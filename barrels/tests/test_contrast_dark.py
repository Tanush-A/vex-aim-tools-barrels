"""The dark-band reading (contrast_dark.py; EXPERIMENT M2, off by default): the sums, the noise arithmetic, the two
conditions, and that the switch being off leaves stage 11 as it is. Whether the rule is any good is judged by the
eval, not here."""
import numpy as np

from barrels import camnoise as cm
from barrels import contrast as cn
from barrels import contrast_dark as cd
from barrels import geometry as geo
from barrels.io import BLUE, ORANGE

CAM = geo.AIM_4A8B6118_BOXFIT
NONE = np.zeros((480, 640), np.uint8)
ON = cn.ContrastConfig(x_dark=True)
D, X = 200.0, 300


def barrel(upper, stripe, lower=None, table=(3, 3, 3)) -> np.ndarray:
    """A dark table with one barrel at 20 cm: the body above the stripe, the stripe, the body below it."""
    rgb = np.zeros((480, 640, 3), np.int16)
    rgb[:] = table
    r = CAM.barrel_rows(D)
    x0, x1 = int(round(X - r.width_px / 2)), int(round(X + r.width_px / 2))
    rgb[int(round(r.top)):int(round(r.stripe_top)), x0:x1] = upper
    rgb[int(round(r.stripe_top)):int(round(r.stripe_bottom)), x0:x1] = stripe
    rgb[int(round(r.stripe_bottom)):int(round(r.bottom)), x0:x1] = lower if lower is not None else upper
    rgb.setflags(write=False)
    return rgb


def dim_blue() -> np.ndarray:
    """A blue barrel in weak light: its body is nearly black and neutral, its orange stripe still reddish."""
    return barrel((14, 14, 16), (60, 30, 12))


def stripe_point() -> tuple[int, int]:
    return int(round(CAM.barrel_rows(D).stripe_center)), X


def test_the_switch_is_off_by_default():
    c = cn.ContrastConfig()
    assert c.x_dark is False and (c.x_dark_offset, c.x_dark_k, c.x_dark_ratio) == (2.0, 5.0, 2.93)


def test_stage_11_cannot_read_a_dim_barrel_and_the_dark_reading_can():
    rgb = dim_blue()
    off, cands = cn.contrast_mask(rgb, NONE, CAM)
    assert cands == [] and not off.any()                                # the body's pixels are under the brightness floor
    on, cands = cn.contrast_mask(rgb, NONE, CAM, ON)
    mine = [c for c in cands if c.info.get("dark") and c.info.get("painted")]
    assert len(mine) == 1 and mine[0].color == BLUE and abs(mine[0].x - X) <= 3
    assert (on == BLUE).sum() > 300 and (on == ORANGE).sum() > 100


def test_the_sides_are_the_log_ratios_of_the_band_means():
    rgb = dim_blue()
    y, x = stripe_point()
    rd = cd.read(cd.sums(rgb, CAM, ON), CAM, ON, 2.0)
    want = np.log((14 + 2) / (16 + 2)) - np.log((60 + 2) / (12 + 2))
    assert abs(rd.du[y, x] - want) < 1e-6 and abs(rd.dl[y, x] - want) < 1e-6
    assert rd.share[BLUE][y, x] > 0.9 and rd.share[ORANGE][y, x] == 0
    assert 0 < rd.su[y, x] < abs(want) / 5                              # this barrel is more than 5 spreads strong


def test_a_dark_side_is_noisier_than_a_bright_one_and_averaging_never_adds_noise():
    y, x = stripe_point()
    dim = cd.read(cd.sums(dim_blue(), CAM, ON, kind="dim"), CAM, ON, 2.0)
    lit = cd.read(cd.sums(barrel((70, 70, 80), (240, 150, 60)), CAM, ON, kind="dim"), CAM, ON, 2.0)
    assert dim.su[y, x] > 3 * lit.su[y, x]
    G = cd.gammas(CAM, 480, ON)
    for k in ("SS", "UU", "LL"):
        assert 0 < G[k][y] <= 1
    assert 0 < G["US"][y] <= np.sqrt(G["UU"][y] * G["SS"][y]) and 0 < G["LS"][y] <= np.sqrt(G["LL"][y] * G["SS"][y])


def test_the_spread_formula_agrees_with_re_shot_copies():
    rgb = dim_blue()
    y, x = stripe_point()
    rd = cd.read(cd.sums(rgb, CAM, ON, kind="dim"), CAM, ON, 2.0)
    bgr = np.ascontiguousarray(rgb[..., ::-1]).astype(np.uint8)
    seen = []
    for seed in range(30):
        noisy = cm.noisy_bgr_cal(bgr, seed, "test", kind="dim")[..., ::-1]
        seen.append(cd.read(cd.sums(noisy, CAM, ON, kind="dim"), CAM, ON, 2.0).du[y, x])
    assert 0.6 < np.std(seen, ddof=1) / rd.su[y, x] < 1.5


def test_a_black_band_beside_bright_ones_is_not_a_dim_barrel():
    trap = barrel((8, 8, 8), (120, 70, 30), (90, 100, 115), table=(200, 200, 200))    # black over orange over pale blue
    _, cands = cn.contrast_mask(trap, NONE, CAM, ON)
    assert not any(c.info.get("dark") for c in cands)
    _, cands = cn.contrast_mask(trap, NONE, CAM, cn.ContrastConfig(x_dark=True, x_dark_ratio=0.0))     # the condition off
    assert any(c.info.get("dark") and c.color == BLUE for c in cands)


def test_a_barrel_stage_11_reads_is_left_to_stage_11_and_an_empty_table_gives_nothing():
    lit = barrel((230, 110, 30), (30, 70, 160), table=(150, 150, 150))
    m0, c0 = cn.contrast_mask(lit, NONE, CAM)
    m1, c1 = cn.contrast_mask(lit, NONE, CAM, ON)
    assert any(c.info.get("painted") for c in c0) and (m0 == m1).all() and not any(c.info.get("dark") for c in c1)
    for level in (3, 60):
        empty = np.zeros((480, 640, 3), np.int16)
        empty[:] = level
        assert cn.contrast_mask(empty, NONE, CAM, ON)[1] == []
