"""EXPERIMENT (2026-12-09, research shortlist rank 5): a stripe contrast that glare cannot fake. OFF by default:
nothing here runs unless ``ContrastConfig.x_glare_min`` (or a measuring script) asks for it.

Why. Stage 11 reads ``log((R + 8) / (B + 8))``. Glare on a glossy barrel adds the light's own color, close to equal
amounts of R, G and B after white balance. An added constant pulls every ratio toward 1, so the stripe-against-body
difference shrinks under glare. A DIFFERENCE of channels does not change at all when the same amount is added to all
three.

What. For one image row taken as a stripe's middle (the bands of ``contrast.row_bands``), in one column:

1. The mean R, G and B of the stripe band S and the two body bands U (above) and L (below), over the usable pixels
   (the same pixels ``contrast.band_means`` reads: dark and clipped ones left out; clipped glare holds nothing).
2. Each band's color as a point in the plane of two opponent channels, ``o1 = (R - B) / sqrt 2`` and
   ``o2 = (R + B - 2G) / sqrt 6``. Both are blind to an equal amount added to R, G and B: glare is gone here by
   construction. The length of ``o`` is the band's distance from gray in RGB units ("chroma").
3. Shading (a band in shadow, or lit more) multiplies a color by a positive number: it moves ``o`` along its own
   direction and never past gray. So the part of the stripe's ``o`` that no shading of the body's ``o`` explains is
   ``o(S) - max(0, <o(S), unit o(X)>) unit o(X)``; and the same with stripe and body swapped. The smaller of the two
   is the PAINT difference of the pair: what neither glare nor shading can make.
4. The score of the sandwich: the smaller paint difference of (S, U) and (S, L), when the stripe is on the same side
   of both bodies in ``o1`` (bluer than both: an orange barrel; redder than both: a blue barrel), divided by
   ``max(largest chroma of the three bands, c0)``. The division makes it independent of exposure; dividing by chroma
   and not by brightness keeps glare out of it too (glare raises brightness, not chroma). ``c0`` keeps nearly gray
   bands (a gray table, chroma of a few units) from making a big ratio out of small numbers.

``g2`` is that score. ``g1`` divides the same paint difference by the bands' mean brightness instead (the research
report's wording); it is computed for the measuring table only.

No pixel is changed; nothing is learned.
"""
from __future__ import annotations

import numpy as np

SQ2, SQ6 = float(np.sqrt(2.0)), float(np.sqrt(6.0))


def opponent(r, g, b):
    """(o1, o2): two channels blind to an equal amount added to R, G and B, orthonormal (length = RGB distance from gray)."""
    return (r - b) / SQ2, (r + b - 2.0 * g) / SQ6


def unexplained(a1, a2, b1, b2, eps: float = 1e-6):
    """Length of the part of chroma ``a`` that no positive scaling of chroma ``b`` explains:
    ``|a - max(0, <a, b/|b|>) b/|b||``. A gray ``b`` (length under ``eps``) explains nothing."""
    nb = np.hypot(b1, b2)
    ok = nb > eps
    inv = np.where(ok, 1.0 / np.maximum(nb, eps), 0.0)
    u1, u2 = b1 * inv, b2 * inv
    p = np.maximum(a1 * u1 + a2 * u2, 0.0)
    return np.hypot(a1 - p * u1, a2 - p * u2)


def paint_diff(s, x):
    """The paint difference of two band colors ``s`` and ``x`` (each a pair (o1, o2)): the smaller of the two
    unexplained parts (s given x, x given s)."""
    return np.minimum(unexplained(s[0], s[1], x[0], x[1]), unexplained(x[0], x[1], s[0], s[1]))


def band_colors(rgb: np.ndarray, good: np.ndarray, rb, cfg):
    """Per pixel (y, x): the mean (R, G, B) of the stripe band, upper body band and lower body band that row y predicts,
    in column x, over usable pixels; and ``valid`` (as ``contrast.band_means``). Returns (S, U, L, valid), each band
    an H x W x 3 float array."""
    from . import contrast as cn
    x = np.asarray(rgb, np.float64)
    out = [[], [], []]
    valid = None
    for k in range(3):
        S, U, L, v = cn.band_means(x[..., k], good, rb, cfg)
        for i, a in enumerate((S, U, L)):
            out[i].append(a)
        valid = v
    return np.stack(out[0], -1), np.stack(out[1], -1), np.stack(out[2], -1), valid


def scores(rgb: np.ndarray, good: np.ndarray, rb, cfg, c0: float = 20.0, v_floor: float = 25.0):
    """Per pixel the signed glare-proof sandwich score: ``g2`` (paint difference / max(chroma, c0)) and ``g1`` (paint
    difference / mean brightness of the three bands, at least ``v_floor``). Positive: the stripe band is bluer than
    both body bands in ``o1`` (an orange barrel); negative: redder (a blue barrel); 0 where the bands disagree or
    are not valid."""
    S, U, L, valid = band_colors(rgb, good, rb, cfg)
    oS, oU, oL = opponent(*np.moveaxis(S, -1, 0)), opponent(*np.moveaxis(U, -1, 0)), opponent(*np.moveaxis(L, -1, 0))
    du, dl = oU[0] - oS[0], oL[0] - oS[0]
    sign = np.where((du > 0) & (dl > 0), 1.0, np.where((du < 0) & (dl < 0), -1.0, 0.0))
    paint = np.minimum(paint_diff(oS, oU), paint_diff(oS, oL))
    chroma = np.maximum(np.maximum(np.hypot(*oS), np.hypot(*oU)), np.hypot(*oL))
    bright = (S.mean(-1) + U.mean(-1) + L.mean(-1)) / 3.0
    g2 = np.where(valid, sign * paint / np.maximum(chroma, c0), 0.0)
    g1 = np.where(valid, sign * paint / np.maximum(bright, v_floor), 0.0)
    return g2, g1


def strengths(score: np.ndarray, rb) -> dict:
    """Per color, the mean of the score's size over the counting window (as ``contrast.respond`` does for its own
    score): ``{ORANGE: map, BLUE: map}``."""
    from . import contrast as cn
    from .io import BLUE, ORANGE
    return {color: cn._hmean(np.maximum(sgn * score, 0.0), rb.half) for color, sgn in ((ORANGE, 1.0), (BLUE, -1.0))}
