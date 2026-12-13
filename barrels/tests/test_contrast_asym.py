"""EXPERIMENT L-f (2026-12-12): the asymmetric sandwich (contrast_asym.py). Off by default: the default path does not
change. Infrastructure checks only (the score, the switch, add-only); whether it is good is judged by the eval."""
from dataclasses import replace

import numpy as np
import pytest

from barrels import contrast as cn
from barrels import contrast_asym as ca
from barrels import geometry as geo
from barrels.detect_types import Barrel
from barrels.io import BLUE, ORANGE

CAM = geo.AIM_4A8B6118_BOXFIT
NONE = np.zeros((480, 640), np.uint8)
ON = replace(cn.ContrastConfig(), x_asym=True, x_asym_strong=1.5, x_asym_weak=0.5)


def shaded(d: float = 200.0, x: int = 300, lower=(70, 48, 30)) -> np.ndarray:
    """A gray table with one orange barrel whose stripe is a dull blue-gray and whose body below the stripe is in shadow
    (``lower``): the stripe differs a lot from the body above it and only a little from the body below."""
    rgb = np.zeros((480, 640, 3), np.int16)
    rgb[:] = (150, 150, 150)
    rgb[:70] = (90, 90, 90)
    r = CAM.barrel_rows(d)
    x0, x1 = int(round(x - r.width_px / 2)), int(round(x + r.width_px / 2))
    rgb[int(round(r.top)):int(round(r.stripe_top)), x0:x1] = (230, 110, 30)
    rgb[int(round(r.stripe_top)):int(round(r.stripe_bottom)), x0:x1] = (90, 90, 110)
    rgb[int(round(r.stripe_bottom)):int(round(r.bottom)), x0:x1] = lower
    rgb.setflags(write=False)
    return rgb


def test_off_by_default_and_the_fields_are_the_last_of_the_config():
    c = cn.ContrastConfig()
    assert c.x_asym is False
    assert (c.x_asym_strong, c.x_asym_weak) == (c.strength_min, c.strength_min)


def test_with_both_bars_at_the_floor_the_score_is_stage_11s_own():
    rgb = shaded()
    cfg = cn.ContrastConfig()
    resp = cn.respond(rgb, CAM, cfg)
    du, dl = ca.side_differences(resp, cfg)
    for lower in (False, True):
        assert ca.asym_score(du, dl, cfg.strength_min, cfg.strength_min, lower, cfg.strength_min) == pytest.approx(resp.score, abs=1e-9)
    same = ca.asym_response(resp, cfg.strength_min, cfg.strength_min, True, cfg)
    for color in (ORANGE, BLUE):
        assert same.strength[color] == pytest.approx(resp.strength[color], abs=1e-9)
        assert (same.share[color] == resp.share[color]).all()


def test_a_shaded_lower_body_is_no_stage_11_candidate_but_an_asymmetric_one():
    rgb = shaded()
    assert cn.find(rgb, CAM) == []                                      # the lower side is under the floor
    resp = cn.respond(rgb, CAM, ON)
    got = ca.candidates(rgb, resp, [], [], CAM, ON)
    assert len(got) == 1 and got[0].color == ORANGE and abs(got[0].x - 300) <= 3
    upper_weak = shaded()[::1].copy()                                   # the same barrel with the shade ABOVE the stripe
    r = CAM.barrel_rows(200.0)
    x0, x1 = int(round(300 - r.width_px / 2)), int(round(300 + r.width_px / 2))
    upper_weak[int(round(r.top)):int(round(r.stripe_top)), x0:x1] = (70, 48, 30)
    upper_weak[int(round(r.stripe_bottom)):int(round(r.bottom)), x0:x1] = (230, 110, 30)
    resp = cn.respond(upper_weak, CAM, ON)
    assert ca.candidates(upper_weak, resp, [], [], CAM, ON) == []        # x_asym_lower (the default): the weak side must be the lower one
    assert len(ca.candidates(upper_weak, resp, [], [], CAM, replace(ON, x_asym_lower=False))) == 1


def test_the_pass_adds_one_box_and_only_when_switched_on():
    rgb = shaded()
    assert cn.add_boxes(rgb, NONE, [], CAM) == []                       # today: nothing
    log: list = []
    out = cn.add_boxes(rgb, NONE, [], CAM, cfg=ON, log=log)
    assert len(out) == 1 and out[0].color == ORANGE and out[0].source == ca.SOURCE
    r = CAM.barrel_rows(200.0)
    assert abs(out[0].bbox[1] - r.top) <= 4 and abs(out[0].bbox[3] - r.bottom) <= 4
    assert [e["stage"] for e in log] == ["contrast_asym"]


def test_the_pass_never_touches_a_found_box():
    rgb = shaded()
    r = CAM.barrel_rows(200.0)
    found = Barrel(color=BLUE, bbox=(int(300 - r.width_px / 2) + 4, int(r.top), int(300 + r.width_px / 2) + 4, int(r.bottom)), source="det2")
    assert cn.add_boxes(rgb, NONE, [found], CAM, cfg=ON) == [found]     # its stripe point lies in a found box: left alone
    assert (rgb == shaded()).all()
