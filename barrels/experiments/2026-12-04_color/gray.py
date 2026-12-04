"""Stage 11b, the stripe by structure (2026-12-04, EXPERIMENT ONLY): a barrel whose stripe the color step did not
paint at all, whatever color it reads (gray, dark, glare). Per row the geometry predicts a stripe band and a body band
above and below it (``contrast.row_bands``). A column agrees when the color step painted the body color in at least
``body_min`` of both body bands and in at most ``stripe_max`` of the stripe band, and the stripe band is darker than
the body bands (median brightness at most ``dark`` x theirs) - a stripe of the other color is darker than the
body on every barrel. A candidate is a point where at least ``share`` of the counting window agrees, the strongest
first; a candidate inside a found box, or inside a stronger candidate's box, is dropped. Each kept candidate's stripe
band (its agreeing columns, its unpainted pixels) is painted the other color; then stages 1-10 run again."""
from __future__ import annotations

import numpy as np

from barrels import contrast as cn
from barrels.io import BLUE, ORANGE, OTHER


def _band(cs, a, b):
    return (cs[b] - cs[a]) / np.maximum(b - a, 1)[:, None]


def candidates(mask, val, cam, ccfg, skip_boxes=(), body_min=0.6, stripe_max=0.15, share=0.5, dark=0.85, limit=10):
    h, w = mask.shape
    rb = cn.row_bands(cam, h, ccfg)
    v = cn._vsum(val.astype(np.float64))
    Sv, Uv, Lv = (_band(v, a, b) for a, b in ((rb.s0, rb.s1), (rb.u0, rb.u1), (rb.l0, rb.l1)))
    out = []
    for color in (ORANGE, BLUE):
        cs = cn._vsum((mask == color).astype(np.float64))
        S, U, L = (_band(cs, a, b) for a, b in ((rb.s0, rb.s1), (rb.u0, rb.u1), (rb.l0, rb.l1)))
        unp = cn._vsum((mask == OTHER).astype(np.float64))
        Sn = _band(unp, rb.s0, rb.s1)
        ok = (U >= body_min) & (L >= body_min) & (S <= stripe_max) & (Sn >= 1 - stripe_max - 0.05) & (Sv <= dark * np.minimum(Uv, Lv)) & rb.ok[:, None]
        sh = cn._hmean(ok.astype(np.float64), rb.half)
        ys, xs = np.nonzero(sh >= share)
        for y, x in zip(ys, xs):
            out.append((float(sh[y, x]), int(y), int(x), color, ok))
    out.sort(key=lambda t: -t[0])
    kept = []
    for s, y, x, color, ok in out:
        W = float(rb.width[y])
        box = (x + 0.5 - W / 2, float(rb.top[y]), x + 0.5 + W / 2, float(rb.bottom[y]))
        if any(cn._inside(b, x, y) for b in skip_boxes) or any(cn._inside(k["box"], x, y) or cn._inside(box, k["x"], k["row"]) for k in kept):
            continue
        kept.append({"x": x, "row": y, "color": color, "share": s, "box": box, "ok": ok})
        if len(kept) >= limit:
            break
    return kept, rb


def paint(mask, kept, rb):
    out = mask.copy()
    for k in kept:
        y, x0, x1 = k["row"], int(max(0, k["box"][0])), int(min(mask.shape[1], k["box"][2]))
        cols = np.nonzero(k["ok"][y, x0:x1])[0] + x0
        if cols.size == 0:
            continue
        a, b = int(round(rb.s_top[y])), int(round(rb.s_bot[y]))
        sub = out[a:b, cols]
        sub[sub == OTHER] = BLUE if k["color"] == ORANGE else ORANGE
        out[a:b, cols] = sub
    return out
