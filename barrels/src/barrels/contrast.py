"""The stripe by color DIFFERENCE: a barrel the fixed colors missed, found from its stripe and painted in its own colors.

Part of what runs by default since 2026-11-27 (``pipeline.detect_frame``: color step, detector, then this). Judged in
experiment C4 (``experiments/2026-11-26_contrast`` on branch ``wip/exp-contrast``): leave one place out it found 155.3
of 172 placements against 133.8, 64 barrels gained, none lost, no box on an empty frame. The numbers below are the
setting the fold rule picks on all eight places. docs/DETECTOR-MAP.md, "Stage 11", walks through every check.

The fixed color step asks of every pixel "is this the home orange, is this the home blue". Under another light the
answer is no for one of a barrel's two colors, and the detector, which needs both, drops the barrel. This module asks
a question that the light mostly cancels out of: **is this band bluer (or redder) than what is right above it AND
right below it, by a margin, at the size its row predicts?**

One entry point: ``add_boxes(rgb, mask, boxes, cam, det_cfg)``. In the order the data flows:

1. ``channel``: red against blue, per pixel, without brightness: ``log((R + 8) / (B + 8))``. A change of light adds
   roughly a constant to it everywhere, and a difference between two bands removes a constant.
2. ``row_bands``: for every image row taken as the middle of a stripe, the camera model gives the barrel that would
   stand there: its stripe's rows, the body's rows above and below, its top, bottom and width (``geometry.py``).
3. ``band_means``: per pixel, the mean of the channel over the stripe band, the upper body band and the lower body
   band in its own column (running sums; dark and clipped pixels are left out, never changed).
4. ``sandwich``: per pixel, the smaller of (upper - stripe) and (lower - stripe) when both have the same sign, else
   0. Positive: the band is bluer than both neighbours (an ORANGE barrel's blue stripe). Negative: redder (a BLUE
   barrel's orange stripe).
5. ``find``: a candidate is a place where at least half of the predicted width passes the margin with one sign, and
   the mean difference over the width (the strength) is at least 1.15. The strongest first; a weaker one whose
   stripe point lies in a stronger one's predicted box is dropped (a barrel's own body bands are "sandwiches" of the
   other sign: lid or table, body, stripe).
6. ``measure``: for one candidate, THAT barrel's own two colors, read from its stripe band and its two body bands,
   and what is around its predicted box (left, right, above, below). Two checks: the part that should be orange is
   reddish at all; what is right above the top and right below the bottom is not the body color.
7. ``paint``: inside the predicted box only, and only where the fixed colors painted nothing, a pixel is body when it
   is nearer to this barrel's body color than to its stripe color and than to anything around the box, and stripe
   likewise (stripe only near the stripe's rows).
8. ``add_boxes``: the detector (``detector.detect``, the same numbers) runs again on the painted mask, and a box of
   that run is ADDED when it is on none of the boxes the fixed colors gave. A barrel found by the fixed colors is
   never touched: a candidate whose stripe point lies in one of its boxes is left alone, and its boxes are kept as
   they are. (Painting into the fixed mask and keeping only the second run's answer FAILED: second boxes on barrels
   already found.)

No pixel is ever changed: every step compares one part of the picture with another. Nothing is learned and nothing is
carried from one frame to the next; the numbers are the fields of ``ContrastConfig``.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field, replace
from functools import lru_cache

import numpy as np

from . import geometry as geo
from .io import BLUE, ORANGE, OTHER

SOURCE = "contrast"             # Barrel.source of a box this stage added (the detector's own boxes say det1 / det2 / det3)
_MID_Z = geo.BARREL_HEIGHT_MM / 2
_BULGE_R = geo.BARREL_BULGE_DIAMETER_MM / 2


@dataclass(frozen=True)
class ContrastConfig:
    """The contrast stage's numbers. There is no on/off switch: every check always runs. "A stripe height" and "the
    width" are what the geometry expects of a barrel whose stripe's middle is on the row in question. "d" is the
    distance between THIS barrel's body color and its stripe color (``measure``): the unit every "differs" is in.
    Where each number is used: docs/DETECTOR-MAP.md, "Stage 11"."""
    # the channel
    offset: float = 8.0             # log((R + offset) / (B + offset)): keeps the ratio of two nearly black values from being noise
    v_min: int = 25                 # a pixel whose brightest channel is below this is left out of every band mean
    clip: int = 250                 # ... and one with any channel at or above this (glare): its ratio means nothing
    band_valid: float = 0.5         # a band mean counts when at least this share of its pixels were usable
    # the bands, in units of the stripe height the row predicts
    core: float = 0.6               # the stripe band = the middle ``core`` of the predicted stripe rows
    gap: float = 0.25               # the body bands start this far beyond the predicted stripe edge ...
    body: float = 0.9               # ... and are this tall (the side wall above / below the stripe is about 1.5)
    # the candidate
    margin: float = 0.5             # both body bands differ from the stripe band by more than this, same sign ...
    width_share: float = 0.5        # ... in at least this share of the columns of the counting window
    window: float = 0.8             # the counting window = this share of the predicted barrel width, centred
    strength_min: float = 1.15      # the mean size of the difference over the counting window is at least this (the
    #                                 sharpest number: a red jar with a teal label reads 1.09)
    min_stripe_px: float = 4.0      # rows whose predicted stripe is thinner are not searched (the detector's own floor)
    min_width_px: float = 16.0      # ... nor rows whose predicted barrel is narrower (beyond the table; DetConfig.min_width_px)
    top_row: int = 50               # the horizon gate of the color step: no stripe point above it
    max_candidates: int = 20        # at most this many candidates a frame, the strongest first
    # the two checks (measure)
    orange_min: float = 0.8         # the orange part (an orange barrel's body, a blue barrel's stripe) reads at least this
    #                                 in the channel: reddish at all (a blue tin's "orange body" is not)
    extent: float = 0.15            # what is right above the predicted top, and right below the predicted bottom, differs
    #                                 from the body by at least this x d: the barrel ends where the geometry says
    # the paint
    feat_offset: float = 8.0        # the own-color comparison: (log R/G, log B/G, bright x log brightness), same offset idea
    bright: float = 0.5             # ... the weight of brightness against color
    box_slack: float = 0.08         # the paint box = the predicted box grown by this share of its height / width
    match: float = 0.6              # a pixel matches a color when its distance to it is under this x d
    distinct: float = 0.35          # a surround sample nearer than this x d to the body or the stripe is a neighbour (or a
    #                                 table of the barrel's color), not something to tell apart
    stripe_zone: float = 0.75       # stripe paint only within this many stripe heights beyond the predicted stripe rows
    # EXPERIMENT (flicker, 2026-12-03), live only: inside a "hint" box (a barrel the live view showed last frame) a
    # candidate needs only these. A still photo has no hints, so these never change its answer.
    hint_strength_min: float = 0.9   # (strength_min elsewhere)
    hint_orange_min: float = 0.5     # (orange_min elsewhere)
    # EXPERIMENTS (color + logic block, 2026-12-04); every default is today's behaviour
    x_pass_mean: bool = False       # True: the strength is the mean score over the columns that pass the margin only (a barrel half
    #                                 hidden by something in front is not diluted by its hidden half); the share still has to pass
    x_low_keep: float = 0.5         # the frame may cut the LOWER body band to this share of its rows (0.5 today; a close-up's lower
    #                                 body runs out of the frame)
    # EXPERIMENT R4 (2026-12-09), the half pass (``half_pass``, section 9); every default is off = today's behaviour
    x_half: bool = False            # True: after stage 11, the candidates that pass on their passing columns only (a stripe seen
    #                                 in part) are painted and stages 1-10 run once more; a box is only added
    x_half_run: float = 0.0         # > 0: the longest unbroken run of passing columns holds at least this share of the window's
    #                                 passing columns (one stripe, not scattered columns)
    x_half_wmax: float = 0.0        # > 0: that run, followed to its two ends, is at most this x W wide (a stripe is not wider than
    #                                 its barrel)
    x_half_body: float = 0.0        # > 0: in the run's columns, the body band above or the one below holds at least this share of
    #                                 the color step's OWN body color (the half pass adds a stripe to a body that is seen)
    x_half_reason: float = 0.0      # > 0: a run narrower than this x W needs a reason for its hidden part at one end: the frame
    #                                 edge, a found box, or unreadable (dark, glare) columns
    x_half_part: float = 0.0        # > 0: the run is NARROWER than this x W: the half pass is for a stripe seen in part; a stripe
    #                                 seen whole (0.76 to 0.88 W on whole barrels) has to pass stage 11's own strength floor
    # EXPERIMENT R6 (2026-12-09, experiments/2026-12-09_r6_weighted): weighted evidence for dim light (contrast_weighted.py).
    # False = today, byte for byte. True: band values from the band's sums (no brightness floor in the bands), and a window
    # counts as strong only when its sandwich is at least x_w_k times its own noise under the model of sigma x_w_sigma.
    x_weighted: bool = False
    x_w_offset: float = 8.0         # log((sum R + o n) / (sum B + o n))
    x_w_k: float = 5.0              # the sandwich in units of its own model noise
    x_w_sigma: float = 2.0          # pixel noise per channel of the judge's photo-noise model (simulated, not measured)
    x_w_vmin: int = 25              # the brightness floor of measure and paint when x_weighted (25 = today's)
    # EXPERIMENT (glare, 2026-12-09, research rank 5; glareproof.py): a second way to pass. > 0: a point whose window passes the
    # margin share but not strength_min is still a candidate when its glare-proof strength (paint difference over chroma, blind
    # to an equal amount added to R, G, B) is at least this. 0 = off (today).
    x_glare_min: float = 0.0
    x_glare_c0: float = 20.0        # ... chroma (RGB distance from gray) below this counts as gray in that score
    # EXPERIMENT (2026-12-09_r6_body, rule (b)): True replaces the check "the orange part reads reddish at all" (orange_min)
    # by "the orange part is redder than the table beside it" by ``margin`` (bodytable.Read.orange_vs_table; the absolute
    # check stays when no side of the table can be read, and inside a live hint box). False: today.
    x_orange_vs_table: bool = False
    # EXPERIMENT L-f (2026-12-12, experiments/2026-12-12_lf_warm): the asymmetric sandwich (contrast_asym.py). False = today.
    # True: one more pass, run last, that only adds boxes: a stripe whose strong side reaches x_asym_strong and whose weak
    # side reaches x_asym_weak (both of one sign) is a candidate; then stage 11's own checks and paint.
    x_asym: bool = False
    x_asym_strong: float = 1.15     # the strong side's bar (1.15 = strength_min)
    x_asym_weak: float = 1.15       # the weak side's bar; both at strength_min = stage 11's own rule, so nothing is added
    x_asym_lower: bool = True       # the weak side must be the lower one (the body below the stripe, in the barrel's own shadow)
    # EXPERIMENT (L-c, 2026-12-13, experiments/2026-12-12_lce_closeup): True adds the one-sided stripe (contrast_oneside.py):
    # on the rows where the frame's bottom edge cuts the lower body band (stage 11 reads none of them), a stripe is read
    # against the upper body band alone, with the numbers above. False: today.
    x_oneside_cut: bool = False
    # EXPERIMENT M2 (2026-12-20, experiments/2026-12-20_m2_dark_bands): stage 11's comparison on dark bands (contrast_dark.py).
    # False = today. True: where the darkest of a window's three bands is under ``v_min`` (stage 11 leaves most of it out), the
    # bands are read as sums (dark pixels included) with a small offset; a candidate needs both sides at ``strength_min`` and at
    # ``x_dark_k`` times their own spread under the camera-matched noise model; then stage 11's own checks and paint. Adds only.
    x_dark: bool = False
    x_dark_offset: float = 2.0      # log((mean R + o) / (mean B + o)): about the camera's black level (8 = stage 11's own offset)
    x_dark_k: float = 5.0           # each side is at least this many times its own spread
    x_dark_ratio: float = 2.93      # the brightest band is at most this many times as bright as the darkest (mean of R and B): a
    #                                 black band beside bright ones is a black thing, not a barrel in weak light. 0 = not asked


# ---------------------------------------------------------------- 1. the channel

def usable(rgb: np.ndarray, cfg: ContrastConfig = ContrastConfig()) -> np.ndarray:
    """Pixels bright enough and not clipped: the only ones a band mean reads."""
    v = np.asarray(rgb).max(-1)
    return (v >= cfg.v_min) & (v < cfg.clip)


def channel(rgb: np.ndarray, offset: float = 8.0) -> np.ndarray:
    """Red against blue per pixel, ``log((R + offset) / (B + offset))``, float32. ``rgb``: H x W x 3 in R, G, B order,
    any number type; not written to."""
    x = np.asarray(rgb, np.float32)
    return np.log((x[..., 0] + offset) / (x[..., 2] + offset))


def features(rgb: np.ndarray, offset: float = 8.0, bright: float = 0.5) -> np.ndarray:
    """H x W x 3 float32: (log R/G, log B/G, ``bright`` x log mean brightness). What "nearer to which color" is
    measured in: two numbers for the color, and a weaker one for how light it is (a dark gray body on a pale floor)."""
    x = np.asarray(rgb, np.float32) + offset
    r, g, b = x[..., 0], x[..., 1], x[..., 2]
    return np.stack([np.log(r / g), np.log(b / g), bright * np.log((r + g + b) / 3.0)], -1)


# ---------------------------------------------------------------- 2. what the row predicts

@dataclass(frozen=True)
class RowBands:
    """Per image row y taken as a stripe's middle row (arrays of length H). ``ok``: a barrel can stand there, is
    large enough to search, and the frame does not cut any of its three bands to under half. Row ranges are
    half-open and clipped to the frame."""
    ok: np.ndarray
    top: np.ndarray                 # float: the barrel's top row
    bottom: np.ndarray              # float: its bottom row
    s_top: np.ndarray               # float: the stripe's rows
    s_bot: np.ndarray
    width: np.ndarray               # float: the barrel's width, px
    s0: np.ndarray                  # int: the stripe band [s0, s1)
    s1: np.ndarray
    u0: np.ndarray                  # int: the upper body band
    u1: np.ndarray
    l0: np.ndarray                  # int: the lower body band
    l1: np.ndarray
    half: np.ndarray                # int: half the counting window, in columns

    @property
    def stripe_h(self) -> np.ndarray:
        return self.s_bot - self.s_top

    @property
    def height(self) -> np.ndarray:
        return self.bottom - self.top


def barrel_at(cam: geo.CameraModel, stripe_row: float) -> geo.BarrelRows | None:
    """The barrel whose stripe's middle is at ``stripe_row`` (None above the horizon or nearer than a barrel can be)."""
    d = cam._d_axis_from_point_row(stripe_row, _MID_Z, -_BULGE_R)
    if not math.isfinite(d) or d <= _BULGE_R + 1:
        return None
    return cam.barrel_rows(d)


def row_bands(cam: geo.CameraModel, h: int, cfg: ContrastConfig = ContrastConfig()) -> RowBands:
    """The bands every row predicts (see ``RowBands``). Pure geometry: the same for every frame of one camera, so it is
    kept (``_row_bands``)."""
    return _row_bands(cam, int(h), cfg)


@lru_cache(maxsize=16)
def _row_bands(cam: geo.CameraModel, h: int, cfg: ContrastConfig) -> RowBands:
    f = {k: np.zeros(h, np.float64) for k in ("top", "bottom", "s_top", "s_bot", "width")}
    i = {k: np.zeros(h, np.int64) for k in ("s0", "s1", "u0", "u1", "l0", "l1", "half")}
    ok = np.zeros(h, bool)
    for y in range(max(0, cfg.top_row), h):
        b = barrel_at(cam, y + 0.5)
        if b is None:
            continue
        hs = b.stripe_bottom - b.stripe_top
        if hs < cfg.min_stripe_px or b.width_px < cfg.min_width_px:
            continue
        mid = (b.stripe_top + b.stripe_bottom) / 2
        s0, s1 = mid - cfg.core * hs / 2, mid + cfg.core * hs / 2
        # the body bands never leave the barrel: a close barrel is seen from above, so its wall below the stripe is
        # shorter in the picture than the stripe is tall, and the lid takes the top of the box
        u1 = b.stripe_top - cfg.gap * hs
        u0 = max(u1 - cfg.body * hs, b.top + 0.25 * (b.stripe_top - b.top))
        l0 = b.stripe_bottom + cfg.gap * hs
        l1 = min(l0 + cfg.body * hs, b.bottom - 0.1 * (b.bottom - b.stripe_bottom))
        r = [int(round(v)) for v in (s0, s1, u0, u1, l0, l1)]
        r[1] = max(r[1], r[0] + 1); r[3] = max(r[3], r[2] + 1); r[5] = max(r[5], r[4] + 1)
        want = (r[1] - r[0], r[3] - r[2], r[5] - r[4])
        c = [min(max(v, 0), h) for v in r]
        got = (c[1] - c[0], c[3] - c[2], c[5] - c[4])
        keep = (0.5, 0.5, cfg.x_low_keep)                  # stripe, upper body, lower body
        if any(g < k * w_ or g < 1 for g, w_, k in zip(got, want, keep)):
            continue                                        # the frame cuts a band: no sandwich to read here
        ok[y] = True
        f["top"][y], f["bottom"][y], f["s_top"][y], f["s_bot"][y], f["width"][y] = b.top, b.bottom, b.stripe_top, b.stripe_bottom, b.width_px
        for k, v in zip(("s0", "s1", "u0", "u1", "l0", "l1"), c):
            i[k][y] = v
        i["half"][y] = max(1, int(round(cfg.window * b.width_px / 2)))
    for a in (*f.values(), *i.values(), ok):
        a.setflags(write=False)                             # kept and shared between frames: read only
    return RowBands(ok=ok, **f, **i)


# ---------------------------------------------------------------- 3. band means, 4. the sandwich

def _vsum(a: np.ndarray) -> np.ndarray:
    out = np.zeros((a.shape[0] + 1,) + a.shape[1:], np.float64)
    np.cumsum(a, axis=0, out=out[1:])
    return out


def band_means(chan: np.ndarray, good: np.ndarray, rb: RowBands, cfg: ContrastConfig = ContrastConfig()):
    """(S, U, L, valid): per pixel (y, x) the mean of ``chan`` over the usable pixels of the stripe band, the upper
    body band and the lower body band that row y predicts, in column x; ``valid`` where all three bands had at least
    ``band_valid`` of their pixels usable and the row can hold a stripe."""
    cs = _vsum(np.where(good, chan, 0.0))
    cn = _vsum(good.astype(np.float64))
    out, valid = [], np.repeat(rb.ok[:, None], chan.shape[1], axis=1)
    for a, b in ((rb.s0, rb.s1), (rb.u0, rb.u1), (rb.l0, rb.l1)):
        n = cn[b] - cn[a]
        full = np.maximum(b - a, 1)[:, None]
        out.append((cs[b] - cs[a]) / np.maximum(n, 1.0))
        valid = valid & (n >= cfg.band_valid * full)
    return out[0], out[1], out[2], valid


def sandwich(S: np.ndarray, U: np.ndarray, L: np.ndarray, valid: np.ndarray | None = None) -> np.ndarray:
    """The signed sandwich score: the smaller of (U - S) and (L - S) in size when they have the same sign, else 0.
    Positive = the band is bluer than both neighbours (orange barrel), negative = redder (blue barrel)."""
    du, dl = U - S, L - S
    pos = np.minimum(du, dl)
    neg = np.maximum(du, dl)
    out = np.where(pos > 0, pos, np.where(neg < 0, neg, 0.0))
    if valid is not None:
        out = np.where(valid, out, 0.0)
    return out


def _hmean(a: np.ndarray, half: np.ndarray) -> np.ndarray:
    """Per row y, the mean of ``a`` over the columns x - half[y] .. x + half[y] (clipped at the frame; the divisor
    stays the full window, so a window the frame cuts counts its missing part as "does not agree")."""
    h, w = a.shape
    out = np.zeros((h, w), np.float64)
    rows = np.flatnonzero(a.any(axis=1))                 # a row of zeros has mean 0: only the others are summed
    if rows.size == 0:
        return out
    cs = np.zeros((rows.size, w + 1), np.float64)
    np.cumsum(a[rows], axis=1, out=cs[:, 1:])
    x = np.arange(w)
    hr = np.asarray(half)[rows]
    for k in np.unique(hr):                             # rows with the same window share one pair of column indices
        g = np.flatnonzero(hr == k)
        hi, lo = np.clip(x + k + 1, 0, w), np.clip(x - k, 0, w)
        out[rows[g]] = (cs[g][:, hi] - cs[g][:, lo]) / (2 * k + 1)
    return out


# ---------------------------------------------------------------- 5. candidates

@dataclass
class Candidate:
    color: int                      # ORANGE | BLUE: the barrel (its body); the stripe is the other color
    row: int                        # the stripe's middle row
    x: int                          # ... and its middle column
    share: float                    # the share of the counting window that passes the margin
    strength: float                 # the mean size of the score over the window (what candidates are ranked by)
    box: tuple[float, float, float, float]      # the predicted barrel: x0, top, x1, bottom (floats, not clipped)
    stripe: tuple[float, float]     # the predicted stripe rows
    width: float
    info: dict = field(default_factory=dict)    # measure(): the colors read, the checks; contrast_mask(): "painted"

    @property
    def stripe_color(self) -> int:
        return BLUE if self.color == ORANGE else ORANGE


@dataclass
class Response:
    """Everything ``respond`` computed, for looking at: the channel, the signed score, and per color the share map."""
    chan: np.ndarray
    good: np.ndarray
    score: np.ndarray
    share: dict
    strength: dict
    rb: RowBands
    S: np.ndarray
    U: np.ndarray
    L: np.ndarray
    glare: dict | None = None       # EXPERIMENT (x_glare_min > 0): per color the glare-proof strength map (glareproof.py)
    rgb: np.ndarray | None = None   # the picture (read only; for ``x_orange_vs_table``)


def respond(rgb: np.ndarray, cam: geo.CameraModel = geo.AIM_4A8B6118_BOXFIT, cfg: ContrastConfig = ContrastConfig(),
            rb: RowBands | None = None) -> Response:
    """Steps 1 to 4 on one picture, and per color the two maps ``find`` reads: per pixel, the share of the counting
    window that passes the margin, and the mean size of the score over it."""
    if cfg.x_weighted:                                  # EXPERIMENT R6, off by default
        from . import contrast_weighted as cw
        return cw.respond(rgb, cam, cfg, rb)
    h = rgb.shape[0]
    rb = rb or row_bands(cam, h, cfg)
    chan = channel(rgb, cfg.offset)
    good = usable(rgb, cfg)
    S, U, L, valid = band_means(chan, good, rb, cfg)
    score = sandwich(S, U, L, valid)
    share, strength = {}, {}
    for color, sgn in ((ORANGE, 1.0), (BLUE, -1.0)):
        s = np.maximum(sgn * score, 0.0)
        share[color] = _hmean((s > cfg.margin).astype(np.float64), rb.half)
        if cfg.x_pass_mean:
            strength[color] = _hmean(np.where(s > cfg.margin, s, 0.0), rb.half) / np.maximum(share[color], 1e-9)
        else:
            strength[color] = _hmean(s, rb.half)
    glare = None
    if cfg.x_glare_min > 0:
        from . import glareproof as gp
        glare = gp.strengths(gp.scores(rgb, good, rb, cfg, cfg.x_glare_c0)[0], rb)
    return Response(chan, good, score, share, strength, rb, S, U, L, glare, rgb)


def _inside(box, x: float, y: float) -> bool:
    x0, y0, x1, y1 = box
    return x0 <= x < x1 and y0 <= y < y1


def _recentre(passes: np.ndarray, x: int, half: int, w: float) -> int:
    """The stripe's middle column, from the run of agreeing columns of its row. ``passes``: that row, True where the
    column passes the margin. The longest run inside the counting window around ``x`` is followed to its two ends.
    A run no wider than 1.2 barrels is one stripe: its middle. A longer one is the shared stripe of touching barrels
    of one color, each ``w`` wide: the middle of the barrel-wide slot ``x`` falls in, counted from the nearer end of
    the run. The move is at most half a window."""
    n = len(passes)
    lo, hi = max(0, x - half), min(n, x + half + 1)
    seg = passes[lo:hi]
    if not seg.any():
        return x
    edges = np.flatnonzero(np.diff(np.concatenate(([0], seg.astype(np.int8), [0]))))
    starts, ends = edges[::2], edges[1::2]
    k = int(np.argmax(ends - starts))
    a, b = lo + int(starts[k]), lo + int(ends[k])
    while a > 0 and passes[a - 1]:
        a -= 1
    while b < n and passes[b]:
        b += 1
    if b - a <= 1.2 * w:
        new = (a + b - 1) / 2
    elif x - a <= b - 1 - x:
        new = a + (math.floor(max(0.0, x - a) / w) + 0.5) * w - 0.5
    else:
        new = b - (math.floor(max(0.0, b - 1 - x) / w) + 0.5) * w - 0.5
    return int(round(min(max(new, x - half), x + half)))


def _recentre_row(col: np.ndarray, y: int, reach: int, keep: float = 0.9) -> int:
    """The stripe's middle row: the middle of the run of rows around ``y`` (at most ``reach`` rows each way) whose
    strength in this column is at least ``keep`` x the strength at ``y``. The stripe band is shorter than the stripe,
    so the strength is flat over a few rows, and the first of them is not the middle."""
    t = keep * col[y]
    a = b = y
    while a > max(0, y - reach) and col[a - 1] >= t:
        a -= 1
    while b < min(len(col) - 1, y + reach) and col[b + 1] >= t:
        b += 1
    return (a + b + 1) // 2


def _hint_mask(shape, hints) -> np.ndarray | None:
    """True inside any hint box (x0, y0, x1, y1); None when there are none."""
    if not hints:
        return None
    m = np.zeros(shape[:2], bool)
    for x0, y0, x1, y1 in hints:
        m[max(0, int(y0)):max(0, int(y1)), max(0, int(x0)):max(0, int(x1))] = True
    return m


def find(rgb: np.ndarray, cam: geo.CameraModel = geo.AIM_4A8B6118_BOXFIT, cfg: ContrastConfig = ContrastConfig(),
         rb: RowBands | None = None, resp: Response | None = None, limit: int | None = None, hints: tuple = ()) -> list[Candidate]:
    """The candidates of one picture, the strongest first, at most ``limit`` (default ``cfg.max_candidates``). A
    candidate is the strongest point of its neighbourhood where ``share >= width_share`` and the mean score over the
    window is at least ``strength_min``; a weaker candidate of either color whose stripe point lies inside a stronger
    one's predicted box (or the other way round) is dropped."""
    resp = resp or respond(rgb, cam, cfg, rb)
    rb = resp.rb
    limit = cfg.max_candidates if limit is None else limit
    pts = []
    hm = _hint_mask(rgb.shape, hints)
    for color in (ORANGE, BLUE):
        strong = resp.strength[color] >= cfg.strength_min
        if hm is not None:
            strong |= hm & (resp.strength[color] >= cfg.hint_strength_min)
        if cfg.x_glare_min > 0 and resp.glare is not None:
            strong |= resp.glare[color] >= cfg.x_glare_min
        ys, xs = np.nonzero((resp.share[color] >= cfg.width_share) & strong)
        if len(ys) == 0:
            continue
        st = resp.strength[color][ys, xs]
        pts.append(np.stack([st, ys.astype(np.float64), xs.astype(np.float64), np.full(len(ys), float(color))], 1))
    if not pts:
        return []
    a = np.concatenate(pts)
    a = a[np.argsort(-a[:, 0], kind="stable")]
    alive = np.ones(len(a), bool)
    out: list[Candidate] = []
    ya, xa = a[:, 1], a[:, 2]
    yi = ya.astype(np.int64)
    wj, tj, bj, hj = rb.width[yi], rb.top[yi], rb.bottom[yi], rb.height[yi]
    for i in range(len(a)):
        if not alive[i]:
            continue
        y, x, color = int(a[i, 1]), int(a[i, 2]), int(a[i, 3])
        sgn = 1.0 if color == ORANGE else -1.0
        # the middle of the stripe, not the first point of a flat top: first the row, then the column
        ny = _recentre_row(resp.strength[color][:, x], y, max(1, int(rb.stripe_h[y] / 2)))
        ny = ny if rb.ok[ny] else y
        nx = _recentre(sgn * resp.score[ny] > cfg.margin, x, int(rb.half[ny]), float(rb.width[ny]))
        if resp.share[color][ny, nx] >= cfg.width_share and resp.strength[color][ny, nx] >= 0.9 * a[i, 0]:
            y, x = ny, nx
        w = float(rb.width[y])
        box = (x + 0.5 - w / 2, float(rb.top[y]), x + 0.5 + w / 2, float(rb.bottom[y]))
        out.append(Candidate(color, y, x, float(resp.share[color][y, x]), float(resp.strength[color][y, x]), box,
                             (float(rb.s_top[y]), float(rb.s_bot[y])), w))
        if len(out) >= limit:
            break
        # drop every weaker point inside this box (grown by a quarter of a width at the sides: no second stripe can
        # have its middle there), and every weaker point whose own box holds this stripe point
        gx, gy = 0.25 * (box[2] - box[0]), 0.1 * (box[3] - box[1])
        inside = (xa >= box[0] - gx) & (xa < box[2] + gx) & (ya >= box[1] - gy) & (ya < box[3] + gy)
        holds = (np.abs(xa - x) <= 0.75 * wj) & (tj - 0.1 * hj <= y) & (y < bj + 0.1 * hj)
        alive &= ~(inside | holds)
    return out


# ---------------------------------------------------------------- 6. the barrel's own colors

def _cell(feat: np.ndarray, good: np.ndarray, x0: float, y0: float, x1: float, y1: float) -> np.ndarray | None:
    """The median feature of the usable pixels of a rectangle (None when under 4 of them are usable)."""
    h, w = good.shape
    xa, xb, ya, yb = max(0, int(round(x0))), min(w, int(round(x1))), max(0, int(round(y0))), min(h, int(round(y1)))
    if xb - xa < 1 or yb - ya < 1:
        return None
    g = good[ya:yb, xa:xb]
    if int(g.sum()) < 4:
        return None
    return np.median(feat[ya:yb, xa:xb][g], axis=0)


def measure(c: Candidate, resp: Response, feat: np.ndarray, cfg: ContrastConfig = ContrastConfig(), hints: tuple = (),
            avoid: tuple = ()) -> dict:
    """Read candidate ``c``'s own colors and what stands around its predicted box, and ask the two checks. Fills and
    returns ``c.info``:

    - ``body``, ``stripe``: the feature of the upper and lower body bands (the mean of their two medians) / the
      median of the stripe band, over the middle 60 % of the predicted width. ``upper``, ``lower``: the bands apart.
    - ``d``: the feature distance between body and stripe (the unit every "differs" below is measured in).
    - ``chan_body``, ``chan_stripe``, ``chan_upper``, ``chan_lower``: the same cells in the red-against-blue channel.
    - ``around``: the median features left of, right of, above and below the predicted box; ``off``: how far each
      is from the body, in units of ``d``.
    - ``orange_part``: the channel of the part that should be orange (the body of an orange barrel, the stripe of a
      blue one).
    - ``reasons``: what refuses this candidate (empty = it is painted). ``unreadable``: a band has under 4 usable
      pixels, or body and stripe read the same. ``orange_min``: the orange part is not reddish (under
      ``orange_min``). ``extent_top`` / ``extent_bottom``: what is right above the top / right below the bottom is
      the body color (nearer than ``extent`` x d): the barrel does not end where its row says it does."""
    rb, y = resp.rb, c.row
    x0, top, x1, bottom = c.box
    w = c.width
    cx0, cx1 = c.x + 0.5 - 0.3 * w, c.x + 0.5 + 0.3 * w
    good = resp.good
    cells = {"stripe": (cx0, rb.s0[y], cx1, rb.s1[y]), "upper": (cx0, rb.u0[y], cx1, rb.u1[y]), "lower": (cx0, rb.l0[y], cx1, rb.l1[y])}
    info: dict = {"reasons": []}
    for k, r in cells.items():
        info[k] = _cell(feat, good, *r)
        ch = _cell(resp.chan[..., None], good, *r)
        info["chan_" + k] = None if ch is None else float(ch[0])
    if any(info[k] is None for k in cells):
        info["reasons"].append("unreadable")
        c.info = info
        return info
    info["body"] = (info["upper"] + info["lower"]) / 2
    info["chan_body"] = (info["chan_upper"] + info["chan_lower"]) / 2
    d = float(np.linalg.norm(info["body"] - info["stripe"]))
    info["d"] = d
    hgt = bottom - top
    hs = c.stripe[1] - c.stripe[0]
    band = max(2.0, 0.6 * hs)
    info["around"] = {
        "left": _cell(feat, good, x0 - 0.45 * w, top + 0.15 * hgt, x0 - 0.12 * w, bottom - 0.1 * hgt),
        "right": _cell(feat, good, x1 + 0.12 * w, top + 0.15 * hgt, x1 + 0.45 * w, bottom - 0.1 * hgt),
        "above": _cell(feat, good, cx0, top - 0.1 * hgt - band, cx1, top - 0.1 * hgt),
        "below": _cell(feat, good, cx0, bottom + 0.1 * hgt, cx1, bottom + 0.1 * hgt + band),
    }
    info["off"] = {k: (None if a is None or d <= 0 else float(np.linalg.norm(a - info["body"])) / d) for k, a in info["around"].items()}
    info["orange_part"] = info["chan_body"] if c.color == ORANGE else info["chan_stripe"]
    rs = info["reasons"]
    if d <= 0:
        rs.append("unreadable")
    in_hint = any(_inside(b, c.x, c.row) for b in hints)
    rel = None
    if cfg.x_orange_vs_table and not in_hint and resp.rgb is not None:   # EXPERIMENT 2026-12-09_r6_body; ``avoid``: found boxes
        from . import bodytable as bt
        rel = bt.read_box(bt.Pixels(resp.rgb), c.box, c.stripe, others=avoid).orange_vs_table(c.color)
        info["orange_vs_table"] = rel
    if rel is not None:
        if rel < cfg.margin:
            rs.append("orange_vs_table")
    elif info["orange_part"] < (cfg.hint_orange_min if in_hint else cfg.orange_min):
        rs.append("orange_min")
    if info["off"]["above"] is not None and info["off"]["above"] < cfg.extent:
        rs.append("extent_top")
    if info["off"]["below"] is not None and info["off"]["below"] < cfg.extent:
        rs.append("extent_bottom")
    c.info = info
    return info


# ---------------------------------------------------------------- 7. the paint

def paint(c: Candidate, feat: np.ndarray, good: np.ndarray, out: np.ndarray, cfg: ContrastConfig = ContrastConfig(),
          free: np.ndarray | None = None) -> int:
    """Paint candidate ``c`` (already ``measure``d and passing) into the class mask ``out``, inside its predicted box
    grown by ``box_slack``: a pixel becomes body when body is the nearest of (this barrel's body color, its stripe
    color, the distinct things around the box) and nearer than ``match`` x the body-stripe distance; stripe likewise,
    and only within ``stripe_zone`` stripe heights of the predicted stripe rows. Only pixels where ``free`` is True
    are written (default: where ``out`` is still OTHER). Returns the number of pixels painted."""
    info = c.info
    if info.get("reasons") or "body" not in info:
        return 0
    h, w = out.shape
    x0, top, x1, bottom = c.box
    sx, sy = cfg.box_slack * (x1 - x0), cfg.box_slack * (bottom - top)
    xa, xb = max(0, int(round(x0 - sx))), min(w, int(round(x1 + sx)))
    ya, yb = max(0, int(round(top - sy))), min(h, int(round(bottom + sy)))
    if xb - xa < 2 or yb - ya < 2:
        return 0
    d = info["d"]
    f = feat[ya:yb, xa:xb]
    refs = [info["body"], info["stripe"]]
    for a in info["around"].values():
        if a is not None and min(np.linalg.norm(a - info["body"]), np.linalg.norm(a - info["stripe"])) >= cfg.distinct * d:
            refs.append(a)
    dist = np.stack([np.linalg.norm(f - r, axis=-1) for r in refs], 0)
    near = dist.argmin(0)
    ok = good[ya:yb, xa:xb] & (free[ya:yb, xa:xb] if free is not None else out[ya:yb, xa:xb] == OTHER)
    body = ok & (near == 0) & (dist[0] < cfg.match * d)
    stripe = ok & (near == 1) & (dist[1] < cfg.match * d)
    hs = c.stripe[1] - c.stripe[0]
    rows = np.arange(ya, yb)[:, None]
    stripe &= (rows >= c.stripe[0] - cfg.stripe_zone * hs) & (rows < c.stripe[1] + cfg.stripe_zone * hs)
    view = out[ya:yb, xa:xb]
    view[body] = c.color
    view[stripe] = c.stripe_color
    return int(body.sum() + stripe.sum())


def contrast_mask(rgb: np.ndarray, base: np.ndarray, cam: geo.CameraModel = geo.AIM_4A8B6118_BOXFIT, cfg: ContrastConfig = ContrastConfig(),
                  skip_boxes: tuple = (), hints: tuple = (), found: tuple = (), overlap: float = 0.0) -> tuple[np.ndarray, list[Candidate]]:
    """A copy of the class mask ``base`` (the fixed colors' mask; kept as it is, only pixels it left OTHER are
    painted) with the paint of every candidate that passes its checks. ``skip_boxes``: boxes (x0, y0, x1, y1) of
    barrels already found; a candidate whose stripe point lies in one is left alone. Returns (mask, candidates); each
    candidate's ``info["painted"]`` says how many pixels it got (0 = refused, see ``info["reasons"]``).
    EXPERIMENT L-a (2026-12-12), ``overlap`` above 0 (``DetConfig.x_overlap``; 0 = today): ``found`` are the Barrels
    behind ``skip_boxes``, and a box of the other color that stands behind the candidate no longer makes it
    ``found_already`` (``overlap.found_already``)."""
    from . import overlap as ov
    out = np.asarray(base).copy()
    free = out == OTHER
    resp = respond(rgb, cam, cfg)
    cands = find(rgb, cam, cfg, resp=resp, hints=hints)
    feat = None
    for c in cands:
        if (ov.found_already(c, found, cam) if overlap else any(_inside(b, c.x, c.row) for b in skip_boxes)):
            c.info = {"reasons": ["found_already"], "painted": 0}
            continue
        if feat is None:
            feat = features(rgb, cfg.feat_offset, cfg.bright)
        measure(c, resp, feat, cfg, hints, avoid=skip_boxes)
        c.info["painted"] = paint(c, feat, resp.good, out, cfg, free)
    if cfg.x_oneside_cut:                               # EXPERIMENT L-c (2026-12-13), off by default: a close barrel whose lower
        from . import contrast_oneside as co            # body the frame cuts, read from its stripe against the upper body alone
        cands = cands + co.extend(rgb, out, free, cands, cam, cfg, skip_boxes, feat)
    if cfg.x_dark:                                      # EXPERIMENT M2 (2026-12-20), off by default: a barrel in weak light, whose
        from . import contrast_dark as cdk              # bands the brightness floor leaves out, read from the bands' sums
        cands = cands + cdk.extend(rgb, out, free, cands, cam, cfg, skip_boxes, feat)
    return out, cands


# ---------------------------------------------------------------- 8. the boxes it adds

def add_boxes(rgb: np.ndarray, mask: np.ndarray, boxes: list, cam: geo.CameraModel = geo.AIM_4A8B6118_BOXFIT, det_cfg=None,
              cfg: ContrastConfig = ContrastConfig(), log: list | None = None, hints: tuple = ()) -> list:
    """The boxes of one frame with the contrast stage's boxes added. ``rgb``: the picture (H x W x 3, R, G, B; not
    written to). ``mask``: the fixed colors' class mask. ``boxes``: what ``detector.detect`` gave on that mask (with
    ``det_cfg``, which the second run uses too). Returns ``boxes`` unchanged when no candidate was painted; else
    ``boxes`` plus every box of the detector's run on the painted mask that is on none of them (``counting.is_on``:
    half of the smaller box inside the other), left to right; an added box has ``source == SOURCE``. So a barrel the fixed colors found is never lost or moved.
    ``log``: pass a list to get one dict per candidate (its color, stripe point, strength and ``reasons``,
    ``painted``); diagnostics only, the answer never depends on it."""
    from . import counting as ct, detector as det, overlap as ov
    painted, cands = contrast_mask(rgb, mask, cam, cfg, skip_boxes=tuple(b.bbox for b in boxes), hints=tuple(hints),
                                   found=tuple(boxes), overlap=float(getattr(det_cfg, "x_overlap", 0.0) or 0.0))
    if log is not None:
        log.extend({"stage": "contrast", "color": c.color, "row": c.row, "x": c.x, "strength": round(c.strength, 3),
                    "reasons": list(c.info.get("reasons", [])), "painted": int(c.info.get("painted", 0))} for c in cands)
    if not any(c.info.get("painted") for c in cands):
        out = list(boxes) if not cfg.x_half else half_pass(rgb, mask, painted, list(boxes), cands, cam, det_cfg, cfg, log)
        return out if not cfg.x_asym else _asym_pass(rgb, painted, out, cands, cam, det_cfg, cfg, log)
    new = det.detect(painted, det_cfg if det_cfg is not None else det.DetConfig(), cam)
    out = list(boxes) + [replace(b, source=SOURCE) for b in new if not ov.blocked(b, boxes, det_cfg, cam, "stage11")]
    out = sorted(out, key=lambda b: b.bbox[0])
    out = out if not cfg.x_half else half_pass(rgb, mask, painted, out, cands, cam, det_cfg, cfg, log)
    return out if not cfg.x_asym else _asym_pass(rgb, painted, out, cands, cam, det_cfg, cfg, log)


def _asym_pass(*a):
    """EXPERIMENT L-f (2026-12-12), off by default (``ContrastConfig.x_asym``): the asymmetric sandwich, see contrast_asym.py."""
    from . import contrast_asym
    return contrast_asym.asym_pass(*a)


# ---------------------------------------------------------------- 9. EXPERIMENT R4 (2026-12-09): the half pass
#
# Off by default (``ContrastConfig.x_half``). Stage 11 asks half of a window 0.8 W wide to agree AND the mean over the
# WHOLE window to reach strength_min, so a stripe seen in part (cut by the frame, hidden at one side, half in the dark)
# fails on its mean. The half pass takes the candidates that reach strength_min over their passing columns only, which
# stage 11 did not take, checks their structure (``half_checks``), paints them as stage 11 does, runs stages 1-10 once
# more, and adds at most ONE box per candidate: a box of the candidate's color that holds its stripe point, lies on no
# box found so far, and agrees best with the candidate's predicted box. Stage 11 itself is not changed: no candidate of
# it is re-ranked, no box of it is moved or lost. experiments/2026-12-09_r4_half/ENTRY.md.

HALF_SOURCE = "contrast_half"       # Barrel.source of a box the half pass added


def pass_response(resp: Response, cfg: ContrastConfig = ContrastConfig()) -> Response:
    """``resp`` with the strength taken over the passing columns of the window only (the share is unchanged)."""
    strength = {}
    for color, sgn in ((ORANGE, 1.0), (BLUE, -1.0)):
        s = np.maximum(sgn * resp.score, 0.0)
        strength[color] = _hmean(np.where(s > cfg.margin, s, 0.0), resp.rb.half) / np.maximum(resp.share[color], 1e-9)
    return replace(resp, strength=strength)


def stripe_run(c: Candidate, resp: Response, cfg: ContrastConfig = ContrastConfig()) -> dict:
    """The stripe a candidate stands on, as columns of its row: ``n`` passing columns in its window; ``a``, ``b``: the
    longest unbroken run of them, followed beyond the window to its two ends (half-open); ``main``: the share of the
    window's passing columns that lie in that run (1 = one stripe, lower = scattered columns)."""
    y, x = c.row, c.x
    w = resp.score.shape[1]
    sgn = 1.0 if c.color == ORANGE else -1.0
    p = sgn * resp.score[y] > cfg.margin
    half = int(resp.rb.half[y])
    lo, hi = max(0, x - half), min(w, x + half + 1)
    seg = p[lo:hi]
    n = int(seg.sum())
    if n == 0:
        return {"n": 0, "a": x, "b": x, "main": 0.0}
    edges = np.flatnonzero(np.diff(np.concatenate(([0], seg.astype(np.int8), [0]))))
    starts, ends = edges[::2], edges[1::2]
    k = int(np.argmax(ends - starts))
    a, b = lo + int(starts[k]), lo + int(ends[k])
    main = (b - a) / n
    while a > 0 and p[a - 1]:
        a -= 1
    while b < w and p[b]:
        b += 1
    return {"n": n, "a": a, "b": b, "main": float(main)}


def _unreadable(resp: Response, cfg: ContrastConfig, y: int, cols) -> float:
    """The share of the columns ``cols`` where one of row ``y``'s three bands has under ``band_valid`` of its pixels
    usable (too dark or glare): nothing can be read there, for or against a stripe."""
    rb = resp.rb
    cols = [x for x in cols if 0 <= x < resp.good.shape[1]]
    if not cols:
        return 0.0
    bad = np.zeros(len(cols), bool)
    for r0, r1 in ((rb.s0[y], rb.s1[y]), (rb.u0[y], rb.u1[y]), (rb.l0[y], rb.l1[y])):
        bad |= resp.good[r0:r1, cols].sum(0) < cfg.band_valid * max(1, int(r1 - r0))
    return float(bad.mean())


def half_checks(c: Candidate, resp: Response, base: np.ndarray, boxes: list, cfg: ContrastConfig = ContrastConfig()) -> list[str]:
    """The structure checks of a half-pass candidate; returns what refuses it (empty = it goes on to ``measure`` and
    ``paint``). ``base``: the color step's own mask. Each check is on only when its number is above 0; fills
    ``c.info["run"]`` with what was read.

    - ``half_scattered`` (x_half_run): under that share of the window's passing columns lie in one unbroken run.
    - ``half_wide`` (x_half_wmax): the run is wider than that x W: a stripe is not wider than its barrel.
    - ``half_whole`` (x_half_part): the run is at least that x W wide: a stripe seen whole is stage 11's own case
      (its strength over the whole window decides), not the half pass's.
    - ``half_no_body`` (x_half_body): in the run's columns neither body band holds that share of the color step's own
      body color: the half pass adds a stripe to a body that is seen, it does not make up both colors.
    - ``half_no_reason`` (x_half_reason): the run is narrower than that x W and neither end has a reason for a hidden
      part: the frame edge within the edge tolerance (0.15 W, at least 4 px), a found box holding one of the 3 pixels
      beside the end on the stripe's row, or at least half of the 0.15 W columns beside the end unreadable."""
    rb, y, W = resp.rb, c.row, c.width
    w = base.shape[1]
    run = stripe_run(c, resp, cfg)
    a, b = run["a"], run["b"]
    up = float((base[rb.u0[y]:rb.u1[y], a:b] == c.color).mean()) if b > a and rb.u1[y] > rb.u0[y] else 0.0
    low = float((base[rb.l0[y]:rb.l1[y], a:b] == c.color).mean()) if b > a and rb.l1[y] > rb.l0[y] else 0.0
    tol = max(4, int(round(0.15 * W)))
    left = a <= tol or any(_inside(o.bbox, x, y) for o in boxes for x in range(a - 3, a)) \
        or _unreadable(resp, cfg, y, range(a - tol, a)) >= 0.5
    right = b >= w - tol or any(_inside(o.bbox, x, y) for o in boxes for x in range(b, b + 3)) \
        or _unreadable(resp, cfg, y, range(b, b + tol)) >= 0.5
    run.update(width=(b - a) / W, body_up=up, body_low=low, left=bool(left), right=bool(right))
    why = []
    if cfg.x_half_run > 0 and run["main"] < cfg.x_half_run:
        why.append("half_scattered")
    if cfg.x_half_wmax > 0 and b - a > cfg.x_half_wmax * W:
        why.append("half_wide")
    if cfg.x_half_part > 0 and b - a >= cfg.x_half_part * W:
        why.append("half_whole")
    if cfg.x_half_body > 0 and max(up, low) < cfg.x_half_body:
        why.append("half_no_body")
    if cfg.x_half_reason > 0 and b - a < cfg.x_half_reason * W and not (left or right):
        why.append("half_no_reason")
    c.info["run"] = run
    return why


def half_candidates(rgb: np.ndarray, resp: Response, boxes: list, cands: list, cam: geo.CameraModel,
                    cfg: ContrastConfig = ContrastConfig()) -> list[Candidate]:
    """The candidates of the half pass: found with the strength over the passing columns (``pass_response``), and
    left alone by stage 11: the strength over the whole window at its stripe point is under strength_min, its stripe
    point is in no box found so far, in no stage 11 candidate's predicted box (painted or refused), and in no earlier
    half candidate's predicted box."""
    out: list[Candidate] = []
    for c in find(rgb, cam, cfg, resp=pass_response(resp, cfg)):
        if resp.strength[c.color][c.row, c.x] >= cfg.strength_min:
            continue                                    # stage 11's own candidate (or one it dropped for a stronger one)
        if any(_inside(b.bbox, c.x, c.row) for b in boxes) or any(_inside(k.box, c.x, c.row) for k in cands) \
                or any(_inside(k.box, c.x, c.row) for k in out):
            continue
        out.append(c)
    return out


def half_pass(rgb: np.ndarray, base: np.ndarray, painted: np.ndarray, boxes: list, cands: list,
              cam: geo.CameraModel = geo.AIM_4A8B6118_BOXFIT, det_cfg=None, cfg: ContrastConfig = ContrastConfig(),
              log: list | None = None) -> list:
    """``boxes`` plus the boxes of the half pass (see the note above). ``base``: the color step's own mask (for
    ``half_checks``); ``painted``: the mask after stage 11 (a copy of it is painted); ``cands``: stage 11's candidates.
    Never moves or drops a box of ``boxes``. ``log``: one dict per half candidate, diagnostics only."""
    from . import counting as ct, detector as det, overlap as ov
    resp = respond(rgb, cam, replace(cfg, x_pass_mean=False))
    halves = half_candidates(rgb, resp, boxes, cands, cam, cfg)
    mask, free, feat = None, None, None
    for c in halves:
        c.info = {}
        why = half_checks(c, resp, base, boxes, cfg)
        if why:
            c.info.update(reasons=why, painted=0)
            continue
        if mask is None:
            mask = np.asarray(painted).copy()
            free = mask == OTHER
            feat = features(rgb, cfg.feat_offset, cfg.bright)
        run = c.info["run"]
        measure(c, resp, feat, cfg)
        c.info["run"] = run
        c.info["painted"] = paint(c, feat, resp.good, mask, cfg, free)
    if log is not None:
        log.extend({"stage": "contrast_half", "color": c.color, "row": c.row, "x": c.x, "strength": round(c.strength, 3),
                    "reasons": list(c.info.get("reasons", [])), "painted": int(c.info.get("painted", 0)),
                    "run": dict(c.info.get("run", {}))} for c in halves)
    kept = [c for c in halves if c.info.get("painted")]
    if not kept:
        return list(boxes)
    new = det.detect(mask, det_cfg if det_cfg is not None else det.DetConfig(), cam)
    out = list(boxes)
    for c in kept:
        mine = [b for b in new if b.color == c.color and _inside(b.bbox, c.x, c.row) and not ov.blocked(b, out, det_cfg, cam, "half")]
        if mine:
            out.append(replace(max(mine, key=lambda b: det.box_iou(b.bbox, c.box)), source=HALF_SOURCE))
    return sorted(out, key=lambda b: b.bbox[0])
