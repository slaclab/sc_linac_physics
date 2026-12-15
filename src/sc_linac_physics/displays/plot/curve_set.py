"""What goes on a plot: curves and the Y axes they sit on.

Plain data with no Qt, so presets can be built and tested without a
display. `ArchiverPlot` draws a `CurveSet`.
"""

import colorsys
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

RGB = Tuple[int, int, int]
YRange = Tuple[float, float]

# Golden-ratio hue steps keep consecutive colors far apart without knowing
# how many curves there will be, so a curve's color never changes when
# another curve is added.
_GOLDEN_RATIO = 0.618033988749895

# The golden-ratio steps alone put curves 7-10 within 20-35 degrees of hue
# of an earlier curve (1 and 9 both red, 2 and 10 both blue), which made the
# 10 decarad heads hard to tell apart. So the first ten colors are fixed.
# The first six are what the golden-ratio steps already gave, so plots with
# six or fewer curves keep their colors. Curves 7-10 get colors that also
# differ in lightness. Each must show on the black plot and on a light
# widget background (legend text, swatches), so no white or pale yellow.
# Past ten, golden-ratio steps at lower brightness, so they do not repeat
# the first ten.
_FIRST_COLORS: List[RGB] = [
    (242, 24, 24),  # red
    (24, 87, 242),  # blue
    (151, 242, 24),  # lime
    (242, 24, 215),  # magenta
    (24, 242, 205),  # teal
    (242, 142, 24),  # orange
    (165, 165, 165),  # gray
    (255, 160, 190),  # pink
    (120, 200, 255),  # sky blue
    (130, 60, 200),  # violet
]


def nth_color(n: int) -> RGB:
    """Return the color for the nth curve added to a plot."""
    if n < len(_FIRST_COLORS):
        return _FIRST_COLORS[n]
    hue = (n * _GOLDEN_RATIO) % 1.0
    r, g, b = colorsys.hsv_to_rgb(hue, 0.6, 0.7)
    return int(r * 255), int(g * 255), int(b * 255)


@dataclass(frozen=True)
class Curve:
    """One PV drawn against time.

    `color` of None means the plot assigns the next color when the curve
    is added.
    """

    pv: str
    label: str
    axis: str
    color: Optional[RGB] = None
    dashed: bool = False


@dataclass
class CurveSet:
    """Curves for one plot, plus fixed Y ranges for some of its axes.

    An axis missing from `y_ranges` auto-scales.
    """

    title: str = ""
    curves: List[Curve] = field(default_factory=list)
    y_ranges: Dict[str, YRange] = field(default_factory=dict)

    @property
    def axis_names(self) -> List[str]:
        """Axis names in the order their first curve appears."""
        return list(dict.fromkeys(curve.axis for curve in self.curves))
