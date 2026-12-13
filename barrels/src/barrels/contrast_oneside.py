"""EXPERIMENT (L-c, 2026-12-13): the one-sided stripe, for a close barrel whose lower body the frame cuts.

Off by default (``ContrastConfig.x_oneside_cut``); nothing that runs by default reaches this file. Plan and result:
``experiments/2026-12-12_lce_closeup/PREREG.md`` (Amendment 2) and ``ENTRY.md``.

Stage 11 (``contrast.py``) reads a stripe as a band that is bluer (or redder) than the body band above it AND the
body band below it. A close barrel fills the frame: its stripe is in view, but the body below the stripe is under the
frame's bottom edge. On those rows stage 11 reads nothing (``contrast._row_bands`` skips a row whose lower body band
the frame cuts to under ``x_low_keep`` of its rows).

This module reads exactly those rows, and only those, with the stripe band against the ONE body band that is in the
frame, the upper one. It is stage 11's own code with one change, the row bands:

1. ``cut_bands``: for the rows stage 11 skips because of the lower body band (the stripe band and the upper body band
   keep at least half of their rows), the same stripe band and upper body band, with the upper band put in the place
   of the lower one. ``contrast.sandwich(S, U, U)`` is then ``U - S``: the stripe against the upper body alone.
2. ``extend``: ``contrast.respond`` and ``contrast.find`` on those bands (the same margin, width share and strength
   floor), then per candidate ``contrast.measure`` (the "lower" cell is the upper cell, so the body color is the upper
   body's; there is nothing below the box to check) and ``contrast.paint``, into the mask stage 11 painted.

No number is new. A candidate whose stripe point lies in a found box, or in a stage 11 candidate's predicted box, is
left alone. The caller (``contrast.add_boxes``, or an experiment's ``stack.run``) then runs stages 1 to 10 on the mask
and adds a box only where no box was found, as for stage 11.

The frame's TOP edge never cuts a body band of a barrel standing on the table with this camera (a barrel whose bottom
row is the frame's last row has its top at row 232), so only the bottom side exists.
"""
from __future__ import annotations

from functools import lru_cache

import numpy as np

from . import contrast as cn, geometry as geo


def cut_bands(cam: geo.CameraModel, h: int, cfg: cn.ContrastConfig = cn.ContrastConfig()) -> cn.RowBands:
    """The row bands of the rows stage 11 cannot read because the frame's bottom edge cuts the lower body band; the
    lower band of each such row is its upper band. Pure geometry, kept per camera (``_cut_bands``)."""
    return _cut_bands(cam, int(h), cfg)


@lru_cache(maxsize=16)
def _cut_bands(cam: geo.CameraModel, h: int, cfg: cn.ContrastConfig) -> cn.RowBands:
    f = {k: np.zeros(h, np.float64) for k in ("top", "bottom", "s_top", "s_bot", "width")}
    i = {k: np.zeros(h, np.int64) for k in ("s0", "s1", "u0", "u1", "l0", "l1", "half")}
    ok = np.zeros(h, bool)
    for y in range(max(0, cfg.top_row), h):
        b = cn.barrel_at(cam, y + 0.5)
        if b is None:
            continue
        hs = b.stripe_bottom - b.stripe_top
        if hs < cfg.min_stripe_px or b.width_px < cfg.min_width_px:
            continue
        # the bands, exactly as contrast._row_bands places them
        mid = (b.stripe_top + b.stripe_bottom) / 2
        s0, s1 = mid - cfg.core * hs / 2, mid + cfg.core * hs / 2
        u1 = b.stripe_top - cfg.gap * hs
        u0 = max(u1 - cfg.body * hs, b.top + 0.25 * (b.stripe_top - b.top))
        l0 = b.stripe_bottom + cfg.gap * hs
        l1 = min(l0 + cfg.body * hs, b.bottom - 0.1 * (b.bottom - b.stripe_bottom))
        r = [int(round(v)) for v in (s0, s1, u0, u1, l0, l1)]
        r[1] = max(r[1], r[0] + 1); r[3] = max(r[3], r[2] + 1); r[5] = max(r[5], r[4] + 1)
        want = (r[1] - r[0], r[3] - r[2], r[5] - r[4])
        c = [min(max(v, 0), h) for v in r]
        got = (c[1] - c[0], c[3] - c[2], c[5] - c[4])
        if got[0] < 0.5 * want[0] or got[0] < 1 or got[1] < 0.5 * want[1] or got[1] < 1:
            continue                                        # the stripe band or the upper body band is cut: nothing to read
        if not (got[2] < cfg.x_low_keep * want[2] or got[2] < 1):
            continue                                        # the lower body band is in the frame: stage 11's row, not this rule's
        ok[y] = True
        f["top"][y], f["bottom"][y], f["s_top"][y], f["s_bot"][y], f["width"][y] = b.top, b.bottom, b.stripe_top, b.stripe_bottom, b.width_px
        for k, v in zip(("s0", "s1", "u0", "u1"), c[:4]):
            i[k][y] = v
        i["l0"][y], i["l1"][y] = c[2], c[3]                 # the lower band := the upper band
        i["half"][y] = max(1, int(round(cfg.window * b.width_px / 2)))
    for a in (*f.values(), *i.values(), ok):
        a.setflags(write=False)                             # kept and shared between frames: read only
    return cn.RowBands(ok=ok, **f, **i)


def extend(rgb: np.ndarray, out: np.ndarray, free: np.ndarray, cands: list, cam: geo.CameraModel, cfg: cn.ContrastConfig,
           skip_boxes: tuple = (), feat: np.ndarray | None = None) -> list:
    """The one-sided candidates of one picture, painted into ``out`` (the mask stage 11 painted; only pixels where
    ``free`` is True are written). ``cands``: stage 11's candidates; ``skip_boxes``: the boxes already found. Returns
    the new candidates; each has ``info["oneside"]`` and ``info["painted"]`` (0 = left alone or refused, see
    ``info["reasons"]``: ``found_already``, ``stage11_here``, or what ``contrast.measure`` says)."""
    rb = cut_bands(cam, rgb.shape[0], cfg)
    if not rb.ok.any():
        return []
    resp = cn.respond(rgb, cam, cfg, rb=rb)
    new = cn.find(rgb, cam, cfg, resp=resp)
    for c in new:
        if any(cn._inside(b, c.x, c.row) for b in skip_boxes):
            c.info = {"reasons": ["found_already"], "painted": 0, "oneside": True}
            continue
        if any(cn._inside(k.box, c.x, c.row) for k in cands):
            c.info = {"reasons": ["stage11_here"], "painted": 0, "oneside": True}
            continue
        if feat is None:
            feat = cn.features(rgb, cfg.feat_offset, cfg.bright)
        cn.measure(c, resp, feat, cfg)
        c.info["oneside"] = True
        c.info["painted"] = cn.paint(c, feat, resp.good, out, cfg, free)
    return new
