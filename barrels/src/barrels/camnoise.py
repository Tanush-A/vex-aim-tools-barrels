"""Photo noise: a frame "re-shot" by a simulated camera. EVAL ONLY, and OFF BY DEFAULT.

Two models:

- ``old`` (the judge's since 2026-12-01; ``flicker.noisy``, ``metric.noisy``, ``2026-12-01_noise_contrast``): every
  pixel times one gain drawn uniformly from 0.97..1.03 for the frame, plus independent Gaussian noise of sigma 2 per
  channel. Every number the judge, the gate and the flicker clause use rests on it; nothing here changes it, and
  nothing that runs by default calls this module.
- ``cal`` (experiments/2026-12-09_noise_calib, calibrated on the still recordings of the burst audit of 2026-12-09):
  1. one gain for the frame, uniform, with the real camera's spread (sd 0.685 %);
  2. pixel noise whose size depends on the scene and the pixel's level, per channel. A bright scene (the campus
     recordings) has little noise on bright surfaces (about 1.1 to 1.4 levels at 160-255) and more in dark and mid
     tones (2.6 to 4.9); a dim lamp scene (the black and wood desk recordings) has much more everywhere (B 6.1, G 3.6,
     R 3.7). Which kind of scene a photo is, is read from the photo itself: the spread of its fine detail on flat
     pixels (``fine_sd``), about 0.85 on the bright recordings and 2.3 to 2.5 on the dim ones; under 1.43 = bright,
     unless the photo is almost black (mean brightness under 50), which is dim;
  3. the noise is alike between neighbouring pixels as measured (0.82 at 1 px, 0.48 at 4 px, 0.28 at 8 px
     horizontally; 0.76, 0.36, 0.17 vertically): a sum of three Gaussian-blurred white noises; half of its variance is
     common to the three channels (the real channels are alike 0.49 to 0.55);
  4. rounded and clipped to 0..255, like the old model.

Every number of ``cal`` and where it comes from: experiments/2026-12-09_noise_calib/PREREG.md.
"""
from __future__ import annotations

import zlib

import cv2
import numpy as np

# ---------------------------------------------------------------- old

OLD_GAIN, OLD_SIGMA = 0.03, 2.0

# ---------------------------------------------------------------- cal (results/2026-12-09_noise_calib/{real,fit,tables}.json)

CAL_GAIN_SD = 0.00685                       # per-frame gain sd, the audit pooled over its 9 still stretches: uniform 1 +- sqrt(3) * this
CAL_BRIGHT = {                              # bright scene: noise sd per channel in each 32-level bin of the pixel's own level
    "B": (2.90, 3.40, 4.60, 3.94, 2.05, 1.21, 1.21, 1.21),     # (0-31, 32-63, ..., 224-255); the campus stretches, 141
    "G": (2.64, 2.69, 4.60, 4.90, 2.50, 1.09, 1.09, 1.09),     # frames, each frame's gain taken out (calib.py tables)
    "R": (2.82, 3.66, 4.60, 3.69, 2.40, 1.40, 1.40, 1.40),
}
CAL_DIM = {"B": 6.06, "G": 3.59, "R": 3.74}  # dim lamp scene: one sd per channel (the black and wood stretches, 13 frames)
CAL_SPLIT = 1.43                            # fine_sd under this = a bright scene (geometric mean of the recordings' 0.85 and 2.39)
DARK_LUMA = 50.0                            # mean brightness under this = dim whatever fine_sd says (the darkest recording is 84)
CAL_PARTS = (                               # the noise's shape in space: a sum of white noises blurred by Gaussians,
    (0.3254, 0.659, 0.544),                 # (share of the variance, sigma x, sigma y in px), fitted to how alike the real
    (0.4458, 2.766, 1.856),                 # noise is 1 to 16 px apart, horizontally and vertically (calib.py fit)
    (0.2288, 16.866, 9.449),
)
CAL_CHANNEL_SHARED = 0.513                  # share of the variance common to the three channels (real channels alike 0.49..0.55)
ROUNDING_VAR = 1.0 / 12.0                   # rounding to whole levels adds this variance; taken off so the result has the table's sd
FLAT_SD, FLAT_MIN = 4.0, 500                # fine_sd: pixels whose 9 x 9 spread is under 4 levels; at least 500 of them, else "dim"


def ksize(sig: float) -> int:
    """The odd kernel size used for a Gaussian of this sigma (4 sigma each side)."""
    return int(2 * np.ceil(4 * sig) + 1)


def _blur_unit(white: np.ndarray, sx: float, sy: float) -> np.ndarray:
    """White noise blurred by a separable Gaussian, re-scaled to unit variance (exactly, from the kernel)."""
    kx = cv2.getGaussianKernel(ksize(sx), sx)
    ky = cv2.getGaussianKernel(ksize(sy), sy)
    out = cv2.sepFilter2D(white, cv2.CV_32F, kx, ky, borderType=cv2.BORDER_REFLECT)
    return out / np.float32(np.sqrt((kx ** 2).sum() * (ky ** 2).sum()))


def _field(rng: np.random.Generator, h: int, w: int) -> np.ndarray:
    """Unit-variance noise of the measured shape, h x w (one channel)."""
    out = np.zeros((h, w), np.float32)
    for share, sx, sy in CAL_PARTS:
        out += np.float32(np.sqrt(share)) * _blur_unit(rng.standard_normal((h, w), dtype=np.float32), sx, sy)
    return out


def fine_sd(bgr: np.ndarray) -> float:
    """The spread of a photo's fine detail on its flat pixels: brightness Y minus its 9 x 9 mean, on pixels whose 9 x 9
    spread is under 4 levels. inf when fewer than 500 pixels are flat. (``2026-12-09_noise_calib/structure.py``.)"""
    b, g, r = [bgr[..., k].astype(np.float32) for k in range(3)]
    Y = 0.299 * r + 0.587 * g + 0.114 * b
    m = cv2.blur(Y, (9, 9))
    sd = np.sqrt(np.maximum(cv2.blur(Y * Y, (9, 9)) - m * m, 0))
    flat = sd < FLAT_SD
    return float((Y - m)[flat].std()) if flat.sum() >= FLAT_MIN else float("inf")


def mean_luma(bgr: np.ndarray) -> float:
    return float((0.299 * bgr[..., 2].astype(np.float32) + 0.587 * bgr[..., 1] + 0.114 * bgr[..., 0]).mean())


def scene(bgr: np.ndarray) -> str:
    """"bright" or "dim". An almost black photo (mean brightness under ``DARK_LUMA``: the camera at its highest gain, and
    too little fine detail survives the JPEG to read the noise from) is dim; otherwise the fine detail decides."""
    if mean_luma(bgr) < DARK_LUMA:
        return "dim"
    return "bright" if fine_sd(bgr) < CAL_SPLIT else "dim"


def sigma_map(bgr: np.ndarray, kind: str | None = None) -> np.ndarray:
    """H x W x 3: the noise sd to add at each pixel and channel (less the rounding that follows)."""
    kind = kind or scene(bgr)
    out = np.empty(bgr.shape, np.float32)
    for c, nm in enumerate("BGR"):
        if kind == "bright":
            tab = np.sqrt(np.maximum(np.square(np.asarray(CAL_BRIGHT[nm], np.float32)) - ROUNDING_VAR, 0)).astype(np.float32)
            out[..., c] = tab[np.clip(bgr[..., c].astype(np.int32) // 32, 0, len(tab) - 1)]
        else:
            out[..., c] = np.float32(np.sqrt(CAL_DIM[nm] ** 2 - ROUNDING_VAR))
    return out


def noisy_bgr_old(bgr: np.ndarray, seed: int, stem: str) -> np.ndarray:
    """The old model, exactly ``flicker.noisy`` (same random stream for the same seed and name)."""
    rng = np.random.default_rng([seed, zlib.crc32(stem.encode())])
    x = bgr.astype(np.float32) * rng.uniform(1 - OLD_GAIN, 1 + OLD_GAIN) + rng.normal(0, OLD_SIGMA, bgr.shape)
    return np.clip(np.rint(x), 0, 255).astype(np.uint8)


def noisy_bgr_cal(bgr: np.ndarray, seed: int, stem: str, kind: str | None = None) -> np.ndarray:
    """The calibrated model on a BGR uint8 image (module docstring). Seeded by the seed and the frame's name, a random
    stream of its own (not the old model's). ``kind`` ("bright" / "dim") overrides the scene read from the photo."""
    rng = np.random.default_rng([seed, zlib.crc32(stem.encode()), 20261209])
    h, w, _ = bgr.shape
    x = bgr.astype(np.float32)
    g = rng.uniform(1 - np.sqrt(3) * CAL_GAIN_SD, 1 + np.sqrt(3) * CAL_GAIN_SD)
    shared = _field(rng, h, w)
    cs, co = np.float32(np.sqrt(CAL_CHANNEL_SHARED)), np.float32(np.sqrt(1 - CAL_CHANNEL_SHARED))
    sig = sigma_map(bgr, kind)
    y = x * np.float32(g)
    for c in range(3):
        y[..., c] += sig[..., c] * (cs * shared + co * _field(rng, h, w))
    return np.clip(np.rint(y), 0, 255).astype(np.uint8)


def noisy_bgr(bgr: np.ndarray, seed: int, stem: str, model: str = "old") -> np.ndarray:
    if model == "old":
        return noisy_bgr_old(bgr, seed, stem)
    if model == "cal":
        return noisy_bgr_cal(bgr, seed, stem)
    raise ValueError(f"unknown noise model {model!r} (old, cal)")


def noisy(frame, seed: int, stem: str, model: str = "old"):
    """A ``pipeline.Frame`` re-shot with this model (``old`` gives exactly ``flicker.noisy``)."""
    from . import pipeline as pl
    return pl.Frame.from_image(noisy_bgr(frame.bgr, seed, stem, model))


def noisy_cal(frame, seed: int, stem: str):
    """``flicker.noisy`` with the calibrated model: a new ``pipeline.Frame``."""
    return noisy(frame, seed, stem, "cal")


def describe(model: str = "old") -> dict:
    """What a stored run records about its noise (``flicker.snapshot``'s ``noise``); the old model's is unchanged."""
    if model == "old":
        return {"gain": OLD_GAIN, "sigma": OLD_SIGMA}
    return {"model": "cal", "gain_sd": CAL_GAIN_SD, "bright": {k: list(v) for k, v in CAL_BRIGHT.items()}, "dim": dict(CAL_DIM),
            "split": CAL_SPLIT, "dark_luma": DARK_LUMA, "parts": [list(p) for p in CAL_PARTS], "channel_shared": CAL_CHANNEL_SHARED}
