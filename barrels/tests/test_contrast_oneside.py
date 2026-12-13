"""The one-sided stripe (contrast_oneside.py; EXPERIMENT L-c, off by default): its row bands, and that the switch
being off leaves stage 11 as it is. Whether the rule is any good is judged by the eval, not here."""
import numpy as np

from barrels import contrast as cn
from barrels import contrast_oneside as co
from barrels import geometry as geo
from barrels.io import BLUE, ORANGE

CAM = geo.AIM_4A8B6118_BOXFIT
ORANGE_RGB, BLUE_RGB, TABLE_RGB = (230, 110, 30), (30, 70, 160), (150, 150, 150)
NONE = np.zeros((480, 640), np.uint8)


def close_barrel(stripe_row: float, x: int = 320) -> np.ndarray:
    """A gray table with one orange barrel whose stripe's middle is at ``stripe_row``; what is below the frame is cut."""
    rgb = np.zeros((480, 640, 3), np.int16)
    rgb[:] = TABLE_RGB
    rgb[:70] = (90, 90, 90)
    b = cn.barrel_at(CAM, stripe_row)
    x0, x1 = int(round(x - b.width_px / 2)), int(round(x + b.width_px / 2))
    rgb[int(round(b.top)):min(480, int(round(b.bottom))), x0:x1] = ORANGE_RGB
    rgb[int(round(b.stripe_top)):min(480, int(round(b.stripe_bottom))), x0:x1] = BLUE_RGB
    rgb.setflags(write=False)
    return rgb


def test_the_switch_is_off_by_default():
    assert cn.ContrastConfig().x_oneside_cut is False


def test_cut_rows_are_the_rows_right_below_stage_11s_and_never_one_of_them():
    p = cn.ContrastConfig()
    two, one = cn.row_bands(CAM, 480, p), co.cut_bands(CAM, 480, p)
    assert one.ok.any() and not (one.ok & two.ok).any()
    assert np.flatnonzero(one.ok).min() == np.flatnonzero(two.ok).max() + 1          # no row between the two is read by neither
    y = int(np.flatnonzero(one.ok).min())
    assert one.bottom[y] > 480                                                         # the barrel of such a row is cut by the frame
    assert (one.l0[one.ok] == one.u0[one.ok]).all() and (one.l1[one.ok] == one.u1[one.ok]).all()   # the lower band is the upper band
    assert (one.u1[one.ok] <= one.s0[one.ok]).all() and (one.s1[one.ok] <= 480).all()


def test_a_cut_close_barrel_is_painted_only_with_the_switch_on():
    y = int(np.flatnonzero(co.cut_bands(CAM, 480).ok).min()) + 15
    rgb = close_barrel(y + 0.5)
    off, cands = cn.contrast_mask(rgb, NONE, CAM)
    assert not any(c.info.get("painted") for c in cands) and not off.any()             # stage 11 cannot read this row
    on, cands = cn.contrast_mask(rgb, NONE, CAM, cn.ContrastConfig(x_oneside_cut=True))
    mine = [c for c in cands if c.info.get("oneside") and c.info.get("painted")]
    assert len(mine) == 1 and mine[0].color == ORANGE and abs(mine[0].x - 320) <= 3
    assert (on == ORANGE).sum() > 1000 and (on == BLUE).sum() > 1000


def test_a_barrel_stage_11_reads_is_not_read_twice_and_an_empty_table_gives_nothing():
    cfg = cn.ContrastConfig(x_oneside_cut=True)
    rgb = close_barrel(300.5)                                                          # both body bands in the frame
    m0, c0 = cn.contrast_mask(rgb, NONE, CAM)
    m1, c1 = cn.contrast_mask(rgb, NONE, CAM, cfg)
    assert (m0 == m1).all() and not any(c.info.get("painted") for c in c1 if c.info.get("oneside"))
    empty = np.zeros((480, 640, 3), np.int16)
    empty[:] = TABLE_RGB
    assert cn.contrast_mask(empty, NONE, CAM, cfg)[1] == []
