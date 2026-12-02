"""Stage 12 (experiment module): the invariants the judged numbers rest on. Synthetic arrays only."""
import numpy as np

from barrels import stage12 as s12
from barrels.detect_types import Barrel
from barrels.io import BLUE, ORANGE, OTHER


def test_box_mask_grows_and_clips():
    m = s12.box_mask([(10, 10, 20, 30)], (40, 40), grow=0.1)
    assert m[9, 9] and m[31, 20] and not m[32, 20]
    m2 = s12.box_mask([(0, 0, 10, 10)], (8, 8), grow=0.5)
    assert m2.all()


def test_edge_keep_only_pieces_touching_left_right_bottom():
    paint = np.zeros((20, 20), bool)
    paint[5:8, 0:3] = True        # touches the left edge
    paint[8:10, 8:12] = True      # floating
    paint[0:2, 10:12] = True      # touches the top only: not kept
    keep = s12._edge_keep(paint, np.zeros_like(paint))
    assert keep[5:8, 0:3].all() and not keep[8:10, 8:12].any() and not keep[0:2, 10:12].any()


def test_edge_keep_through_existing_color():
    paint = np.zeros((20, 20), bool)
    paint[5:8, 5:8] = True
    cls = np.zeros_like(paint)
    cls[8:20, 6] = True           # existing pixels of that color join the piece to the bottom edge
    assert s12._edge_keep(paint, cls)[5:8, 5:8].all()


def _frame(bgr):
    from barrels import pipeline as pl
    return pl.Frame.from_image(bgr)


def test_paint_feat_never_inside_found_boxes_and_only_other():
    h, w = 120, 160
    bgr = np.full((h, w, 3), 200, np.uint8)               # gray table
    bgr[60:100, 20:40] = (0, 110, 230)                    # orange (BGR) found barrel body
    bgr[75:82, 20:40] = (200, 90, 0)                      # its blue stripe
    bgr[60:100, 100:120] = (0, 110, 230)                  # another orange thing, not found
    painted = np.zeros((h, w), np.uint8)
    painted[60:100, 20:40] = ORANGE
    painted[75:82, 20:40] = BLUE
    painted[60:70, 100:105] = BLUE                        # already painted: must stay as it is
    b = s12.Base(painted, painted, [Barrel(ORANGE, (20, 60, 40, 100))], [Barrel(ORANGE, (20, 60, 40, 100))])
    cfg = s12.Stage12Config(top_row=10, flood_max=1.0, min_cell_px=5)
    out = s12.paint_feat(_frame(bgr), b, cfg, {})
    assert out is not None
    assert (out[56:104, 18:42] == OTHER).all()            # nothing inside the grown found box
    assert (out[painted != OTHER] == OTHER).all()         # never over an existing color
    assert (out[72:100, 105:120] == ORANGE).mean() > 0.9  # the other orange thing takes the frame's orange
    assert (out[0:50] == OTHER).all()                     # the gray table takes nothing


def test_flood_guard_drops_a_color():
    h, w = 120, 160
    bgr = np.full((h, w, 3), (0, 110, 230), np.uint8)     # an orange table everywhere
    bgr[60:100, 20:40, :] = (0, 105, 225)
    bgr[75:82, 20:40] = (200, 90, 0)
    painted = np.zeros((h, w), np.uint8)
    painted[60:100, 20:40] = ORANGE
    painted[75:82, 20:40] = BLUE
    b = s12.Base(painted, painted, [Barrel(ORANGE, (20, 60, 40, 100))], [Barrel(ORANGE, (20, 60, 40, 100))])
    info = {}
    out = s12.paint_feat(_frame(bgr), b, s12.Stage12Config(top_row=10, min_cell_px=5), info)
    assert info["flood"][ORANGE] > 0.03 and not (out == ORANGE).any()


def test_table_floor_is_the_top_of_a_16px_barrel():
    assert 85 < s12.table_floor(16.0) < 95


def test_guard_g2_needs_the_other_color_in_the_middle_rows():
    mask = np.zeros((120, 160), np.uint8)
    mask[60:100, 20:40] = ORANGE
    cfg = s12.Stage12Config(g_table=True)
    b = Barrel(ORANGE, (20, 60, 40, 100))
    assert s12.guard(b, None, mask, cfg, None, {}) == "no_stripe"
    mask[76:84, 20:40] = BLUE
    assert s12.guard(b, None, mask, cfg, None, {}) == ""


def test_no_boxes_means_no_change():
    h, w = 120, 160
    bgr = np.full((h, w, 3), 200, np.uint8)
    painted = np.zeros((h, w), np.uint8)
    b = s12.Base(painted, painted, [], [])
    r = s12.Stage12().run(_frame(bgr), b)
    assert r.boxes == [] and r.mask is None
