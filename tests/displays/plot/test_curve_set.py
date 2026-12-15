from sc_linac_physics.displays.plot.curve_set import Curve, CurveSet, nth_color


def test_nth_color_does_not_depend_on_curve_count():
    """A curve keeps its color when more curves are added after it."""
    first_five = [nth_color(n) for n in range(5)]
    first_fifty = [nth_color(n) for n in range(50)]
    assert first_fifty[:5] == first_five


def test_consecutive_colors_differ():
    colors = [nth_color(n) for n in range(20)]
    assert len(set(colors)) == len(colors)


def test_first_ten_colors_are_far_apart():
    """A decarad has 10 heads; no two of their curves look alike."""
    colors = [nth_color(n) for n in range(10)]
    closest = min(
        sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5
        for i, a in enumerate(colors)
        for b in colors[i + 1 :]
    )
    # The golden-ratio steps alone gave 73 here (red vs. red-pink).
    assert closest > 90


def test_first_six_colors_unchanged():
    """Plots with six or fewer curves keep the colors they had."""
    assert [nth_color(n) for n in range(6)] == [
        (242, 24, 24),
        (24, 87, 242),
        (151, 242, 24),
        (242, 24, 215),
        (24, 242, 205),
        (242, 142, 24),
    ]


def test_axis_names_in_first_appearance_order():
    curve_set = CurveSet(
        curves=[
            Curve("A", "a", axis="Y2"),
            Curve("B", "b", axis="Y1"),
            Curve("C", "c", axis="Y2"),
        ]
    )
    assert curve_set.axis_names == ["Y2", "Y1"]
