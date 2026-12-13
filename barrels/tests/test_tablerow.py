"""The table reader's masking and reading on synthetic pictures (no project frame is read)."""
import numpy as np
import pytest

from barrels import geometry as geo, tablerow as tr
from barrels.detect_types import Barrel
from barrels.io import BLUE, ORANGE

CAM = geo.AIM_4A8B6118_BOXFIT
CFG = tr.TableRowConfig()
H, W = 480, 640
TOP = H - CFG.band_rows             # 384: the band's first row
TABLE = (120, 110, 100)


def picture(color=TABLE):
    return np.full((H, W, 3), color, np.int16)


def test_no_box_reads_the_whole_band():
    r = tr.read(picture())
    assert r.ok and r.why == "" and r.closeups == 0
    assert r.n == CFG.band_rows * W and r.share == 1.0
    assert r.rgb == TABLE
    assert r.spread_rgb == (0.0, 0.0, 0.0) and r.uneven == 0.0
    assert r.mask.shape == (H, W) and not r.mask[:TOP].any() and r.mask[TOP:].all()
    assert len(r.cells) == CFG.cells and all(c == TABLE for c in r.cells)


def test_hsv_is_opencv_units():
    r = tr.read(picture((200, 100, 100)))           # a red: hue 0, saturation 127.5, brightness 200
    assert r.hsv[0] == pytest.approx(0.0, abs=0.5) and r.hsv[1] == pytest.approx(128, abs=1) and r.hsv[2] == 200
    assert r.q == pytest.approx(np.log(208 / 108))
    a, b, q = r.chans
    assert q == pytest.approx(a - b)


def test_a_far_box_masks_nothing_in_the_band():
    r = tr.read(picture(), [(300, 150, 350, 200)])          # 50 px at bottom row 200: one barrel wide, far from the band
    assert not tr.is_closeup((300, 150, 350, 200), (H, W))
    assert r.n == CFG.band_rows * W and r.closeups == 0


def test_a_box_is_grown_at_the_sides_above_and_below():
    box = (300, 320, 340, 380)                               # 40 wide, 60 tall, ends 4 rows above the band; narrow for its row
    keep, n_close = tr.clean_mask((H, W), [box])
    assert n_close == 0
    # sides: 0.25 x 40 = 10 px; below: 0.5 x 60 = 30 rows -> rows up to 410, columns 290..350
    assert not keep[TOP:410, 290:350].any()
    assert keep[410:, 290:350].all() and keep[TOP:, :290].all() and keep[TOP:, 350:].all()
    assert int(keep.sum()) == CFG.band_rows * W - (410 - TOP) * 60


def test_a_box_reaching_the_band_takes_its_columns_out_of_the_whole_band():
    box = (200, 250, 400, 400)                               # reaches row 400 > 384
    assert tr.is_closeup(box, (H, W))
    keep, n_close = tr.clean_mask((H, W), [box])
    assert n_close == 1
    assert not keep[TOP:, 150:450].any()                     # 200 wide -> 50 px margin each side, every band row
    assert keep[TOP:, :150].all() and keep[TOP:, 450:].all()


def test_a_closeup_does_not_color_the_reading():
    img = picture()
    img[200:480, 180:420] = (230, 90, 30)                    # an orange barrel filling the bottom rows, with its glow
    r = tr.read(img, [Barrel(ORANGE, (200, 220, 400, 480))])
    assert r.ok and r.closeups == 1 and r.rgb == TABLE
    blind = tr.read(img)                                     # the v1 prior's mistake: no boxes, the barrel is read too
    assert blind.spread_rgb[0] > 0 and blind.uneven > 0.5


def test_big_for_its_row_is_a_closeup():
    # at bottom row 250 one barrel is about 94 px wide; 300 px is a barrel in the hand or a close-up drawn too high
    w1 = CAM.f * geo.BARREL_BULGE_DIAMETER_MM / CAM.d_axis_from_bottom_row(250)
    assert 85 < w1 < 105
    big, normal = (100, 100, 400, 250), (100, 170, 195, 250)
    assert tr.is_closeup(big, (H, W)) and not tr.is_closeup(normal, (H, W))
    keep, n_close = tr.clean_mask((H, W), [big])
    assert n_close == 1 and not keep[TOP:, 25:475].any() and keep[TOP:, 475:].all()
    keep, n_close = tr.clean_mask((H, W), [normal])
    assert n_close == 0 and keep[TOP:].all()


def test_a_box_above_the_horizon_is_not_a_closeup():
    assert not tr.is_closeup((0, 0, 600, 60), (H, W))


def test_not_ok_when_little_table_is_left():
    boxes = [Barrel(ORANGE, (0, 200, 250, 480)), Barrel(BLUE, (400, 200, 600, 480))]     # columns 0..313 and 350..640 are gone: 37 of 640 left
    r = tr.read(picture(), boxes)
    assert r.closeups == 2 and not r.ok and r.why == "little_table"
    assert r.share < CFG.min_share and r.n > 0 and r.rgb == TABLE    # the color is still reported
    full = tr.read(picture(), [(0, 100, 640, 480)])
    assert not full.ok and full.n == 0 and full.rgb is None and full.hsv is None and full.q is None


def test_glare_and_exclude_are_not_read():
    img = picture()
    img[TOP:, :100] = 255
    r = tr.read(img)
    assert r.n == CFG.band_rows * (W - 100) and r.rgb == TABLE and not r.mask[TOP:, :100].any()
    ex = np.zeros((H, W), bool)
    ex[:, 320:] = True
    r2 = tr.read(img, exclude=ex)
    assert r2.n == CFG.band_rows * 220 and not r2.mask[:, 320:].any()


def test_hue_goes_around_the_circle():
    img = picture()
    img[TOP:, ::2] = (200, 100, 104)                         # hue just under 180 (about 179)
    img[TOP:, 1::2] = (200, 104, 100)                        # hue just over 0 (about 1)
    r = tr.read(img)
    assert min(r.hsv[0], 180 - r.hsv[0]) < 3                 # not 90
    assert r.spread_hsv[0] < 3


def test_spread_and_uneven_see_two_tables():
    img = picture()
    img[:, 320:] = (60, 60, 140)
    r = tr.read(img)
    assert r.spread_rgb[0] == pytest.approx(30.0) and r.uneven > 0.3
    assert r.cells[0] == TABLE and r.cells[-1] == (60, 60, 140)


def test_pure_and_accepts_read_only_pictures():
    img = picture()
    img[TOP:, 10:20] = (10, 200, 30)
    img.setflags(write=False)
    before = img.copy()
    boxes = [Barrel(BLUE, (300, 150, 350, 200))]
    r1, r2 = tr.read(img, boxes), tr.read(img, boxes)
    assert np.array_equal(img, before)
    assert r1 == r2 and np.array_equal(r1.mask, r2.mask)
    assert tr.read(img.astype(np.uint8), [(300, 150, 350, 200)]) == r1


def test_other_band_and_frame_sizes():
    cfg = tr.TableRowConfig(band_rows=40, min_share=0.5)
    r = tr.read(np.full((240, 320, 3), 90, np.uint8), cfg=cfg)
    assert r.n == 40 * 320 and r.ok and r.mask.shape == (240, 320)
