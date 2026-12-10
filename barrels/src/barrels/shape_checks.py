"""EXPERIMENT (2026-12-09, shape research ranks 2 and 3; experiments/2026-12-09_shape_checks/PREREG.md): checks on
the PHOTO after the color step, decision only. Nothing that runs by default imports this module.

A box (from any proposer) gives a distance (its bottom row, or its top row when the frame cuts the bottom), and the
distance gives the barrel's outline in the picture, drawn from the real profile (``radius``: 18 mm across at the lid
and base, 25.5 mm at the bulge; the curve between is a parabola, an assumption: the profile is not measured). The
outline has six parts: the two bulged sides, the top edge (the far half of the lid), the base arc (the near half of
the base) and the two stripe borders (the near halves of the circles at 15 mm and 9 mm).

**Rank 2, outline support.** For each part, the mean agreement between the outline's normal and the photo's
gradient direction (``cos``), a pixel whose gradient is under a noise floor counting as 0. The outer parts are read on
the gray picture as the absolute value of the part's sum (the table's brightness is unknown: a barrel may be darker
or lighter than it); the stripe borders on stage 11's red-against-blue channel, signed (the color order is known
for each barrel kind). The same is read for four decoy outlines (0.7 and 1.4 x the size, and shifted half a width
each way); a part's decoy level is the highest of the four.

**Rank 3, around and inside.** Side edges continued in strips above the predicted top and below the base; the ring
around the box against the inside, in the red-against-blue channel; long horizontal edges crossing the left and
right borders; and the stripe layout on the photo: both borders' sign and strength, the stripe's height over the side
pair's width (against what the row predicts), the body above and below the stripe alike, the stripe reaching each side.

The rules (``decide``) only ever remove a box. ``filter_boxes`` applies them to the boxes a selector picks (the boxes a
looser proposer added, or all). No pixel is changed: every number compares one part of the picture with another.
"""
from __future__ import annotations

import math
import warnings
from dataclasses import dataclass, replace

import cv2
import numpy as np

from . import contrast as cn
from . import geometry as geo
from .io import ORANGE

R_END = geo.BARREL_END_DIAMETER_MM / 2
R_BULGE = geo.BARREL_BULGE_DIAMETER_MM / 2
Z_TOP = geo.BARREL_HEIGHT_MM
Z_SU = geo.BARREL_HEIGHT_MM / 2 + geo.STRIPE_HEIGHT_MM / 2      # 15 mm: the stripe's upper border
Z_SL = geo.BARREL_HEIGHT_MM / 2 - geo.STRIPE_HEIGHT_MM / 2      # 9 mm: its lower border
HALF_SOURCE = "contrast_half"
PARTS = ("left", "right", "top", "base", "su", "sl")
OUTER = ("left", "right", "base")                                  # the parts the rank 2 rule reads


def radius(z):
    """The barrel's radius (mm) at height z (mm): 9 at the lid and base, 12.75 at mid-height, a parabola between."""
    z = np.asarray(z, np.float64)
    return R_END + (R_BULGE - R_END) * (1.0 - ((z - Z_TOP / 2) / (Z_TOP / 2)) ** 2)


@dataclass(frozen=True)
class ShapeConfig:
    """Every number of the checks. Written in PREREG.md before any frame was read; none is fitted (PREREG section 3
    )."""
    gray_floor: float = 2.0         # gray gradient (Sobel / 8, gray levels per px) under this counts as no edge (camera
    #                                 noise of sigma 2 per channel gives a gradient of about 0.6; 2.0 is over its 99.9 %)
    chan_floor: float = 0.03        # the same for the red-against-blue channel (log units per px)
    search: int = 1                 # each part is read at offsets -search..search px along its normal; the best is kept
    seen_min: float = 0.3           # a part with under this share of its points inside the frame is not read (None)
    decoy_scales: tuple = (0.7, 1.4)
    decoy_shift: float = 0.5        # the shifted decoys: +- this x W
    strip: float = 0.5              # the strips above the top and below the base: this x H tall
    ring: float = 0.25              # the ring cells: this x W (left, right) or x H (above, below) wide
    margin: float = 0.5             # the sandwich margin of stage 11 (a column passes when both body bands differ from
    #                                 the stripe band by more than this, right sign): used for "the stripe reaches a side"
    # the rules
    tau2: float = 0.0               # rank 2: reject when left, right and base are each at most this above their best decoy
    run_on: float = 0.5             # rank 3a: a side "runs on" when its strip above the top reads at least this x its own
    #                                 support on the barrel
    layout_min: float = 0.25        # rank 3b: reject when the layout score is under this
    soft_min: float = 0.4           # s23: reject when the soft score (rank 2 part and layout) is under this


# ---------------------------------------------------------------- the gradient maps of one picture

@dataclass
class Maps:
    gx: np.ndarray          # unit gradient of the gray picture, 0 under the floor
    gy: np.ndarray
    gmag: np.ndarray        # gray gradient magnitude (Sobel / 8)
    cx: np.ndarray          # unit gradient of the red-against-blue channel, 0 under the floor or where unusable
    cy: np.ndarray
    chan: np.ndarray        # the channel itself
    good: np.ndarray        # stage 11's usable pixels (not dark, not clipped)
    gxs: np.ndarray         # the raw gray x gradient (Sobel / 8), for the side pair


def maps(rgb: np.ndarray, cfg: ShapeConfig = ShapeConfig()) -> Maps:
    """The gradient maps of one picture (RGB order, any number type; not written to)."""
    x = np.asarray(rgb, np.float32)
    gray = 0.299 * x[..., 0] + 0.587 * x[..., 1] + 0.114 * x[..., 2]
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3) / 8.0
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3) / 8.0
    m = np.hypot(gx, gy)
    k = np.where(m >= cfg.gray_floor, 1.0 / np.maximum(m, 1e-6), 0.0).astype(np.float32)
    chan = cn.channel(rgb).astype(np.float32)
    good = cn.usable(rgb)
    cxg = cv2.Sobel(chan, cv2.CV_32F, 1, 0, ksize=3) / 8.0
    cyg = cv2.Sobel(chan, cv2.CV_32F, 0, 1, ksize=3) / 8.0
    cm = np.hypot(cxg, cyg)
    ck = np.where((cm >= cfg.chan_floor) & good, 1.0 / np.maximum(cm, 1e-6), 0.0).astype(np.float32)
    return Maps(gx * k, gy * k, m, cxg * ck, cyg * ck, chan, good, gx)


# ---------------------------------------------------------------- where the barrel of a box stands

@dataclass(frozen=True)
class Place:
    d: float                # axis distance, mm
    cx: float               # the axis column
    top: float              # predicted rows
    su: float
    sl: float
    bottom: float
    W: float                # predicted width, px
    H: float                # predicted height, px


def place(box, cam: geo.CameraModel, w: int = 640, h: int = 480) -> Place | None:
    """The barrel a box stands for: its distance from the bottom row (from the top row when the frame cuts the
    bottom), its axis column from the box centre (from the uncut side when the frame cuts a side and the box is
    narrower than the barrel)."""
    x0, y0, x1, y1 = (float(v) for v in box)
    if y1 < h - 1:
        d = cam.d_axis_from_bottom_row(y1)
    else:
        d = cam._d_axis_from_point_row(y0, Z_TOP, +R_END)
    if not math.isfinite(d) or d <= R_BULGE + 1:
        return None
    r = cam.barrel_rows(d)
    W = r.width_px
    cx = (x0 + x1) / 2
    if x1 - x0 < 0.9 * W:
        if x0 <= 1:
            cx = x1 - W / 2
        elif x1 >= w - 1:
            cx = x0 + W / 2
    su = _rows(cam, np.array([d - float(radius(Z_SU))]), np.array([Z_SU]))[0]
    sl = _rows(cam, np.array([d - float(radius(Z_SL))]), np.array([Z_SL]))[0]
    return Place(d, cx, r.top, su, sl, r.bottom, W, r.bottom - r.top)


def _rows(cam, dd, z):
    return cam.cy + cam.f * np.tan(np.arctan2(cam.height_mm - z, dd) - cam.tilt)


def _proj(cam, cx, dd, lat, z):
    dd, lat, z = np.broadcast_arrays(np.asarray(dd, np.float64), np.asarray(lat, np.float64), np.asarray(z, np.float64))
    zc = dd * math.cos(cam.tilt) + (cam.height_mm - z) * math.sin(cam.tilt)
    return np.stack([cx + cam.f * lat / zc, _rows(cam, dd, z)], -1)


def _normals(p: np.ndarray, centre: np.ndarray) -> np.ndarray:
    """Unit normals of a polyline, each turned to point away from ``centre``."""
    t = np.gradient(p, axis=0)
    n = np.stack([-t[:, 1], t[:, 0]], -1)
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    flip = ((p - centre) * n).sum(1) < 0
    n[flip] *= -1
    return n


# ---------------------------------------------------------------- the outline

def outline(cam: geo.CameraModel, pl_: Place) -> dict:
    """{part: [(points N x 2 as (col, row), normals N x 2), ...segments]}. Sides have three segments (above, beside and
    below the stripe: the gray contrast may change sign at the stripe); the other parts one. Normals point outward;
    for both stripe borders that is downward."""
    d, cx = pl_.d, pl_.cx
    n_side = max(8, int(math.ceil(pl_.H * 1.2)))
    z = np.linspace(0.0, Z_TOP, n_side)
    r = radius(z)
    axis_mid = _proj(cam, cx, d, 0.0, Z_TOP / 2)[None, :]
    out = {}
    for name, sgn in (("left", -1.0), ("right", 1.0)):
        p = _proj(cam, cx, d, sgn * r, z)
        nr = _normals(p, np.stack([np.full(len(z), cx), p[:, 1]], -1))
        segs = []
        for lo, hi in ((Z_SU, Z_TOP), (Z_SL, Z_SU), (0.0, Z_SL)):
            k = (z >= lo) & (z <= hi)
            if k.sum() >= 2:
                segs.append((p[k], nr[k]))
        out[name] = segs

    def arc(zz, rr, far: bool):
        n = max(8, int(math.ceil(1.6 * cam.f * 2 * rr / d)))
        t = np.linspace(-math.pi / 2, math.pi / 2, n)
        dd = d + rr * np.cos(t) if far else d - rr * np.cos(t)
        p = _proj(cam, cx, dd, rr * np.sin(t), zz)
        c = _proj(cam, cx, d, 0.0, zz)[None, :]
        return [(p, _normals(p, c))]
    out["top"] = arc(Z_TOP, R_END, True)
    out["base"] = arc(0.0, R_END, False)
    out["su"] = arc(Z_SU, float(radius(Z_SU)), False)
    out["sl"] = arc(Z_SL, float(radius(Z_SL)), False)
    out["_centre"] = axis_mid[0]
    return out


def transform(ol: dict, scale: float = 1.0, shift: float = 0.0) -> dict:
    """A decoy: the outline scaled about its middle and shifted sideways (normals unchanged)."""
    c = ol["_centre"]
    res = {"_centre": c + np.array([shift, 0.0])}
    for k, segs in ol.items():
        if k == "_centre":
            continue
        res[k] = [(c + scale * (p - c) + np.array([shift, 0.0]), n) for p, n in segs]
    return res


# ---------------------------------------------------------------- reading a part

def _read(ux, uy, segs, search: int, seen_min: float, signed: float | None = None) -> float | None:
    """The support of one part: for each offset along the normals, per segment the mean of (unit gradient . normal)
    over its points inside the frame (|.| of it for an outer part; ``signed`` x it for a stripe border); segments
    weighted by their points; the best offset. None when under ``seen_min`` of the points are inside the frame."""
    h, w = ux.shape
    total = sum(len(p) for p, _ in segs)
    best = None
    for o in range(-search, search + 1):
        num, den, seen = 0.0, 0, 0
        for p, n in segs:
            q = np.rint(p + o * n).astype(np.int64)
            ins = (q[:, 0] >= 0) & (q[:, 0] < w) & (q[:, 1] >= 0) & (q[:, 1] < h)
            k = int(ins.sum())
            seen += k
            if k == 0:
                continue
            qi = q[ins]
            c = ux[qi[:, 1], qi[:, 0]] * n[ins, 0] + uy[qi[:, 1], qi[:, 0]] * n[ins, 1]
            s = float(c.sum())
            num += abs(s) if signed is None else signed * s
            den += k
        if total == 0 or seen < seen_min * total or den == 0:
            continue
        v = num / den
        best = v if best is None else max(best, v)
    return best


def read_outline(mp: Maps, ol: dict, color: int, cfg: ShapeConfig) -> dict:
    sg = 1.0 if color == ORANGE else -1.0
    out = {}
    for k in ("left", "right", "top", "base"):
        out[k] = _read(mp.gx, mp.gy, ol[k], cfg.search, cfg.seen_min)
    out["su"] = _read(mp.cx, mp.cy, ol["su"], cfg.search, cfg.seen_min, signed=-sg)
    out["sl"] = _read(mp.cx, mp.cy, ol["sl"], cfg.search, cfg.seen_min, signed=+sg)
    return out


# ---------------------------------------------------------------- rank 3 helpers

def _vline(x: float, y0: float, y1: float, sgn: float):
    ys = np.arange(math.floor(y0), math.ceil(y1) + 1, dtype=np.float64)
    if len(ys) < 2:
        return []
    p = np.stack([np.full(len(ys), x), ys], -1)
    n = np.tile(np.array([[sgn, 0.0]]), (len(ys), 1))
    return [(p, n)]


def _cell(a: np.ndarray, good: np.ndarray, x0, y0, x1, y1) -> float | None:
    h, w = a.shape
    xa, xb = max(0, int(round(x0))), min(w, int(round(x1)))
    ya, yb = max(0, int(round(y0))), min(h, int(round(y1)))
    if xb - xa < 1 or yb - ya < 1:
        return None
    g = good[ya:yb, xa:xb]
    if int(g.sum()) < 4:
        return None
    return float(np.median(a[ya:yb, xa:xb][g]))


def _colmed(a, good, xs, y0, y1) -> np.ndarray:
    """Per column x of ``xs``, the median of ``a`` over rows [y0, y1) where usable (nan when under 2 usable)."""
    h, w = a.shape
    ya, yb = max(0, int(round(y0))), min(h, int(round(y1)))
    out = np.full(len(xs), np.nan)
    if yb - ya < 1:
        return out
    for i, x in enumerate(xs):
        if 0 <= x < w:
            g = good[ya:yb, x]
            if g.sum() >= 2:
                out[i] = float(np.median(a[ya:yb, x][g]))
    return out


def measure(mp: Maps, box, color: int, cam: geo.CameraModel, cfg: ShapeConfig = ShapeConfig()) -> dict | None:
    """Every number of ranks 2 and 3 for one box (None when the box gives no distance)."""
    h, w = mp.gx.shape
    pl_ = place(box, cam, w, h)
    if pl_ is None:
        return None
    ol = outline(cam, pl_)
    s = read_outline(mp, ol, color, cfg)
    dec = {k: None for k in PARTS}
    decs = []
    for k in cfg.decoy_scales:
        decs.append(read_outline(mp, transform(ol, scale=k), color, cfg))
    for sh in (-cfg.decoy_shift, cfg.decoy_shift):
        decs.append(read_outline(mp, transform(ol, shift=sh * pl_.W), color, cfg))
    for k in PARTS:
        vals = [dd[k] for dd in decs if dd[k] is not None]
        dec[k] = max(vals) if vals else None
    m = {"W": pl_.W, "H": pl_.H, "cx": pl_.cx, "top": pl_.top, "bottom": pl_.bottom, "d": pl_.d}
    for k in PARTS:
        m["s_" + k] = s[k]
        m["dec_" + k] = dec[k]
        m["m_" + k] = None if s[k] is None else s[k] - (dec[k] if dec[k] is not None else 0.0)
    outer = [m["m_" + k] for k in OUTER if m["m_" + k] is not None]
    m["m2"] = max(outer) if outer else None

    # rank 3: the sides continued above the top and below the base
    zc_top = (pl_.d + R_END) * math.cos(cam.tilt) + (cam.height_mm - Z_TOP) * math.sin(cam.tilt)
    zc_base = (pl_.d - R_END) * math.cos(cam.tilt) + cam.height_mm * math.sin(cam.tilt)
    lt, lb = cam.f * R_END / zc_top, cam.f * R_END / zc_base
    ext = cfg.strip * pl_.H
    for side, sgn in (("L", -1.0), ("R", 1.0)):
        m["above_" + side] = _read(mp.gx, mp.gy, _vline(pl_.cx + sgn * lt, pl_.top - ext, pl_.top - 2, sgn), cfg.search, cfg.seen_min) \
            if pl_.top - 2 > 0 else None
        m["below_" + side] = _read(mp.gx, mp.gy, _vline(pl_.cx + sgn * lb, pl_.bottom + 2, pl_.bottom + ext, sgn), cfg.search, cfg.seen_min) \
            if pl_.bottom + 2 < h else None

    # rank 3: the colors inside, the ring around, the stripe layout (red-against-blue channel)
    W, H = pl_.W, pl_.H
    hs = max(1.0, pl_.sl - pl_.su)
    cx0, cx1 = pl_.cx - 0.3 * W, pl_.cx + 0.3 * W
    mid = (pl_.su + pl_.sl) / 2
    s0, s1 = mid - 0.3 * hs, mid + 0.3 * hs
    u1 = pl_.su - 0.25 * hs
    u0 = max(u1 - 0.9 * hs, pl_.top + 0.25 * (pl_.su - pl_.top))
    l0 = pl_.sl + 0.25 * hs
    l1 = min(l0 + 0.9 * hs, pl_.bottom - 0.1 * (pl_.bottom - pl_.sl))
    cU = _cell(mp.chan, mp.good, cx0, u0, cx1, max(u1, u0 + 1))
    cS = _cell(mp.chan, mp.good, cx0, s0, cx1, max(s1, s0 + 1))
    cL = _cell(mp.chan, mp.good, cx0, l0, cx1, max(l1, l0 + 1))
    m.update(chan_U=cU, chan_S=cS, chan_L=cL)
    sg = 1.0 if color == ORANGE else -1.0
    if None not in (cU, cS, cL):
        body = (cU + cL) / 2
        dch = abs(body - cS)
        m["dch"] = dch
        m["agree"] = abs(cU - cL) / max(min(abs(cU - cS), abs(cL - cS)), 1e-3)
        m["sand_U"], m["sand_L"] = sg * (cU - cS), sg * (cL - cS)
        ring = {"left": (pl_.cx - W / 2 - 2 - cfg.ring * W, pl_.top + 0.15 * H, pl_.cx - W / 2 - 2, pl_.bottom - 0.1 * H),
                "right": (pl_.cx + W / 2 + 2, pl_.top + 0.15 * H, pl_.cx + W / 2 + 2 + cfg.ring * W, pl_.bottom - 0.1 * H),
                "above": (cx0, pl_.top - 2 - cfg.ring * H, cx1, pl_.top - 2),
                "below": (cx0, pl_.bottom + 2, cx1, pl_.bottom + 2 + cfg.ring * H)}
        for k, r in ring.items():
            c = _cell(mp.chan, mp.good, *r)
            m["ring_" + k] = None if c is None else abs(c - body) / max(dch, 0.05)
        # the stripe reaching each side: per column, the sandwich of stage 11 (right sign, both bands past the margin)
        xs = np.arange(int(math.floor(pl_.cx - W / 2)), int(math.ceil(pl_.cx + W / 2)))
        U = _colmed(mp.chan, mp.good, xs, u0, max(u1, u0 + 1))
        S = _colmed(mp.chan, mp.good, xs, s0, max(s1, s0 + 1))
        L = _colmed(mp.chan, mp.good, xs, l0, max(l1, l0 + 1))
        with np.errstate(invalid="ignore"):
            ok = (sg * (U - S) > cfg.margin) & (sg * (L - S) > cfg.margin)
        known = ~np.isnan(U) & ~np.isnan(S) & ~np.isnan(L)
        rel = (xs + 0.5 - pl_.cx) / W
        for k, sel in (("L", rel < -0.25), ("R", rel >= 0.25)):
            kk = sel & known
            m["reach_" + k] = float(ok[kk].mean()) if kk.sum() >= 2 else None
        m["reach"] = float(ok[known].mean()) if known.sum() >= 2 else None
    # stripe height from the channel's row profile; the side pair's width from the gray x gradient
    ya, yb = int(math.floor(pl_.su - hs)), int(math.ceil(pl_.sl + hs)) + 1
    xa, xb = max(0, int(round(cx0))), min(w, int(round(cx1)))
    if ya >= 0 and yb <= h and xb - xa >= 2:
        blk = np.where(mp.good[ya:yb, xa:xb], mp.chan[ya:yb, xa:xb], np.nan)
        with np.errstate(all="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            prof = np.nanmean(blk, axis=1)
        if np.isfinite(prof).sum() >= 4:
            prof = np.where(np.isfinite(prof), prof, np.nanmean(prof))
            dp = sg * np.diff(prof)
            k_mid = int(round(mid - ya))
            if 1 <= k_mid < len(dp) - 1:
                up = int(np.argmin(dp[:k_mid]))
                lo = k_mid + int(np.argmax(dp[k_mid:]))
                m["h_obs"] = float(lo - up)
                m["border_up"] = float(-dp[up])
                m["border_lo"] = float(dp[lo])
    ra, rb_ = max(0, int(round(pl_.top + 0.15 * H))), min(h, int(round(pl_.bottom - 0.1 * H)))
    if rb_ - ra >= 2:
        sides = []
        for sgn in (-1.0, 1.0):
            xc = pl_.cx + sgn * W / 2
            xs = np.arange(int(round(xc - 0.25 * W)), int(round(xc + 0.25 * W)) + 1)
            xs = xs[(xs >= 0) & (xs < w)]
            if len(xs) < 2:
                sides.append(None)
                continue
            q = np.abs(mp.gxs[ra:rb_, xs].mean(0))
            sides.append(float(xs[int(np.argmax(q))]))
        if None not in sides and sides[1] - sides[0] > 2:
            m["w_obs"] = sides[1] - sides[0]
            if "h_obs" in m:
                m["hw"] = (m["h_obs"] / m["w_obs"]) / (hs / W)
    # long horizontal edges crossing the left and right borders
    rows = np.arange(max(0, int(round(pl_.top))), min(h, int(round(pl_.bottom))))
    cross = []
    for sgn in (-1.0, 1.0):
        xb0 = pl_.cx + sgn * W / 2
        a1 = np.arange(int(round(xb0 - 0.25 * W)), int(round(xb0)) - 1)
        a2 = np.arange(int(round(xb0)) + 2, int(round(xb0 + 0.25 * W)))
        out_c, in_c = (a1, a2) if sgn < 0 else (a2, a1)
        out_c = out_c[(out_c >= 0) & (out_c < w)]
        in_c = in_c[(in_c >= 0) & (in_c < w)]
        if len(rows) < 2 or len(out_c) < 2 or len(in_c) < 2:
            cross.append(None)
            continue
        e = np.abs(mp.gy) >= 0.9                 # a strong edge (unit gradient is 0 under the floor) running sideways
        so = e[np.ix_(rows, out_c)].mean(1)
        si = e[np.ix_(rows, in_c)].mean(1)
        cross.append(float(np.max(np.minimum(so, si))))
    m["cross_L"], m["cross_R"] = cross
    return m


# ---------------------------------------------------------------- the rules

def layout_score(m: dict) -> float | None:
    """One layout score in [0, 1] (PREREG section 3): the mean of four parts, each in [0, 1]:
    (1) the border pair: the smaller of the two stripe borders' signed support, clipped to [0, 0.5], / 0.5 (signed:
        a border of the wrong color order reads below 0; the decoys of a horizontal border are the border itself, so
        the support is used, not its margin over the decoys);
    (2) the stripe's height over the side pair's width against the row's: 1 at a ratio of 1, falling linearly to 0 at
        a factor of 2 either way (|log2 hw|);
    (3) the body above and below alike: 1 - agree, clipped to [0, 1];
    (4) the stripe reaches a side: the larger of reach_L and reach_R.
    A part that cannot be read is left out of the mean; None when none can."""
    parts = []
    a, b = m.get("s_su"), m.get("s_sl")
    if a is not None and b is not None:
        parts.append(min(max(min(a, b), 0.0), 0.5) / 0.5)
    if m.get("hw") is not None and m["hw"] > 0:
        parts.append(max(0.0, 1.0 - abs(math.log2(m["hw"]))))
    if m.get("agree") is not None:
        parts.append(min(max(1.0 - m["agree"], 0.0), 1.0))
    r = [m.get("reach_L"), m.get("reach_R")]
    r = [v for v in r if v is not None]
    if r:
        parts.append(max(r))
    return float(np.mean(parts)) if parts else None


def runs_on(m: dict, cfg: ShapeConfig) -> bool:
    """Rank 3a: both sides are seen on the barrel (above their decoys) and both go on above the top at least
    ``run_on`` x as strongly."""
    for k in ("L", "R"):
        side = "left" if k == "L" else "right"
        sv, mv, av = m.get("s_" + side), m.get("m_" + side), m.get("above_" + k)
        if sv is None or mv is None or av is None or mv <= 0 or av < cfg.run_on * sv:
            return False
    return True


def box_above(box, others, m: dict) -> bool:
    """Another box sits on top of this one: its bottom within [top - 0.5 H, top + 0.25 H] and it covers half of this
    box's width."""
    x0, _, x1, _ = box
    top, H = m["top"], m["H"]
    for o in others:
        ox0, _, ox1, oy1 = o
        if top - 0.5 * H <= oy1 <= top + 0.25 * H and min(x1, ox1) - max(x0, ox0) >= 0.5 * (x1 - x0):
            return True
    return False


def decide(m: dict | None, checks: str, cfg: ShapeConfig, box=None, others=()) -> list[str]:
    """What removes a box (empty = kept), PREREG section 3. ``checks``: "s2" (rank 2: ``m2 <= tau2``), "s3" (rank 3:
    the sides run on with no top edge and no box on top (3a), or the layout score under ``layout_min`` (3b)), "s23"
    (3a, or the soft score under ``soft_min``). ``box`` and ``others`` (boxes x0, y0, x1, y1) are for 3a only."""
    if m is None:
        return []
    why = []
    if checks == "s2":
        if m.get("m2") is not None and m["m2"] <= cfg.tau2:
            why.append("outline_at_decoy")
    if checks in ("s3", "s23"):
        if runs_on(m, cfg) and (m.get("m_top") is None or m["m_top"] <= 0) and not (box is not None and box_above(box, others, m)):
            why.append("runs_on")
    if checks == "s3":
        ls = layout_score(m)
        if ls is not None and ls < cfg.layout_min:
            why.append("layout")
    if checks == "s23":
        sc = soft_score(m)
        if sc is not None and sc < cfg.soft_min:
            why.append("soft")
    return why


def soft_score(m: dict) -> float | None:
    """The combined soft score (PREREG section 3): the mean of the rank 2 part (the outer margin m2 clipped to
    [-0.2, 0.2] and mapped to [0, 1]) and the layout score."""
    ls = layout_score(m)
    if m.get("m2") is None and ls is None:
        return None
    parts = []
    if m.get("m2") is not None:
        parts.append((min(max(m["m2"], -0.2), 0.2) + 0.2) / 0.4)
    if ls is not None:
        parts.append(ls)
    return float(np.mean(parts))


# ---------------------------------------------------------------- applying the checks to a version's boxes

def filter_boxes(rgb: np.ndarray, boxes: list, selected, checks: str, cam: geo.CameraModel,
                 cfg: ShapeConfig = ShapeConfig(), log: list | None = None) -> list:
    """``boxes`` without the selected boxes the checks refuse. ``selected``: one bool per box (the boxes a looser
    proposer added, or all). Unselected boxes are never touched. ``log``: one dict per selected box."""
    sel = list(selected)
    if not any(sel):
        return list(boxes)
    mp = maps(rgb, cfg)
    out = []
    for i, b in enumerate(boxes):
        if not sel[i]:
            out.append(b)
            continue
        m = measure(mp, b.bbox, b.color, cam, cfg)
        others = [o.bbox for j, o in enumerate(boxes) if j != i]
        why = decide(m, checks, cfg, b.bbox, others)
        if log is not None:
            log.append({"bbox": list(b.bbox), "color": b.color, "source": b.source, "why": why, "m": m})
        if not why:
            out.append(b)
    return out


_CACHE: dict = {}


def _cached(key: str, frame, hints, fn) -> list:
    """``fn(frame, hints)``, kept for the last few frames: the versions s2, s3 and s23 of one base, run on the same frame
    object in one process, share the base's boxes (and the twin's). Speed only: the answer is the same."""
    if hints:
        return list(fn(frame, hints))
    k = (key, id(frame))
    hit = _CACHE.get(k)
    if hit is not None and hit[0] is frame:
        return list(hit[1])
    out = list(fn(frame, hints))
    _CACHE[k] = (frame, out)
    while len(_CACHE) > 16:
        _CACHE.pop(next(iter(_CACHE)))
    return list(out)


def wrap(detect, spec: dict, make, cam: geo.CameraModel):
    """A version's ``detect(frame, hints)`` with the shape checks after it (``spec["shape"]``: ``checks`` "s2" | "s3" |
    "s23"; ``on`` "half" (boxes of the half pass), "patch" (boxes not on any box of the same version without its
    ``sized`` color step), "all"; any ``ShapeConfig`` field)."""
    import json
    sh = dict(spec["shape"])
    checks, on = sh.pop("checks"), sh.pop("on")
    cfg = replace(ShapeConfig(), **{k: (tuple(v) if isinstance(v, list) else v) for k, v in sh.items()})
    inner_key = json.dumps({k: v for k, v in spec.items() if k != "shape"}, sort_keys=True)
    twin, twin_key = None, None
    if on == "patch":
        tspec = {k: v for k, v in spec.items() if k not in ("sized", "shape")}
        twin, twin_key = make(tspec), json.dumps(tspec, sort_keys=True)

    def detect2(frame, hints=()):
        boxes = _cached(inner_key, frame, hints, detect)
        if on == "half":
            sel = [b.source == HALF_SOURCE for b in boxes]
        elif on == "patch":
            ref = _cached(twin_key, frame, hints, twin)
            from . import counting as ct
            sel = [not any(o.color == b.color and ct.is_on(b, o) for o in ref) for b in boxes]
        elif on == "all":
            sel = [True] * len(boxes)
        else:
            raise ValueError(f"shape: on = {on!r}")
        return filter_boxes(frame.rgb, boxes, sel, checks, cam, cfg)
    return detect2
