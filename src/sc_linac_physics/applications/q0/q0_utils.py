import json
import os
import shutil
import tempfile
from dataclasses import dataclass
from datetime import datetime, timedelta
from os import devnull
from os.path import isfile
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

import numpy as np
from matplotlib import pyplot as plt
from matplotlib.axes import Axes
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from scipy.stats import linregress, siegelslopes

from sc_linac_physics.utils.platform_paths import get_json_dir

USE_SIEGELSLOPES = True

# Q0Measurement.fit_sensitive is True when the linregress Q0 differs from the
# official Q0 by more than this many q0_sigma.
FIT_SENSITIVE_SIGMAS = 1

DATETIME_FORMATTER = "%m/%d/%y %H:%M:%S"

# The relationship between the LHE content of a cryomodule and the readback from
# the liquid level sensors isn't linear over the full range of the sensors. We
# have chosen to gather all our data with the downstream sensor above 90%. When
# refilling the cryomodule we refill to at least 95%.
MIN_DS_LL = 90
MAX_DS_LL = 93

MIN_US_LL = 66

# Used to reject data where the JT valve wasn't at the correct position
VALVE_POS_TOL = 2

# Used to reject data where the cavity heater wasn't at the correct value
HEATER_TOL = 1.2

# We want the liquid level to drop by at least 2.5% during our runs. This isn't
# actually enforced however, unlike the run duration.
TARGET_LL_DIFF = 4

# Used to reject data where the cavity amplitude wasn't at the correct value
AMPLITUDE_TOL = 0.3

# We fetch data from the JLab archiver with a program called MySampler, which
# samples the chosen PVs at a user-specified time interval. Increase to improve
# statistics, decrease to lower the size of the CSV files and speed up
# MySampler data acquisition.
ARCHIVER_TIME_INTERVAL = 1

# Used in custom input functions
ERROR_MESSAGE = "Please provide valid input"

# This is used to suppress the output of the caput function.
FNULL = open(devnull, "w")

# The starting point for our calibration
INITIAL_CAL_HEAT_LOAD = 8

# The number of distinct heater settings we're using for cryomodule calibrations
NUM_CAL_STEPS = 7

NUM_LL_POINTS_TO_AVG = 10

CAV_HEATER_RUN_LOAD = 24
FULL_MODULE_CALIBRATION_LOAD = 80

CAL_HEATER_DELTA = 8

JT_SEARCH_TIME_RANGE: timedelta = timedelta(hours=24)
JT_SEARCH_OVERLAP_DELTA: timedelta = timedelta(minutes=30)
DELTA_NEEDED_FOR_FLATNESS: timedelta = timedelta(hours=2)

RUN_STATUS_MSSG = (
    "\nWaiting for the LL to drop {DIFF}% "
    "or below {MIN}%...".format(MIN=MIN_DS_LL, DIFF=TARGET_LL_DIFF)
)

JT_MANUAL_MODE_VALUE = 0
JT_AUTO_MODE_VALUE = 1

HEATER_MANUAL_VALUE = 0
HEATER_SEQUENCER_VALUE = 2

CRYO_ACCESS_VALUE = 1
MINIMUM_HEATLOAD = 48

JSON_START_KEY = "Start Time"
JSON_END_KEY = "End Time"
JSON_LL_KEY = "Liquid Level Data"
JSON_HEATER_RUN_KEY = "Heater Run"
JSON_RF_RUN_KEY = "RF Run"
JSON_HEATER_READBACK_KEY = "Average Heater Readback"
JSON_DLL_KEY = "dLL/dt"
JSON_CAV_AMPS_KEY = "Cavity Amplitudes"
JSON_AVG_PRESS_KEY = "Average Pressure"


class DataError(Exception):
    pass


class Q0AbortError(Exception):
    pass


class DataRun:
    def __init__(self, reference_heat=0):
        self.ll_data: Dict[float, float] = {}
        self.heater_readback_buffer: List[float] = []
        self._dll_dt = None
        self._start_time: Optional[datetime] = None
        self._end_time: Optional[datetime] = None
        self._average_heat = None
        self.reference_heat = reference_heat
        self._fit_window: Optional[Tuple[float, float]] = None
        self._linregress = None

    @property
    def fit_window(self) -> Optional[Tuple[float, float]]:
        """(lo, hi) timestamps that limit the dll_dt fit, or None for all.

        View-only: ll_data keeps every sample, and the save methods refuse
        to run while a window is set (see require_no_fit_windows).
        """
        return self._fit_window

    @fit_window.setter
    def fit_window(self, window: Optional[Tuple[float, float]]):
        if window is not None:
            lo, hi = window
            if lo > hi:
                raise ValueError(f"Fit window start is after its end: {window}")
            n_samples = sum(lo <= t <= hi for t in self.ll_data)
            if n_samples < 2:
                raise DataError(
                    f"Fit window {window} holds {n_samples} liquid level"
                    " sample(s); a dLL/dt fit needs at least 2"
                )
        self._fit_window = window
        self._dll_dt = None
        self._linregress = None

    @property
    def fit_ll_data(self) -> Dict[float, float]:
        """The ll_data samples inside fit_window, inclusive."""
        if self._fit_window is None:
            return self.ll_data
        lo, hi = self._fit_window
        return {t: ll for t, ll in self.ll_data.items() if lo <= t <= hi}

    @property
    def average_heat(self) -> float:
        if not self._average_heat:
            self._average_heat = (
                np.mean(self.heater_readback_buffer) - self.reference_heat
            )
        return self._average_heat

    @average_heat.setter
    def average_heat(self, value: float):
        self._average_heat = value

    @property
    def start_time(self) -> Optional[str]:
        if not self._start_time:
            return None
        return self._start_time.strftime(DATETIME_FORMATTER)

    @start_time.setter
    def start_time(self, value: datetime):
        self._start_time = value

    @property
    def end_time(self) -> Optional[str]:
        if not self._end_time:
            return None
        return self._end_time.strftime(DATETIME_FORMATTER)

    @end_time.setter
    def end_time(self, value: datetime):
        self._end_time = value

    @property
    def dll_dt(self) -> float:
        if not self._dll_dt:
            if USE_SIEGELSLOPES:
                slope, intercept = siegelslopes(
                    list(self.fit_ll_data.values()),
                    list(self.fit_ll_data.keys()),
                )
            else:
                slope, intercept, r_val, p_val, std_err = linregress(
                    list(self.fit_ll_data.keys()),
                    list(self.fit_ll_data.values()),
                )
            self._dll_dt = slope
        return self._dll_dt

    @dll_dt.setter
    def dll_dt(self, value: float):
        self._dll_dt = value

    def _linregress_fit(self):
        if self._linregress is None:
            self._linregress = linregress(
                list(self.fit_ll_data.keys()),
                list(self.fit_ll_data.values()),
            )
        return self._linregress

    @property
    def dll_dt_linregress(self) -> float:
        """Least-squares dLL/dt over fit_ll_data, shown beside dll_dt."""
        return self._linregress_fit().slope

    @property
    def dll_dt_stderr(self) -> float:
        """How much dll_dt_linregress would vary from noise alone, in LL %
        per second. Returns nan when the fit has fewer than 3 samples.

        linregress reports a standard error that treats every LL reading as
        independent noise. In the packaged data they are not: each reading's
        distance from the fitted line is close to the previous reading's
        (median correlation 0.97 between neighbours). That makes the plain
        standard error several times too small.

        This measures that neighbour-to-neighbour correlation, rho, from the
        residuals in time order, treating a negative value as 0. It then
        multiplies the standard error by sqrt((1 + rho) / (1 - rho)). That is
        the usual correction when each residual is mostly the previous one
        plus some new noise. At rho = 0.97 the factor is about 8.
        """
        fit = self._linregress_fit()
        # Read once: with a fit window set, each read of fit_ll_data filters
        # a new copy of the whole run.
        data = self.fit_ll_data
        times = np.array(sorted(data))
        if len(times) < 3:
            # A line through two points has no spread to estimate.
            return np.nan
        levels = np.array([data[t] for t in times])
        resid = levels - (fit.intercept + fit.slope * times)
        if np.std(resid[:-1]) == 0 or np.std(resid[1:]) == 0:
            # Every reading sits on the line, so there is no correlation to
            # measure. The plain standard error is already right.
            return fit.stderr
        rho = max(np.corrcoef(resid[:-1], resid[1:])[0, 1], 0.0)
        if rho >= 1:
            # Each residual repeats the last exactly, so the readings carry
            # no independent information and the spread is unbounded.
            return np.inf
        return fit.stderr * np.sqrt((1 + rho) / (1 - rho))


class HeaterRun(DataRun):
    def __init__(self, heat_load: float, reference_heat=0):
        super().__init__(reference_heat=reference_heat)
        self.heat_load_des: float = heat_load


def require_no_fit_windows(runs: Iterable[DataRun]) -> None:
    """Raise DataError if any run has a fit window set.

    Fit windows only change what the GUI shows. Saving while one is set would
    write a dLL/dt or Q0 fitted to part of the data next to the full ll_data,
    with nothing in the file saying so.
    """
    if any(run.fit_window is not None for run in runs):
        raise DataError("Clear the fit windows before saving")


def update_json_data(filepath, time_stamp, new_data):
    make_json_file(filepath)
    with open(filepath, "r+") as f:
        data: Dict = json.load(f)
        data[time_stamp] = new_data

        # go to the beginning of the file to overwrite the existing data structure
        f.seek(0)
        json.dump(data, f, indent=4)
        f.truncate()


# The calculated Q0 value for this run. Formula from Mike Drury
# (drury@jlab.org) to calculate Q0 from the measured heat load on a cavity,
# the RF gradient used during the test, and the pressure of the incoming
# 2 K helium.
def calc_q0(
    amplitude: float,
    rf_heat_load: float,
    avg_pressure: float,
    cav_length: float,
    use_correction: bool = False,
    r_over_q=1012,
) -> float:
    if rf_heat_load <= 0:
        raise ValueError("RF heat load must be positive")
    if amplitude <= 0:
        raise ValueError("Amplitude must be positive")

    # The initial Q0 calculation doesn't account for the temperature
    # variation of the 2 K helium

    uncorrected_q0 = ((amplitude * 1e6) ** 2) / (r_over_q * rf_heat_load)
    print(f"Uncorrected Q0: {uncorrected_q0}")

    # We can correct Q0 for the helium temperature
    mbar_to_torr = 0.750062
    temp_from_press = (mbar_to_torr * avg_pressure * 0.0125) + 1.705

    c1 = 271
    c2 = 0.0000726
    c3 = 0.00000214
    c4 = amplitude / cav_length - 0.7
    c5 = 0.000000043
    c6 = -17.02
    c7 = c2 - (c3 * c4) + (c5 * (c4**2))

    corrected_q0 = c1 / (
        (c7 / 2) * np.exp(c6 / 2)
        + c1 / uncorrected_q0
        - (c7 / temp_from_press) * np.exp(c6 / temp_from_press)
    )
    print(f"Corrected Q0: {corrected_q0}")

    return corrected_q0 if use_correction else uncorrected_q0


# The calibration and Q0 history shipped with the package. Read-only once
# installed: new runs are written under data_dir() instead.
PACKAGED_DATA_DIR = Path(__file__).parent


def data_dir() -> Path:
    """Where the app reads and writes its JSON files.

    /home/physics/srf/json/q0 on Linux, ~/.sc_linac_physics/json/q0 on macOS.
    Same layout as PACKAGED_DATA_DIR: calibrations/, q0_measurements/,
    data/calibrations/, data/q0_measurements/.
    """
    return get_json_dir() / "q0"


def data_file(relative_path: str) -> str:
    """Path under data_dir() for relative_path, created on first use."""
    target = data_dir() / relative_path
    if not target.is_file():
        target.parent.mkdir(parents=True, exist_ok=True)
        seed_data_file(PACKAGED_DATA_DIR / relative_path, target)
    return str(target)


def seed_data_file(packaged: Path, target: Path) -> None:
    """Create target, the first time this file is used outside the package.

    packaged is the same file in the installed package. It may not exist
    (a CM with no shipped history). target's folder already exists.
    """
    # Copy rather than merge: after the first use, target is the only copy
    # the app reads or writes. History committed to the package later does
    # not reach an existing target.
    #
    # Write a temp file next to target, then hard-link it into place.
    # os.link fails if target exists, so a second sc-q0 seeding the same
    # file at the same time can't replace runs the first already saved,
    # and a failed copy never leaves a partial target behind.
    fd, tmp_name = tempfile.mkstemp(dir=target.parent, suffix=".seed")
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "w") as f:
            if packaged.is_file():
                with open(packaged) as src:
                    shutil.copyfileobj(src, f)
            else:
                json.dump({}, f)
        try:
            os.link(tmp, target)
        except FileExistsError:
            pass  # another instance seeded it first; keep theirs
    finally:
        tmp.unlink(missing_ok=True)


def make_json_file(filepath):
    if not isfile(filepath):
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "w+") as f:
            json.dump({}, f)


class RFError(Exception):
    """
    Exception thrown during RF Execution for the GUI to catch
    """

    pass


class CryoError(Exception):
    """
    Exception thrown during Cryo Execution for the GUI to catch
    """

    pass


def q0_hash(arg_list: List[Any]):
    """
    A hash is effectively a unique numerical identifier. The purpose of a
    hash function is to generate an ID for an object. This function
    takes all the input parameters and XORs (the ^ symbol) them.

    What is an XOR? It's an operator that takes two bit strings and goes
    through them, bit by bit, returning True (1) only if one bit is 0 and the
    other is 1

    EX: consider the following two bit strings a, b, and c = a^b:
          a: 101010010010 (2706 in base 10)
          b: 100010101011 (2219)
          ---------------
          c: 001000111001 (569)

    What we're doing here is taking each input data object's built-in hash
    function (which returns an int) and XORing those ints together. It's not
    QUITE unique, but XOR is the accepted way to hash in Python because
    collisions are extremely rare.

    As to WHY we're doing this, it's to have an easy way to compare
    two data sessions so that we can avoid creating (and storing) duplicate
    data sessions.
    """

    if not arg_list:
        return 0
    if len(arg_list) == 1:
        return hash(arg_list[0])

    result = hash(arg_list[0])
    for arg in arg_list[1:]:
        result ^= hash(arg)
    return result


@dataclass
class ValveParams:
    refValvePos: float
    refHeatLoadDes: float
    refHeatLoadAct: float


def gen_axis(title: str, xlabel: str, ylabel: str) -> Axes:
    fig = plt.figure()
    ax = fig.add_subplot(111)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    return ax


def redraw_axis(
    canvas: FigureCanvasQTAgg, title: str, xlabel: str, ylabel: str
):
    canvas.axes.cla()
    canvas.draw_idle()
    canvas.axes.set_title(title)
    canvas.axes.set_xlabel(xlabel)
    canvas.axes.set_ylabel(ylabel)


def draw_and_show():
    # type: () -> None
    plt.draw()
    plt.show()


def round_for_printing(unrounded_number):
    return np.round(unrounded_number, decimals=3)
