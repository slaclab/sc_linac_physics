"""An on-disk cache of archived PV data, one Parquet file per PV per month.

Raw pulls of a year or more don't fit in memory (see docs/utils/archiver.md),
and analyses re-read the same past months many times. This keeps each month
the archiver has finished with on disk, so it is fetched once, then read in
pieces.

Layout: ``<root>/<pv>/<YYYY-MM>.parquet``, months in UTC. Columns are
archiver.COLUMNS less ``valid``, which is derived on read.

Why Parquet: it is columnar and compressed (about 12 bytes per scalar sample
with zstd, against 99 in the archiver's JSON; measured 2026-10-12 on 550k
samples), and pandas, polars, DuckDB and MATLAB read it directly. Files are
written whole and never edited, so a shared cache needs no locks: each file
is written to a temporary name in the same directory and renamed into place.
That matters because /home, and so /home/physics/srf, is NFS v4
(mccfs2:/export/mccfs/home; findmnt on lcls-srv01, 2026-10-12), where
HDF5's file locking is unreliable.
"""

import os
import time
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable, Dict, Iterable, Iterator, List, Optional, Tuple
from urllib.parse import quote

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

from sc_linac_physics.utils import archiver
from sc_linac_physics.utils.epics.config import EPICS_INVALID_VAL
from sc_linac_physics.utils.platform_paths import get_srf_base_dir

# A month is written once it ended this long ago; until then it is fetched
# fresh on every read. Archived data doesn't change once written (Lisa
# Zacarias, 2026-10-12), so this only leaves time for samples still on their
# way in when a month ends. It delays caching only the month just finished.
SETTLE = timedelta(days=1)

STORED_COLUMNS = [c for c in archiver.COLUMNS if c != "valid"]

# Called with a short message before each month, e.g. "May 2026 (2 of 3):
# from disk", so a display can say more than "loading". Runs on the reading
# thread.
Progress = Optional[Callable[[str], None]]


def get_archiver_cache_dir() -> Path:
    """The shared cache: /home/physics/srf/archiver_cache on Linux."""
    return get_srf_base_dir() / "archiver_cache"


class ArchiverStore:
    """Archived samples for PVs, read through a cache of finished months.

    Reads return what archiver.get_values_over_time_range would: samples from
    start to end, which may start with the last sample before start.
    """

    def __init__(self, root: Optional[Path] = None):
        self.root = Path(root) if root else get_archiver_cache_dir()

    def iter_months(
        self,
        pv: str,
        start: datetime,
        end: datetime,
        progress: Progress = None,
    ) -> Iterator[pd.DataFrame]:
        """Yield the PV's samples from start to end, one month at a time.

        Finished months come from the cache, filled from the archiver the
        first time. Frames are in time order, never empty, with no sample
        twice. Naive datetimes are read as America/Los_Angeles.
        Raises archiver.PVNotArchivedError if the archiver does not know the
        PV. progress, if given, is called before each month.
        """
        start = archiver._aware(start).astimezone(timezone.utc)
        end = archiver._aware(end).astimezone(timezone.utc)
        before: Optional[pd.DataFrame] = None
        last = None
        began, months, from_disk, samples = time.monotonic(), 0, 0, 0
        all_months = _months(start, end)
        for month_start, month_end in all_months:
            months += 1
            fetching = _announce(
                progress,
                f"{month_start:%b %Y} ({months} of {len(all_months)})",
                _exists(self.path(pv, month_start)),
            )
            frame, cached = self._month(
                pv, month_start, month_end, start, end, fetching
            )
            from_disk += cached
            # A month can start with the sample before it, which the month
            # before already returned.
            if last is not None:
                frame = frame[frame["timestamp"] > last]
            if frame.empty:
                continue
            last = frame["timestamp"].iloc[-1]
            times = frame["timestamp"]
            if (times <= start).any():
                before = frame[times <= start].iloc[[-1]]
            body = frame[(times > start) & (times <= end)]
            if body.empty:
                continue
            if before is not None:
                body = pd.concat([before, body])
                before = None
            samples += len(body)
            yield _with_valid(body)
        if before is not None:
            samples += 1
            yield _with_valid(before)
        archiver.get_logger().info(
            "cache: %s %s: %d samples, %d of %d month(s) from disk, %.2f s",
            pv,
            archiver._span(start, end),
            samples,
            from_disk,
            months,
            time.monotonic() - began,
        )

    def read(
        self,
        pv: str,
        start: datetime,
        end: datetime,
        progress: Progress = None,
    ) -> pd.DataFrame:
        """The PV's samples from start to end as one DataFrame."""
        frames = list(self.iter_months(pv, start, end, progress))
        if not frames:
            return _with_valid(_empty())
        return pd.concat(frames, ignore_index=True)

    def fill(
        self,
        pvs: Iterable[str],
        start: datetime,
        end: datetime,
        max_workers: int = archiver.MAX_WORKERS,
    ) -> None:
        """Cache every finished month of each PV from start to end.

        Up to max_workers PVs at once, months one after another. Raises
        archiver.PVNotArchivedError naming every unknown PV once all finish.
        """
        pvs = list(pvs)
        start = archiver._aware(start).astimezone(timezone.utc)
        end = archiver._aware(end).astimezone(timezone.utc)

        def fill_one(pv: str) -> bool:
            try:
                for month_start, month_end in _months(start, end):
                    if _settled(month_end):
                        self._cache(
                            self.path(pv, month_start),
                            pv,
                            month_start,
                            month_end,
                        )
            except archiver.PVNotArchivedError:
                return False
            return True

        found = archiver._map_in_daemon_threads(fill_one, pvs, max_workers)
        missing = [pv for pv, ok in zip(pvs, found) if not ok]
        if missing:
            raise archiver.PVNotArchivedError(missing)

    def read_window(
        self, pv: str, start: datetime, end: datetime
    ) -> pd.DataFrame:
        """The PV's samples from start to end, caching this exact window.

        For a short window read again and again, such as a field emission
        run: reading it through months would fetch every month it touches.
        If those months are all cached already, they are used. Otherwise
        the window is fetched alone, and written once it ended more than
        SETTLE ago. Returns what read would.
        """
        start = archiver._aware(start).astimezone(timezone.utc)
        end = archiver._aware(end).astimezone(timezone.utc)
        if all(_exists(self.path(pv, m)) for m, _ in _months(start, end)):
            return self.read(pv, start, end)
        if _settled(end):
            path = self.window_path(pv, start, end)
            frame, _ = self._cached(path, pv, start, end)
        else:
            frame = _join(archiver.iter_range_chunks(pv, start, end))
        return _with_valid(frame)

    def read_windows(
        self,
        pvs: Iterable[str],
        start: datetime,
        end: datetime,
        max_workers: int = archiver.MAX_WORKERS,
    ) -> Dict[str, pd.DataFrame]:
        """read_window for each PV, up to max_workers at once.

        Raises archiver.PVNotArchivedError naming every unknown PV once all
        finish.
        """
        pvs = list(pvs)

        def read_one(pv: str) -> Optional[pd.DataFrame]:
            try:
                return self.read_window(pv, start, end)
            except archiver.PVNotArchivedError:
                return None

        frames = dict(
            zip(
                pvs, archiver._map_in_daemon_threads(read_one, pvs, max_workers)
            )
        )
        missing = [pv for pv, frame in frames.items() if frame is None]
        if missing:
            raise archiver.PVNotArchivedError(missing)
        return frames

    def has_window(self, pv: str, start: datetime, end: datetime) -> bool:
        """Whether read_window can answer from disk alone."""
        start = archiver._aware(start).astimezone(timezone.utc)
        end = archiver._aware(end).astimezone(timezone.utc)
        months = _months(start, end)
        return all(_exists(self.path(pv, m)) for m, _ in months) or (
            _exists(self.window_path(pv, start, end))
        )

    def path(self, pv: str, month_start: datetime) -> Path:
        return self.root / quote(pv, safe=":") / f"{month_start:%Y-%m}.parquet"

    def window_path(self, pv: str, start: datetime, end: datetime) -> Path:
        """<root>/<pv>/windows/<start>_<end>.parquet, times in UTC.

        Naive datetimes are read as America/Los_Angeles, as in read_window.
        """
        fmt = "%Y%m%dT%H%M%S.%fZ"
        start = archiver._aware(start).astimezone(timezone.utc)
        end = archiver._aware(end).astimezone(timezone.utc)
        name = f"{start:{fmt}}_{end:{fmt}}"
        return self.root / quote(pv, safe=":") / "windows" / f"{name}.parquet"

    def _month(
        self,
        pv: str,
        month_start: datetime,
        month_end: datetime,
        start: datetime,
        end: datetime,
        on_fallback: Callable[[], None] = lambda: None,
    ) -> Tuple[pd.DataFrame, bool]:
        """One month's samples, from the cache when the month is settled.

        A month not yet settled is fetched only where it overlaps start..end,
        and not written. If the cache can't be written or read (no
        permission, disk full), that overlap is fetched without it: the cache
        only saves time. Also returns whether the samples came from a file
        that was on disk before this call. on_fallback is called just before
        a settled month is fetched without the cache.
        """
        lo, hi = max(month_start, start), min(month_end, end)
        if not _settled(month_end):
            return _join(archiver.iter_range_chunks(pv, lo, hi)), False
        return self._cached(
            self.path(pv, month_start),
            pv,
            month_start,
            month_end,
            lo,
            hi,
            on_fallback,
        )

    def _cached(
        self,
        path: Path,
        pv: str,
        start: datetime,
        end: datetime,
        lo: Optional[datetime] = None,
        hi: Optional[datetime] = None,
        on_fallback: Callable[[], None] = lambda: None,
    ) -> Tuple[pd.DataFrame, bool]:
        """The samples from start to end, read from the file at path.

        Call only once end is SETTLE ago. If the file doesn't exist yet, the
        samples are fetched and written first. If it can't be written or
        read, lo..hi (default start..end) is fetched without it. Also
        returns whether the samples came from a file that was on disk
        before this call. on_fallback is called just before a file that
        couldn't be read is fetched without it.
        """
        was_on_disk = _exists(path)
        if self._cache(path, pv, start, end):
            log = archiver.get_logger()
            try:
                frame = pq.read_table(path).to_pandas()
            except OSError as e:
                log.warning(
                    "cache: cannot read %s (%s); fetching %s without it",
                    path,
                    e,
                    pv,
                )
            else:
                log.debug("cache: %s %s from %s", pv, path.stem, path)
                return frame, was_on_disk
            on_fallback()
        fetched = _join(archiver.iter_range_chunks(pv, lo or start, hi or end))
        return fetched, False

    def _cache(
        self, path: Path, pv: str, start: datetime, end: datetime
    ) -> bool:
        """Write start..end to path unless it is there already.

        Never reads the file back, so fill() holds about one chunk per PV.
        Returns False, with a warning, if the cache can't be used.
        """
        log = archiver.get_logger()
        try:
            if _exists(path):
                return True
            _write_atomically(path, archiver.iter_range_chunks(pv, start, end))
        except OSError as e:
            log.warning("cache: cannot write %s (%s)", path, e)
            return False
        try:
            size = f", {path.stat().st_size / 1e3:.0f} kB"
        except OSError:
            # Shared cache: another user may have removed it already. The
            # write itself worked, so this is only a log detail.
            size = ""
        log.info("cache: wrote %s %s%s", pv, path.stem, size)
        return True


def _write_atomically(path: Path, chunks: Iterator[pd.DataFrame]) -> None:
    """Write chunks to path as row groups, all or nothing.

    A chunk is written as it arrives, so memory stays at about one chunk.
    If the fetch fails partway, the temporary file is removed and path is
    left as it was.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    writer: Optional[pq.ParquetWriter] = None
    try:
        for chunk in chunks:
            chunk = chunk[STORED_COLUMNS]
            # The first chunk fixes the file's schema. Integer values are
            # stored as float64 so a later chunk with 0.5 in it still fits,
            # the way pandas would widen them when joining the chunks.
            # float64 holds every integer up to 2**53 exactly.
            if pd.api.types.is_integer_dtype(chunk["value"]):
                chunk = chunk.astype({"value": "float64"})
            table = pa.Table.from_pandas(chunk, preserve_index=False)
            if writer is None:
                writer = pq.ParquetWriter(tmp, table.schema, compression="zstd")
            writer.write_table(table.cast(writer.schema))
        if writer is None:
            # Nothing archived that month: record it, so it isn't asked again.
            empty = pa.Table.from_pandas(_empty(), preserve_index=False)
            pq.write_table(empty, tmp, compression="zstd")
        else:
            writer.close()
            writer = None
        os.replace(tmp, path)
    finally:
        if writer is not None:
            writer.close()
        tmp.unlink(missing_ok=True)


def _announce(progress: Progress, label: str, on_disk: bool):
    """Say where a month will come from; return what to call on fallback.

    If a file on disk can't be read, the month is fetched after all, and
    the returned function says so before that fetch.
    """
    if not progress:
        return lambda: None
    fetch = f"{label}: fetching from the archiver"
    progress(f"{label}: from disk" if on_disk else fetch)
    return (lambda: progress(fetch)) if on_disk else (lambda: None)


def _months(start: datetime, end: datetime) -> List[Tuple[datetime, datetime]]:
    """UTC calendar months overlapping start..end, as (start, end) pairs."""
    months = []
    month = start.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    while month < end:
        following = (month + timedelta(days=32)).replace(day=1)
        months.append((month, following))
        month = following
    return months


def _exists(path: Path) -> bool:
    """path.exists(), but False when the check itself fails.

    On Python 3.12 and 3.13, Path.exists raises PermissionError under a
    directory it can't search. A cache we can't look in is a cache miss,
    so the read falls back to the archiver.
    """
    try:
        return path.exists()
    except OSError:
        return False


def _join(chunks: Iterator[pd.DataFrame]) -> pd.DataFrame:
    frames = list(chunks)
    return pd.concat(frames, ignore_index=True) if frames else _empty()


def _settled(month_end: datetime) -> bool:
    return month_end <= datetime.now(timezone.utc) - SETTLE


def _empty() -> pd.DataFrame:
    return archiver._to_frame([])[STORED_COLUMNS]


def _with_valid(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.reset_index(drop=True)
    frame["valid"] = frame["severity"] != EPICS_INVALID_VAL
    return frame[archiver.COLUMNS]
