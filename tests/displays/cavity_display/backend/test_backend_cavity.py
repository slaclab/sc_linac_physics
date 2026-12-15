from datetime import timedelta, datetime, timezone
from random import randint, choice
from unittest.mock import MagicMock, patch

import pandas as pd
import pytest
from sc_linac_physics.utils.epics import make_mock_pv

from sc_linac_physics.displays.cavity_display.backend.backend_cavity import (
    BackendCavity,
)
from sc_linac_physics.displays.cavity_display.backend.fault import Fault
from sc_linac_physics.utils.archiver import LOCAL_TZ
from tests.displays.cavity_display.test_utils.utils import mock_parse


@pytest.fixture
def cavity():
    cav_num = randint(1, 8)
    rack = MagicMock()
    rack.rack_name = "A" if cav_num <= 4 else "B"

    rack.cryomodule.linac.machine.lazy_fault_pvs = True
    with patch(
        "sc_linac_physics.displays.cavity_display.utils.utils.parse_csv",
        mock_parse,
    ):
        cavity = BackendCavity(cavity_num=cav_num, rack_object=rack)
        cavity._status_pv_obj = make_mock_pv()
        cavity._severity_pv_obj = make_mock_pv()
        cavity._description_pv_obj = make_mock_pv()
        for fault in cavity.faults.values():
            fault.is_currently_faulted = MagicMock(return_value=False)

        yield cavity


def test_create_faults(cavity):
    cavity.create_faults()

    # mock rack fault is for rack A
    if cavity.number <= 4:
        assert len(cavity.faults.items()) == 6
    else:
        assert len(cavity.faults.items()) == 5


def test_run_through_faults_not_faulted(cavity):
    """1st part we're testing is: No faults"""

    # Calling method
    cavity.run_through_faults()

    cavity._status_pv_obj.put.assert_called_with(str(cavity.number))
    cavity._severity_pv_obj.put.assert_called_with(0)
    cavity._description_pv_obj.put.assert_called_with(" ")


def test_run_through_faults_faulted(cavity):
    """Test that faulted cavity updates status correctly."""
    from unittest.mock import patch

    faulted_fault: Fault = choice(list(cavity.faults.values()))
    print(f"Fault mocked as faulted: {faulted_fault.pv}")
    faulted_fault.is_currently_faulted = MagicMock(return_value=True)

    # Force batch read to fail so it uses sequential fallback
    with patch(
        "sc_linac_physics.utils.epics.batch.PVBatch.get_values",
        side_effect=Exception("Mocked failure"),
    ):
        cavity.run_through_faults()

    cavity._status_pv_obj.put.assert_called_with(faulted_fault.tlc)
    cavity._severity_pv_obj.put.assert_called_with(faulted_fault.severity)
    cavity._description_pv_obj.put.assert_called_with(
        faulted_fault.short_description
    )


def _make_frame(samples):
    """A frame like utils.archiver returns, from (value, naive time) pairs.

    Times are read as Pacific, as the archiver client returns them.
    """
    return pd.DataFrame(
        {
            "timestamp": [ts.replace(tzinfo=LOCAL_TZ) for _, ts in samples],
            "value": [value for value, _ in samples],
        }
    )


def _severity_at(timestamp, severity_samples):
    """Reference scan: the last severity at or before timestamp.

    Copied from utils.severity_of_fault, removed from src as unused, so the
    merge pass in process_fault_history still has something to match.
    """
    sevr = None
    for severity, severity_timestamp in severity_samples:
        try:
            rounded_ts = severity_timestamp.replace(
                microsecond=round(severity_timestamp.microsecond / 10000)
                * 10000
            )
        except ValueError:
            rounded_ts = severity_timestamp.replace(microsecond=0) + timedelta(
                seconds=1
            )
        if (timestamp - rounded_ts).total_seconds() >= 0:
            sevr = severity
        else:
            break
    return sevr


class TestRoundTo10ms:
    def test_rounds_to_nearest_10ms(self):
        ts = datetime(2025, 6, 2, 12, 0, 26, 994000)
        assert BackendCavity._round_to_10ms(ts) == ts.replace(
            microsecond=990000
        )

    def test_carry_goes_to_start_of_next_second(self):
        ts = datetime(2025, 6, 2, 12, 0, 26, 996000)
        assert BackendCavity._round_to_10ms(ts) == datetime(
            2025, 6, 2, 12, 0, 27
        )

    def test_carry_across_minute(self):
        ts = datetime(2025, 6, 2, 12, 0, 59, 999999)
        assert BackendCavity._round_to_10ms(ts) == datetime(
            2025, 6, 2, 12, 1, 0
        )


class TestProcessFaultHistory:
    def test_status_near_end_of_second_ignores_later_severity(self, cavity):
        """A status at .996 s must not pick up a severity 0.6 s later."""
        base = datetime(2025, 6, 2, 12, 0, 0)
        status_ts = base + timedelta(seconds=26, microseconds=996000)
        statuses = _make_frame([("SSA", status_ts)])
        severities = _make_frame(
            [
                (2, status_ts),
                (0, status_ts + timedelta(milliseconds=600)),
            ]
        )

        counts, events = cavity.process_fault_history(statuses, severities)

        assert events[0].severity == 2
        assert counts["SSA"].alarm_count == 1

    def test_counts_and_events_match_severities(self, cavity):
        """Statuses pick up the severity in effect at their timestamp."""
        base = datetime(2025, 6, 2, 12, 0, 0)
        statuses = _make_frame(
            [
                ("SSA", base + timedelta(seconds=10)),
                (str(cavity.number), base + timedelta(seconds=20)),
                ("QCH", base + timedelta(seconds=30)),
            ]
        )
        severities = _make_frame(
            [
                (2, base + timedelta(seconds=10)),  # alarm during SSA
                (0, base + timedelta(seconds=20)),
                (1, base + timedelta(seconds=30)),  # warning during QCH
            ]
        )

        counts, events = cavity.process_fault_history(statuses, severities)

        assert counts["SSA"].alarm_count == 1
        assert counts["QCH"].warning_count == 1
        # All three transitions recorded, including the OK one
        assert len(events) == 3
        assert events[0].severity == 2
        assert events[1].severity == 0  # the OK clear
        assert events[2].severity == 1
        assert events[0].timestamp < events[1].timestamp < events[2].timestamp

    def test_severity_matching_equivalent_to_per_sample_scan(self, cavity):
        """The merge pass must match a per-sample scan of the severities."""
        base = datetime(2025, 6, 2, 12, 0, 0)
        # offset timestamps so the matching isn't trivial
        severity_samples = [
            (i % 4, base + timedelta(seconds=5 * i)) for i in range(40)
        ]
        severities = _make_frame(severity_samples)
        statuses = _make_frame(
            [("SSA", base + timedelta(seconds=3 + 7 * i)) for i in range(25)]
        )

        _, events = cavity.process_fault_history(statuses, severities)

        for event in events:
            ts = cavity._round_to_10ms(event.timestamp)
            assert event.severity == _severity_at(ts, severity_samples)

    def test_status_before_any_severity_counts_invalid(self, cavity):
        """A status sample with no severity yet has severity None."""
        base = datetime(2025, 6, 2, 12, 0, 0)
        statuses = _make_frame([("SSA", base)])
        severities = _make_frame([(2, base + timedelta(seconds=10))])

        counts, events = cavity.process_fault_history(statuses, severities)

        assert counts["SSA"].invalid_count == 1
        assert events[0].severity is None

    def test_event_times_are_naive_pacific(self, cavity):
        """The heatmap compares event times with naive Qt times."""
        base = datetime(2025, 6, 2, 12, 0, 0)
        statuses = _make_frame([("SSA", base)])
        severities = _make_frame([(2, base)])

        _, events = cavity.process_fault_history(statuses, severities)

        assert events[0].timestamp == base
        assert events[0].timestamp.tzinfo is None

    def test_fall_back_hour_keeps_archiver_order(self, cavity):
        """Both 01:30s on 2024-11-03 become naive 01:30, still in order."""
        pdt = datetime(2024, 11, 3, 8, 30, tzinfo=timezone.utc)
        pst = datetime(2024, 11, 3, 9, 30, tzinfo=timezone.utc)
        statuses = pd.DataFrame(
            {"timestamp": [pdt, pst], "value": ["SSA", "QCH"]}
        )
        severities = pd.DataFrame({"timestamp": [pdt], "value": [2]})

        _, events = cavity.process_fault_history(statuses, severities)

        assert [e.status for e in events] == ["SSA", "QCH"]
        assert [e.timestamp for e in events] == [
            datetime(2024, 11, 3, 1, 30)
        ] * 2


class TestGetFaultHistory:
    READ = (
        "sc_linac_physics.displays.cavity_display.backend.backend_cavity"
        ".ArchiverStore.read"
    )

    def test_reads_status_and_severity_through_the_store(self, cavity):
        start = datetime(2025, 6, 2, 12, 0)
        end = datetime(2025, 6, 2, 13, 0)
        status_pv = cavity.pv_addr("CUDSTATUS")
        sevr_pv = cavity.pv_addr("CUDSEVR")
        frames = {
            status_pv: _make_frame([("SSA", start)]),
            sevr_pv: _make_frame([(2, start)]),
        }
        with patch(
            self.READ,
            autospec=True,
            side_effect=lambda _, pv, s, e, progress: frames[pv],
        ) as read:
            counts, events = cavity.get_fault_history(start, end)

        assert [c.args[1:4] for c in read.call_args_list] == [
            (status_pv, start, end),
            (sevr_pv, start, end),
        ]
        assert counts["SSA"].alarm_count == 1
        assert events[0].timestamp == start

    def test_progress_says_which_pv(self, cavity):
        messages = []

        def read(_, pv, start, end, progress):
            progress("May 2026 (1 of 1): from disk")
            return _make_frame([])

        with patch(self.READ, autospec=True, side_effect=read):
            cavity.get_fault_history(
                datetime(2025, 6, 2, 12, 0),
                datetime(2025, 6, 2, 13, 0),
                messages.append,
            )

        assert messages == [
            "fault status, May 2026 (1 of 1): from disk",
            "severity, May 2026 (1 of 1): from disk",
        ]

    def test_archiver_error_returns_empty(self, cavity):
        with patch(self.READ, side_effect=RuntimeError("archiver down")):
            counts, events = cavity.get_fault_history(
                datetime(2025, 6, 2, 12, 0), datetime(2025, 6, 2, 13, 0)
            )

        assert len(counts) == 0
        assert events == []


def test_batch_pv_init_keeps_only_connected_pvs(cavity):
    """Created together, then each waited on; a dead PV is left unset."""
    from sc_linac_physics.utils.epics import PVConnectionError

    cavity._status_pv_obj = None
    cavity._severity_pv_obj = None
    cavity._description_pv_obj = None
    created = []

    def fake_pv(name, **kwargs):
        pv = MagicMock(pvname=name)
        if name == cavity.severity_pv:
            pv.ensure_connected.side_effect = PVConnectionError("down")
        created.append(pv)
        return pv

    with patch(
        "sc_linac_physics.displays.cavity_display.backend.backend_cavity.PV",
        side_effect=fake_pv,
    ):
        connected = cavity._batch_pv_init()

    assert connected == 2
    assert len(created) == 3
    assert cavity._status_pv_obj is created[0]
    assert cavity._severity_pv_obj is None
    assert cavity._description_pv_obj is created[2]
    for pv in created:
        pv.ensure_connected.assert_called_once_with(timeout=0.5)
