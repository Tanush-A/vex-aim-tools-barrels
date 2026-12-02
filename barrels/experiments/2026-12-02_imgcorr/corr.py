"""Image corrections in memory, before the pipeline (experiment 2026-12-02_imgcorr; plan: PREREG.md).

EXPERIMENT ONLY. Nothing that runs by default imports this file. A correction is a function BGR uint8 -> a NEW BGR
uint8 picture; the input is never written. Every number is fixed in PREREG.md before any judged run.

Two ways to use a correction (the "mode"):

- ``W`` (whole pipeline): the corrected picture goes through ``pipeline.detect_frame``; the color step and the stripe
  by contrast both see it.
- ``K`` (color step only): the color step reads the corrected picture; the detector runs on that mask; the stripe by
  contrast reads the ORIGINAL picture (``contrast.add_boxes(original.rgb, corrected_mask, ...)``).
"""
from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np

from barrels import contrast as cn, detector as det, geometry as geo, pipeline as pl

HERE = Path(__file__).resolve().parent
BARRELS = HERE.parents[1]
CAM = geo.AIM_4A8B6118_BOXFIT

# -- the numbers (PREREG.md, "The corrections")
V_MIN, CLIP, MIN_PX = 40, 250, 200          # readable pixels for an estimate (as 2026-11-27): brightest channel in [40, 250)
GAIN_LO, GAIN_HI = 0.25, 4.0                # white-balance gains held inside this
WP_PCT = 99.0                               # white patch: the 99th percentile per channel
EXP_PCT, EXP_TARGET, EXP_MAX = 99.0, 200.0, 4.0   # exposure: the 99th percentile of the brightest channel (rows >= 50) -> 200, gain in [1, 4]
GATE_ROW = 50
CLAHE_CLIP, CLAHE_TILES = 2.0, (8, 8)       # CLAHE on LAB L
LIFT_GAMMA = 0.65                           # tone lift: V' = 255 (V / 255) ** 0.65, so V = 15 -> 40 (the brightness floor)


def _apply_gains(bgr: np.ndarray, g_rgb: np.ndarray) -> np.ndarray:
    return np.clip(np.rint(bgr.astype(np.float32) * np.asarray(g_rgb, np.float32)[::-1]), 0, 255).astype(np.uint8)


def _readable(bgr: np.ndarray) -> np.ndarray:
    m = bgr.max(-1)
    return (m >= V_MIN) & (m < CLIP)


def gray_world(bgr: np.ndarray, alpha: float = 1.0) -> np.ndarray:
    """Gray world, as 2026-11-27 (``wb.py``): L = mean colour of the readable pixels; g_c = (mean(L) / L_c) ** alpha."""
    keep = _readable(bgr)
    if keep.sum() < MIN_PX:
        return bgr.copy()
    L = np.maximum(bgr[keep][:, ::-1].astype(np.float64).mean(0), 1.0)      # R, G, B
    return _apply_gains(bgr, np.clip((L.mean() / L) ** alpha, GAIN_LO, GAIN_HI))


def white_patch(bgr: np.ndarray) -> np.ndarray:
    """Max-RGB, robust: P_c = 99th percentile of channel c over the readable pixels; g_c = mean(P) / P_c (full)."""
    keep = _readable(bgr)
    if keep.sum() < MIN_PX:
        return bgr.copy()
    P = np.maximum(np.percentile(bgr[keep][:, ::-1].astype(np.float64), WP_PCT, axis=0), 1.0)
    return _apply_gains(bgr, np.clip(P.mean() / P, GAIN_LO, GAIN_HI))


def exposure_gain(bgr: np.ndarray) -> np.ndarray:
    """One gain for the whole frame: the 99th percentile of the brightest channel below row 50 is brought to 200;
    the gain is held in [1, 4] (never darkens)."""
    v = bgr[GATE_ROW:].max(-1)
    p = max(float(np.percentile(v, EXP_PCT)), 1.0)
    g = float(np.clip(EXP_TARGET / p, 1.0, EXP_MAX))
    if g == 1.0:
        return bgr.copy()
    return _apply_gains(bgr, np.array([g, g, g]))


def exposure_then_half_gray(bgr: np.ndarray) -> np.ndarray:
    return gray_world(exposure_gain(bgr), 0.5)


_CLAHE = cv2.createCLAHE(clipLimit=CLAHE_CLIP, tileGridSize=CLAHE_TILES)


def clahe_l(bgr: np.ndarray) -> np.ndarray:
    """CLAHE on the lightness channel of 8-bit LAB only (a and b untouched)."""
    lab = cv2.cvtColor(np.ascontiguousarray(bgr), cv2.COLOR_BGR2LAB)
    lab[..., 0] = _CLAHE.apply(np.ascontiguousarray(lab[..., 0]))
    return cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)


_LIFT = np.array([0.0] + [255.0 * (v / 255.0) ** LIFT_GAMMA / v for v in range(1, 256)], np.float32)   # factor by V


def tone_lift(bgr: np.ndarray) -> np.ndarray:
    """Per pixel, all three channels times the same factor 255 (V/255)^0.65 / V (V = brightest channel): dark pixels
    lifted most, hue and HSV saturation unchanged but for rounding."""
    f = _LIFT[bgr.max(-1)]
    return np.clip(np.rint(bgr.astype(np.float32) * f[..., None]), 0, 255).astype(np.uint8)


def tone_lift_then_half_gray(bgr: np.ndarray) -> np.ndarray:
    return gray_world(tone_lift(bgr), 0.5)


CORRECTIONS = {
    "A1_gray_world": lambda b: gray_world(b, 1.0),
    "A2_gray_world_half": lambda b: gray_world(b, 0.5),
    "B_white_patch99": white_patch,
    "C_exposure": exposure_gain,
    "D_exposure_halfgray": exposure_then_half_gray,
    "E_clahe_L": clahe_l,
    "F1_tone_lift": tone_lift,
    "F2_tone_lift_halfgray": tone_lift_then_half_gray,
}
MODES = ("W", "K")


def detector_for(name: str, mode: str, model=None):
    """A judge ``detect_frame(stem, frame)`` for correction ``name`` in ``mode`` W or K."""
    fn = CORRECTIONS[name]
    model = model if model is not None else pl.default_model()
    cfg = det.DetConfig()

    def detect_frame(stem: str, frame) -> list:
        fc = pl.Frame.from_image(fn(np.asarray(frame.bgr)))
        if mode == "W":
            return pl.detect_frame(fc, model, CAM, cfg)
        mask = pl.segment(fc, model)[0]
        boxes = det.detect(mask, cfg, CAM)
        return cn.add_boxes(frame.rgb, mask, boxes, CAM, cfg)
    detect_frame.describe = f"{name}, mode {mode} ({'whole pipeline sees the corrected picture' if mode == 'W' else 'color step only; contrast reads the original'})"
    return detect_frame


def patched_detect_frame(name: str, mode: str):
    """A drop-in for ``pipeline.detect_frame`` (same signature) that corrects first: for the gate, which calls
    ``pl.detect_frame(frame, model, cam, det_cfg, contrast=...)`` with its own model (the HOME re-fit)."""
    fn = CORRECTIONS[name]
    orig = pl.detect_frame

    def detect_frame(frame, model=None, cam=None, det_cfg=None, *, contrast=True, mask=None, log=None):
        fc = pl.Frame.from_image(fn(np.asarray(frame.bgr)))
        if mode == "W":
            return orig(fc, model, cam, det_cfg, contrast=contrast, log=log)
        model_ = model if model is not None else pl.default_model()
        cam_ = cam if cam is not None else CAM
        cfg_ = det_cfg if det_cfg is not None else det.DetConfig()
        m = pl.segment(fc, model_)[0]
        boxes = det.detect(m, cfg_, cam_, log)
        return cn.add_boxes(frame.rgb, m, boxes, cam_, cfg_, log=log) if contrast else boxes
    detect_frame._orig = orig
    return detect_frame
