"""EXPERIMENT M4 (2026-12-20), ``DetConfig.x_side_photo`` and ``barrels.sidecut``: off by default, off without a photo,
and the cut line's measurements (the tests of 2026-11-27_occl_photo, carried over)."""
import dataclasses

import numpy as np

from barrels import detector as det, sidecut
from barrels.io import BLUE, ORANGE


def _photo_with_edge(col: int, rows=(0, 480), dark_left: bool = True) -> np.ndarray:
    img = np.full((480, 640, 3), 200, np.uint8)
    if dark_left:
        img[rows[0]:rows[1], :col] = 30
    else:
        img[rows[0]:rows[1], col:] = 30
    return img


def _barrel_mask(x0=100, x1=125, top=120, bottom=170) -> np.ndarray:
    m = np.zeros((480, 640), np.uint8)
    m[top:bottom, x0:x1] = ORANGE
    m[140:148, x0:x1] = BLUE
    return m


def test_default_is_off():
    cfg = det.DetConfig()
    assert cfg.x_side_photo == 0.0 and cfg.x_side_slack == 0.0


def test_a_photo_changes_nothing_while_the_field_is_off():
    m = _barrel_mask()
    plain = det.detect(m, det.DetConfig())
    with sidecut.photo(_photo_with_edge(100)):
        assert det.detect(m, det.DetConfig()) == plain


def test_the_field_changes_nothing_without_a_photo():
    m = _barrel_mask()
    on = dataclasses.replace(det.DetConfig(), x_side_photo=1.0)
    assert det.detect(m, on) == det.detect(m, det.DetConfig())


def test_the_photo_is_handed_back_when_the_frame_is_done():
    with sidecut.photo(_photo_with_edge(100)):
        assert sidecut._STATE["photo"] is not None
        with sidecut.photo(None):
            assert sidecut._STATE["photo"] is None
        assert sidecut._STATE["photo"] is not None
    assert sidecut._STATE["photo"] is None and sidecut._STATE["steps"] is None


def test_photo_steps_finds_the_edge():
    g = sidecut.photo_steps(_photo_with_edge(100))
    assert g.shape == (480, 640)
    assert abs(int(np.argmax(g[200, 50:150])) + 50 - 100) <= 2
    assert g[200, 300] == 0


def test_cut_line_runs_on_above_a_front_edge():
    m = _barrel_mask()
    steps = sidecut.photo_steps(_photo_with_edge(100))
    up = sidecut.cut_line_in_band(steps, m, "L", 100, 120, 170, 50.0, 50.0, 144.0, "up")
    assert up["frac"] >= 0.9 and abs(up["lean"]) < 0.1 and up["cross"] == 0.0 and abs(up["touch"]) <= 1.5
    assert sidecut.is_cut(up, 50.0)
    # the free right end: no edge in the photo there
    right = sidecut.cut_line_in_band(steps, m, "R", 125, 120, 170, 50.0, 50.0, 144.0, "up")
    assert right["frac"] == 0.0 and not sidecut.is_cut(right, 50.0)


def test_cut_line_crossed_by_the_barrel_is_an_edge_behind():
    m = _barrel_mask(x0=95)                                         # the barrel runs 5 px past the edge: the edge is behind it
    steps = sidecut.photo_steps(_photo_with_edge(100))
    up = sidecut.cut_line_in_band(steps, m, "L", 95, 120, 170, 50.0, 50.0, 144.0, "up")
    assert up["cross"] > 0.5 and not sidecut.is_cut(up, 50.0)
