"""Stage 12, "colors from this frame": a round after stage 11 that paints with the colors of the barrels already found.

EXPERIMENT ONLY (branch ``wip/exp-stage12``, plan ``experiments/2026-12-02_stage12/PREREG.md``). Nothing that runs by
default calls this module.

Why. Stages 1-10 need both of a barrel's colors in the class mask; stage 11 paints a barrel only when it sees its stripe
by contrast. A close-up (stripe below the frame), a frame-cut barrel, a hidden one or one whose stripe the lamp turned
brown stays missed even when a barrel of the same colors, under the same light, was found elsewhere in the same frame.
That found barrel shows what orange and blue look like in THIS photo.

The steps, for one frame (``run``):

1. ``base``: today's path, step by step, keeping the masks: the fixed colors (``mask0``), stages 1-10, stage 11
   (``contrast.contrast_mask``, then stages 1-10 again; boxes only added). ``painted`` is the final class mask: the
   fixed colors plus what stage 11 painted. The boxes are exactly ``pipeline.detect_frame``'s.
2. ``references``: per color, the median feature (``contrast.features``: log R/G, log B/G, 0.5 x log brightness) of
   the usable pixels of that color in ``painted`` inside any found box. A color needs ``min_ref_px`` of them.
   ``d`` = the distance between the two references (one reference only: between it and the table, see below).
3. ``background``: the frame cut into a grid of cells under the horizon gate; each cell's median feature over its
   usable OTHER pixels outside the found boxes. A cell nearer than ``distinct`` x d to a reference is not a
   background color (it is a barrel, or a table of barrel color). The table = the median of all those pixels.
4. ``paint``: an OTHER, usable pixel under the gate and outside every found box (grown by ``box_grow``) becomes color c
   when c's reference is the nearest of all references (both colors, every background cell) and nearer than
   ``match`` x d. A color whose new paint covers more than ``flood_max`` of the pixels under the gate is not painted
   at all (the table took the color). ``region`` says where paint may go (``all``, ``near`` found boxes, pieces
   touching the frame ``edge``).
5. ``add``: stages 1-10 run again on the painted mask (so close-ups, caps, half stripes and frame-cut rules all
   apply); a box is ADDED when it is on none of the existing boxes and holds at least ``min_new_px`` newly painted
   pixels. A found box is never moved or removed.

The ``hs`` variant replaces 3-4 by the selfcal idea (``wip/exp-selfcal``, ``selfcal.frame_ranges``): each color's fixed
hue sector and saturation floor are widened to hold what the found barrels show, and the color step is run again with
the widened ranges; only pixels OTHER in ``painted`` and outside the found boxes take the new colors.

No pixel is changed, nothing is learned, nothing is carried from one frame to the next.
"""
from __future__ import annotations

import dataclasses
import math
from dataclasses import dataclass, field, replace

import cv2
import numpy as np

from . import contrast as cn
from . import counting as ct
from . import detector as det
from . import geometry as geo
from . import overlap as ov
from . import pipeline as pl
from .io import BLUE, ORANGE, OTHER

SOURCE = "stage12"
CLASSES = (ORANGE, BLUE)


@dataclass(frozen=True)
class Stage12Config:
    """Every number of stage 12 (PREREG.md lists each with its reason)."""
    method: str = "feat"            # "feat": nearest reference in feature space; "hs": widened hue/saturation ranges
    region: str = "all"             # "all" | "near" | "edge"
    # usable pixels and the gate (contrast's numbers, the color step's gate)
    v_min: int = 25
    clip: int = 250
    top_row: int = 50
    feat_offset: float = 8.0
    bright: float = 0.5
    # references
    min_ref_px: int = 40            # a color's reference needs this many of its pixels inside found boxes
    # background
    grid: tuple[int, int] = (8, 4)  # columns x rows of background cells under the gate
    min_cell_px: int = 50           # a cell counts when it has this many usable OTHER pixels
    distinct: float = 0.35          # a cell nearer than this x d to a reference is not a background color (contrast's)
    # the paint
    match: float = 0.5              # paint when the reference is the nearest and nearer than this x d
    box_grow: float = 0.1           # no paint inside a found box grown by this share of its width / height
    flood_max: float = 0.03         # a color painting more than this share of the pixels under the gate is dropped (selfcal's)
    near_w: float = 1.0             # region "near": within this many box widths left / right of a found box ...
    near_h: tuple[float, float] = (0.5, 0.25)   # ... and from this share of its height above its top to this below its bottom
    # the boxes it adds
    min_new_px: int = 20            # an added box holds at least this many pixels stage 12 painted
    # round 2 guards (PREREG addendum 2026-12-02; all off = round 1)
    g_extent: bool = False          # G1: an added box passes the extent and size checks below
    extent: float = 0.15            # G1: just above the top / below the bottom is NOT within this x d of the box's color (stage 11's)
    size_ratio: tuple[float, float] = (0.7, 1.3)   # G1: seen width / the width its bottom row predicts (frame-cut sides exempt)
    g_table: bool = False           # G2: paint only rows a barrel at least min_width_px wide can reach, and ...
    min_width_px: float = 16.0      # G2: (DetConfig.min_width_px; the top row of that barrel is the floor)
    stripe_px: int = 10             # G2: ... an added box holds this many pixels of the other color in its middle rows
    stripe_rows: tuple[float, float] = (0.3, 0.7)  # G2: the middle rows, as shares of the box height
    g_trust: bool = False           # G3: both colors referenced, each from at least trust_px pixels; no one-color fallback
    trust_px: int = 150
    # hs variant (selfcal's frame_ranges numbers)
    hs_pct: tuple[float, float] = (5.0, 95.0)
    hue_margin: float = 3.0
    s_margin: float = 20.0
    hue_move_max: float = 10.0
    s_floor_min: float = 60.0


@dataclass
class Base:
    mask0: np.ndarray
    painted: np.ndarray
    boxes: list
    boxes10: list


def base(frame: pl.Frame, model: pl.Model | None = None, cam=None, det_cfg=None) -> Base:
    """Today's ``pipeline.detect_frame``, step by step, keeping the final painted mask (the same boxes)."""
    model = model if model is not None else pl.default_model()
    cam = cam if cam is not None else geo.AIM_4A8B6118_BOXFIT
    det_cfg = det_cfg if det_cfg is not None else det.DetConfig()
    mask0 = pl.segment(frame, model)[0]
    boxes10 = det.detect(mask0, det_cfg, cam)
    painted, cands = cn.contrast_mask(frame.rgb, mask0, cam, cn.ContrastConfig(), skip_boxes=tuple(b.bbox for b in boxes10),
                                      found=tuple(boxes10), overlap=float(getattr(det_cfg, "x_overlap", 0.0) or 0.0))
    if not any(c.info.get("painted") for c in cands):
        return Base(mask0, mask0, list(boxes10), list(boxes10))
    new = det.detect(painted, det_cfg, cam)
    out = list(boxes10) + [replace(b, source=cn.SOURCE) for b in new if not ov.blocked(b, boxes10, det_cfg, cam, "stage11")]
    return Base(mask0, painted, sorted(out, key=lambda b: b.bbox[0]), list(boxes10))


def _clip(x0, y0, x1, y1, h, w):
    xa, xb, ya, yb = max(0, int(math.floor(x0))), min(w, int(math.ceil(x1))), max(0, int(math.floor(y0))), min(h, int(math.ceil(y1)))
    return (xa, ya, xb, yb) if xb > xa and yb > ya else None


def box_mask(boxes, shape, grow: float = 0.0) -> np.ndarray:
    h, w = shape
    m = np.zeros(shape, bool)
    for b in boxes:
        x0, y0, x1, y1 = b.bbox if hasattr(b, "bbox") else b
        gx, gy = grow * (x1 - x0), grow * (y1 - y0)
        r = _clip(x0 - gx, y0 - gy, x1 + gx, y1 + gy, h, w)
        if r is not None:
            m[r[1]:r[3], r[0]:r[2]] = True
    return m


def near_mask(boxes, shape, cfg: Stage12Config) -> np.ndarray:
    h, w = shape
    m = np.zeros(shape, bool)
    for b in boxes:
        x0, y0, x1, y1 = b.bbox
        bw, bh = x1 - x0, y1 - y0
        r = _clip(x0 - cfg.near_w * bw, y0 - cfg.near_h[0] * bh, x1 + cfg.near_w * bw, y1 + cfg.near_h[1] * bh, h, w)
        if r is not None:
            m[r[1]:r[3], r[0]:r[2]] = True
    return m


@dataclass
class Result:
    boxes: list                     # the answer: base boxes plus the ones stage 12 added
    base: Base
    mask: np.ndarray | None = None  # the mask stages 1-10 re-ran on (None: stage 12 painted nothing)
    new_paint: np.ndarray | None = None
    added: list = field(default_factory=list)
    info: dict = field(default_factory=dict)


def _feat_at(rgb: np.ndarray, sel: np.ndarray, cfg: "Stage12Config") -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(rows, cols, features) of the pixels in ``sel``: ``contrast.features`` computed on those pixels only."""
    ys, xs = np.nonzero(sel)
    x = np.asarray(rgb)[ys, xs].astype(np.float32) + cfg.feat_offset
    r, g, b = x[:, 0], x[:, 1], x[:, 2]
    f = np.stack([np.log(r / g), np.log(b / g), cfg.bright * np.log((r + g + b) / 3.0)], -1)
    return ys, xs, f


def references(rgb, painted, good, boxes, cfg: Stage12Config) -> dict[int, np.ndarray]:
    """Per color, the median feature of the usable pixels of that color in the final mask inside any found box."""
    inbox = box_mask(boxes, painted.shape)
    refs = {}
    for c in CLASSES:
        sel = inbox & good & (painted == c)
        if int(sel.sum()) >= cfg.min_ref_px:
            refs[c] = np.median(_feat_at(rgb, sel, cfg)[2], axis=0)
    return refs


def background(ys, xs, f, shape, refs, d, cfg: Stage12Config) -> tuple[list[np.ndarray], np.ndarray | None]:
    """The distinct background colors (one per grid cell under the gate) and the table's median, from the free
    pixels (``ys``, ``xs``, features ``f``). With ``d`` None every cell is kept (the distinct test needs d)."""
    h, w = shape
    nx, ny = cfg.grid
    top = cfg.top_row
    cx = np.minimum(nx - 1, (xs * nx) // w)
    cy = np.clip(((ys - top) * ny) // max(1, h - top), 0, ny - 1)
    cid = cy * nx + cx
    order = np.argsort(cid, kind="stable")
    bounds = np.searchsorted(cid[order], np.arange(nx * ny + 1))
    out = []
    for k in range(nx * ny):
        idx = order[bounds[k]:bounds[k + 1]]
        if len(idx) < cfg.min_cell_px:
            continue
        m = np.median(f[idx], axis=0)
        if d is None or all(np.linalg.norm(m - r) >= cfg.distinct * d for r in refs.values()):
            out.append(m)
    table = np.median(f, axis=0) if len(f) >= cfg.min_cell_px else None
    return out, table


def _edge_keep(paint_c: np.ndarray, cls_px: np.ndarray) -> np.ndarray:
    """New paint in 8-connected pieces (new paint plus that color's existing pixels) that touch the frame's left, right
    or bottom edge."""
    piece = (paint_c | cls_px).astype(np.uint8)
    n, lab = cv2.connectedComponents(piece, connectivity=8)
    if n <= 1:
        return np.zeros_like(paint_c)
    edge = set(np.unique(lab[:, 0])) | set(np.unique(lab[:, -1])) | set(np.unique(lab[-1, :]))
    edge.discard(0)
    if not edge:
        return np.zeros_like(paint_c)
    return paint_c & np.isin(lab, list(edge))


def _dist(f: np.ndarray, r: np.ndarray) -> np.ndarray:
    q = f - r.astype(np.float32)
    return np.sqrt((q * q).sum(-1))


def paint_feat(frame: pl.Frame, b: Base, cfg: Stage12Config, info: dict) -> np.ndarray | None:
    """Per pixel, the color stage 12 paints (OTHER = none), or None when there is no reference."""
    shape = b.painted.shape
    v = np.asarray(frame.rgb).max(-1)
    good = (v >= cfg.v_min) & (v < cfg.clip)
    refs = references(frame.rgb, b.painted, good, b.boxes, cfg)
    info["refs"] = sorted(int(c) for c in refs)
    if not refs:
        return None
    if cfg.g_trust:
        inbox = box_mask(b.boxes, shape)
        if len(refs) < 2 or any(int((inbox & good & (b.painted == c)).sum()) < cfg.trust_px for c in CLASSES):
            info["trust"] = False
            return None
    info["_refs"] = refs
    blocked = box_mask(b.boxes, shape, cfg.box_grow)
    under = np.zeros(shape, bool)
    under[cfg.top_row:] = True
    if cfg.g_table:
        under[:max(cfg.top_row, int(math.floor(table_floor(cfg.min_width_px))))] = False
    free = under & good & (b.painted == OTHER) & ~blocked
    ys, xs, f = _feat_at(frame.rgb, free, cfg)
    d = float(np.linalg.norm(refs[ORANGE] - refs[BLUE])) if len(refs) == 2 else None
    bgs, table = background(ys, xs, f, shape, refs, d, cfg)
    if d is None:
        if table is None:
            return None
        d = float(np.linalg.norm(next(iter(refs.values())) - table))
        bgs = [m for m in bgs if all(np.linalg.norm(m - r) >= cfg.distinct * d for r in refs.values())]
    info["d"] = round(d, 3)
    info["_d"] = d
    info["n_bg"] = len(bgs)
    if d <= 0:
        return None
    if table is not None and all(np.linalg.norm(table - r) >= cfg.distinct * d for r in refs.values()):
        bgs = bgs + [table]
    info["_bgs"] = bgs                          # for an experiment's filter_paint (2026-12-20_m3_stage12_noise); not read here
    keys = list(refs)
    dref = np.stack([_dist(f, refs[c]) for c in keys], 0)
    cand = dref.min(0) < cfg.match * d          # only these can be painted: the nearest-of-all test runs on them alone
    ys, xs, f, dref = ys[cand], xs[cand], f[cand], dref[:, cand]
    dbg = np.stack([_dist(f, r) for r in bgs], 0).min(0) if bgs else np.full(len(f), np.inf, np.float32)
    kmin = dref.argmin(0)
    win = dref.min(0) < dbg                     # a color reference is the nearest of all references
    out = np.zeros(shape, np.uint8)
    n_under = int(under.sum())
    flood = {}
    for k, c in enumerate(keys):
        hit = win & (kmin == k) & (dref[k] < cfg.match * d)
        pc = np.zeros(shape, bool)
        pc[ys[hit], xs[hit]] = True
        flood[int(c)] = round(float(pc.sum()) / max(1, n_under), 4)
        if flood[int(c)] > cfg.flood_max:
            continue
        out[pc] = c
    info["flood"] = flood
    return out


def paint_hs(frame: pl.Frame, b: Base, model: pl.Model, cfg: Stage12Config, info: dict) -> np.ndarray | None:
    """The hs variant: widen each color's fixed range to hold the found barrels' pixels of that color (selfcal's
    frame_ranges, one reading per color), and paint what the widened ranges add."""
    from . import boxfit as bf
    shape = b.painted.shape
    inbox = box_mask(b.boxes, shape)
    newb = dict(model.boxes)
    moved = []
    for c in CLASSES:
        sel = inbox & (b.painted == c) & (frame.val >= cfg.v_min)
        if int(sel.sum()) < cfg.min_ref_px:
            continue
        shift = pl.HUE_SHIFT[c]
        hs = frame.hs(shift)
        hue = hs[..., 0][sel] - shift
        sat = hs[..., 1][sel]
        col = sat >= cfg.s_floor_min
        if int(col.sum()) < cfg.min_ref_px:
            continue
        lo_p, hi_p = np.percentile(hue[col], cfg.hs_pct)
        s_p = float(np.percentile(sat, cfg.hs_pct[0]))
        fx = model.boxes[c]
        f_lo, f_hi, f_s = fx.lo[0] - shift, fx.hi[0] - shift, fx.lo[1]
        lo = max(f_lo - cfg.hue_move_max, min(f_lo, lo_p - cfg.hue_margin))
        hi = min(f_hi + cfg.hue_move_max, max(f_hi, hi_p + cfg.hue_margin))
        s = max(min(cfg.s_floor_min, f_s), min(f_s, s_p - cfg.s_margin))
        lo, hi, s = float(math.floor(lo)), float(math.ceil(hi)), float(math.floor(s))
        if (lo, hi, s) != (f_lo, f_hi, f_s):
            newb[c] = bf.Box((lo + shift, s), (hi + shift, fx.hi[1]))
            moved.append(int(c))
    info["moved"] = moved
    if not moved:
        return None
    m2 = pl.segment(frame, dataclasses.replace(model, boxes=newb))[0]
    v = np.asarray(frame.rgb).max(-1)
    blocked = box_mask(b.boxes, shape, cfg.box_grow)
    under = np.zeros(shape, bool)
    under[cfg.top_row:] = True
    free = under & (b.painted == OTHER) & ~blocked & (v >= cfg.v_min)
    out = np.zeros(shape, np.uint8)
    n_under = int(under.sum())
    flood = {}
    for c in CLASSES:
        pc = free & (m2 == c)
        flood[int(c)] = round(float(pc.sum()) / max(1, n_under), 4)
        if flood[int(c)] <= cfg.flood_max:
            out[pc] = c
    info["flood"] = flood
    return out


def table_floor(min_width_px: float, cam=None) -> float:
    """G2: the top row of the farthest barrel at least ``min_width_px`` wide (row 90 for the 4A8B camera)."""
    cam = cam if cam is not None else geo.AIM_4A8B6118_BOXFIT
    return cam.barrel_rows(cam.d_axis_from_bottom_row(cam.bottom_row_from_width(min_width_px))).top


def guard(nb, frame: pl.Frame, mask: np.ndarray, cfg: Stage12Config, cam, info: dict) -> str:
    """Round 2: why an added box is refused ('' = kept)."""
    h, w = mask.shape
    x0, y0, x1, y1 = nb.bbox
    bh, bw = y1 - y0, x1 - x0
    if cfg.g_table:
        a, z = int(round(y0 + cfg.stripe_rows[0] * bh)), int(round(y0 + cfg.stripe_rows[1] * bh))
        other = BLUE if nb.color == ORANGE else ORANGE
        if int((mask[max(0, a):min(h, z), max(0, x0):min(w, x1)] == other).sum()) < cfg.stripe_px:
            return "no_stripe"
    if cfg.g_extent:
        if y1 >= h - 1:
            return "bottom_cut"
        if x0 > 0 and x1 < w - 1:
            want = cam.expected_barrel_width_px(bottom_row=float(y1))
            if not (cfg.size_ratio[0] <= bw / max(want, 1e-6) <= cfg.size_ratio[1]):
                return "size"
        refs, d = info.get("_refs"), info.get("_d")
        if refs is not None and d and nb.color in refs:
            v = np.asarray(frame.rgb).max(-1)
            good = (v >= cfg.v_min) & (v < cfg.clip)
            band = max(2.0, 0.15 * bh)
            cx0, cx1 = x0 + 0.2 * bw, x1 - 0.2 * bw
            for name, (ra, rb) in (("extent_top", (y0 - 0.1 * bh - band, y0 - 0.1 * bh)), ("extent_bottom", (y1 + 0.1 * bh, y1 + 0.1 * bh + band))):
                r = _clip(cx0, ra, cx1, rb, h, w)
                if r is None:
                    continue
                sel = np.zeros((h, w), bool)
                sel[r[1]:r[3], r[0]:r[2]] = good[r[1]:r[3], r[0]:r[2]]
                if int(sel.sum()) < 4:
                    continue
                m = np.median(_feat_at(frame.rgb, sel, cfg)[2], axis=0)
                if np.linalg.norm(m - refs[nb.color]) < cfg.extent * d:
                    return name
    return ""


class Stage12:
    """Today's path plus stage 12. ``detect_frame(stem, frame)`` is the judge's interface."""

    def __init__(self, cfg: Stage12Config = Stage12Config(), model: pl.Model | None = None, cam=None, det_cfg=None):
        self.cfg = cfg
        self.model = model if model is not None else pl.default_model()
        self.cam = cam if cam is not None else geo.AIM_4A8B6118_BOXFIT
        self.det_cfg = det_cfg if det_cfg is not None else det.DetConfig()

    def run(self, frame: pl.Frame, b: Base | None = None) -> Result:
        cfg = self.cfg
        b = b if b is not None else base(frame, self.model, self.cam, self.det_cfg)
        info: dict = {}
        res = Result(list(b.boxes), b, info=info)
        if not b.boxes:
            return res
        if cfg.method == "feat":
            paint = paint_feat(frame, b, cfg, info)
        elif cfg.method == "hs":
            paint = paint_hs(frame, b, self.model, cfg, info)
        else:
            raise ValueError(f"method must be 'feat' or 'hs', got {cfg.method!r}")
        if paint is None:
            return res
        self.paint_info = info                     # for an experiment's filter_paint: this frame's references and d (2026-12-20_m3_stage12_noise)
        paint = self.filter_paint(paint)
        if cfg.region == "near":
            paint[~near_mask(b.boxes, paint.shape, cfg)] = OTHER
        elif cfg.region == "edge":
            for c in CLASSES:
                pc = paint == c
                keep = _edge_keep(pc, (b.painted == c) & ~box_mask(b.boxes, paint.shape, cfg.box_grow))
                paint[pc & ~keep] = OTHER
        elif cfg.region != "all":
            raise ValueError(f"region must be all, near or edge, got {cfg.region!r}")
        newp = paint != OTHER
        info["painted"] = int(newp.sum())
        if not newp.any():
            return res
        mask = b.painted.copy()
        mask[newp] = paint[newp]
        res.mask, res.new_paint = mask, newp
        second = det.detect(mask, self.det_cfg, self.cam)
        h, w = mask.shape
        for nb in second:
            if ov.blocked(nb, b.boxes, self.det_cfg, self.cam, "stage12"):
                continue
            r = _clip(*nb.bbox, h, w)
            if r is None or int(newp[r[1]:r[3], r[0]:r[2]].sum()) < cfg.min_new_px:
                continue
            why = guard(nb, frame, mask, cfg, self.cam, info)
            if why and any(hb[0] <= (nb.bbox[0] + nb.bbox[2]) / 2 < hb[2] and hb[1] <= (nb.bbox[1] + nb.bbox[3]) / 2 < hb[3]
                           for hb in getattr(self, "hints", ())):
                why = ""                              # EXPERIMENT (flicker, 2026-12-04), live only: a barrel the view showed last frame
            if why:
                info.setdefault("refused", []).append((nb.bbox, why))
                continue
            res.added.append(replace(nb, source=SOURCE))
        res.boxes = sorted(list(b.boxes) + res.added, key=lambda x: x.bbox[0])
        return res

    def filter_paint(self, paint: np.ndarray) -> np.ndarray:
        """The paint before the region rule (per pixel the color stage 12 paints, OTHER = none). Unchanged here; an
        experiment's subclass may take paint away (experiments/2026-12-10_c1s_strays/persist.py)."""
        return paint

    def detect_frame(self, stem: str, frame: pl.Frame) -> list:
        return self.run(frame).boxes
