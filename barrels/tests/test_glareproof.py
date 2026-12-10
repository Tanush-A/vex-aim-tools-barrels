"""The glare-proof paint difference (experiment 2026-12-09): the math, not the detector."""
import numpy as np

from barrels import glareproof as gp

ORANGE = np.array([200.0, 90.0, 30.0])
BLUE = np.array([30.0, 80.0, 160.0])


def op(c):
    return gp.opponent(*np.asarray(c, float))


def paint(a, b):
    return float(gp.paint_diff(op(a), op(b)))


def test_opponent_blind_to_added_gray():
    for k in (0.0, 40.0, 120.0):
        o = op(ORANGE + k)
        assert np.allclose(o, op(ORANGE))


def test_opponent_length_is_distance_from_gray():
    c = ORANGE
    d = np.linalg.norm(c - c.mean())
    assert np.isclose(np.hypot(*op(c)), d)


def test_shading_and_glare_are_no_paint():
    assert paint(0.5 * ORANGE, ORANGE) < 1e-9          # the same paint in shadow
    assert paint(ORANGE + 60, ORANGE) < 1e-9           # the same paint with glare
    assert paint(0.4 * ORANGE + 80, ORANGE) < 1e-9     # both
    assert paint([90, 90, 90], ORANGE) < 1e-9          # a gray band against orange: no chroma of its own


def test_other_paint_is_paint_and_glare_does_not_change_it():
    p = paint(BLUE, ORANGE)
    assert p > 80
    assert np.isclose(paint(BLUE + 70, ORANGE + 70), p)
    assert np.isclose(paint(BLUE + 70, ORANGE), p)     # glare on the stripe only
