"""Blue follows the light, bluer than both sides, the size guard (``warmcolor``): the arithmetic on synthetic pictures
(no project frame is read)."""
import numpy as np
import pytest

from barrels import geometry as geo, pipeline as pl, warmcolor as wc
from barrels.detect_types import Barrel
from barrels.io import BLUE, ORANGE, OTHER

CAM = geo.AIM_4A8B6118_BOXFIT
H, W = 480, 640
WARM = (200, 150, 60)               # a lamp-lit wall or table: (R - B) / (R + G + B + 1) = 0.34
GRAY = (120, 120, 120)
PALE_BLUE = (70, 90, 100)           # hue 100, saturation 76: blue paint under a mid lamp (under the fixed floor of 113)


def frame(color, patches=()):
    rgb = np.empty((H, W, 3), np.uint8)
    rgb[:] = color
    for (x0, y0, x1, y1), c in patches:
        rgb[y0:y1, x0:x1] = c
    return pl.Frame.from_image(np.ascontiguousarray(rgb[..., ::-1]))


def test_limits_follow_the_light_on_a_straight_line():
    cfg = wc.WarmConfig(light=True, w0=0.10, ramp=0.05, h1=80, s1=25)
    assert wc.blue_limits(0.0, cfg, 103, 113) == (103, 113)
    assert wc.blue_limits(0.10, cfg, 103, 113) == (103, 113)
    assert wc.blue_limits(0.125, cfg, 103, 113) == (round(103 - 0.5 * 23), 69)
    assert wc.blue_limits(0.15, cfg, 103, 113) == (80, 25)
    assert wc.blue_limits(0.9, cfg, 103, 113) == (80, 25)
    assert wc.blue_limits(0.9, wc.WarmConfig(h1=110, s1=140), 103, 113) == (103, 113)       # the rule never raises a limit


def test_light_reading_is_the_smaller_of_the_two():
    assert wc.light_reading(frame(GRAY).rgb) == pytest.approx(0.0)
    assert wc.light_reading(frame(WARM).rgb) == pytest.approx(140 / 411, abs=1e-3)
    note = frame((220, 220, 220), [((0, 0, W, 50), WARM)])   # yellow above the gate, a brighter white table below: not a lamp
    assert wc.light_reading(note.rgb) == pytest.approx(0.0, abs=1e-3)
    lamp_note = frame(GRAY, [((0, 0, W, 50), WARM)])         # what the reading cannot tell: the yellow part is also the brightest
    assert wc.light_reading(lamp_note.rgb) > 0.3


def test_everything_off_changes_nothing():
    f = frame(WARM, [((300, 200, 340, 240), PALE_BLUE)])
    mask = np.full((H, W), OTHER, np.uint8)
    cfg = wc.WarmConfig()
    assert not wc.extra_blue(f, mask, cfg).any()
    assert wc.paint(f, mask, cfg) is mask
    boxes = [Barrel(color=ORANGE, bbox=(10, 100, 60, 150), source="det")]
    assert wc.add_pass(f, mask, boxes, cfg) == boxes


def test_pale_blue_is_painted_under_a_lamp_and_not_in_daylight():
    cfg = wc.WarmConfig(light=True, patch=False)
    mask = np.full((H, W), OTHER, np.uint8)
    box = (300, 200, 340, 240)
    info = {}
    ext = wc.extra_blue(frame(WARM, [(box, PALE_BLUE)]), mask, cfg, info=info)
    assert ext[200:240, 300:340].all() and ext.sum() == 40 * 40
    assert info["limits"] == (cfg.h1, cfg.s1) and info["raw"] == info["kept"] == 1600
    assert not wc.extra_blue(frame(GRAY, [(box, PALE_BLUE)]), mask, cfg).any()
    taken = mask.copy()
    taken[200:240, 300:320] = ORANGE                         # paint the version already has is never repainted
    assert wc.extra_blue(frame(WARM, [(box, PALE_BLUE)]), taken, cfg).sum() == 40 * 20


def test_the_guard_keeps_a_barrel_sized_patch_and_refuses_a_wall():
    cfg = wc.WarmConfig()
    core = np.zeros((H, W), bool)
    ext = np.zeros((H, W), bool)
    ext[150:200, 300:350] = True                             # 50 x 50 with its bottom at row 200: about one barrel
    ext[100:400, 0:200] = True                               # a wall
    kept = wc.fits_barrel(core, ext, CAM, cfg)
    assert kept[150:200, 300:350].all() and not kept[100:400, 0:200].any()
    thin = np.zeros((H, W), bool)
    thin[150:200, 300:302] = True
    thin[150:152, 300:350] = True                            # an L of two thin lines: its pixels do not fill its box
    assert not wc.fits_barrel(core, thin, CAM, cfg).any()


def test_bluer_than_both_sides():
    rgb = np.empty((H, W, 3), np.uint8)
    rgb[:] = WARM
    Wr = wc.width_at_rows(CAM, H)
    bw = int(round(Wr[205]))                                 # one barrel's width at row 205
    rgb[180:230, 300:300 + bw] = GRAY                        # a gray thing one barrel wide on a warm table
    rgb[:, 520:] = GRAY                                      # a wall edge: gray on one side only
    q = wc.q_of(rgb)
    rel_or, rel_bl = wc.sandwich(q, Wr)
    step = float(np.log(208 / 68))
    cx = 300 + bw // 2
    assert rel_bl[205, cx] == pytest.approx(step, abs=0.05) and rel_or[205, cx] < 0
    assert rel_bl[205, 30] == 0.0                                           # the frame cuts its left box: no answer
    assert rel_bl[205, 200] <= 0.0                                          # table beside the gray thing: never bluer than both sides
    assert rel_bl[205, 630] == 0.0 and rel_bl[205, 540] <= 0.05             # the wall: no right box, or the same on its right
    cfg = wc.WarmConfig(relative=True, patch=False, w_rel=0.15, delta=0.8)
    f = pl.Frame.from_image(np.ascontiguousarray(rgb[..., ::-1]))
    ext = wc.extra_blue(f, np.full((H, W), OTHER, np.uint8), cfg)
    assert ext[200:210, cx - 5:cx + 5].all() and not ext[200:210, 530:640].any() and not ext[200:210, 100:250].any()
    assert not wc.extra_blue(f, np.full((H, W), OTHER, np.uint8), wc.WarmConfig(relative=True, w_rel=0.9)).any()
