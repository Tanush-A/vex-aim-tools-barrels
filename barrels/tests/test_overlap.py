"""overlap.py (EXPERIMENT L-a, 2026-12-12): the detector's "already there" test. Off = ``counting.is_on``, exactly."""
from types import SimpleNamespace

import numpy as np

from barrels import counting as ct, detector as det, geometry as geo, overlap as ov
from barrels.detect_types import Barrel
from barrels.io import BLUE, ORANGE

CAM = geo.AIM_4A8B6118_BOXFIT
ON = det.DetConfig(x_overlap=1.0)
# 4A8B_lampcool3_wood_occl_04: the back orange barrel (stages 1-10) and the front blue barrel (stage 11's box)
BACK = Barrel(ORANGE, (186, 126, 239, 185))
FRONT = Barrel(BLUE, (186, 149, 268, 246))


def test_default_is_off_and_off_is_is_on():
    assert det.DetConfig().x_overlap == 0.0
    rng = np.random.default_rng(0)
    for _ in range(300):
        x0, y0, x1, y1 = rng.integers(0, 200, 4)
        a = Barrel(int(rng.integers(1, 3)), (int(x0), int(y0), int(x0 + 20 + x1 // 4), int(y0 + 20 + y1 // 4)))
        x0, y0, x1, y1 = rng.integers(0, 200, 4)
        b = Barrel(int(rng.integers(1, 3)), (int(x0), int(y0), int(x0 + 20 + x1 // 4), int(y0 + 20 + y1 // 4)))
        assert ov.already_there(a, b) == ct.is_on(a, b)
        assert ov.blocked(a, [b]) == ct.is_on(a, b) == ov.blocked(a, [b], det.DetConfig(), CAM)


def test_two_barrels_one_in_front_of_the_other():
    assert ct.is_on(FRONT, BACK)                                   # the judge's rule, and the old add test: "already there"
    assert ov.two_barrels(FRONT, BACK, CAM) and ov.two_barrels(BACK, FRONT, CAM)
    assert ov.apart_mm(FRONT.bbox, BACK.bbox, CAM) > 60
    assert not ov.already_there(FRONT, BACK, CAM, 1.0) and not ov.blocked(FRONT, [BACK], ON, CAM)
    assert ov.blocked(FRONT, [BACK], None, CAM)                    # rule off: blocked, as before


def test_same_color_always_blocks():
    same = Barrel(ORANGE, FRONT.bbox)
    assert ov.already_there(same, BACK, CAM, 1.0) and ov.blocked(same, [BACK], ON, CAM)
    assert ov.blocked(FRONT, [BACK, Barrel(BLUE, (190, 150, 266, 244))], ON, CAM)     # one same-color box on it is enough


def test_other_color_on_the_same_place_blocks():
    a = Barrel(ORANGE, (100, 120, 150, 174))
    assert ov.blocked(Barrel(BLUE, (102, 124, 150, 174)), [a], ON, CAM)               # level bottoms: not staggered
    assert ov.blocked(Barrel(BLUE, (100, 123, 150, 177)), [a], ON, CAM)               # staggered, but 3 px = under one barrel width
    assert ov.apart_mm((100, 123, 150, 177), a.bbox, CAM) < geo.BARREL_BULGE_DIAMETER_MM
    assert ov.blocked(Barrel(BLUE, (105, 130, 145, 165)), [a], ON, CAM)               # one inside the other: not staggered
    assert not ov.staggered((105, 130, 145, 165), a.bbox) and not ov.staggered(a.bbox, a.bbox)


def test_a_box_above_the_horizon_blocks_as_before():
    hi = Barrel(ORANGE, (100, 20, 150, 60))                        # bottom above the horizon (row 76): no place on the table
    assert ov.apart_mm(hi.bbox, (100, 40, 150, 90), CAM) == 0.0
    assert ov.blocked(Barrel(BLUE, (100, 40, 150, 90)), [hi], ON, CAM)


def test_the_record_never_changes_the_answer():
    try:
        ov.RECORD = []
        assert ov.blocked(FRONT, [BACK], None, CAM) and not ov.blocked(FRONT, [BACK], ON, CAM)
        assert [r["blocked"] for r in ov.RECORD] == [True, False] and ov.RECORD[0]["on"][0][1] == BACK.bbox
    finally:
        ov.RECORD = None


def test_found_already_candidate_in_front_or_behind():
    def cand(color, x, row, box):
        return SimpleNamespace(color=color, x=x, row=row, box=box)
    front = cand(BLUE, 226, 202, (183.0, 145.0, 270.0, 239.0))     # the blue candidate of 4A8B_lampcool6_wood_occl_04
    wrong = Barrel(ORANGE, (186, 141, 266, 214))                   # the orange box its stripe point lies in
    assert not ov.found_already(front, [wrong], CAM)               # it stands in front: looked at
    assert ov.found_already(front, [Barrel(BLUE, wrong.bbox)], CAM)                   # its own color: found already
    behind = cand(ORANGE, 408, 124, (392.0, 105.0, 425.0, 141.0))  # 4A8B_window_light_occl_01: a band inside the back barrel's box
    assert ov.found_already(behind, [Barrel(BLUE, (388, 112, 431, 157))], CAM)        # the box stands nearer: left alone
    assert not ov.found_already(front, [Barrel(ORANGE, (300, 100, 340, 150))], CAM)   # its stripe point is in no box
    assert ov.found_already(front, [wrong, Barrel(BLUE, (180, 150, 270, 240))], CAM)  # one blocking box is enough
