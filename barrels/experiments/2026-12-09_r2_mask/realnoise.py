"""A camera-noise model calibrated on the still recordings, for flicker DIAGNOSIS only (R2, 2026-12-09).

The judge's noise (``metric.noisy``: gain 0.97 to 1.03, Gaussian sigma 2.0 per pixel and channel) is NOT changed: the
pass-rule margins were measured with it. ``noise.py`` measured that the real camera's noise has another shape: it
comes in blotches the size of a JPEG block (a pixel and its neighbour are 0.85 alike), it is three to four times
stronger at edges, and the frame's gain moves about 0.7 %, not 1.7 %. The robot sends JPEG pictures; noise that the
sensor adds BEFORE the picture is packed comes out of the packing as blotches and as ringing at edges. So the model
is: one gain per frame, Gaussian noise per channel, then the picture packed and unpacked as a JPEG.

Three numbers per light (``calib.py`` picks them on the still recordings, never on a train frame): the noise before
packing (per channel), and the JPEG quality. ``results/2026-12-09_r2_mask/noise_model.json`` holds them; the values
below are used when that file is missing.
"""
from __future__ import annotations

import json
import zlib
from pathlib import Path

import cv2
import numpy as np

from barrels import pipeline as pl

ROOT = Path(__file__).resolve().parents[2]
MODEL = ROOT / "results" / "2026-12-09_r2_mask" / "noise_model.json"
GAIN = 0.006                                        # one frame's gain: spread 0.6 % (measured 0.7 to 1.2 %, steps 0.4 to 0.8 %)
DEFAULT = {"day": {"sigma": [3.0, 3.0, 3.0], "quality": 60}, "lamp": {"sigma": [9.0, 4.0, 4.0], "quality": 60}}
_P: dict = {}


def params(kind: str) -> dict:
    if not _P:
        _P.update(json.loads(MODEL.read_text())["models"] if MODEL.exists() else DEFAULT)
    return _P[kind]


def kind_of(stem: str) -> str:
    """Which calibration a train frame gets: the lamp sets the lamp one, everything else the daylight one."""
    parts = stem.split("_")
    return "lamp" if len(parts) > 1 and parts[1].startswith("lamp") else "day"


def degrade(bgr: np.ndarray, rng, p: dict, gain: float = GAIN) -> np.ndarray:
    x = bgr.astype(np.float32) * (1.0 + rng.normal(0, gain))
    x += rng.normal(0, 1, bgr.shape).astype(np.float32) * np.asarray(p["sigma"], np.float32)
    img = np.clip(np.rint(x), 0, 255).astype(np.uint8)
    ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, int(p["quality"])])
    return cv2.imdecode(buf, cv2.IMREAD_COLOR)


def noisy(frame, seed: int, stem: str, kind: str | None = None):
    """The same call as ``metric.noisy``: a re-shot copy of a photo, with the calibrated model."""
    rng = np.random.default_rng([seed, zlib.crc32(stem.encode()), 20261209])
    return pl.Frame.from_image(degrade(np.asarray(frame.bgr), rng, params(kind or kind_of(stem))))
