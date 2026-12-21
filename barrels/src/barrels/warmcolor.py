"""Blue paint under lamp light, by ways other than "far from the table" (M1b, 2026-12-20). EXPERIMENT ONLY: nothing that
runs by default imports this module. A version reaches it through the spec key ``warm`` of
``experiments/2026-12-04_color/arms.py``; plan and numbers: ``experiments/2026-12-20_m1b_warm_color/PREREG.md``.

Why. Measured on the train frames (``results/2026-12-20_m1b_warm_color/measure.md``): under a lamp the blue paint of a
barrel loses its saturation (mid lamp: hue still 98 to 105, saturation 50 to 100 against the fixed floor of 113) and,
under the warm lamp, its hue as well (hue 55 to 90, saturation 25 to 35). In daylight a floor that low paints walls,
white tables and the glass table (100,000 pixels and more a frame). Under lamp light almost nothing but blue paint is
inside the blue hue range at any saturation: the lamp turns gray things yellow. So how low the blue limits may go can
be read from the light.

Three pieces, each with its own switch in ``WarmConfig``:

1. ``light``, BLUE FOLLOWS THE LIGHT. The light is read from the picture (``light_reading``): how yellow the brightest
   pixels are, (R - B) / (R + G + B), above the horizon gate (the brightest 20 % of rows 0 to 49) and in the whole
   picture (its brightest 5 %); the SMALLER of the two counts, so a yellow note above the table or a close orange
   barrel alone does not read as a lamp. Up to a reading of ``w0`` nothing changes. From ``w0`` to ``w0 + ramp`` the low
   end of the blue hue range goes from the model's value (103) to ``h1`` and the blue saturation floor from the
   model's value (113) to ``s1``, on a straight line (whole numbers). The rule only ever lowers the two numbers; it
   never touches orange, the high end of the hue range or the brightness gate.
2. ``relative``, BLUER THAN BOTH SIDES. Under the warmest lamp the blue paint has no blue hue left, so no hue range
   can hold it. Where the light reads ``w_rel`` or more, a pixel is blue paint when its small neighbourhood is bluer,
   in stage 11's channel q = log((R + 8) / (B + 8)), than the box one barrel-width to its left AND the box to its
   right on the same rows, each by ``delta`` or more, and the pixel itself does not read reddish (q under ``q_max``).
   The barrel width is that of a barrel whose stripe is at the pixel's row. A wall, a table edge or a tile line has
   the same color on at least one side; a thing the size of a barrel standing on the table does not.
3. ``patch``, THE SIZE GUARD (the rule of ``colorx.sized``, 2026-12-04, with its numbers): the new paint and the
   blue the version already has are joined into patches; a patch keeps its new paint only when it is at most
   ``k_w`` barrel-widths wide and ``k_h`` barrel-widths tall for its row and its pixels fill ``fill`` of its box.

How the paint is used (``where``):

- ``"pass"`` (the default), an ADD-ONLY pass after the version's own answer: the new paint goes into the version's
  color mask where that mask is "other", stages 1 to 10 run on it, and a box that is on no box of the version is
  added (the add test every later step uses, ``overlap.blocked``). No box of the version is moved or removed.
- ``"color"``: the new paint goes into the color step's mask before anything else runs (for comparison).

The picture read is always the photo itself (under picture correction too). No pixel is changed, nothing is learned
from the frame being looked at beyond the one light reading, and nothing is carried from one frame to the next.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from functools import lru_cache

import cv2
import numpy as np

from . import detector as det, geometry as geo, lightcolor as lc, pipeline as pl
from .io import BLUE, OTHER

OFFSET = 8.0                    # as contrast / bodytable: q = log((R + 8) / (B + 8))
SOURCE = "warm"                 # Barrel.source of a box the add-only pass added


@dataclass(frozen=True)
class WarmConfig:
    """Every number of the three pieces. All switches off = nothing happens."""
    light: bool = False         # piece 1: blue follows the light
    relative: bool = False      # piece 2: bluer than both sides, in lamp light
    patch: bool = True          # piece 3: the size guard on the new paint
    where: str = "pass"         # "pass": an add-only pass after the version's answer; "color": in the color step
    # the light reading
    rows: int = 50              # the rows above the horizon gate ...
    top_pct: float = 20.0       # ... their brightest 20 % (2026-11-26, the reading "above_gate20")
    all_pct: float = 5.0        # the whole picture's brightest 5 % (``lightcolor.TOP_SHARE``)
    # piece 1 (w0, h1, s1 are fitted on train, leaving one place out; ramp is fixed)
    w0: float = 0.12            # up to this reading the fixed limits stay
    ramp: float = 0.05          # the limits reach (h1, s1) at w0 + ramp
    h1: int = 80                # the low end of the blue hue range in full lamp light (fixed: 103)
    s1: int = 25                # the blue saturation floor in full lamp light (fixed: 113)
    # piece 2 (delta is fitted on train, leaving one place out)
    w_rel: float = 0.17         # the rule is on at this reading and above (= w0 + ramp: where piece 1 is fully on)
    delta: float = 0.8          # bluer than each side by this much in q
    q_max: float = 0.8          # the pixel itself does not read reddish (stage 11's ``orange_min``)
    inner: float = 0.15         # the pixel's neighbourhood: +- this x W
    gap: float = 0.75           # a side box starts this x W from the pixel (a quarter width off a barrel's own edge) ...
    side: float = 1.0           # ... and is this x W wide (``bodytable``'s side boxes)
    band: float = 0.25          # ... on the rows +- this x W
    # piece 3 (the numbers N10S1's patches use; "nodown" is left out: under a lamp the shaded lower body is the part that needs paint)
    k_w: float = 1.3
    k_h: float = 1.5
    link: int = 10
    fill: float = 0.4


def from_spec(d: dict | None) -> WarmConfig:
    return replace(WarmConfig(), **(d or {}))


# ---------------------------------------------------------------- the light

def light_reading(rgb: np.ndarray, cfg: WarmConfig = WarmConfig()) -> float:
    """How yellow the light is: the smaller of ``lightcolor.light_warmth`` above the horizon gate (the brightest
    ``top_pct`` % of rows 0 to ``rows``) and over the whole picture (its brightest ``all_pct`` %). About 0 in daylight
    and white ceiling light, 0.05 under the cool lamp, 0.12 to 0.22 under the mid lamp, 0.17 to 0.34 under the warm one."""
    x = np.asarray(rgb)
    return float(min(lc.light_warmth(x[: cfg.rows], cfg.top_pct), lc.light_warmth(x, cfg.all_pct)))


def blue_limits(w: float, cfg: WarmConfig, hue_lo: float, s_floor: float) -> tuple[int, int]:
    """(low end of the blue hue range, blue saturation floor) at light reading ``w``: the model's own numbers up to
    ``w0``, (h1, s1) from ``w0 + ramp``, a straight line between, rounded to whole numbers. Never above the model's."""
    t = float(np.clip((w - cfg.w0) / cfg.ramp, 0.0, 1.0)) if cfg.ramp > 0 else float(w >= cfg.w0)
    h = int(round(hue_lo - t * (hue_lo - cfg.h1)))
    s = int(round(s_floor - t * (s_floor - cfg.s1)))
    return min(h, int(hue_lo)), min(s, int(s_floor))


def light_blue(frame: pl.Frame, model: pl.Model, w: float, cfg: WarmConfig) -> np.ndarray | None:
    """Piece 1: the pixels inside the blue range with its two limits moved by the light (None when nothing moved).
    The same gates as the color step: below the horizon gate, brightness at least ``v_min``."""
    box = model.boxes[BLUE]
    h0, s0 = float(box.lo[0]), float(box.lo[1])
    hlo, sfl = blue_limits(w, cfg, h0, s0)
    if hlo >= h0 and sfl >= s0:
        return None
    hs = frame.hs(pl.HUE_SHIFT[BLUE])
    keep = pl._fixed_keep(frame, model.cfg)
    return keep & (hs[..., 0] >= hlo) & (hs[..., 0] <= box.hi[0]) & (hs[..., 1] >= sfl) & (hs[..., 1] <= box.hi[1])


# ---------------------------------------------------------------- bluer than both sides

@lru_cache(maxsize=8)
def width_at_rows(cam: geo.CameraModel, h: int) -> np.ndarray:
    """Per row: the width in px of a barrel whose stripe centre is at that row (held at the farthest barrel's width
    above the rows a barrel can stand at, and at the nearest one's below)."""
    d = np.arange(34.0, 900.0, 0.5)
    rows = [cam.barrel_rows(float(x)) for x in d]
    sc = np.array([r.stripe_center for r in rows])
    wd = np.array([r.width_px for r in rows])
    o = np.argsort(sc)
    return np.interp(np.arange(h), sc[o], wd[o])


def q_of(rgb: np.ndarray) -> np.ndarray:
    x = np.asarray(rgb).astype(np.float32)
    return np.log((x[..., 0] + OFFSET) / (x[..., 2] + OFFSET))


def _box_mean(I: np.ndarray, y0, y1, x0, x1) -> np.ndarray:
    """Mean over [y0, y1) x [x0, x1) (index arrays, already clipped) from the integral image I (h + 1, w + 1)."""
    return (I[y1, x1] - I[y0, x1] - I[y1, x0] + I[y0, x0]) / np.maximum((y1 - y0) * (x1 - x0), 1)


def sandwich(q: np.ndarray, W: np.ndarray, cfg: WarmConfig = WarmConfig()) -> tuple[np.ndarray, np.ndarray]:
    """(rel_or, rel_bl) per pixel. The mean q of the pixel's neighbourhood (+- ``inner`` x W) minus the mean q of the
    box ``side`` x W wide that starts ``gap`` x W to its left, and the same to its right, on the rows +- ``band`` x W
    (W: the barrel width at the pixel's row). rel_or = the smaller of the two differences (redder than BOTH sides);
    rel_bl = the smaller of the two with the sign turned (bluer than both). Where the frame cuts one of the side boxes
    to under half there is no answer (both are 0): the rule needs both sides, so it says nothing within about 1.75
    barrel-widths of the picture's left and right edge."""
    h, w = q.shape
    I = np.zeros((h + 1, w + 1), np.float64)
    I[1:, 1:] = q.astype(np.float64).cumsum(0).cumsum(1)
    yy, xx = np.mgrid[0:h, 0:w]
    Wc = np.asarray(W, np.float64)[:, None]
    a = np.maximum(1, np.round(cfg.inner * Wc)).astype(int)
    r = np.maximum(1, np.round(cfg.band * Wc)).astype(int)
    qc = _box_mean(I, np.clip(yy - a, 0, h), np.clip(yy + a + 1, 0, h), np.clip(xx - a, 0, w), np.clip(xx + a + 1, 0, w))
    y0, y1 = np.clip(yy - r, 0, h), np.clip(yy + r + 1, 0, h)
    g, s = np.round(cfg.gap * Wc).astype(int), np.maximum(2, np.round(cfg.side * Wc)).astype(int)
    both = np.ones((h, w), bool)
    ds = []
    for left in (True, False):
        xa = xx - g - s if left else xx + g
        x0, x1 = np.clip(xa, 0, w), np.clip(xa + s, 0, w)
        both &= (x1 - x0) >= 0.5 * s
        ds.append(qc - _box_mean(I, y0, y1, x0, x1))
    rel_or = np.where(both, np.minimum(ds[0], ds[1]), 0.0)
    rel_bl = np.where(both, np.minimum(-ds[0], -ds[1]), 0.0)
    return rel_or.astype(np.float32), rel_bl.astype(np.float32)


def relative_blue(frame: pl.Frame, model: pl.Model, w: float, cfg: WarmConfig, cam: geo.CameraModel) -> np.ndarray | None:
    """Piece 2: the pixels bluer than both sides (None when the light reads under ``w_rel``)."""
    if w < cfg.w_rel:
        return None
    q = q_of(frame.rgb)
    _, rel_bl = sandwich(q, width_at_rows(cam, frame.shape[0]), cfg)
    return pl._fixed_keep(frame, model.cfg) & (rel_bl >= cfg.delta) & (q < cfg.q_max)


# ---------------------------------------------------------------- the size guard

def fits_barrel(core: np.ndarray, ext: np.ndarray, cam: geo.CameraModel, cfg: WarmConfig = WarmConfig()) -> np.ndarray:
    """Piece 3: the pixels of ``ext`` (new paint) that are kept. ``core`` (the blue the version already has) and
    ``ext`` are joined into patches (8 neighbours; patches within ``link`` px are one). A patch keeps its new paint
    when it is at most ``k_w`` x one barrel's width wide and ``k_h`` x that width tall for its row
    (``detector.expected_width_px``) and its pixels fill at least ``fill`` of its box."""
    core, ext = np.asarray(core, bool), np.asarray(ext, bool) & ~np.asarray(core, bool)
    out = np.zeros(ext.shape, bool)
    if not ext.any():
        return out
    H = ext.shape[0]
    union = (core | ext).astype(np.uint8)
    if cfg.link:
        k = 2 * int(cfg.link) + 1
        n, lab = cv2.connectedComponents(cv2.dilate(union, np.ones((k, k), np.uint8)), connectivity=8)
        lab = np.where(union > 0, lab, 0)
    else:
        n, lab = cv2.connectedComponents(union, connectivity=8)
    ys, xs = np.nonzero(lab)
    ids = lab[ys, xs]
    cnt = np.bincount(ids, minlength=n)
    x0 = np.full(n, 1 << 30); y0 = np.full(n, 1 << 30); x1 = np.full(n, -1); y1 = np.full(n, -1)
    np.minimum.at(x0, ids, xs); np.minimum.at(y0, ids, ys); np.maximum.at(x1, ids, xs); np.maximum.at(y1, ids, ys)
    good = np.zeros(n, bool)
    for i in np.unique(lab[ext]):
        if i == 0:
            continue
        w, h = int(x1[i] - x0[i] + 1), int(y1[i] - y0[i] + 1)
        W = det.expected_width_px((int(x0[i]), int(y0[i]), int(x0[i]) + w, int(y0[i]) + h), cam, H)
        if not (np.isfinite(W) and w <= cfg.k_w * W and h <= cfg.k_h * W):
            continue                                # bigger than a barrel, or reaching above the horizon (no width there)
        if cfg.fill and cnt[i] < cfg.fill * w * h:
            continue                                # a barrel is a solid patch: its pixels fill its box
        good[i] = True
    return ext & good[lab]


# ---------------------------------------------------------------- the paint, and the two ways it is used

def extra_blue(frame: pl.Frame, mask: np.ndarray, cfg: WarmConfig, cam: geo.CameraModel | None = None, model: pl.Model | None = None,
               info: dict | None = None) -> np.ndarray:
    """The new blue paint for this photo (H x W true / false), only where ``mask`` (a class mask) is "other".
    ``info``: pass a dict to get the light reading ``w``, the moved limits, and the pixels before and after the guard."""
    model = model if model is not None else pl.default_model()
    cam = cam if cam is not None else geo.AIM_4A8B6118_BOXFIT
    mask = np.asarray(mask)
    ext = np.zeros(mask.shape, bool)
    if not (cfg.light or cfg.relative):
        return ext
    w = light_reading(frame.rgb, cfg)
    if info is not None:
        box = model.boxes[BLUE]
        info.update(w=w, limits=blue_limits(w, cfg, float(box.lo[0]), float(box.lo[1])) if cfg.light else None)
    if cfg.light:
        m = light_blue(frame, model, w, cfg)
        if m is not None:
            ext |= m
    if cfg.relative:
        m = relative_blue(frame, model, w, cfg, cam)
        if m is not None:
            ext |= m
    ext &= mask == OTHER
    if info is not None:
        info["raw"] = int(ext.sum())
    if cfg.patch and ext.any():
        ext = fits_barrel(mask == BLUE, ext, cam, cfg)
    if info is not None:
        info["kept"] = int(ext.sum())
    return ext


def paint(frame: pl.Frame, mask: np.ndarray, cfg: WarmConfig, cam=None, model=None, info: dict | None = None) -> np.ndarray:
    """``mask`` with the new blue paint (a copy; ``mask`` itself when there is none): ``where = "color"``."""
    ext = extra_blue(frame, mask, cfg, cam, model, info)
    if not ext.any():
        return mask
    out = np.asarray(mask).copy()
    out[ext] = BLUE
    return out


def add_pass(frame: pl.Frame, mask: np.ndarray, boxes: list, cfg: WarmConfig, cam=None, det_cfg=None, model=None,
             info: dict | None = None) -> list:
    """``where = "pass"``: ``boxes`` (a version's answer) plus the barrels the new paint brings; never moves or removes
    one. The new paint goes into ``mask`` (the version's color mask) where it is "other"; stages 1 to 10 run on it; a
    box that is on no box of ``boxes`` (``overlap.blocked``, the add test of every later step) is added, source "warm"."""
    from . import overlap as ov
    cam = cam if cam is not None else geo.AIM_4A8B6118_BOXFIT
    det_cfg = det_cfg if det_cfg is not None else det.DetConfig()
    painted = paint(frame, mask, cfg, cam, model, info)
    if painted is mask:
        return list(boxes)
    new: list = []
    for b in det.detect(painted, det_cfg, cam):
        if not ov.blocked(b, list(boxes) + new, det_cfg, cam, "warm"):
            new.append(replace(b, source=SOURCE))
    if info is not None:
        info["added"] = len(new)
    return sorted(list(boxes) + new, key=lambda b: b.bbox[0]) if new else list(boxes)
