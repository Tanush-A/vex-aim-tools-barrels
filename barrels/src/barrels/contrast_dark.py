"""EXPERIMENT M2 (2026-12-20, experiments/2026-12-20_m2_dark_bands): stage 11's comparison on dark bands.

Off by default; nothing that runs by default reaches this file.

Stage 11 (``contrast.py``) compares a stripe band with the body band above it and the one below it in the channel
``log((R + 8) / (B + 8))``, per pixel, pixels darker than 25 left out, and asks both sides for 1.15. Two things in that
hurt a dark barrel. The ``+ 8`` pulls a dark ratio toward 0 (R 12 against B 4 reads 0.51, not 1.10). And a band whose
pixels are mostly under 25 is not read at all.

This module reads the same three bands another way (the research note of 2026-12-12, rule C):

1. **Sums before the log.** Per band, R and B are averaged over the band's rows and the counting window's columns
   first; one log ratio per band: ``log((mean R + o) / (mean B + o))`` with a small offset ``o``. No pixel is left
   out for being dark (a clipped pixel still is). A dark pixel adds little to a sum, so it counts for what it is worth.
2. **Both sides, as stage 11.** The two sides are (upper band - stripe band) and (lower band - stripe band). Both must
   have the sign of the barrel's color and both must pass the floor. Nothing is asymmetric.
3. **A floor per side in units of that side's own noise.** The camera-matched noise model (``camnoise.py``, "cal")
   says how much a pixel's R and B move at its brightness, how alike neighbouring pixels move, and how alike the
   channels move. From that, the spread of each side's value follows by arithmetic (``side_sigma``): a mean over a
   dark band moves more, in log units, than a mean over a bright one. A side passes when it is at least the fixed
   floor AND at least ``k`` times its own spread.

``sums`` and ``read`` are the measuring half (used by the experiment's ``measure.py``); ``extend`` (added after the
plan was committed) is the detector half.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

import numpy as np

from . import camnoise as cm
from . import contrast as cn
from . import geometry as geo
from .io import BLUE, ORANGE

MEAN_FLOOR = 0.5                # a band mean (plus the offset) under half a count reads as half a count: the log stays finite
BANDS = ("stripe", "upper", "lower")


# ---------------------------------------------------------------- 1. the sums

def keep(rgb: np.ndarray, clip: int = 250) -> np.ndarray:
    """Pixels that are not clipped (no channel at or above ``clip``). Dark pixels stay."""
    return np.asarray(rgb).max(-1) < clip


def _vsum(a: np.ndarray) -> np.ndarray:
    out = np.zeros((a.shape[0] + 1,) + a.shape[1:], np.float64)
    np.cumsum(a, axis=0, out=out[1:])
    return out


def _hsum(a: np.ndarray, half: np.ndarray, rows: np.ndarray) -> np.ndarray:
    """Per row y of ``rows``, the sum of ``a`` over the columns x - half[y] .. x + half[y] (clipped at the frame; a sum,
    so the part outside the frame adds nothing). Other rows are 0."""
    h, w = a.shape
    out = np.zeros((h, w), np.float64)
    if rows.size == 0:
        return out
    cs = np.zeros((rows.size, w + 1), np.float64)
    np.cumsum(a[rows], axis=1, out=cs[:, 1:])
    x = np.arange(w)
    hr = np.asarray(half)[rows]
    for k in np.unique(hr):
        g = np.flatnonzero(hr == k)
        hi, lo = np.clip(x + k + 1, 0, w), np.clip(x - k, 0, w)
        out[rows[g]] = cs[g][:, hi] - cs[g][:, lo]
    return out


def sigma_planes(rgb: np.ndarray, kind: str) -> tuple:
    """(sd of R, sd of B) per pixel under the camera-matched model: one number per channel in a dim scene, a number by
    the pixel's own level (32-level bins) in a bright one. Floats for a dim scene, H x W arrays for a bright one."""
    if kind != "bright":
        return float(cm.CAL_DIM["R"]), float(cm.CAL_DIM["B"])
    x = np.asarray(rgb)
    out = []
    for c, nm in ((0, "R"), (2, "B")):
        tab = np.asarray(cm.CAL_BRIGHT[nm], np.float64)
        out.append(tab[np.clip(x[..., c].astype(np.int64) // 32, 0, len(tab) - 1)])
    return out[0], out[1]


def scene_of(rgb: np.ndarray) -> str:
    """"bright" or "dim": which noise table the camera-matched model uses for this photo (``camnoise.scene``)."""
    return cm.scene(np.ascontiguousarray(np.asarray(rgb)[..., ::-1]).astype(np.uint8))


@dataclass
class Sums:
    """What one picture's bands add up to; nothing here depends on the offset. Lists are per band, in the order
    stripe, upper, lower; every array is H x W (the value at (y, x) is for the stripe point (y, x))."""
    rb: cn.RowBands
    keep: np.ndarray                # H x W bool: not clipped
    valid: np.ndarray               # H x W bool: in this column all three bands have enough pixels
    col: list                       # per band (sum R, sum B, n) of the band's rows in this column
    win: list                       # per band (mean R, mean B, n pixels) over the counting window's valid columns
    sig: list                       # per band (mean sd of R, mean sd of B) of the model over the same pixels
    bright: list | None             # per band the mean of the pixels' brightest channel (only when asked for)
    kind: str                       # the scene class of the noise model


def sums(rgb: np.ndarray, cam: geo.CameraModel = geo.AIM_4A8B6118_BOXFIT, cfg: cn.ContrastConfig = cn.ContrastConfig(),
         rb: cn.RowBands | None = None, kind: str | None = None, bright: bool = False) -> Sums:
    rgb = np.asarray(rgb)
    h = rgb.shape[0]
    rb = rb or cn.row_bands(cam, h, cfg)
    kind = kind or scene_of(rgb)
    kp = keep(rgb, cfg.clip)
    x = rgb.astype(np.float64)
    sR, sB = sigma_planes(rgb, kind)
    planes = [x[..., 0], x[..., 2]]
    if kind == "bright":
        planes += [sR, sB]
    if bright:
        planes.append(x.max(-1))
    cs = [_vsum(np.where(kp, p, 0.0)) for p in planes]
    cn_ = _vsum(kp.astype(np.float64))
    col, ncol, extra = [], [], []
    valid = np.repeat(rb.ok[:, None], rgb.shape[1], axis=1)
    for a, b in ((rb.s0, rb.s1), (rb.u0, rb.u1), (rb.l0, rb.l1)):
        n = cn_[b] - cn_[a]
        col.append((cs[0][b] - cs[0][a], cs[1][b] - cs[1][a], n))
        extra.append([c[b] - c[a] for c in cs[2:]])
        valid = valid & (n >= cfg.band_valid * np.maximum(b - a, 1)[:, None])
    rows = np.flatnonzero(rb.ok)
    win, sig, br = [], [], []
    for (r, b_, n), ex in zip(col, extra):
        N = _hsum(np.where(valid, n, 0.0), rb.half, rows)
        Nn = np.maximum(N, 1.0)
        win.append((_hsum(np.where(valid, r, 0.0), rb.half, rows) / Nn, _hsum(np.where(valid, b_, 0.0), rb.half, rows) / Nn, N))
        ex = list(ex)
        if kind == "bright":
            sig.append((_hsum(np.where(valid, ex[0], 0.0), rb.half, rows) / Nn, _hsum(np.where(valid, ex[1], 0.0), rb.half, rows) / Nn))
            ex = ex[2:]
        else:
            sig.append((sR, sB))
        if bright:
            br.append(_hsum(np.where(valid, ex[0], 0.0), rb.half, rows) / Nn)
    return Sums(rb, kp, valid, col, win, sig, br if bright else None, kind)


# ---------------------------------------------------------------- 2. the noise of a side

@lru_cache(maxsize=16)
def gammas(cam: geo.CameraModel, h: int, cfg: cn.ContrastConfig) -> dict:
    """How much averaging over a band shrinks the model's noise, per row taken as a stripe's middle. The model's noise
    is alike between neighbours (a sum of three blurred white noises, ``camnoise.CAL_PARTS``), so a mean over n pixels
    keeps much more than 1 / n of a pixel's variance. ``G["SS"][y]`` = the variance of the stripe band's window mean as
    a share of one pixel's variance; ``UU``, ``LL`` the body bands; ``US``, ``LS`` = the same for the covariance of a
    body band's mean with the stripe band's (they are a few rows apart and share the coarse part of the noise).
    Pure geometry and the model's shape: the same for every frame of one camera."""
    rb = cn.row_bands(cam, h, cfg)
    out = {k: np.zeros(h, np.float64) for k in ("SS", "UU", "LL", "US", "LS")}
    gx_memo: dict = {}

    def gx(n: int, s: float) -> float:
        if (n, s) not in gx_memo:
            d = np.arange(-(n - 1), n, dtype=np.float64)
            gx_memo[(n, s)] = float(((n - np.abs(d)) * np.exp(-d * d / (4 * s * s))).sum() / n ** 2)
        return gx_memo[(n, s)]

    def gy(a: tuple, b: tuple, s: float) -> float:
        i = np.arange(a[0], a[1], dtype=np.float64)[:, None]
        j = np.arange(b[0], b[1], dtype=np.float64)[None, :]
        return float(np.exp(-(i - j) ** 2 / (4 * s * s)).mean())

    for y in np.flatnonzero(rb.ok):
        n = 2 * int(rb.half[y]) + 1
        S, U, L = (int(rb.s0[y]), int(rb.s1[y])), (int(rb.u0[y]), int(rb.u1[y])), (int(rb.l0[y]), int(rb.l1[y]))
        for key, (a, b) in (("SS", (S, S)), ("UU", (U, U)), ("LL", (L, L)), ("US", (U, S)), ("LS", (L, S))):
            out[key][y] = sum(share * gx(n, sx) * gy(a, b, sy) for share, sx, sy in cm.CAL_PARTS)
    for a in out.values():
        a.setflags(write=False)
    return out


def _ratio(r: np.ndarray, b: np.ndarray, offset: float) -> np.ndarray:
    return np.log(np.maximum(r + offset, MEAN_FLOOR) / np.maximum(b + offset, MEAN_FLOOR))


def side_sigma(sm: Sums, G: dict, offset: float) -> tuple[np.ndarray, np.ndarray]:
    """(spread of the upper side, spread of the lower side) per stripe point, in the channel's log units. A side is
    ``log((R_body + o) / (B_body + o)) - log((R_stripe + o) / (B_stripe + o))`` of four window means. Each mean moves
    by (the model's pixel sd) x sqrt(the band's ``gammas`` share); a small move d of a mean m moves its log by
    d / (m + o). Moves of R and B of one band are alike by the model's shared share (0.513) and partly cancel in the
    ratio; moves of the body band and the stripe band are alike by ``US`` / ``LS`` and partly cancel in the difference.
    The frame's one gain cancels in a ratio and is left out."""
    s = cm.CAL_CHANNEL_SHARED
    (rS, bS, _), (rU, bU, _), (rL, bL, _) = sm.win
    (sRS, sBS), (sRU, sBU), (sRL, sBL) = sm.sig
    aRS = sRS / np.maximum(rS + offset, MEAN_FLOOR)
    aBS = sBS / np.maximum(bS + offset, MEAN_FLOOR)
    gSS = G["SS"][:, None]
    out = []
    for (r, b, sR, sB, gBB, gBS) in ((rU, bU, sRU, sBU, G["UU"][:, None], G["US"][:, None]), (rL, bL, sRL, sBL, G["LL"][:, None], G["LS"][:, None])):
        aR = sR / np.maximum(r + offset, MEAN_FLOOR)
        aB = sB / np.maximum(b + offset, MEAN_FLOOR)
        var = (aR ** 2 + aB ** 2 - 2 * s * aR * aB) * gBB + (aRS ** 2 + aBS ** 2 - 2 * s * aRS * aBS) * gSS \
            - 2 * (aR * aRS + aB * aBS - s * aR * aBS - s * aB * aRS) * gBS
        out.append(np.sqrt(np.maximum(var, 0.0)))
    return out[0], out[1]


# ---------------------------------------------------------------- 3. the reading at one offset

@dataclass
class Reading:
    """One picture read at one offset. ``du``, ``dl``: the upper and the lower side (body minus stripe, from window
    means; positive = the stripe is bluer than that body band), 0 where the row holds no stripe or a band is empty.
    ``su``, ``sl``: each side's spread under the noise model. ``share``: per color, the share of the window's columns
    whose own column reading passes ``margin`` on both sides (stage 11's width test, in this channel). ``score``: that
    per-column sandwich (signed)."""
    offset: float
    du: np.ndarray
    dl: np.ndarray
    su: np.ndarray
    sl: np.ndarray
    share: dict
    score: np.ndarray
    sm: Sums


def read(sm: Sums, cam: geo.CameraModel, cfg: cn.ContrastConfig, offset: float) -> Reading:
    rb = sm.rb
    # per column, for the width test
    S, U, L = (np.where(n > 0, _ratio(r / np.maximum(n, 1.0), b / np.maximum(n, 1.0), offset), 0.0) for r, b, n in sm.col)
    score = cn.sandwich(S, U, L, sm.valid)
    share = {}
    for color, sgn in ((ORANGE, 1.0), (BLUE, -1.0)):
        share[color] = cn._hmean((sgn * score > cfg.margin).astype(np.float64), rb.half)
    # per window
    (rS, bS, nS), (rU, bU, nU), (rL, bL, nL) = sm.win
    ok = (nS > 0) & (nU > 0) & (nL > 0)
    wS = _ratio(rS, bS, offset)
    du = np.where(ok, _ratio(rU, bU, offset) - wS, 0.0)
    dl = np.where(ok, _ratio(rL, bL, offset) - wS, 0.0)
    su, sl = side_sigma(sm, gammas(cam, sm.keep.shape[0], cfg), offset)
    return Reading(offset, du, dl, su, sl, share, score, sm)


def strength(rd: Reading, k: float = 0.0) -> dict:
    """Per color, the smaller of the two sides where both have the color's sign and each is at least ``k`` times its
    own spread; 0 elsewhere. (Orange barrel: positive sides; blue barrel: negative.)"""
    out = {}
    for color, sgn in ((ORANGE, 1.0), (BLUE, -1.0)):
        a, b = sgn * rd.du, sgn * rd.dl
        okk = (a > 0) & (b > 0)
        if k > 0:
            okk &= (a >= k * rd.su) & (b >= k * rd.sl)
        out[color] = np.where(okk, np.minimum(a, b), 0.0)
    return out


def as_response(rgb: np.ndarray, rd: Reading, cfg: cn.ContrastConfig, k: float = 0.0) -> cn.Response:
    """The reading in the shape ``contrast.find``, ``measure`` and ``paint`` take. ``good`` = every pixel that is not
    clipped (dark pixels are read); ``chan`` = stage 11's own per-pixel channel (for its "reddish at all" check)."""
    return cn.Response(cn.channel(rgb, cfg.offset), rd.sm.keep, rd.score, rd.share, strength(rd, k), rd.sm.rb, None, None, None, None, rgb)


# ---------------------------------------------------------------- 4. the detector half (added after PREREG.md was committed)

def dark_window(sm: Sums, cfg: cn.ContrastConfig) -> np.ndarray:
    """H x W bool: the stripe points where the dark-band reading is used (``sm`` made with ``bright=True``).

    DARK: the darkest of the three bands has a mean brightness (the pixels' brightest channel) under ``cfg.v_min``,
    stage 11's own brightness floor: the windows stage 11 mostly cannot read. Everywhere else stage 11's own reading
    stands. RATIO (``cfg.x_dark_ratio`` above 0): the brightest band is at most that many times as bright as the
    darkest, brightness = the mean of the band's R mean and B mean. A barrel's bands are two paints in one light; a
    black band beside bright ones is a black thing (black reads as neutral, and neutral is "bluer" than orange)."""
    v = np.stack(sm.bright)
    ok = (sm.win[0][2] > 0) & (sm.win[1][2] > 0) & (sm.win[2][2] > 0) & (v.min(0) < cfg.v_min)
    if cfg.x_dark_ratio > 0:
        m = np.stack([(r + b) / 2 for r, b, _ in sm.win])
        ok &= m.max(0) <= cfg.x_dark_ratio * np.maximum(m.min(0), MEAN_FLOOR)
    return ok


def orange_part(rgb: np.ndarray, kp: np.ndarray, c: cn.Candidate, rb: cn.RowBands, offset: float) -> float | None:
    """The channel of the part of candidate ``c`` that should be orange (an orange barrel's body: the mean of its two
    body cells; a blue barrel's stripe), read as this module reads a band: mean R and mean B of the not-clipped pixels
    of a cell (the middle 60 % of the predicted width, the band's rows), then ``log((mean R + o) / (mean B + o))``.
    None when a cell has under 4 such pixels. Stage 11 reads the same cells per pixel at offset 8, where a dark orange
    is squeezed under its 0.8."""
    h, w = kp.shape
    y = c.row
    xa, xb = max(0, int(round(c.x + 0.5 - 0.3 * c.width))), min(w, int(round(c.x + 0.5 + 0.3 * c.width)))

    def cell(a: int, b: int) -> float | None:
        g = kp[a:b, xa:xb]
        if xb <= xa or int(g.sum()) < 4:
            return None
        px = np.asarray(rgb)[a:b, xa:xb][g].astype(np.float64)
        return float(_ratio(px[:, 0].mean(), px[:, 2].mean(), offset))
    if c.color == BLUE:
        return cell(rb.s0[y], rb.s1[y])
    u, lo = cell(rb.u0[y], rb.u1[y]), cell(rb.l0[y], rb.l1[y])
    return None if u is None or lo is None else (u + lo) / 2


def extend(rgb: np.ndarray, out: np.ndarray, free: np.ndarray, cands: list, cam: geo.CameraModel, cfg: cn.ContrastConfig,
           skip_boxes: tuple = (), feat: np.ndarray | None = None) -> list:
    """The dark-band candidates of one picture, painted into ``out`` (the mask stage 11 painted; only pixels where
    ``free`` is True are written). ``cands``: stage 11's candidates (and the one-sided ones); ``skip_boxes``: the boxes
    already found. In order:

    1. the bands read as sums at ``cfg.x_dark_offset`` (``sums``, ``read``);
    2. a point is strong where both sides have the color's sign, each is at least ``cfg.x_dark_k`` times its own spread
       (``strength``), and the window is dark with no band far darker than the others (``dark_window``);
    3. ``contrast.find`` with stage 11's own numbers (width share, ``strength_min`` on the smaller side);
    4. a candidate whose stripe point lies in a found box (``found_already``) or in an earlier candidate's predicted
       box (``stage11_here``) is left alone;
    5. ``contrast.measure`` with dark pixels read; its "reddish at all" check is asked of ``orange_part`` (this
       reading's channel) with stage 11's number;
    6. ``contrast.paint``, dark pixels paintable.

    Returns the new candidates; each has ``info["dark"]`` and ``info["painted"]`` (0 = left alone or refused, see
    ``info["reasons"]``). The caller runs stages 1 to 10 on the mask and adds a box only where none was found."""
    rgb = np.asarray(rgb)
    sm = sums(rgb, cam, cfg, bright=True)
    rd = read(sm, cam, cfg, cfg.x_dark_offset)
    gate = dark_window(sm, cfg)
    st = {color: np.where(gate, s, 0.0) for color, s in strength(rd, cfg.x_dark_k).items()}
    if not any(bool((s >= cfg.strength_min).any()) for s in st.values()):
        return []
    resp = cn.Response(cn.channel(rgb, cfg.offset), sm.keep, rd.score, rd.share, st, sm.rb, None, None, None, None, rgb)
    new = cn.find(rgb, cam, cfg, resp=resp)
    for c in new:
        if any(cn._inside(b, c.x, c.row) for b in skip_boxes):
            c.info = {"reasons": ["found_already"], "painted": 0, "dark": True}
            continue
        if any(cn._inside(k.box, c.x, c.row) for k in cands):
            c.info = {"reasons": ["stage11_here"], "painted": 0, "dark": True}
            continue
        if feat is None:
            feat = cn.features(rgb, cfg.feat_offset, cfg.bright)
        info = cn.measure(c, resp, feat, cfg)
        if "unreadable" not in info["reasons"] and not cfg.x_orange_vs_table:
            op = orange_part(rgb, sm.keep, c, sm.rb, cfg.x_dark_offset)
            info["orange_part"] = op
            info["reasons"] = [r for r in info["reasons"] if r != "orange_min"] + ([] if op is not None and op >= cfg.orange_min else ["orange_min"])
        c.info["dark"] = True
        c.info["painted"] = cn.paint(c, feat, resp.good, out, cfg, free)
    return new
