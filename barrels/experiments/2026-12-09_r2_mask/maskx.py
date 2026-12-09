"""R2, fixes (b) and (c): a steadier color step. EXPERIMENT ONLY (reached through ``x_mask`` in a version spec).

**The distance to a limit in noise units.** Today a pixel is barrel color when four tests pass: hue at or above the
low limit, hue at or under the high limit, saturation at or above the floor, brightness at least 40. ``margins``
gives, per class and pixel, how far inside the nearest of those limits the pixel sits, divided by how much camera
noise of ``sigma`` gray levels per channel moves that reading at THIS pixel:

    hue moves by about         40 x sigma / chroma        (chroma = max - min of the three channels)
    saturation moves by about  255 x sigma / brightness   (brightness = the max channel)
    brightness moves by        sigma

(both formulas checked against the 11-run replay, ``cause.py``: 0.80 against 0.80 hue units at chroma 80 to 119, 4.0
against 4.1 saturation units at brightness 100 to 149). ``z >= 0`` is exactly today's mask; ``z = -2`` is a pixel two
noise units outside.

**(b) Pixel hysteresis, the double threshold of Canny's edge detector** (``kind: "hyst"``): pixels with ``z >= hi``
are seeds; pixels with ``z >= lo`` are kept when they hang together (8 neighbours) with a seed. The gap between the
two is in noise units, so it is wide where the camera's hue is jumpy (dim, weakly colored pixels) and narrow where it
is steady; no number is set per place.

``sigma`` = 2.0 gray levels: the judge's noise, and inside what ``noise.py`` measured on the still recordings (1.2 to
1.6 on flat daylight pixels, 2.8 to 3.0 under the lamp, 4 to 7 at edges).
"""
from __future__ import annotations

import cv2
import numpy as np

from barrels import pipeline as pl
from barrels.io import BLUE, ORANGE, OTHER

SIGMA = 2.0
FIXES = {"hystA": {"kind": "hyst", "lo": -2.0, "hi": 0.0},      # seeds: today's mask; kept: up to 2 noise units outside, joined to a seed
         "hystB": {"kind": "hyst", "lo": -1.0, "hi": 1.0},      # seeds: 1 unit inside; kept: up to 1 unit outside, joined to a seed
         "stick": {"kind": "sticky", "z0": 2.0}}                # (c): a painted pixel stays painted until it is 2 noise units outside


def margins(frame: pl.Frame, model: pl.Model, sigma: float = SIGMA) -> dict[int, np.ndarray]:
    cfg = model.cfg
    assert cfg.color_model == "hs" and not cfg.hs_adapt and not cfg.hs_light, "the fixed hs model only"
    chroma = np.maximum(frame.sat.astype(np.float32), 1.0)
    val = frame.val.astype(np.float32)
    s_hue = 40.0 * sigma / chroma
    s_sat = 255.0 * sigma / np.maximum(val, 1.0)
    z_val = (val - cfg.v_min + 0.5) / sigma
    out = {}
    for c in pl.CLASSES:
        hs = frame.hs(pl.HUE_SHIFT[c])
        box = model.boxes[c]
        assert all(float(v).is_integer() for v in (*box.lo, *box.hi)), "whole-number limits (the half step below assumes it)"
        h, s = hs[..., 0], hs[..., 1]
        z = np.minimum(np.minimum((h - box.lo[0] + 0.5) / s_hue, (box.hi[0] + 0.5 - h) / s_hue),
                       np.minimum(np.minimum((s - box.lo[1] + 0.5) / s_sat, (box.hi[1] + 0.5 - s) / s_sat), z_val))
        if cfg.horizon_row is not None:
            z[: max(0, cfg.horizon_row)] = -np.inf
        out[c] = z
    return out


def hysteresis(z: np.ndarray, lo: float, hi: float) -> np.ndarray:
    loose = (z >= lo).astype(np.uint8)
    n, lab = cv2.connectedComponents(loose, connectivity=8)
    keep = np.zeros(n, bool)
    keep[np.unique(lab[z >= hi])] = True
    keep[0] = False
    return keep[lab]


def decide(z: np.ndarray, cfg: dict) -> np.ndarray:
    kind = cfg["kind"]
    if kind == "hyst":
        return hysteresis(z, float(cfg["lo"]), float(cfg["hi"]))
    if kind == "plain":                                   # today's mask from the margins (a check of ``margins``)
        return z >= 0
    raise ValueError(f"unknown x_mask kind {kind!r}")


def segment(frame: pl.Frame, model: pl.Model, cfg: dict, memory: dict | None = None) -> np.ndarray:
    """The class mask (as ``pipeline.segment(frame, model)[0]``) with the decision of ``cfg``.

    ``kind: "sticky"`` (fix (c), hysteresis in TIME): a pixel is painted when it passes today's test (``z >= 0``), or
    when it was painted on the frame before and is still within ``z0`` noise units of the limit (``z >= -z0``). The
    first frame of a still scene has no frame before: it is today's mask exactly. ``memory`` holds the last frame's
    answer per color model; the caller empties it when the scene is new (the robot moved)."""
    z = margins(frame, model, float(cfg.get("sigma", SIGMA)))
    if cfg["kind"] == "sticky":
        mem = memory if memory is not None else {}
        prev = mem.get(id(model))
        cand = {}
        for c in pl.CLASSES:
            cand[c] = z[c] >= 0
            if prev is not None and prev[c].shape == z[c].shape:
                cand[c] |= prev[c] & (z[c] >= -float(cfg["z0"]))
        mem[id(model)] = {c: cand[c].copy() for c in pl.CLASSES}
    else:
        cand = {c: decide(z[c], cfg) for c in pl.CLASSES}
    both = cand[ORANGE] & cand[BLUE]
    if both.any():                                        # as pipeline.segment: redder than blue = orange
        ow = frame.rgb[..., 0] > frame.rgb[..., 2]
        cand[ORANGE] &= ~both | ow
        cand[BLUE] &= ~both | ~ow
    mask = np.full(frame.shape, OTHER, np.uint8)
    mask[cand[ORANGE]] = ORANGE
    mask[cand[BLUE]] = BLUE
    return mask


# ---------------------------------------------------------------- for cause.py: "<base>+<fix>"

def cause_step(name: str):
    """A color step for ``cause.py``: ``today+hystA``, ``n10s1+med3``, ... (base ``today`` or ``n10s1``; fix a key of
    ``FIXES`` or ``med<k>`` / ``avg<k>``: the last k frames as one picture, ``tavg.Still``)."""
    import sys
    from pathlib import Path
    here = Path(__file__).resolve().parent
    for p in (here, here.parent / "versions"):
        if str(p) not in sys.path:
            sys.path.insert(0, str(p))
    import tavg
    import versions as V
    base, fix = name.split("+")
    still = None
    if fix[:3] in ("med", "avg") and fix[3:4].isdigit():        # "med3", "avg5", "med3stick"
        still = {"k": int(fix[3]), "how": {"med": "median", "avg": "mean"}[fix[:3]]}
        fix = fix[4:]
    xm = FIXES[fix] if fix else None
    A = V._arms()
    m = pl.default_model()

    def run(frames):
        memory: dict = {}
        segfn = (lambda fr, mdl: segment(fr, mdl, xm, memory)) if xm else (lambda fr, mdl: pl.segment(fr, mdl)[0])
        if still:
            st = tavg.Still(**still)
            frames = [st.push(f) for f in frames]
        out = []
        for f in frames:
            if base == "today":
                out.append({"mask": segfn(f, m), "frame": f, "model": m})
            else:
                sp = V.spec("N10S1")["sized"]
                wide = A.model_for(sp["win"])
                kw = {k: v for k, v in sp.items() if k != "win"}
                fc = pl.Frame.from_image(A.stack.corr.exposure_then_half_gray(np.asarray(f.bgr)))
                out.append({"mask": A.colorx.sized(fc, m, wide, A.CAM, segment=segfn, **kw), "frame": fc, "model": wide, "wide": segfn(fc, wide)})
        return out
    return run
