"""Stage 12 paints only solid clumps (experiment 2026-12-12_lb_specks, logic item L-b; plan PREREG.md). EXPERIMENT ONLY:
reached through ``"s12_solid"`` in a version spec (``arms.make``); nothing that runs by default imports this.

Stage 12 decides pixel by pixel. On wood grain and dark furniture it paints specks, a different set in every noisy
frame; stages 1-10 close the specks (3 x 3) into blobs and sometimes draw a barrel-sized box on them. A barrel stage 12
paints is a solid region. So, before stages 1-10 read stage 12's paint:

- the paint is cut into CLUMPS: pixels stage 12 paints (either color) that touch, diagonals included;
- per clump, the CORE: the side of the largest square that is painted in full. A speck cloud has a core of 1 to 3
  pixels however wide the cloud is; a painted barrel face has a core of about its stripe's height or more;
- a clump is kept only when its core is at least ``core`` x the stripe height of the SMALLEST barrel that could hold
  it (the barrel standing with its base at the clump's bottom row: ``geometry.barrel_rows``), and at least ``min_core``
  pixels. With ``of: "union"`` the square may also use the paint that was there before stage 12 (the fixed colors,
  stage 11), so a stripe stage 12 paints into a body the fixed colors already painted counts as part of that body.

A clump that fails loses its paint; nothing else changes (the hook ``Stage12.filter_paint``). An empty rule keeps every
clump: the boxes are then exactly the version's (``clumps.py`` measures with it).

``clump_table`` is also what the measuring step uses (``RECORD``).
"""
from __future__ import annotations

import functools
import math

import cv2
import numpy as np

from barrels import stage12 as s12
from barrels.io import BLUE, ORANGE, OTHER

RECORD: list | None = None      # measuring only (clumps.py, whatif.py): gets one dict per Stage12.run
_K2 = np.ones((2, 2), np.uint8)


def barrel_at(cam, bottom_row: float) -> tuple[float, float, float]:
    """(width, height, stripe height) in pixels of a barrel whose base is at ``bottom_row``; zeros at or above the
    horizon (no barrel on the table can have its base there)."""
    d = cam.d_axis_from_bottom_row(float(bottom_row))
    if not math.isfinite(d) or d <= 0:
        return 0.0, 0.0, 0.0
    r = cam.barrel_rows(d)
    return r.width_px, r.bottom - r.top, r.stripe_bottom - r.stripe_top


def largest_barrel(cam, top_row: float) -> tuple[float, float]:
    """(width, height) of the LARGEST barrel that can hold a clump whose top row is ``top_row``: the barrel whose lid's
    far edge is at that row (a nearer barrel's lid would be lower). Zeros at or above the horizon: nothing standing
    on the table has its top there. Infinite when the row is so low that no bound follows."""
    try:
        br = cam.bottom_row_from_top_row(float(top_row))
    except ValueError:
        return math.inf, math.inf
    if not math.isfinite(br):
        return 0.0, 0.0
    return barrel_at(cam, br)[:2]


def stripe_of_width(cam, width_px: float) -> float:
    """The stripe height of a barrel ``width_px`` wide (16 px, the smallest barrel the detector accepts: 4.3 px)."""
    return barrel_at(cam, cam.bottom_row_from_width(float(width_px)))[2]


@functools.lru_cache(maxsize=8)
def _by_row(cam, h: int) -> tuple[np.ndarray, np.ndarray]:
    """(per bottom row 0..h: W, H, S of the smallest barrel; per top row 0..h: W, H of the largest barrel)."""
    return np.array([barrel_at(cam, y) for y in range(h + 1)]), np.array([largest_barrel(cam, y) for y in range(h + 1)])


def squares(mask: np.ndarray) -> np.ndarray:
    """Per pixel, the side of the largest square painted in full whose top-left corner is this pixel (0 where the
    pixel is not painted). A square never leaves the frame."""
    side = np.zeros(mask.shape, np.int32)
    cur = mask.astype(np.uint8)
    k = 0
    while cur.any():
        k += 1
        side[cur > 0] = k
        cur = cv2.erode(cur, _K2, anchor=(0, 0), borderType=cv2.BORDER_CONSTANT, borderValue=0)
    return side


def _hull_areas(lab: np.ndarray, n: int) -> np.ndarray:
    """Per clump, the area of the convex hull of its pixels (as unit squares, so never under its pixel count)."""
    out = np.zeros(n, np.float64)
    ys, xs = np.nonzero(lab)
    if not len(ys):
        return out
    l = lab[ys, xs]
    order = np.argsort(l, kind="stable")
    ys, xs, l = ys[order], xs[order], l[order]
    cut = np.flatnonzero(np.diff(l)) + 1
    for y, x, k in zip(np.split(ys, cut), np.split(xs, cut), l[np.r_[0, cut]]):
        if len(y) == 1:
            out[k] = 1.0
            continue
        pts = np.concatenate([np.stack([x + dx, y + dy], -1) for dx in (0, 1) for dy in (0, 1)]).astype(np.float32)
        out[k] = float(cv2.contourArea(cv2.convexHull(pts)))
    return out


def clump_table(paint: np.ndarray, old: np.ndarray, cam, hull: bool = False) -> tuple[np.ndarray, dict]:
    """``paint``: per pixel the color stage 12 paints (OTHER = none); ``old``: True where a color was painted before
    stage 12. Returns (labels, table): ``labels`` numbers the clumps of new paint from 1 (0 = no new paint); ``table``
    has one array per measure, indexed by label (index 0 is not a clump):

    ``area``; ``x0 y0 x1 y1`` (its box, end exclusive); ``n_orange``; ``core`` (largest full square of new paint);
    ``area_u``, ``core_u`` (the same for the clump together with the old paint it touches); ``W H S`` (width, height
    and stripe height of the smallest barrel that can hold it: base at ``y1``); ``hull`` (only when asked)."""
    new = paint != OTHER
    n, lab, stats, _ = cv2.connectedComponentsWithStats(new.astype(np.uint8), connectivity=8)
    t = {"area": stats[:, cv2.CC_STAT_AREA].astype(np.int64), "x0": stats[:, cv2.CC_STAT_LEFT].astype(np.int64),
         "y0": stats[:, cv2.CC_STAT_TOP].astype(np.int64)}
    t["x1"] = t["x0"] + stats[:, cv2.CC_STAT_WIDTH]
    t["y1"] = t["y0"] + stats[:, cv2.CC_STAT_HEIGHT]
    t["area"][0] = 0
    ln = lab[new]
    t["n_orange"] = np.bincount(lab[paint == ORANGE], minlength=n).astype(np.int64)
    core = np.zeros(n, np.int64)
    np.maximum.at(core, ln, squares(new)[new])
    t["core"] = core
    both = new | old
    nu, labu = cv2.connectedComponents(both.astype(np.uint8), connectivity=8)
    lb = labu[both]
    core_by_u = np.zeros(nu, np.int64)
    np.maximum.at(core_by_u, lb, squares(both)[both])
    area_by_u = np.bincount(lb, minlength=nu)
    of_u = np.zeros(n, np.int64)
    of_u[ln] = labu[new]                    # every pixel of a clump lies in the same joined piece
    t["core_u"], t["area_u"] = core_by_u[of_u], area_by_u[of_u].astype(np.int64)
    t["core_u"][0] = t["area_u"][0] = 0
    small, big = _by_row(cam, paint.shape[0])
    t["W"], t["H"], t["S"] = (small[t["y1"], k] for k in range(3))
    t["Wmax"], t["Hmax"] = (big[t["y0"], k] for k in range(2))
    if hull:
        t["hull"] = _hull_areas(lab, n)
    return lab, t


def kept(t: dict, rule: dict, cam) -> np.ndarray:
    """Per clump (by label; index 0 True): does it keep its paint? An empty rule keeps every clump.

    - ``core`` (x S), ``floor_w`` (a barrel width in px), ``min_core`` (px): the clump's core is at least ``core`` x the
      stripe height of the smallest barrel that can hold it, at least the stripe height of a barrel ``floor_w`` wide,
      and at least ``min_core``. ``of``: "new" (stage 12's paint alone) or "union" (with the paint already there).
    - ``fit`` = (kw, kh): the clump fits ONE barrel: no wider than kw x the width and no taller than kh x the height of
      the largest barrel that can hold it (so a clump whose top is at or above the horizon never fits)."""
    keep = np.ones(len(t["area"]), bool)
    if not rule:
        return keep
    if any(k in rule for k in ("core", "floor_w", "min_core")):
        core = t["core_u"] if rule.get("of", "new") == "union" else t["core"]
        floor = float(rule.get("min_core", 1))
        if rule.get("floor_w"):
            floor = max(floor, stripe_of_width(cam, rule["floor_w"]))
        keep &= core >= np.maximum(floor, float(rule.get("core", 0.0)) * t["S"]) - 1e-9
    if rule.get("fit"):
        kw, kh = rule["fit"]
        keep &= ((t["x1"] - t["x0"]) <= kw * t["Wmax"] + 1e-9) & ((t["y1"] - t["y0"]) <= kh * t["Hmax"] + 1e-9)
    keep[0] = True
    return keep


def table_near(frame, b, cfg, cam) -> dict:
    """Option 2 (the table reader of L-g, ``barrels.tablerow``): how near is the table's color to the barrel colors
    stage 12 reads from this frame? ``ratio[color]`` = the distance, in stage 12's own color space, between the
    table's median color (bottom rows, found boxes masked out) and that color's reference, as a share of ``d``, the
    distance between the two references. Empty when stage 12 has fewer than two references (its ``d`` is then
    measured against the table itself) or when the reader does not see enough clean table (``ok`` False)."""
    from barrels import tablerow
    rgb = np.asarray(frame.rgb)
    v = rgb.max(-1)
    refs = s12.references(rgb, b.painted, (v >= cfg.v_min) & (v < cfg.clip), b.boxes, cfg)
    out = {"refs": len(refs), "ok": False, "ratio": {}}
    if len(refs) < 2:
        return out
    tr = tablerow.read(rgb, b.boxes, cam)
    out["ok"] = bool(tr.ok)
    if not tr.ok:
        return out
    x = np.asarray(tr.rgb, np.float64) + cfg.feat_offset
    f = np.array([math.log(x[0] / x[1]), math.log(x[2] / x[1]), cfg.bright * math.log(float(x.sum()) / 3.0)])
    d = float(np.linalg.norm(refs[ORANGE] - refs[BLUE]))
    out["d"] = round(d, 4)
    if d > 0:
        out["ratio"] = {int(c): round(float(np.linalg.norm(f - r)) / d, 4) for c, r in refs.items()}
    return out


class Solid12(s12.Stage12):
    def __init__(self, cfg, model, cam, dcfg, *, rule: dict | None = None):
        super().__init__(cfg, model, cam, dcfg)
        self.rule = dict(rule or {})
        self._b = None
        self._seen = None

    def run(self, frame, b=None):
        b = b if b is not None else s12.base(frame, self.model, self.cam, self.det_cfg)
        self._b, self._seen = b, None
        if self.rule.get("table") is not None and b.boxes:
            # option 2: stage 12 is skipped in a frame whose table is of a barrel color (nearer than ``table`` x d)
            tn = table_near(frame, b, self.cfg, self.cam)
            if tn["ratio"] and min(tn["ratio"].values()) < float(self.rule["table"]):
                res = s12.Result(list(b.boxes), b, info={"table_skip": tn})
                if RECORD is not None:
                    RECORD.append({"frame": frame, "base": b, "res": res, "seen": None, "cfg": self.cfg, "det_cfg": self.det_cfg})
                return res
        res = super().run(frame, b)
        if self.rule.get("fill") and res.added and res.mask is not None:
            # box level (a what-if only): a box stage 12 adds holds paint on at least this share of its pixels
            h, w = res.mask.shape
            ok = []
            for a in res.added:
                x0, y0, x1, y1 = a.bbox
                sub = res.mask[max(0, y0):min(h, y1), max(0, x0):min(w, x1)]
                if sub.size and float((sub != OTHER).mean()) >= float(self.rule["fill"]):
                    ok.append(a)
            res.added = ok
            res.boxes = sorted(list(b.boxes) + ok, key=lambda x: x.bbox[0])
        if RECORD is not None:
            RECORD.append({"frame": frame, "base": b, "res": res, "seen": self._seen, "cfg": self.cfg, "det_cfg": self.det_cfg})
        return res

    def filter_paint(self, paint: np.ndarray) -> np.ndarray:
        measuring = RECORD is not None
        if not (set(self.rule) - {"fill", "table"}) and not measuring:
            return paint
        lab, t = clump_table(paint, self._b.painted != OTHER, self.cam, hull=measuring)
        keep = kept(t, self.rule, self.cam)
        out = paint
        if not keep.all():
            out = paint.copy()
            out[~keep[lab]] = OTHER
        if measuring:
            self._seen = {"paint": paint.copy(), "lab": lab, "table": t, "keep": keep}
        return out
