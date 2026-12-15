"""Client for the LCLS archiver appliance.

Replaces ``lcls_tools.common.data.archiver``, which is deprecated.

Measured against the archiver on site (2026-10-05): the time goes into the
archiver reading each PV, not into the response. JSON, CSV and raw protobuf
responses took about as long. So this sends one request per PV and runs up to
MAX_WORKERS of them at once. On 18 PVs that took 0.5 s against 2-3 s for one
multi-PV request (getDataForPVs.json, which lcls_tools used). A PV the
archiver does not know then fails only its own request; the multi-PV endpoint
returns 404 for the whole batch.

getDataForPVs is not in the user guide. Its server side, doGetMultiPV in
DataRetrievalServlet.java, reads the PVs one at a time on one thread
("For now, we only use the current thread to execute in serial."):
https://github.com/archiver-appliance/epicsarchiverap, file
src/main/org/epics/archiverappliance/retrieval/DataRetrievalServlet.java

Value-at-time is the exception: one POST naming every PV took the same 7-8 s
as splitting it into parallel single-PV POSTs, so it stays one request.

Cold queries are slow whichever method is used: the first query of a
session took 55-138 s, and cold value-at-time lookups 26-63 s. CHECK: is that
the archiver reading from slower storage?

Differences from lcls_tools, on purpose:

- Timestamps are timezone-aware (America/Los_Angeles). lcls_tools returned
  naive datetimes in the local time of whatever machine ran the code.
- HTTP errors raise. lcls_tools' get_data_at_time returned {} on one, which a
  caller cannot tell apart from "no data".

Endpoints: https://epicsarchiver.readthedocs.io/en/stable/user/userguide.html
("Retrieving data using other tools" and "Save/Restore API"). That guide is
old; where it is silent, this follows what the LCLS archiver did when tested.
"""

import logging
import math
import queue
import threading
import time
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from time import sleep
from typing import (
    Callable,
    Dict,
    Iterable,
    Iterator,
    List,
    Optional,
    TypeVar,
    Union,
)
from zoneinfo import ZoneInfo

import pandas as pd
import requests

from sc_linac_physics.utils.epics.config import EPICS_INVALID_VAL
from sc_linac_physics.utils.logger import BASE_LOG_DIR, custom_logger

ARCHIVER_BASE_URL = "http://lcls-archapp.slac.stanford.edu"
ARCHIVER_URL = f"{ARCHIVER_BASE_URL}/retrieval/data"

# Measured on site (2026-10-06), 28 PVs x 2 h, uncached windows, median of 3:
# 1 worker 6.9 s, 2: 3.6 s, 4: 1.9 s, 8: 1.1 s, 16: 1.3 s. Same value as
# FaultDataFetcher.MAX_WORKERS.
MAX_WORKERS = 8

# A proxy in front of the archiver answers 502 at 60 s, so a longer timeout
# never helps; 75 s lets the proxy's 502 arrive and be retried. Measured: range
# requests took 12 s at most (72 h window); cold value-at-time took 26-63 s.
# CHECK: who configures the 60 s proxy limit?
RANGE_TIMEOUT = 75.0
AT_TIME_TIMEOUT = 75.0

# A value-at-time lookup the archiver had not cached took up to 4 attempts in
# testing: the proxy cut off the first ones at 60 s (HTTP 502, a gateway
# error) before one succeeded. So one lookup can block for about 4 minutes
# before it fails.
MAX_RETRIES = 4
RETRY_DELAY = 0.5

# Retry only gateway errors, where the proxy or archiver was busy or cut the
# request off. Those are HTTP 502 (the proxy's 60 s cutoff above), 503 and
# 504. Other server errors, such as 500, fail the same way every time. Retrying
# them only turned one failure into about 5 minutes of waiting.
RETRY_STATUS = frozenset({502, 503, 504})

# A proxy cuts every request off at 60 s, and a long window holds more samples
# than one request can return in that time, so ranges are fetched in chunks.
# Measured on site (2026-10-12), ACCL:L2B:0410:AACTMEAN, uncached windows:
# requests of 8-94 MB ran at 20-25 MB/s plus about 0.2 s each; 234 MB and
# 468 MB ran at about 12 MB/s. JSON is about 99 bytes per scalar sample.
#
# Memory sets the chunk size, not time: parsing a chunk peaks at 6.5x its JSON
# size (one dict per sample), and MAX_WORKERS PVs fetch at once. At 250k
# samples (about 25 MB) that is about 190 MB per PV, 1.5 GB for 8, with about
# 2 s per request. Chunks count samples, which assumes scalar PVs: waveforms
# are not archived (Lisa Zacarias, 2026-10-12). A waveform sample would be
# many times bigger.
CHUNK_SAMPLES = 250_000

# get_binned_values: the archiver reads every raw sample to bin them, about
# 2 M samples/s (count_3600 timings, 2026-10-12), but sends back one value per
# bin. So a binned request is limited by raw samples read, not by what comes
# back: 20 M is about 10 s.
BINNED_CHUNK_SAMPLES = 20_000_000
# Each bin still comes back as one JSON datum, so a request is also capped at
# this many bins, the same budget CHUNK_SAMPLES gives raw samples.
BINNED_CHUNK_BINS = CHUNK_SAMPLES

# Statistics get_binned_values asks for, each checked on site against the raw
# samples of one hour (2026-10-12): mean, min and max matched exactly, std is
# the sample (n-1) standard deviation.
STATISTICS = ("mean", "min", "max", "std", "count")

# Chunks are planned from the archiver's own sample counts, not guessed:
# count_3600(pv) returns the samples in each UTC hour, timestamped at the
# hour's midpoint (checked on site; counts matched raw). The archiver reads
# every sample to count them, about 2 M samples/s, so counts are asked for
# COUNT_WINDOW at a time to keep each request short. A window no longer than
# COUNT_BIN is fetched in one request without counting.
COUNT_BIN = timedelta(hours=1)
# 31 days, so one calendar month is one window (utils/archiver_store.py).
COUNT_WINDOW = timedelta(days=31)
# _split_by_total stops halving here: 250k samples in a minute is over 4 kHz.
MIN_SPLIT = timedelta(minutes=1)

LOCAL_TZ = ZoneInfo("America/Los_Angeles")

# The archiver client's logger. At INFO it writes one line per PV fetched,
# per month cached and per value-at-time lookup. WARNING adds retries and
# failed cache writes; DEBUG adds every request and cache hit. It is created
# on first use, as utils/epics/logger.py does, so importing this module opens
# no log files.
_logger: Optional[logging.Logger] = None
# Fetch workers can ask for the logger at the same moment, and
# custom_logger's check-then-add isn't locked: two first calls would each
# add handlers, and every line would print twice.
_logger_lock = threading.Lock()


def get_logger() -> logging.Logger:
    """The archiver client's logger: console, and logfiles/archiver/."""
    global _logger
    with _logger_lock:
        if _logger is None:
            # Handlers pass DEBUG; the logger's own level picks what shows,
            # so get_logger().setLevel(logging.DEBUG) is enough to see more.
            logger = custom_logger(
                "sc_linac_physics.utils.archiver",
                log_dir=BASE_LOG_DIR / "archiver",
                log_filename="archiver",
                level=logging.DEBUG,
            )
            logger.setLevel(logging.INFO)
            _logger = logger
    return _logger


COLUMNS = ["timestamp", "value", "severity", "status", "valid"]

Value = Union[float, int, str]

T = TypeVar("T")
R = TypeVar("R")


class ArchiverError(Exception):
    """The archiver request failed."""


class ArchiverTimeoutError(ArchiverError):
    """The archiver did not answer in time, on every attempt."""


class ArchiverConnectionError(ArchiverError):
    """The archiver could not be reached, on every attempt."""


class PVNotArchivedError(ArchiverError):
    """The archiver does not know one or more PVs (HTTP 404)."""

    def __init__(self, pvs: List[str]):
        self.pvs = pvs
        super().__init__(f"not in the archiver: {', '.join(pvs)}")


@dataclass(frozen=True)
class ArchiverSample:
    """One archived value."""

    timestamp: datetime
    value: Value
    severity: int
    status: int

    @property
    def valid(self) -> bool:
        return self.severity != EPICS_INVALID_VAL


def get_values_over_time_range(
    pvs: Iterable[str],
    start: datetime,
    end: datetime,
    timeout: float = RANGE_TIMEOUT,
    max_workers: int = MAX_WORKERS,
) -> Dict[str, pd.DataFrame]:
    """Return every archived sample of each PV between start and end.

    One DataFrame per PV, with columns COLUMNS. A PV with no samples in the
    window gets an empty DataFrame, not an error. Naive datetimes are read as
    America/Los_Angeles.

    Raises PVNotArchivedError, naming every unknown PV, once all requests have
    finished. Timeouts, connection errors and HTTP 502/503/504 are retried,
    then raised. Any other error raises ArchiverError naming the PV. That
    includes a reply that reports success but isn't the expected JSON.
    """
    pvs = list(pvs)

    def fetch(pv: str) -> Optional[pd.DataFrame]:
        try:
            frames = list(iter_range_chunks(pv, start, end, timeout))
        except PVNotArchivedError:
            return None
        # An empty frame's columns are object dtype; mixing one in would turn
        # the timestamps into objects too, so chunks are never empty.
        return pd.concat(frames, ignore_index=True) if frames else _to_frame([])

    frames = dict(zip(pvs, _map_in_daemon_threads(fetch, pvs, max_workers)))

    missing = [pv for pv, frame in frames.items() if frame is None]
    if missing:
        raise PVNotArchivedError(missing)
    return frames


def iter_range_chunks(
    pv: str, start: datetime, end: datetime, timeout: float = RANGE_TIMEOUT
) -> Iterator[pd.DataFrame]:
    """Yield one PV's samples between start and end, a chunk at a time.

    Chunks come in time order, none empty, with no sample twice. Joined with
    pd.concat they equal get_values_over_time_range's frame for the PV. Use
    this to process or store a long window without holding all of it.
    Naive datetimes are read as America/Los_Angeles.

    Raises PVNotArchivedError if the archiver does not know the PV, before
    the first chunk or partway through. Other errors name the PV.

    A window can start with the last sample before "from", and a sample
    exactly on a boundary came back in both windows around it (checked on
    site, 2026-10-12). So each chunk after the first keeps only samples after
    the last one already kept. That holds whether or not the earlier sample
    comes back. Stitched that way, the chunks matched one request for the
    whole window (60 days, checked on site).

    Each chunk becomes a DataFrame as it arrives. Holding every chunk's JSON
    until the end peaked at 3.7 GB for a 156 MB result (60 days, 4.7 M
    samples, measured 2026-10-12).
    """
    # Chunk in UTC: adding a timedelta to a Pacific time is wall-clock
    # arithmetic, which skips or repeats an hour across a DST change.
    start = _aware(start).astimezone(timezone.utc)
    end = _aware(end).astimezone(timezone.utc)
    try:
        yield from _iter_chunks(pv, start, end, timeout)
    except PVNotArchivedError:
        raise
    except ArchiverError as e:
        # Every range request has the same URL; name the PV that failed.
        raise type(e)(f"{pv}: {e}") from e
    except (KeyError, IndexError, TypeError) as e:
        # The reply reported success, but its JSON is missing fields that
        # splitting the window into chunks, or reading them, depends on.
        raise ArchiverError(f"{pv}: unexpected response: {e!r}") from e


def _iter_chunks(
    pv: str, start: datetime, end: datetime, timeout: float
) -> Iterator[pd.DataFrame]:
    began = time.monotonic()
    bounds = _plan_chunks(pv, start, end, timeout)
    if bounds is None:
        raise PVNotArchivedError([pv])
    last: Optional[tuple] = None
    samples = 0
    for chunk_start, chunk_end in zip(bounds, bounds[1:]):
        payload = _get_json(pv, chunk_start, chunk_end, timeout)
        if payload is None:
            raise PVNotArchivedError([pv])
        chunk = payload[0]["data"] if payload else []
        if last is not None:
            chunk = [datum for datum in chunk if _key(datum) > last]
        if chunk:
            last = _key(chunk[-1])
            samples += len(chunk)
            yield _to_frame(chunk)
        del payload, chunk
    get_logger().info(
        "%s %s: %d samples in %d chunk(s), %.1f s",
        pv,
        _span(start, end),
        samples,
        len(bounds) - 1,
        time.monotonic() - began,
    )


def _plan_chunks(
    pv: str,
    start: datetime,
    end: datetime,
    timeout: float,
    limit: int = CHUNK_SAMPLES,
) -> Optional[List[datetime]]:
    """Return chunk boundaries from start to end; None if not archived.

    Planned COUNT_WINDOW at a time, from hourly counts where the archiver
    gives them and from totals where it does not (_split_by_total).
    """
    if end - start <= COUNT_BIN:
        return [start, end]
    bounds = [start]
    window_start = start
    while window_start < end:
        window_end = min(window_start + COUNT_WINDOW, end)
        planned = _plan_window(pv, window_start, window_end, timeout, limit)
        if planned is None:
            return None
        bounds.extend(planned[1:])
        window_start = window_end
    return bounds


def _plan_window(
    pv: str, start: datetime, end: datetime, timeout: float, limit: int
) -> Optional[List[datetime]]:
    # The archiver applies an operator to a PV when the operator wraps the
    # PV's name in the "pv" parameter: "count_3600(ACCL:...)" returns how
    # many samples fall in each 3600 s bin instead of the samples. That is
    # the retrieval API's way to ask for processed data; see "Processing of
    # data" in the user guide linked at the top. Built from COUNT_BIN so the
    # bins asked for are the ones _group_bins walks.
    operator = f"count_{int(COUNT_BIN.total_seconds())}({pv})"
    payload = _get_json(operator, start, end, timeout)
    if payload is None:
        return None
    bins = payload[0]["data"] if payload else []
    if not bins:
        return _split_by_total(pv, start, end, timeout, limit)
    counts = {_bin_start(datum["secs"]): datum["val"] for datum in bins}
    return _group_bins(start, end, counts, limit)


def _split_by_total(
    pv: str,
    start: datetime,
    end: datetime,
    timeout: float,
    limit: int = CHUNK_SAMPLES,
) -> Optional[List[datetime]]:
    """Bound start..end for a PV count_3600 gives no bins for.

    That is a string PV, or a PV with nothing archived in the window
    (checked on site, 2026-10-12: count_3600 of CUDSTATUS was empty, of
    CUDSEVR, an enum, was not). ncount(pv), one total for the window, does
    work on strings, and matched the raw samples. A string PV can change
    fast (a CUDSTATUS flapping between the cavity number and POT), so a
    window over limit is halved, and each half counted again.
    """
    payload = _get_json(f"ncount({pv})", start, end, timeout)
    if payload is None:
        return None
    data = payload[0]["data"] if payload else []
    total = data[0]["val"] if data else 0
    if total <= limit or end - start <= MIN_SPLIT:
        return [start, end]
    middle = start + (end - start) / 2
    left = _split_by_total(pv, start, middle, timeout, limit)
    if left is None:
        return None
    right = _split_by_total(pv, middle, end, timeout, limit)
    if right is None:
        return None
    return left + right[1:]


def _group_bins(
    start: datetime,
    end: datetime,
    counts: Dict[int, float],
    limit: int = CHUNK_SAMPLES,
) -> List[datetime]:
    """Cut start..end into chunks of at most limit samples.

    counts maps each COUNT_BIN's start (UTC epoch seconds) to its samples;
    a missing bin has none. A bin with more than limit is split into
    equal parts, assuming its samples are spread evenly.
    """
    step = int(COUNT_BIN.total_seconds())
    bounds, in_chunk = [start], 0.0
    t = _bin_start(start.timestamp())
    while t < end.timestamp():
        lo = max(_utc(t), start)
        hi = min(_utc(t + step), end)
        n = counts.get(t, 0.0)
        if in_chunk and in_chunk + n > limit:
            bounds.append(lo)
            in_chunk = 0.0
        parts = max(1, math.ceil(n / limit))
        bounds.extend(lo + (hi - lo) * k / parts for k in range(1, parts))
        in_chunk += n / parts
        t += step
    bounds.append(end)
    return bounds


def _get_json(
    pv: str, start: datetime, end: datetime, timeout: float
) -> Optional[list]:
    began = time.monotonic()
    response = _request(
        "GET",
        f"{ARCHIVER_URL}/getData.json",
        timeout,
        params={"pv": pv, "from": _to_utc_iso(start), "to": _to_utc_iso(end)},
    )
    if response is None:
        get_logger().debug("GET %s %s: not archived", pv, _span(start, end))
        return None
    get_logger().debug(
        "GET %s %s: %.1f MB in %.2f s",
        pv,
        _span(start, end),
        len(response.content) / 1e6,
        time.monotonic() - began,
    )
    return _json(response, "getData.json")


def _span(start: datetime, end: datetime) -> str:
    """start..end in Pacific time, for log lines."""
    fmt = "%Y-%m-%d %H:%M"
    return (
        f"{start.astimezone(LOCAL_TZ):{fmt}}..{end.astimezone(LOCAL_TZ):{fmt}}"
    )


def _bin_start(secs: float) -> int:
    step = int(COUNT_BIN.total_seconds())
    return int(secs // step) * step


def _utc(secs: int) -> datetime:
    return datetime.fromtimestamp(secs, tz=timezone.utc)


def _key(datum: dict) -> tuple:
    return datum["secs"], datum.get("nanos", 0)


def get_binned_values(
    pvs: Iterable[str],
    start: datetime,
    end: datetime,
    bin_size: timedelta,
    statistic: str = "mean",
    timeout: float = RANGE_TIMEOUT,
    max_workers: int = MAX_WORKERS,
) -> Dict[str, pd.DataFrame]:
    """Return one statistic per bin for each PV, computed by the archiver.

    For plotting or skimming long spans of a numeric PV without fetching every
    sample: a year in 1-hour bins is 8,760 values. One DataFrame per PV with
    columns timestamp (each bin's start, America/Los_Angeles), value and count
    (samples in the bin). Bins are aligned to UTC multiples of bin_size, so a
    bin straddling start covers time before it; its count says how many
    samples it holds.

    Bins with no samples are left out: the archiver fills them with the
    previous bin's value (checked on site), which would draw a gap as a flat
    line. statistic is one of STATISTICS. Raises PVNotArchivedError, naming
    every unknown PV, once all requests have finished.
    """
    if statistic not in STATISTICS:
        raise ValueError(f"statistic must be one of {STATISTICS}")
    step = int(bin_size.total_seconds())
    if step < 1 or step != bin_size.total_seconds():
        raise ValueError("bin_size must be a whole number of seconds")
    pvs = list(pvs)
    start = _aware(start).astimezone(timezone.utc)
    end = _aware(end).astimezone(timezone.utc)

    def fetch(pv: str) -> Optional[pd.DataFrame]:
        try:
            return _fetch_binned(pv, start, end, step, statistic, timeout)
        except ArchiverError as e:
            raise type(e)(f"{pv}: {e}") from e

    frames = dict(zip(pvs, _map_in_daemon_threads(fetch, pvs, max_workers)))
    missing = [pv for pv, frame in frames.items() if frame is None]
    if missing:
        raise PVNotArchivedError(missing)
    return frames


def _fetch_binned(
    pv: str,
    start: datetime,
    end: datetime,
    step: int,
    statistic: str,
    timeout: float,
) -> Optional[pd.DataFrame]:
    planned = _plan_chunks(pv, start, end, timeout, BINNED_CHUNK_SAMPLES)
    if planned is None:
        return None
    bounds = _binned_bounds(pv, planned, start, end, step)
    rows = []
    last = len(bounds) - 2
    for i, (lo, hi) in enumerate(zip(bounds, bounds[1:])):
        values = _get_json(f"{statistic}_{step}({pv})", lo, hi, timeout)
        if values is None:
            return None
        if statistic == "count":
            counts = values  # the same request; don't send it twice
        else:
            counts = _get_json(f"count_{step}({pv})", lo, hi, timeout)
            if counts is None:
                return None
        # A sample exactly on hi comes back in both windows around it; its
        # bin belongs to the next chunk
        upper = hi if i < last else None
        rows.extend(_binned_rows(values, counts, lo, upper, step))
    return pd.DataFrame(rows, columns=["timestamp", "value", "count"])


def _binned_bounds(
    pv: str, planned: List[datetime], start: datetime, end: datetime, step: int
) -> List[datetime]:
    """Chunk edges for binned requests, all on bin edges.

    No bin is split between two requests, each request reads at most about
    BINNED_CHUNK_SAMPLES raw samples (the planned edges) and returns at most
    BINNED_CHUNK_BINS bins. Raises ValueError if putting the planned edges on
    bin edges would merge two planned chunks: that bin alone holds more
    samples than one request should read.
    """
    inner = [_floor_to(b, step) for b in planned[1:-1]]
    kept = {b for b in inner if start < b < end}
    if len(kept) < len(inner):
        raise ValueError(
            f"{pv}: one {step} s bin holds more than {BINNED_CHUNK_SAMPLES} "
            "samples; use a smaller bin_size"
        )
    span = BINNED_CHUNK_BINS * step
    first = _floor_to(start, step).timestamp()
    by_bins = {
        _utc(first + k * span)
        for k in range(1, int((end.timestamp() - first) // span) + 1)
    }
    kept |= {b for b in by_bins if start < b < end}
    return [start] + sorted(kept) + [end]


def _binned_rows(
    values: list,
    counts: list,
    lo: datetime,
    hi: Optional[datetime],
    step: int,
):
    """(bin start, value, count) for the bins from lo up to hi.

    Each window's first bin can be the one before lo, holding only the
    sample before the window; a bin ending at or before lo is dropped. A
    bin starting at or after hi is dropped too, unless hi is None (the last
    chunk): it belongs to the next request.
    """
    count_of = {
        (d["secs"] // step) * step: d["val"]
        for d in (counts[0]["data"] if counts else [])
    }
    for datum in values[0]["data"] if values else []:
        bin_start = (datum["secs"] // step) * step
        n = count_of.get(bin_start, 0)
        if hi is not None and bin_start >= hi.timestamp():
            continue
        if n > 0 and bin_start + step > lo.timestamp():
            yield _timestamp(bin_start, 0), datum["val"], int(n)


def _floor_to(moment: datetime, step: int) -> datetime:
    return _utc((int(moment.timestamp()) // step) * step)


def get_series(
    pvs: Iterable[str], start: datetime, end: datetime, **kwargs
) -> Dict[str, pd.Series]:
    """Return each PV's valid samples between start and end, as a Series.

    Indexed by timestamp and named by PV, so a Series plots against time
    directly. Samples with INVALID severity are dropped. Keyword arguments go
    to get_values_over_time_range.
    """
    return series_from_frames(
        get_values_over_time_range(pvs, start, end, **kwargs)
    )


def series_from_frames(
    frames: Dict[str, pd.DataFrame],
) -> Dict[str, pd.Series]:
    """Turn DataFrames into the Series that get_series returns.

    Takes frames such as ArchiverStore.read_windows returns, and keeps each
    PV's valid samples as a Series indexed by timestamp.
    """
    return {
        pv: pd.Series(
            frame.loc[frame["valid"], "value"].to_numpy(),
            index=pd.DatetimeIndex(frame.loc[frame["valid"], "timestamp"]),
            name=pv,
        )
        for pv, frame in frames.items()
    }


def pair_by_time(x: pd.Series, y: pd.Series) -> pd.DataFrame:
    """Pair each x sample with the last y sample at or before it.

    Archived PVs are timestamped separately; this lines them up to plot one
    against the other. Columns are the two Series' names. Rows before y's
    first sample are dropped.
    """
    paired = pd.merge_asof(  # needs both sorted by time
        x.sort_index().rename("x").rename_axis("timestamp").reset_index(),
        y.sort_index().rename("y").rename_axis("timestamp").reset_index(),
        on="timestamp",
    ).dropna()
    return paired.set_index("timestamp").rename(
        columns={"x": x.name, "y": y.name}
    )


def get_values_at_time(
    pvs: Iterable[str], at: datetime, timeout: float = AT_TIME_TIMEOUT
) -> Dict[str, ArchiverSample]:
    """Return each PV's archived value at a moment, in one request.

    One batch POST is as fast as one request per PV here (measured), unlike
    get_values_over_time_range.

    A PV the archiver has no value for is left out of the result. Naive
    datetimes are read as America/Los_Angeles. No PVs means no request.
    """
    pvs = list(pvs)
    if not pvs:
        return {}
    began = time.monotonic()
    response = _request(
        "POST",
        f"{ARCHIVER_URL}/getDataAtTime",
        timeout,
        params={"at": _to_utc_iso(at), "includeProxies": "true"},
        json=pvs,  # the Save/Restore API takes a JSON list of names
    )
    if response is None:  # 404: none of the PVs are known
        get_logger().info("value at %s: none of %d PVs known", at, len(pvs))
        return {}
    payload = _json(response, "getDataAtTime")
    try:
        samples = {pv: _to_sample(d) for pv, d in payload.items()}
    except (AttributeError, KeyError, TypeError) as e:
        raise ArchiverError(f"getDataAtTime: unexpected response: {e!r}") from e
    get_logger().info(
        "value at %s: %d of %d PVs, %.1f s",
        at,
        len(samples),
        len(pvs),
        time.monotonic() - began,
    )
    return samples


def _map_in_daemon_threads(
    fn: Callable[[T], R], items: List[T], max_workers: int
) -> List[R]:
    """Return [fn(item) for item in items], running up to max_workers at once.

    Waits for every call, then raises the first error in item order, as
    ThreadPoolExecutor.map did.

    Not ThreadPoolExecutor: Python joins its worker threads at exit, so one
    request stuck for its ~5 minutes of retries kept the app open after its
    window closed. These threads are daemons, so exit drops them.

    A fixed set of workers pulls items from a queue, rather than one thread
    per item, so each worker reuses its session's connection across PVs as
    the pool's workers did.
    """
    if max_workers <= 0:
        raise ValueError("max_workers must be greater than 0")
    results: List[Optional[R]] = [None] * len(items)
    errors: List[Optional[BaseException]] = [None] * len(items)
    todo: "queue.SimpleQueue" = queue.SimpleQueue()
    for index, item in enumerate(items):
        todo.put((index, item))

    workers = [
        threading.Thread(
            target=_work, args=(fn, todo, results, errors), daemon=True
        )
        for _ in range(min(max_workers, len(items)))
    ]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    first_error = next((e for e in errors if e is not None), None)
    if first_error is not None:
        raise first_error
    return results


def _work(fn, todo, results, errors) -> None:
    """Run fn on queued (index, item) pairs until the queue is empty."""
    while True:
        try:
            index, item = todo.get_nowait()
        except queue.Empty:
            return
        try:
            results[index] = fn(item)
        except BaseException as e:  # raised again in the caller's thread
            errors[index] = e


_local = threading.local()


def _session() -> requests.Session:
    """One session per thread; requests.Session is not thread-safe."""
    if not hasattr(_local, "session"):
        _local.session = requests.Session()
    return _local.session


def _request(
    method: str, url: str, timeout: float, **kwargs
) -> Optional[requests.Response]:
    """Send with retries. Returns None on 404; raises on anything else."""
    last_error = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = _session().request(
                method, url, timeout=timeout, **kwargs
            )
        except requests.exceptions.Timeout as e:
            last_error = ArchiverTimeoutError(f"no answer from {url}: {e}")
        except requests.exceptions.ConnectionError as e:
            last_error = ArchiverConnectionError(f"cannot reach {url}: {e}")
        else:
            if response.status_code == 404:
                return None
            if response.ok:
                return response
            error = ArchiverError(f"HTTP {response.status_code} from {url}")
            if response.status_code not in RETRY_STATUS:
                raise error
            last_error = error
        if attempt < MAX_RETRIES:
            get_logger().warning(
                "attempt %d of %d failed (%s); retrying",
                attempt,
                MAX_RETRIES,
                last_error,
            )
            sleep(RETRY_DELAY * attempt)
    raise last_error


def _json(response: requests.Response, what: str):
    """response.json(), raising ArchiverError if the body isn't JSON.

    A proxy can answer 200 with an HTML page (a login or error page).
    """
    try:
        return response.json()
    except ValueError as e:  # requests' JSONDecodeError is a ValueError
        raise ArchiverError(f"{what}: response is not JSON: {e}") from e


def _aware(moment: datetime) -> datetime:
    return _localize(moment) if moment.tzinfo is None else moment


def _to_utc_iso(moment: datetime) -> str:
    return (
        _aware(moment)
        .astimezone(timezone.utc)
        .strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    )


def _localize(naive: datetime) -> datetime:
    """Read a naive time as Pacific, refusing times DST makes unclear.

    In the fall-back hour (e.g. 01:30 on the first Sunday of November) a wall
    time happens twice; in the spring-forward hour it never happens. Guessing
    would query the wrong window, so pass an aware datetime for those.
    """
    first = naive.replace(tzinfo=LOCAL_TZ, fold=0)
    second = naive.replace(tzinfo=LOCAL_TZ, fold=1)
    if first.utcoffset() != second.utcoffset():
        raise ValueError(
            f"{naive} is ambiguous or does not exist in Pacific time "
            "(daylight saving change); pass a timezone-aware datetime"
        )
    return first


def _timestamp(secs: int, nanos: int) -> datetime:
    # Not fromtimestamp(secs + nanos / 1e9): a float near 1.7e9 s resolves
    # about 0.24 us, so 1 in 17 timestamps came out 1 us off. That made
    # samples of two PVs collide, or stop colliding, when aligned.
    # Add in UTC, then convert: adding a timedelta to a Pacific datetime
    # resets fold to 0, which moved the fall-back hour's samples an hour early.
    moment = datetime.fromtimestamp(secs, tz=timezone.utc) + timedelta(
        microseconds=nanos / 1000
    )
    return moment.astimezone(LOCAL_TZ)


def _to_sample(datum: dict) -> ArchiverSample:
    return ArchiverSample(
        timestamp=_timestamp(datum["secs"], datum.get("nanos", 0)),
        value=datum["val"],
        severity=datum.get("severity", 0),
        status=datum.get("status", 0),
    )


def _to_frame(data: List[dict]) -> pd.DataFrame:
    samples = [_to_sample(datum) for datum in data]
    return pd.DataFrame(
        [
            (s.timestamp, s.value, s.severity, s.status, s.valid)
            for s in samples
        ],
        columns=COLUMNS,
    )
