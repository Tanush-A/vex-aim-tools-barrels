"""L-c, the measuring step: the one-sided stripe reading, as PREREG.md describes it. EXPERIMENT ONLY, measuring only.

Stage 11 reads a stripe as a band that is bluer (or redder) than the body band above it AND the body band below it.
On a row where the frame's bottom edge cuts the lower body band, it reads nothing. The one-sided reading is the same
response with the stripe band compared with the ONE body band that is in the frame, the upper one.

It is built from stage 11's own code with one change: the row bands. ``cut_bands`` gives, for the rows stage 11
cannot read because the frame cuts the lower body band, the same stripe band and upper body band, and puts the upper
band in the place of the lower one. ``contrast.sandwich(S, U, U)`` is then ``U - S``: the stripe against the upper
body alone. ``contrast.find`` and ``contrast.measure`` run unchanged on that response (in ``measure`` the "lower"
cell is the upper cell, so the body color is the upper body's). No number is new here: the margin, the width share
and the strength floor are stage 11's.

The frame's TOP edge never cuts a body band of a barrel standing on the table with this camera (a barrel whose
bottom row is the frame's last row has its top at row 232), so only the bottom side exists here.
"""
from __future__ import annotations

import numpy as np

from barrels import contrast as cn, geometry as geo


def bands(cam: geo.CameraModel, h: int, cfg: cn.ContrastConfig = cn.ContrastConfig(), which: str = "cut") -> cn.RowBands:
    """Row bands for the one-sided reading: the lower body band replaced by the upper one.

    ``which="cut"``: only the rows stage 11 cannot read because the frame cuts the lower body band to under
    ``cfg.x_low_keep`` of its rows (0.5), while the stripe band and the upper body band keep at least half of theirs.
    ``which="all"``: only the rows stage 11 can read (to count what the reading would do if it were allowed there)."""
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
        low_cut = got[2] < cfg.x_low_keep * want[2] or got[2] < 1
        if (which == "cut") != low_cut:
            continue
        ok[y] = True
        f["top"][y], f["bottom"][y], f["s_top"][y], f["s_bot"][y], f["width"][y] = b.top, b.bottom, b.stripe_top, b.stripe_bottom, b.width_px
        for k, v in zip(("s0", "s1", "u0", "u1"), c[:4]):
            i[k][y] = v
        i["l0"][y], i["l1"][y] = c[2], c[3]                 # the lower band := the upper band
        i["half"][y] = max(1, int(round(cfg.window * b.width_px / 2)))
    return cn.RowBands(ok=ok, **f, **i)


def read(rgb: np.ndarray, cam: geo.CameraModel, cfg: cn.ContrastConfig = cn.ContrastConfig(), which: str = "cut"):
    """(candidates, response) of the one-sided reading on one picture. Each candidate is ``contrast.measure``d: its
    ``info["reasons"]`` is empty when stage 11's own two checks pass."""
    rb = bands(cam, rgb.shape[0], cfg, which)
    resp = cn.respond(rgb, cam, cfg, rb=rb)
    cands = cn.find(rgb, cam, cfg, resp=resp)
    if cands:
        feat = cn.features(rgb, cfg.feat_offset, cfg.bright)
        for c in cands:
            cn.measure(c, resp, feat, cfg)
    return cands, resp
