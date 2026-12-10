"""Stage 11's band means as weighted evidence (EXPERIMENT R6, 2026-12-09; plan: experiments/2026-12-09_r6_weighted/PREREG.md).

Today (``contrast.band_means``) every pixel gets its own red-against-blue value ``log((R + 8) / (B + 8))``, a pixel
whose brightest channel is under 25 is dropped, and a band mean is the mean of the per-pixel logs. On the dark ottoman
80 to 100 % of a blue body's pixels fall under that floor, so the band is "unreadable" although the color difference
is about ten times the pixel noise (experiment 2026-11-27, contrast gaps, ``dark.md``).

Here nothing is dropped for being dark. Per band (the same rows ``contrast.row_bands`` predicts, in one column):

    value = log((sum R + o n) / (sum B + o n))         n = the band's pixels that are not clipped (no channel >= 250)

A dark pixel adds little to the sums, so it counts for what it is worth; a log is taken once per band, not per pixel.
The sandwich, the share of the counting window and the strength are then today's (``contrast.sandwich``, ``_hmean``).

**Its own noise figure.** Over the counting window (the band's rows x the window's columns) the same sums give one
value per band, and the camera-noise model of the judge (``experiments/2026-12-03_flicker/metric.py`` ``noisy``:
each channel of each pixel + a normal error of sigma 2.0, and a gain within 3 %, which cancels in a ratio) gives its
variance: Var(log(sum R + o n)) = n sigma^2 / (sum R + o n)^2, the same for B. A side of the sandwich (upper minus
stripe, lower minus stripe) has the variance of its two bands added. ``z`` = the smaller side in units of its own
noise, with the sign of the color (positive: the band is bluer than both, an orange barrel). The noise figure is the
SIMULATED model, not a measurement of this camera.

Nothing here writes a pixel. Pure numpy; nothing is fitted.
"""
from __future__ import annotations

import numpy as np

from . import contrast as cn
from . import geometry as geo
from .io import BLUE, ORANGE


def _vsum(a: np.ndarray) -> np.ndarray:
    out = np.zeros((a.shape[0] + 1,) + a.shape[1:], np.float64)
    np.cumsum(a, axis=0, out=out[1:])
    return out


def _hsum(a: np.ndarray, half: np.ndarray) -> np.ndarray:
    """Per row y, the sum of ``a`` over the columns x - half[y] .. x + half[y], clipped at the frame (a sum, not a
    mean: the part outside the frame adds nothing)."""
    h, w = a.shape
    cs = np.zeros((h, w + 1), np.float64)
    np.cumsum(a, axis=1, out=cs[:, 1:])
    out = np.zeros((h, w), np.float64)
    x = np.arange(w)
    half = np.asarray(half)
    for k in np.unique(half):
        g = np.flatnonzero(half == k)
        hi, lo = np.clip(x + k + 1, 0, w), np.clip(x - k, 0, w)
        out[g] = cs[g][:, hi] - cs[g][:, lo]
    return out


def band_sums(rgb: np.ndarray, rb: cn.RowBands, clip: int = 250):
    """Per band (stripe, upper, lower), per pixel (y, x): (sum R, sum B, n) over the band rows that row y predicts in
    column x, clipped pixels left out. Three tuples of H x W float64 arrays."""
    x = np.asarray(rgb, np.float64)
    keep = np.asarray(rgb).max(-1) < clip
    cs = [_vsum(np.where(keep, x[..., 0], 0.0)), _vsum(np.where(keep, x[..., 2], 0.0)), _vsum(keep.astype(np.float64))]
    out = []
    for a, b in ((rb.s0, rb.s1), (rb.u0, rb.u1), (rb.l0, rb.l1)):
        out.append(tuple(c[b] - c[a] for c in cs))
    return out


def log_ratio(sr: np.ndarray, sb: np.ndarray, n: np.ndarray, offset: float) -> np.ndarray:
    """``log((sum R + o n) / (sum B + o n))``, 0 where the band is empty. With ``offset`` 0 a band whose blue (or red)
    sum is 0 has no ratio: it is floored at a tenth of a count per pixel, so the log stays finite."""
    num = np.maximum(sr + offset * n, 0.1 * np.maximum(n, 1.0))
    den = np.maximum(sb + offset * n, 0.1 * np.maximum(n, 1.0))
    return np.where(n > 0, np.log(num / den), 0.0)


def log_var(sr: np.ndarray, sb: np.ndarray, n: np.ndarray, offset: float, sigma: float) -> np.ndarray:
    """The model variance of ``log_ratio``: n sigma^2 (1 / (sum R + o n)^2 + 1 / (sum B + o n)^2); infinite when n is 0."""
    num = np.maximum(sr + offset * n, 0.1 * np.maximum(n, 1.0))
    den = np.maximum(sb + offset * n, 0.1 * np.maximum(n, 1.0))
    v = n * sigma ** 2 * (1.0 / num ** 2 + 1.0 / den ** 2)
    return np.where(n > 0, v, np.inf)


class WeightedResponse(cn.Response):
    """``contrast.Response`` plus, per color, ``z`` (the window's sandwich in units of its own model noise) and
    ``raw_strength`` (the strength before the noise check)."""


def respond(rgb: np.ndarray, cam: geo.CameraModel = geo.AIM_4A8B6118_BOXFIT, cfg: cn.ContrastConfig = cn.ContrastConfig(),
            rb: cn.RowBands | None = None, offset: float | None = None, sigma: float | None = None, k: float | None = None,
            good_vmin: int | None = None) -> WeightedResponse:
    """Steps 1 to 4 of ``contrast.respond`` with the band values from sums. ``strength`` is set to 0 wherever ``z`` is
    under ``k`` (so ``contrast.find`` needs no change: a window that is not ``k`` times its own noise is not strong).
    ``good`` (what ``measure`` and ``paint`` read) is today's usable-pixel test with the floor ``good_vmin``.
    Defaults come from ``cfg``'s ``x_w_*`` fields."""
    offset = cfg.x_w_offset if offset is None else offset
    sigma = cfg.x_w_sigma if sigma is None else sigma
    k = cfg.x_w_k if k is None else k
    good_vmin = cfg.x_w_vmin if good_vmin is None else good_vmin
    h = rgb.shape[0]
    rb = rb or cn.row_bands(cam, h, cfg)
    bands = band_sums(rgb, rb, cfg.clip)
    vals, valid = [], np.repeat(rb.ok[:, None], rgb.shape[1], axis=1)
    for (a, b), (sr, sb, n) in zip(((rb.s0, rb.s1), (rb.u0, rb.u1), (rb.l0, rb.l1)), bands):
        vals.append(log_ratio(sr, sb, n, offset))
        valid = valid & (n >= cfg.band_valid * np.maximum(b - a, 1)[:, None])
    S, U, L = vals
    score = cn.sandwich(S, U, L, valid)
    # the window: sums over the counting window's columns, one value and one model variance per band
    wv, wvar = [], []
    for sr, sb, n in bands:
        R_, B_, N_ = (_hsum(np.where(valid, a, 0.0), rb.half) for a in (sr, sb, n))
        wv.append(log_ratio(R_, B_, N_, offset))
        wvar.append(log_var(R_, B_, N_, offset, sigma))
    zu = (wv[1] - wv[0]) / np.sqrt(wvar[1] + wvar[0])
    zl = (wv[2] - wv[0]) / np.sqrt(wvar[2] + wvar[0])
    share, strength, raw, z = {}, {}, {}, {}
    for color, sgn in ((ORANGE, 1.0), (BLUE, -1.0)):
        s = np.maximum(sgn * score, 0.0)
        share[color] = cn._hmean((s > cfg.margin).astype(np.float64), rb.half)
        if cfg.x_pass_mean:
            raw[color] = cn._hmean(np.where(s > cfg.margin, s, 0.0), rb.half) / np.maximum(share[color], 1e-9)
        else:
            raw[color] = cn._hmean(s, rb.half)
        z[color] = np.nan_to_num(np.maximum(np.minimum(sgn * zu, sgn * zl), 0.0), nan=0.0, posinf=0.0)
        strength[color] = np.where(z[color] >= k, raw[color], 0.0)
    good_cfg = cn.ContrastConfig(v_min=good_vmin, clip=cfg.clip)
    r = WeightedResponse(np.asarray(cn.channel(rgb, cfg.offset)), cn.usable(rgb, good_cfg), score, share, strength, rb, S, U, L)
    r.z, r.raw_strength = z, raw
    return r
