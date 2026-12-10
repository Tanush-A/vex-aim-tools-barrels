"""Color steps of the 2026-12-04 block. EXPERIMENT ONLY.

``sized``: today's windows (the core), plus wider windows (the extension) accepted only in a patch the size of a
barrel. Per class: the pixels the core paints and the pixels only the wide windows paint are joined into connected
patches (8-neighbours); a patch with extension pixels keeps them only when it is at most ``k_w`` x the width one
barrel has at its bottom row (``detector.expected_width_px``) and at most ``k_h`` x that width tall. A wood table, a
wall or a hand is bigger than a barrel, so it keeps today's colors only. Core pixels are never removed."""
from __future__ import annotations

import cv2
import numpy as np

from barrels import detector as det, pipeline as pl
from barrels.io import BLUE, ORANGE, OTHER


def sized(frame, core_model, wide_model, cam, k_w: float = 1.3, k_h: float = 1.5, log: list | None = None, mode: str = "any", weak: float = 0.5, link: int = 0, fill: float = 0.0, hints: tuple = (), segment=None) -> np.ndarray:
    seg = segment if segment is not None else (lambda f, m: pl.segment(f, m)[0])   # segment: another per-pixel color step (R2, 2026-12-09)
    core = seg(frame, core_model)
    wide = seg(frame, wide_model)
    out = core.copy()
    H = core.shape[0]
    for c in (ORANGE, BLUE):
        ext = (wide == c) & (core == OTHER)
        if not ext.any():
            continue
        union = ((core == c) | ext).astype(np.uint8)
        if link:                                      # patches within ``link`` px of each other are one patch: a speckled
            grown = cv2.dilate(union, np.ones((2 * link + 1, 2 * link + 1), np.uint8))   # table is one big patch, not many
            n, lab, st, _ = cv2.connectedComponentsWithStats(grown, connectivity=8)
            lab = np.where(union > 0, lab, 0)
        else:
            n, lab, st, _ = cv2.connectedComponentsWithStats(union, connectivity=8)
        has_ext = np.bincount(lab[ext], minlength=n) > 0
        for i in np.nonzero(has_ext)[0]:
            if i == 0:
                continue
            sel = (lab == i)
            ys, xs = np.nonzero(sel)                  # the patch's own pixels (not the grown ones)
            x, y, w, h = int(xs.min()), int(ys.min()), int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)
            W = det.expected_width_px((x, y, x + w, y + h), cam, H)
            why = "ok"
            if not (np.isfinite(W) and w <= k_w * W and h <= k_h * W):
                why = "size"                          # bigger than a barrel, or reaching above the horizon (no width there)
            elif fill and len(ys) < fill * w * h:
                why = "fill"                          # a barrel is a solid patch: its pixels fill its box
            elif mode == "weak" and (sel & (core == c)).sum() >= weak * len(ys):
                why = "weak"
            if log is not None:
                log.append({"cls": c, "box": (x, y, x + w, y + h), "W": round(float(W), 1), "why": why, "ext": int((sel & ext).sum()),
                            "fill": round(len(ys) / (w * h), 2)})
            if why == "ok":
                add = sel & ext
                if mode == "nodown":                  # no extension pixel below the lowest core pixel of the patch
                    cy = np.nonzero((sel & (core == c)).any(1))[0]   # (shadows and reflections lie under a barrel)
                    if cy.size:
                        add[cy.max() + 1:] = False
                out[add] = c
    if hints:                                         # live only (flicker, 2026-12-04): inside a box the view showed on the last
        hm = np.zeros(core.shape, bool)               # frame the wide windows apply as they are (a barrel on screen needs less
        for x0, y0, x1, y1 in hints:                  # evidence to stay)
            hm[max(0, int(y0)):int(y1), max(0, int(x0)):int(x1)] = True
        for c in (ORANGE, BLUE):
            out[(wide == c) & (core == OTHER) & (out == OTHER) & hm] = c
    return out
