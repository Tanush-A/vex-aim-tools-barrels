"""The body against the table beside it (experiment 2026-12-09_r6_body; research shortlist rank 2). EXPERIMENT ONLY:
nothing that runs by default imports this; ``contrast.measure`` reads it only when ``ContrastConfig.x_orange_vs_table``
is on, and ``propose`` runs only in a version whose spec asks for it.

The stripe test of stage 11 asks "is this band bluer (or redder) than the body above and below it". The same question
one level up: **is this barrel-sized box more orange (or more blue) than the table to its left and right, on the same
rows?** No color window: a change of light moves the barrel and the table alike, and a difference removes it.

The numbers it reads (written in the experiment's PREREG.md before anything was measured):

- a box's color: the MEAN R, G, B over its usable pixels (brightest channel at least 25, every channel under 250, the
  same test as ``contrast.usable``), then ``q = log((R + 8) / (B + 8))`` (red against blue, the stage 11 channel) and,
  for the tables, ``a = log((R + 8) / (G + 8))`` and ``b = log((B + 8) / (G + 8))`` (so ``q = a - b``). A box counts
  when at least half of its pixels are usable (``contrast.ContrastConfig.band_valid``).
- the body box: the middle 60 % of the barrel's width, rows from 15 % below its top to 10 % above its bottom, without
  the stripe's rows grown by a quarter of a stripe height each way (as ``contrast.measure`` reads around a box).
- the two side boxes: one barrel width wide, a quarter of a width away from the barrel's box, on the body box's full
  rows (top + 15 % to bottom - 10 %). A side box is dropped when the frame cuts it to under half, or when another
  barrel's box covers more than a quarter of it.
- ``score(color)``: the body against the table, signed so that "stands out like a barrel of this color" is positive:
  orange ``q_body - q_side``, blue ``q_side - q_body``, the SMALLER over the sides that are left (it must stand out
  from both, the sandwich of stage 11 turned sideways). No side left: no score.
- ``orange_vs_table``: the part that should be orange (an orange barrel's body, a blue barrel's stripe band) minus the
  LESS red of the sides (``q`` of the orange part - min ``q_side``): "redder than the table beside it".

No pixel is changed; nothing is learned.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field, replace

import numpy as np

from . import geometry as geo
from .io import BLUE, ORANGE, OTHER

OFFSET = 8.0
V_MIN, CLIP = 25, 250           # contrast.ContrastConfig.v_min / clip
VALID = 0.5                     # contrast.ContrastConfig.band_valid
GAP = 0.25                      # side box: this x W away from the barrel's box ...
SIDE_W = 1.0                    # ... and this x W wide
COVER = 0.25                    # a side box another barrel covers more than this share of is dropped
CORE_W = 0.3                    # the body box: centre +- this x W
TOP_CUT, BOT_CUT = 0.15, 0.10   # rows from top + 0.15 H to bottom - 0.10 H
STRIPE_GROW = 0.25              # the stripe's rows grown by this x the stripe height, left out of the body box
SOURCE = "body"                 # Barrel.source of a box ``propose`` added


@dataclass
class Sums:
    """Integral images of one picture: R, G, B summed over usable pixels, and the count of usable pixels."""
    r: np.ndarray
    g: np.ndarray
    b: np.ndarray
    n: np.ndarray
    h: int
    w: int

    def rect(self, xa, ya, xb, yb) -> list[float]:
        return [_rsum(I, xa, ya, xb, yb) for I in (self.r, self.g, self.b, self.n)]


class Pixels:
    """The same sums as ``Sums``, read straight off the picture (cheaper for a handful of boxes)."""

    def __init__(self, rgb: np.ndarray):
        self.x = np.asarray(rgb)
        self.h, self.w = self.x.shape[:2]

    def rect(self, xa, ya, xb, yb) -> list[float]:
        p = self.x[ya:yb, xa:xb].astype(np.float64)
        v = p.max(-1)
        g = (v >= V_MIN) & (v < CLIP)
        q = p[g]
        return [float(q[:, 0].sum()), float(q[:, 1].sum()), float(q[:, 2].sum()), float(g.sum())]


def sums(rgb: np.ndarray) -> Sums:
    x = np.asarray(rgb)
    v = x.max(-1)
    good = (v >= V_MIN) & (v < CLIP)
    h, w = good.shape

    def ii(a):
        out = np.zeros((h + 1, w + 1), np.float64)
        out[1:, 1:] = np.cumsum(np.cumsum(a, 0), 1)
        return out
    gf = good.astype(np.float64)
    return Sums(ii(x[..., 0] * gf), ii(x[..., 1] * gf), ii(x[..., 2] * gf), ii(gf), h, w)


def _clip_rect(S: Sums, x0, y0, x1, y1):
    xa, xb = max(0, int(round(x0))), min(S.w, int(round(x1)))
    ya, yb = max(0, int(round(y0))), min(S.h, int(round(y1)))
    return xa, ya, xb, yb


def _rsum(I, xa, ya, xb, yb) -> float:
    return float(I[yb, xb] - I[ya, xb] - I[yb, xa] + I[ya, xa])


def rect_rgb(S: Sums, rects) -> tuple[np.ndarray | None, float, float]:
    """Mean R, G, B over the usable pixels of one or more rectangles (x0, y0, x1, y1), the share of the WANTED area
    (unclipped) that is inside the frame, and the usable share of the pixels inside. (None, ...) when nothing usable."""
    tot = np.zeros(4)
    want = inside = 0.0
    for x0, y0, x1, y1 in rects:
        want += max(0.0, x1 - x0) * max(0.0, y1 - y0)
        xa, ya, xb, yb = _clip_rect(S, x0, y0, x1, y1)
        if xb <= xa or yb <= ya:
            continue
        inside += (xb - xa) * (yb - ya)
        tot += S.rect(xa, ya, xb, yb)
    frac_in = inside / want if want > 0 else 0.0
    if tot[3] < 4:
        return None, frac_in, 0.0
    return tot[:3] / tot[3], frac_in, tot[3] / max(inside, 1.0)


def chans(m: np.ndarray) -> tuple[float, float, float]:
    """(a, b, q) = (log R/G, log B/G, log R/B) of a mean color, offset 8."""
    r, g, b = (float(v) + OFFSET for v in m)
    return math.log(r / g), math.log(b / g), math.log(r / b)


@dataclass
class Read:
    """What one barrel-sized box reads (see the module docstring)."""
    body: tuple | None = None                     # (a, b, q) of the body box
    stripe: tuple | None = None                   # (a, b, q) of the stripe band (middle 60 % of the stripe rows)
    sides: dict = field(default_factory=dict)     # "left" / "right" -> (a, b, q) of the side boxes kept
    dropped: dict = field(default_factory=dict)   # "left" / "right" -> why: "edge" | "barrel" | "unusable"

    def score(self, color: int) -> float | None:
        if self.body is None or not self.sides:
            return None
        sg = 1.0 if color == ORANGE else -1.0
        return min(sg * (self.body[2] - s[2]) for s in self.sides.values())

    def delta(self, color: int) -> tuple[float, float] | None:
        """(da, db) body minus the side that gives ``score`` (for the two-channel tables)."""
        if self.body is None or not self.sides:
            return None
        sg = 1.0 if color == ORANGE else -1.0
        k = min(self.sides, key=lambda k: sg * (self.body[2] - self.sides[k][2]))
        s = self.sides[k]
        return self.body[0] - s[0], self.body[1] - s[1]

    def orange_vs_table(self, color: int) -> float | None:
        part = self.body if color == ORANGE else self.stripe
        if part is None or not self.sides:
            return None
        return part[2] - min(s[2] for s in self.sides.values())


def stripe_rows(cam: geo.CameraModel, top: float, bottom: float, bottom_seen: bool = True) -> tuple[float, float]:
    """The predicted stripe rows of a barrel whose box is (top, bottom): from the bottom row when it is seen, else from
    the top row (a close-up whose bottom the frame cuts)."""
    if bottom_seen:
        d = cam.d_axis_from_bottom_row(bottom)
    else:
        d = cam._d_axis_from_point_row(top, geo.BARREL_HEIGHT_MM, +geo.BARREL_END_DIAMETER_MM / 2)
    if not math.isfinite(d) or d <= 13:
        h = bottom - top
        return top + 0.4 * h, top + 0.6 * h
    r = cam.barrel_rows(d)
    return r.stripe_top, r.stripe_bottom


def read_box(S: Sums, box, stripe: tuple[float, float], others=()) -> Read:
    """Read one barrel box ``box`` = (x0, top, x1, bottom) (floats; the frame may cut it), with its stripe rows.
    ``others``: boxes of other barrels (a side box they cover more than ``COVER`` of is dropped)."""
    x0, top, x1, bottom = box
    w, h = x1 - x0, bottom - top
    cx = (x0 + x1) / 2
    hs = max(1.0, stripe[1] - stripe[0])
    ya, yb = top + TOP_CUT * h, bottom - BOT_CUT * h
    sa, sb = stripe[0] - STRIPE_GROW * hs, stripe[1] + STRIPE_GROW * hs
    bx0, bx1 = cx - CORE_W * w, cx + CORE_W * w
    out = Read()
    rects = [(bx0, ya, bx1, min(yb, sa)), (bx0, max(ya, sb), bx1, yb)]
    rects = [r for r in rects if r[3] > r[1]]
    m, fin, use = rect_rgb(S, rects) if rects else (None, 0.0, 0.0)
    if m is not None and use >= VALID:
        out.body = chans(m)
    mid = (stripe[0] + stripe[1]) / 2
    m, fin, use = rect_rgb(S, [(bx0, mid - 0.3 * hs, bx1, mid + 0.3 * hs)])
    if m is not None and use >= VALID:
        out.stripe = chans(m)
    for name, (sx0, sx1) in (("left", (x0 - (GAP + SIDE_W) * w, x0 - GAP * w)), ("right", (x1 + GAP * w, x1 + (GAP + SIDE_W) * w))):
        r = (sx0, ya, sx1, yb)
        area = max(1e-9, (sx1 - sx0) * (yb - ya))
        m, fin, use = rect_rgb(S, [r])
        if fin < 0.5:
            out.dropped[name] = "edge"
            continue
        if any(_overlap(r, o) > COVER * area for o in others):
            out.dropped[name] = "barrel"
            continue
        if m is None or use < VALID:
            out.dropped[name] = "unusable"
            continue
        out.sides[name] = chans(m)
    return out


def _overlap(a, b) -> float:
    return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))


def grid(cam: geo.CameraModel, w: int = 640, h: int = 480, top_row: int = 50, min_w: float = 16.0):
    """Barrel-sized boxes on a grid over a frame: bottoms every quarter of a barrel height from the frame's bottom row
    up to where the stripe's middle reaches ``top_row`` or the barrel is narrower than ``min_w`` (the limits of stage
    11), columns every half width with the box inside the frame. Yields (box, stripe rows)."""
    y = h - 1.0
    while True:
        d = cam.d_axis_from_bottom_row(y)
        if not math.isfinite(d):
            return
        r = cam.barrel_rows(d)
        if r.width_px < min_w or r.stripe_center < top_row:
            return
        bw = r.width_px
        x = 0.0
        while x + bw <= w:
            yield (x, r.top, x + bw, y), (r.stripe_top, r.stripe_bottom)
            x += bw / 2
        y -= max(2.0, (r.bottom - r.top) / 4)


# ---------------------------------------------------------------- rule (a): a second proposer, add-only

@dataclass(frozen=True)
class ProposeConfig:
    """Rule (a). Both numbers are stage 11's own, reused (PREREG.md): the weaker stripe is the floor stage 11 already
    uses inside a live hint box (``hint_strength_min``); "stands out from the table" is stage 11's margin for "this band
    differs from its neighbour" (``margin``), now between the body and the table."""
    stripe_min: float = 0.9          # a weaker stripe: strength at least this (stage 11 asks 1.15)
    body_min: float = 0.5            # the body stands out from the table on both sides (``Read.score``) by at least this
    x_table: str = ""                # EXPERIMENT L-g (2026-12-12), "" = off. The table read from the bottom rows of the frame
                                     # (``tablerow.read`` with ``boxes`` masked out): "ref" in place of the side boxes, "also" as one
                                     # more table the body must stand out from, "fallback" only when no side box can be read.
                                     # When the reader has too little clean table, the rule runs as with "" (the side boxes alone)


def propose(rgb: np.ndarray, mask: np.ndarray, boxes: list, cam: geo.CameraModel, det_cfg, pcfg: ProposeConfig = ProposeConfig(),
            ccfg=None, log: list | None = None) -> list:
    """``boxes`` (a version's answer) plus the barrels this rule adds; never moves or removes one. A stage 11 candidate
    at the weaker floor ``stripe_min`` whose stripe point is in none of ``boxes``, whose body stands out from the table
    beside it by ``body_min`` (side boxes on ``boxes`` dropped), and which passes stage 11's own checks (``measure``:
    orange part, extent) is painted into ``mask`` (where it is OTHER) as stage 11 paints; stages 1-10 run on that mask
    and a box that holds such a candidate's stripe point and is on none of ``boxes`` is added (source "body")."""
    from . import contrast as cn, counting as ct, detector as det, overlap as ov
    ccfg = ccfg if ccfg is not None else cn.ContrastConfig()
    wcfg = replace(ccfg, strength_min=pcfg.stripe_min)
    resp = cn.respond(rgb, cam, wcfg)
    cands = cn.find(rgb, cam, wcfg, resp=resp)
    found = [tuple(b.bbox) for b in boxes]
    tq = None                                   # L-g: the bottom-row table's q, when asked for and readable
    if pcfg.x_table:
        from . import tablerow
        t = tablerow.read(rgb, boxes, cam)
        tq = t.q if t.ok else None
    S = None
    feat = None
    painted = np.asarray(mask).copy()
    free = painted == OTHER
    keep = []
    for c in cands:
        if any(cn._inside(b, c.x, c.row) for b in found):
            continue
        S = S or Pixels(rgb)
        rd = read_box(S, c.box, c.stripe, others=found)
        sc = rd.score(c.color)
        if tq is not None:                      # L-g: the body against the bottom-row table (one table, no "smaller of two sides")
            st = None if rd.body is None else (1.0 if c.color == ORANGE else -1.0) * (rd.body[2] - tq)
            if pcfg.x_table == "ref":
                sc = st
            elif pcfg.x_table == "also":
                sc = None if sc is None or st is None else min(sc, st)
            elif pcfg.x_table == "fallback" and sc is None:
                sc = st
        row = {"color": c.color, "row": c.row, "x": c.x, "strength": round(c.strength, 3), "body": None if sc is None else round(sc, 3)}
        if sc is None or sc < pcfg.body_min:
            row["why"] = "no_table" if sc is None else "body"
            if log is not None:
                log.append(row)
            continue
        if feat is None:
            feat = cn.features(rgb, ccfg.feat_offset, ccfg.bright)
        cn.measure(c, resp, feat, ccfg)
        n = cn.paint(c, feat, resp.good, painted, ccfg, free)
        row["why"] = ",".join(c.info.get("reasons", [])) or ("painted" if n else "nothing_painted")
        if log is not None:
            log.append(row)
        if n:
            keep.append(c)
    if not keep:
        return list(boxes)
    run = det.detect(painted, det_cfg, cam)
    new = [replace(b, source=SOURCE) for b in run
           if any(cn._inside(b.bbox, c.x, c.row) for c in keep) and not ov.blocked(b, boxes, det_cfg, cam, "body")]
    return sorted(list(boxes) + new, key=lambda b: b.bbox[0])
