from unittest.mock import MagicMock, patch

import pytest

from sc_linac_physics.cli import pv_info

P = "ACCL:L1B:0210:PZT:"

# PUSH_DFGAIN / SAVE_DFGAIN links as ACCL:L1B:0210:PZT served them on
# 2026-10-20 (docs/utils/epics_records.md). DESCs and values are made up.
PUSH_DFGAIN = {
    P + "PUSH_DFGAIN": "0",
    P + "PUSH_DFGAIN.RTYP": "ao",
    P + "PUSH_DFGAIN.DESC": "Push new DF gain",
    P + "PUSH_DFGAIN.DOL": P + "DFGAIN_NEW NPP NMS",
    P + "PUSH_DFGAIN.OMSL": "closed_loop",
    P + "PUSH_DFGAIN.OUT": P + "DFGAIN PP NMS",
    P + "PUSH_DFGAIN.FLNK": "",
    P + "DFGAIN_NEW": "0.85",
    P + "DFGAIN_NEW.RTYP": "ao",
    P + "DFGAIN_NEW.DESC": "A detune gain",
    P + "DFGAIN": "0.8",
    P + "DFGAIN.RTYP": "ao",
    P + "DFGAIN.DESC": "A detune gain",
}


class FakePV:
    def __init__(self, name, served, enum_strs=None):
        self.pvname = name
        self.connected = name in served
        self._value = served.get(name)
        self.host = "cpu-l1b-rf02:5068"
        self.access = "read-only"
        self.type = "time_enum" if enum_strs else "time_double"
        self.enum_strs = None
        self._enum_strs = enum_strs
        self.put = MagicMock()

    def wait_for_connection(self, timeout=None):
        return self.connected

    def get(self, as_string=False, **kwargs):
        return self._value

    def get_ctrlvars(self, **kwargs):
        self.enum_strs = self._enum_strs


@pytest.fixture
def serve():
    """Patch PV so each PV(name) serves the given {name: string} dict."""
    created = []

    def _serve(served, enums=None):
        enums = enums or {}

        def make_pv(name, **kwargs):
            pv = FakePV(name, served, enums.get(name))
            created.append(pv)
            return pv

        fake = MagicMock(side_effect=make_pv)
        patcher = patch.object(pv_info, "PV", fake)
        patcher.start()
        return created

    yield _serve
    patch.stopall()
    for pv in created:
        pv.put.assert_not_called()


def describe(name, **kwargs):
    return "\n".join(pv_info.describe(name, **kwargs))


class TestResolve:
    def test_full_name_used_as_is(self, serve):
        serve({})
        assert pv_info.candidates("QUAD:L0B:0185:CTRL", "02", 1) == [
            "QUAD:L0B:0185:CTRL"
        ]

    def test_suffix_gets_every_cavity_prefix(self):
        names = pv_info.candidates("PUSH_DFGAIN", "02", 1)
        assert {
            "ACCL:L1B:0210:PUSH_DFGAIN",
            "ACCL:L1B:0210:PZT:PUSH_DFGAIN",
            "ACCL:L1B:0210:STEP:PUSH_DFGAIN",
            "ACCL:L1B:0210:SSA:PUSH_DFGAIN",
        } <= set(names)

    def test_name_as_typed_is_tried_first(self):
        assert pv_info.candidates("CTE:CM01", "01", 1)[0] == "CTE:CM01"

    def test_linac_comes_from_cryomodule(self):
        assert "ACCL:L1B:H180:ADES" in pv_info.candidates("ADES", "H1", 8)
        assert "ACCL:L3B:3530:ADES" in pv_info.candidates("ADES", "35", 3)

    @pytest.mark.parametrize(
        "suffix, cm, full",
        [
            ("DS:LVL", "01", "CLL:CM01:2301:DS:LVL"),
            ("PVJT:SP_RQST", "01", "CLIC:CM01:3001:PVJT:SP_RQST"),
            ("PVJT:SP_RQST", "H1", "CLIC:HL01:3001:PVJT:SP_RQST"),
            ("EHCV:MANPOS_RQST", "01", "CPIC:CM01:0000:EHCV:MANPOS_RQST"),
            ("CAS_ACCESS", "01", "CRYO:CM01:0:CAS_ACCESS"),
            ("AACTMEANSUM", "01", "ACCL:L0B:0100:AACTMEANSUM"),
            ("COMBO_P", "02", "VGXX:L1B:0214:COMBO_P"),
            ("CTRL", "02", "QUAD:L1B:0285:CTRL"),
        ],
    )
    def test_suffix_under_model_prefixes(self, suffix, cm, full):
        assert full in pv_info.candidates(suffix, cm, 1)

    def test_every_decarad_head_is_a_candidate(self):
        names = pv_info.candidates("GAMMAAVE", "02", 1)
        assert "RADM:SYS0:100:01:GAMMAAVE" in names
        assert "RADM:SYS0:200:10:GAMMAAVE" in names

    def test_unknown_cryomodule(self):
        with pytest.raises(ValueError, match="99"):
            pv_info.candidates("ADES", "99", 1)

    def test_suffix_resolves_to_the_one_that_answers(self, serve):
        serve(PUSH_DFGAIN)
        out = describe("PUSH_DFGAIN")
        assert out.startswith(P + "PUSH_DFGAIN\n")

    def test_several_answer_lists_them(self, serve):
        serve({"ACCL:L1B:0210:X": "1", P + "X": "2"})
        out = describe("X")
        assert "answers under more than one prefix" in out
        assert "ACCL:L1B:0210:X" in out and P + "X" in out
        assert "Links" not in out

    def test_none_answer(self, serve):
        serve({})
        out = describe("NOPE")
        assert out.startswith("No response from NOPE, as typed or under any")
        assert "CM02 cavity 1" in out


class TestRecord:
    def test_header_has_cainfo_facts(self, serve):
        serve(PUSH_DFGAIN)
        out = describe(P + "PUSH_DFGAIN")
        assert "cpu-l1b-rf02:5068" in out
        assert "read-only" in out
        assert "DBF_DOUBLE" in out
        assert 'ao record: "Push new DF gain"' in out
        assert "value: 0" in out

    def test_reverse_link_warning_comes_before_links(self, serve):
        serve(PUSH_DFGAIN)
        out = describe(P + "PUSH_DFGAIN")
        assert 'dbgrep "*PUSH_DFGAIN*"' in out
        assert "dbpr" in out
        assert out.index("dbgrep") < out.index("Links")

    def test_enum_states_listed_with_numbers(self, serve):
        name = P + "RFTESTSTAT"
        serve(
            {name: "Pass", name + ".RTYP": "mbbi", name + ".DESC": ""},
            enums={name: ("Pass", "Warning", "Fail")},
        )
        out = describe(name)
        assert "DBF_ENUM" in out
        assert "[0] Pass" in out and "[2] Fail" in out

    def test_no_response(self, serve):
        serve({})
        assert "No response" in describe(P + "NOPE")

    def test_no_record_fields(self, serve):
        """sc-sim serves most PVs without a record behind them."""
        serve({P + "DFGAIN_NEW": "0.85"})
        out = describe(P + "DFGAIN_NEW")
        assert "no record fields" in out
        assert "Links" not in out


class TestLinks:
    def test_push_dfgain(self, serve):
        serve(PUSH_DFGAIN)
        out = describe(P + "PUSH_DFGAIN")
        assert "OMSL  closed_loop" in out
        assert "DOL   " + P + "DFGAIN_NEW" in out
        assert "NPP: reads it as it stands" in out
        assert "NMS: does not pass on its alarm severity" in out
        assert "OUT   " + P + "DFGAIN" in out
        assert (
            "PP: writes it, then makes it process if it is passive "
            "(not over a CA link)" in out
        )
        assert "FLNK" not in out
        assert "Processing it copies DFGAIN_NEW as it stands into DFGAIN." in (
            out
        )

    def test_targets_read_one_hop(self, serve):
        serve(PUSH_DFGAIN)
        out = describe(P + "PUSH_DFGAIN")
        assert '→ ao "A detune gain" = 0.85' in out
        assert '→ ao "A detune gain" = 0.8' in out

    def test_target_no_response(self, serve):
        served = dict(PUSH_DFGAIN)
        del served[P + "DFGAIN"]
        serve(served)
        assert "→ no response" in describe(P + "PUSH_DFGAIN")

    def test_supervisory(self, serve):
        served = dict(PUSH_DFGAIN, **{P + "PUSH_DFGAIN.OMSL": "supervisory"})
        serve(served)
        out = describe(P + "PUSH_DFGAIN")
        assert "supervisory: ignores DOL" in out
        assert "Processing it writes its own value into DFGAIN." in out

    def test_only_type_fields_asked_for(self, serve):
        created = serve(PUSH_DFGAIN)
        describe(P + "PUSH_DFGAIN")
        asked = {pv.pvname for pv in created}
        assert P + "PUSH_DFGAIN.INP" not in asked
        assert P + "PUSH_DFGAIN.INPA" not in asked

    def test_unknown_type_asks_every_field(self, serve):
        name = P + "THING"
        created = serve({name: "1", name + ".RTYP": "weird"})
        describe(name)
        asked = {pv.pvname for pv in created}
        assert {name + ".INP", name + ".DOL", name + ".INPL"} <= asked

    def test_input_record_with_cp(self, serve):
        name = P + "AMP"
        serve(
            {
                name: "3",
                name + ".RTYP": "ai",
                name + ".DESC": "",
                name + ".INP": P + "RAW CP MS",
                name + ".FLNK": P + "NEXT",
            }
        )
        out = describe(name)
        assert "CP: this record processes whenever RAW changes" in out
        assert "MS: passes on its alarm severity" in out
        assert "FLNK  " + P + "NEXT" in out
        assert "Its value comes from RAW." in out

    def test_calc(self, serve):
        name = P + "SUM"
        serve(
            {
                name: "5",
                name + ".RTYP": "calc",
                name + ".DESC": "",
                name + ".CALC": "A+B",
                name + ".INPA": P + "A NPP",
                name + ".INPB": P + "B NPP",
                name + ".INPC": "",
            }
        )
        out = describe(name)
        assert "INPA  " + P + "A" in out
        assert "INPC" not in out
        assert "Its value is CALC = A+B over the inputs above." in out

    @pytest.mark.parametrize(
        "link, label",
        [("@asyn(PORT,0)", "hardware address"), ("0.5", "constant")],
    )
    def test_non_pv_links(self, serve, link, label):
        name = P + "IN"
        serve(
            {
                name: "1",
                name + ".RTYP": "ai",
                name + ".DESC": "",
                name + ".INP": link,
            }
        )
        out = describe(name)
        assert f"INP   {link}  ({label}, not a PV)" in out


def test_pp_dol_summary_is_qualified(serve):
    served = dict(PUSH_DFGAIN, **{P + "PUSH_DFGAIN.DOL": P + "DFGAIN_NEW PP"})
    serve(served)
    out = describe(P + "PUSH_DFGAIN")
    assert "makes it process first if it is passive, then reads it" in out
    assert (
        "copies DFGAIN_NEW after processing it if it is passive into DFGAIN"
        in out
    )


def test_field_qualified_name_uses_its_record(serve):
    served = dict(PUSH_DFGAIN, **{P + "PUSH_DFGAIN.PROC": "0"})
    serve(served)
    out = describe(P + "PUSH_DFGAIN.PROC")
    assert out.startswith(P + "PUSH_DFGAIN.PROC\n")
    assert 'ao record: "Push new DF gain"' in out
    assert 'dbgrep "*PUSH_DFGAIN*"' in out
    assert "copies DFGAIN_NEW as it stands into DFGAIN." in out


def test_field_qualified_target_reads_its_record(serve):
    name = P + "AMP"
    serve(
        {
            name: "3",
            name + ".RTYP": "ai",
            name + ".DESC": "",
            name + ".INP": P + "RAW.VAL NPP",
            name + ".FLNK": "",
            P + "RAW.VAL": "7",
            P + "RAW.RTYP": "ai",
            P + "RAW.DESC": "Raw amp",
        }
    )
    assert '→ ai "Raw amp" = 7' in describe(name)


def test_each_target_read_once(serve):
    name = P + "SUM"
    created = serve(
        {
            name: "5",
            name + ".RTYP": "calc",
            name + ".DESC": "",
            name + ".CALC": "A+B",
            name + ".INPA": P + "A NPP",
            name + ".INPB": P + "A NPP",
        }
    )
    describe(name)
    asked = [pv.pvname for pv in created]
    assert asked.count(P + "A") == 1


def test_sim_style_zero_flnk_is_unset(serve):
    """sc-sim's ai records serve INP and FLNK as "0"."""
    name = "ACCL:L1B:0200:NRP:STATSUMY"
    serve(
        {
            name: "0",
            name + ".RTYP": "ai",
            name + ".DESC": "",
            name + ".INP": "0",
            name + ".FLNK": "0",
        }
    )
    out = describe(name)
    assert "INP   0  (constant, not a PV)" in out
    assert "FLNK" not in out


def test_main_prints(serve, capsys):
    serve(PUSH_DFGAIN)
    with patch("sys.argv", ["sc-pv-info", "PUSH_DFGAIN", "--cm", "02"]):
        pv_info.main()
    assert "copies DFGAIN_NEW" in capsys.readouterr().out


R = "RADM:SYS0:100:01:"

# GAMMAAVE averaging GAMMAHST, the way the decarad IOC was described in
# the request for this feature. SCAN, ALG and N values are made up.
DECARAD = {
    R + "GAMMAAVE": "0.12",
    R + "GAMMAAVE.RTYP": "compress",
    R + "GAMMAAVE.DESC": "Gamma dose rate average",
    R + "GAMMAAVE.SCAN": "Passive",
    R + "GAMMAAVE.INP": R + "GAMMAHST CP MS",
    R + "GAMMAAVE.ALG": "N to 1 Average",
    R + "GAMMAAVE.N": "10",
    R + "GAMMAAVE.NSAM": "1",
    R + "GAMMAAVE.FLNK": "",
    R + "GAMMAHST": "0.1",
    R + "GAMMAHST.RTYP": "compress",
    R + "GAMMAHST.DESC": "Gamma dose rate history",
    R + "GAMMAHST.SCAN": "1 second",
}


class TestScan:
    @pytest.mark.parametrize(
        "scan, words",
        [
            ("1 second", "processes every 1 second"),
            (".1 second", "processes every .1 seconds"),
            ("10 second", "processes every 10 seconds"),
            ("Passive", "Passive: processes only when another record's PP"),
            ("I/O Intr", "processes when its device support reports new data"),
            ("Event", "processes when its EVNT event is posted"),
            ("Weird", "SCAN = Weird"),
            (None, "SCAN doesn't answer"),
        ],
    )
    def test_words(self, scan, words):
        assert words in pv_info._scan_words(scan)

    def test_record_scan_in_header(self, serve):
        served = dict(PUSH_DFGAIN, **{P + "PUSH_DFGAIN.SCAN": "Passive"})
        serve(served)
        out = describe(P + "PUSH_DFGAIN")
        assert "  Passive: processes only when" in out
        assert "one of its own CP/CPP inputs changes" in out
        assert out.index("Passive") < out.index("value:")

    def test_target_scan_under_target(self, serve):
        serve(DECARAD)
        out = describe(R + "GAMMAAVE")
        target = out.index('→ compress "Gamma dose rate history"')
        assert out.index("processes every 1 second") > target

    def test_scan_read_in_the_same_batch(self, serve):
        created = serve(DECARAD)
        with patch.object(
            pv_info, "_connect", wraps=pv_info._connect
        ) as connect:
            describe(R + "GAMMAAVE")
        batches = [list(c.args[0]) for c in connect.call_args_list]
        head = [b for b in batches if R + "GAMMAAVE.RTYP" in b]
        assert R + "GAMMAAVE.SCAN" in head[0]
        assert [pv.pvname for pv in created].count(R + "GAMMAHST.SCAN") == 1


class TestCompress:
    def test_alg_and_n_in_summary(self, serve):
        serve(DECARAD)
        out = describe(R + "GAMMAAVE")
        assert (
            "It averages each group of 10 inputs from GAMMAHST into one "
            "value (ALG N to 1 Average, N 10, NSAM 1)." in out
        )
        assert "CP: this record processes whenever GAMMAHST changes" in out

    def test_only_compress_fields_asked_for(self, serve):
        created = serve(DECARAD)
        describe(R + "GAMMAAVE")
        asked = {pv.pvname for pv in created}
        assert {R + "GAMMAAVE.ALG", R + "GAMMAAVE.N"} <= asked
        assert R + "GAMMAAVE.DOL" not in asked
        assert R + "GAMMAHST.ALG" not in asked

    def test_circular_buffer_uses_nsam(self, serve):
        served = dict(
            DECARAD,
            **{
                R + "GAMMAAVE.ALG": "Circular Buffer",
                R + "GAMMAAVE.NSAM": "10",
            },
        )
        serve(served)
        assert "keeps its last 10 inputs from GAMMAHST" in describe(
            R + "GAMMAAVE"
        )

    def test_average_is_in_groups(self, serve):
        served = dict(DECARAD, **{R + "GAMMAAVE.ALG": "Average"})
        serve(served)
        assert "averages each group of 10 input arrays from GAMMAHST" in (
            describe(R + "GAMMAAVE")
        )

    def test_unknown_alg(self, serve):
        served = dict(DECARAD, **{R + "GAMMAAVE.ALG": "Odd"})
        serve(served)
        out = describe(R + "GAMMAAVE")
        assert "compresses its input from GAMMAHST with ALG = Odd." in out
