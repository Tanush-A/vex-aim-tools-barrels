"""The sums of experiment R6 (contrast_weighted.py) against brute force, and the switch off = today. Synthetic arrays only."""
import numpy as np

from barrels import contrast as cn, contrast_weighted as cw, geometry as geo


def test_hsum_brute():
    rng = np.random.default_rng(0)
    a = rng.normal(size=(7, 23))
    half = np.array([1, 2, 3, 1, 5, 30, 2])
    got = cw._hsum(a, half)
    for y in range(7):
        for x in range(23):
            lo, hi = max(0, x - half[y]), min(23, x + half[y] + 1)
            assert np.isclose(got[y, x], a[y, lo:hi].sum())


def test_band_sums_brute_and_clip():
    rng = np.random.default_rng(1)
    rgb = rng.integers(0, 256, size=(480, 640, 3)).astype(np.uint8)
    rb = cn.row_bands(geo.AIM_4A8B6118_BOXFIT, 480)
    (sr, sb, n), _, _ = cw.band_sums(rgb, rb, 250)
    keep = rgb.max(-1) < 250
    for y in np.flatnonzero(rb.ok)[::40]:
        for x in (0, 100, 639):
            rows = slice(rb.s0[y], rb.s1[y])
            k = keep[rows, x]
            assert n[y, x] == k.sum()
            assert np.isclose(sr[y, x], rgb[rows, x, 0][k].astype(float).sum())
            assert np.isclose(sb[y, x], rgb[rows, x, 2][k].astype(float).sum())


def test_log_var_matches_simulation():
    rng = np.random.default_rng(2)
    n, r, b, o, s = 40, 12.0, 30.0, 8.0, 2.0
    vals = [np.log((np.sum(r + rng.normal(0, s, n)) + o * n) / (np.sum(b + rng.normal(0, s, n)) + o * n)) for _ in range(20000)]
    pred = cw.log_var(np.array(r * n), np.array(b * n), np.array(float(n)), o, s)
    assert abs(np.var(vals) / pred - 1) < 0.05


def test_switch_off_is_today():
    rng = np.random.default_rng(3)
    rgb = rng.integers(0, 256, size=(480, 640, 3)).astype(np.uint8)
    a = cn.respond(rgb)
    assert not isinstance(a, cw.WeightedResponse)
    b = cn.respond(rgb, cfg=cn.ContrastConfig(x_weighted=True))
    assert isinstance(b, cw.WeightedResponse) and set(b.z) == set(a.strength)
