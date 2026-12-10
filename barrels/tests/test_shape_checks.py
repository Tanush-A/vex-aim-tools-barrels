"""The shape checks' geometry and reading on synthetic pictures (no project frame is read)."""
import cv2
import numpy as np
import pytest

from barrels import geometry as geo, shape_checks as sc
from barrels.io import BLUE, ORANGE

CAM = geo.AIM_4A8B6118_BOXFIT


def render(d, cx, color, bg=(200, 200, 200), noise=2.0, seed=0):
    r = CAM.barrel_rows(d)
    p0 = sc.place((cx - 10, r.top, cx + 10, r.bottom), CAM)
    pl = sc.Place(d, cx, p0.top, p0.su, p0.sl, p0.bottom, p0.W, p0.H)
    ol = sc.outline(CAM, pl)
    L = np.concatenate([p for p, _ in ol["left"]])
    R = np.concatenate([p for p, _ in ol["right"]])
    L, R = L[np.argsort(L[:, 1])], R[np.argsort(-R[:, 1])]
    base, top = ol["base"][0][0], ol["top"][0][0]
    base, top = base[np.argsort(base[:, 0])], top[np.argsort(-top[:, 0])]
    img = np.full((480, 640, 3), bg, np.float32)
    m = np.zeros((480, 640), np.uint8)
    cv2.fillPoly(m, [np.rint(np.concatenate([L, base, R, top])).astype(np.int32)], 1)
    body, stripe = ((230, 90, 30), (30, 80, 200)) if color == ORANGE else ((30, 80, 200), (230, 90, 30))
    img[m > 0] = body
    ms = np.zeros_like(m)
    cv2.fillPoly(ms, [np.rint(np.concatenate([ol["su"][0][0], ol["sl"][0][0][::-1]])).astype(np.int32)], 1)
    img[(ms > 0) & (m > 0)] = stripe
    img += np.random.default_rng(seed).normal(0, noise, img.shape)
    return np.clip(img, 0, 255).astype(np.uint8), pl


def test_radius_profile():
    assert sc.radius(0) == pytest.approx(9.0)
    assert sc.radius(24) == pytest.approx(9.0)
    assert sc.radius(12) == pytest.approx(12.75)


def test_place_matches_geometry():
    r = CAM.barrel_rows(200.0)
    p = sc.place((300, r.top, 300 + r.width_px, r.bottom), CAM)
    assert p.d == pytest.approx(200.0, rel=1e-6)
    assert p.W == pytest.approx(r.width_px)
    assert p.top < p.su < p.sl < p.bottom
    # a box cut by the left frame edge: the axis from the uncut side
    q = sc.place((0, r.top, 20, r.bottom), CAM)
    assert q.cx == pytest.approx(20 - r.width_px / 2)


@pytest.mark.parametrize("d", [120.0, 250.0, 450.0])
@pytest.mark.parametrize("color", [ORANGE, BLUE])
def test_synthetic_barrel_beats_its_decoys(d, color):
    rgb, pl = render(d, 300, color)
    m = sc.measure(sc.maps(rgb), (pl.cx - pl.W / 2, pl.top, pl.cx + pl.W / 2, pl.bottom), color, CAM)
    for k in sc.PARTS:
        assert m["s_" + k] > 0.5, (k, m["s_" + k])
    for k in ("left", "right", "base", "top"):
        assert m["m_" + k] > 0.2, (k, m["m_" + k])
    assert m["m2"] > 0.2
    assert sc.decide(m, "s2", sc.ShapeConfig()) == []
    assert sc.layout_score(m) > 0.6


def test_flat_picture_is_refused():
    rgb = np.clip(np.full((480, 640, 3), 150.0) + np.random.default_rng(1).normal(0, 2, (480, 640, 3)), 0, 255).astype(np.uint8)
    m = sc.measure(sc.maps(rgb), (280, 120, 330, 175), ORANGE, CAM)
    assert all(abs(m["s_" + k]) < 0.05 for k in sc.PARTS)
    assert sc.decide(m, "s2", sc.ShapeConfig()) == ["outline_at_decoy"]


def test_filter_only_touches_selected():
    from barrels.detect_types import Barrel
    rgb = np.full((480, 640, 3), 150, np.uint8)
    boxes = [Barrel(ORANGE, (280, 120, 330, 175)), Barrel(BLUE, (400, 120, 450, 175))]
    out = sc.filter_boxes(rgb, boxes, [False, True], "s2", CAM)
    assert out == [boxes[0]]
