"""The table's colors as a cloud and the distance of a pixel to it (``barrels.tablefar``, M1a 2026-12-20): the
infrastructure of an experiment. Whether the rule is any good is judged by eval numbers, not here."""
import numpy as np

from barrels import detector as det, geometry as geo, pipeline as pl, tablefar as tf, tablerow as tr
from barrels.io import BLUE, ORANGE, OTHER

CAM = geo.AIM_4A8B6118_BOXFIT


def _frame(table_bgr=(60, 140, 200), patch_bgr=(150, 110, 90)) -> pl.Frame:
    """A 640 x 480 picture of one table color (default: a wood-like orange) with a 40 x 40 patch of another color
    (default: a weak blue) above the band the table is read from."""
    img = np.zeros((480, 640, 3), np.uint8)
    img[:] = table_bgr
    img[200:240, 300:340] = patch_bgr
    return pl.Frame.from_image(img)


def _masks(shape):
    base = np.zeros(shape, np.uint8)
    base[300:310, 100:110] = ORANGE                     # paint the version already has
    wide = np.zeros(shape, np.uint8)
    wide[200:240, 300:340] = BLUE                       # the wider window paints the patch ...
    wide[250:260, :50] = ORANGE                         # ... and a strip of the table itself
    return base, wide


def test_table_pixels_are_near_and_another_color_is_far():
    fr = _frame()
    r = tr.read(fr.rgb, (), CAM)
    cl = tf.cloud(fr, r)
    assert r.ok and cl.ok and cl.cells_hs == 1 and cl.cells_ab == 1
    d = tf.distance_hs(fr, cl)
    assert d[450, 10] == 0 and d[100, 10] == 0          # the table, inside the band and above it
    assert d[220, 320] >= 8                             # the weak blue patch
    every = tf.distances(fr, cl)
    assert set(every) == {"hs", "ab", "med_ab", "med_abz"}
    assert every["ab"][450, 10] == 0 and every["ab"][220, 320] > 0.3 and every["med_ab"][220, 320] > 0.3


def test_the_hue_goes_around_the_circle():
    fr = _frame(table_bgr=(40, 40, 200), patch_bgr=(60, 40, 200))       # hue 0 against hue 176: neighbours
    cl = tf.cloud(fr, tr.read(fr.rgb, (), CAM))
    assert tf.distance_hs(fr, cl)[220, 320] <= 6


def test_a_dark_table_shows_no_color():
    fr = _frame(table_bgr=(12, 12, 12))
    cl = tf.cloud(fr, tr.read(fr.rgb, (), CAM))
    assert cl.cells_hs == 0
    assert (tf.distance_hs(fr, cl) == tf.FAR).all()


def test_candidates_add_the_far_pixels_only_and_change_nothing_else():
    fr = _frame()
    base, wide = _masks(fr.shape)
    before = base.copy()
    out, info = tf.candidates(fr, base, lambda f: np.zeros(fr.shape, np.uint8), lambda f: wide, CAM, det.DetConfig(), 4.0)
    assert (base == before).all()                                       # the base mask is not written to
    assert (out[200:240, 300:340] == BLUE).all()                        # far from the table: added
    assert (out[250:260, :50] == OTHER).all()                           # the table's own color: not added
    assert (out[300:310, 100:110] == ORANGE).all()
    assert info["ok"] and info["ext"] == 1600 + 500 and info["kept"] == 1600


def test_t_zero_is_no_table_test():
    fr = _frame()
    base, wide = _masks(fr.shape)

    def never(_):
        raise AssertionError("the table is not read when t is 0")
    out, info = tf.candidates(fr, base, never, lambda f: wide, CAM, det.DetConfig(), 0.0)
    assert (out[250:260, :50] == ORANGE).all() and info["kept"] == info["ext"] == 2100


def test_no_answer_from_the_reader_adds_nothing():
    fr = _frame(table_bgr=(255, 255, 255))                              # glare everywhere: no clean table to read
    base, wide = _masks(fr.shape)
    out, info = tf.candidates(fr, base, lambda f: np.zeros(fr.shape, np.uint8), lambda f: wide, CAM, det.DetConfig(), 4.0)
    assert out is base and info["ok"] is False and info["kept"] == 0


def test_nothing_to_add_returns_the_base_mask_itself():
    fr = _frame()
    base, _ = _masks(fr.shape)
    out, info = tf.candidates(fr, base, lambda f: base, lambda f: base, CAM, det.DetConfig(), 4.0)
    assert out is base and info == {"ext": 0, "kept": 0}
