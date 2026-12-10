"""EXPERIMENT (R2, 2026-12-09; OFF: nothing that runs by default imports this). Averaging the last few frames of a
still scene before the color step: the robot is stopped while the detector runs (Dave), so the camera sees the same
scene in consecutive frames and their per-pixel mean has less random noise than any one of them.

In plain words, for every new camera frame:

1. **Guard.** If the scene changed, the frames in the buffer are of another scene, so the buffer is emptied and the
   new frame is used alone. Two checks: (a) a channel mean (B, G or R, whole frame) of the new frame differs from the
   buffer's mean of its channel means by more than ``l_mean`` levels (the exposure or white balance moved, or something
   large moved); (b) a region of an 8 x 6 grid of 80 x 80 px, after the frame's channel means are removed, has a range
   over the buffer plus the new frame above ``l_reg`` levels (something moved in one place: a hand).
2. **Mean.** Otherwise the new frame joins the buffer (the last ``k`` frames are kept) and the picture handed to the
   detector is the per-pixel mean of R, G and B over the buffer, as floats, rounded once to 8 bits (hue is never
   averaged: it is an angle, and orange sits at its wrap). Rounding keeps every later step unchanged: they read 8-bit
   pictures, and after averaging four frames the left-over noise (about 1 level) is well above the rounding (0.29).
3. **The decision-only variant** (``mode="logratio"``): no pixel is changed; the mean over the buffer of stage 11's
   channel ``log((R + 8) / (B + 8))`` is computed instead, and the caller hands it to stage 11 only.

The first frames after a stop (or after a reset) are averaged over what is there: frame 1 alone, then 2, then 3, ...
Pure numpy; no robot, no clock.
"""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass

import cv2
import numpy as np

GRID = (6, 8)                      # rows x columns of 80 x 80 px regions on a 480 x 640 frame


@dataclass(frozen=True)
class AvgConfig:
    k: int = 4                     # frames averaged (the new one included)
    guard: bool = True             # reset on a scene change (checks a and b above)
    l_mean: float = 2.32           # levels: a channel mean moving more than this resets (burst audit 2026-12-09: 3 x the
                                   # sd of a channel mean's frame-to-frame change on the still recordings, 0.774)
    l_reg: float = 10.40           # levels: a region's range above this resets (burst audit: 5 x the sd of a region's
                                   # mean residual over time, 2.08)
    mode: str = "pixels"           # "pixels": the mean picture; "logratio": the mean of stage 11's channel only
    offset: float = 8.0            # stage 11's offset in log((R + offset) / (B + offset)) (ContrastConfig.offset)


def channel_means(bgr: np.ndarray) -> np.ndarray:
    return np.array(cv2.mean(bgr)[:3])


def region_residuals(bgr: np.ndarray, means: np.ndarray) -> np.ndarray:
    """Mean of each 80 x 80 region per channel, minus the frame's channel means (6 x 8 x 3)."""
    x = cv2.resize(bgr[:GRID[0] * 80, :GRID[1] * 80], (GRID[1], GRID[0]), interpolation=cv2.INTER_AREA).astype(np.float32)
    return x - means[None, None, :].astype(np.float32)


def logratio(bgr: np.ndarray, offset: float = 8.0) -> np.ndarray:
    """Stage 11's channel (``contrast.channel``) from a BGR picture."""
    x = bgr.astype(np.float32)
    return np.log((x[..., 2] + offset) / (x[..., 0] + offset))


class FrameAverager:
    """Feed it frames of the camera; it returns the picture (or stage 11's channel) to detect on."""

    def __init__(self, cfg: AvgConfig = AvgConfig()):
        self.cfg = cfg
        self.reset()

    def reset(self) -> None:
        self.frames: deque = deque(maxlen=self.cfg.k)      # the frames in the buffer: uint8 BGR or float32 channel
        self.sum = None                                    # their running sum (float32: exact for integer pixels)
        self.means: deque = deque(maxlen=self.cfg.k)
        self.regions: deque = deque(maxlen=self.cfg.k)
        self.resets = 0                                    # guard trips since the last reset() (for measuring)
        self.pushed = 0

    def _clear(self) -> None:
        self.frames.clear(); self.means.clear(); self.regions.clear()
        self.sum = None

    def _changed(self, m: np.ndarray, r: np.ndarray) -> bool:
        if not self.means:
            return False
        if np.abs(m - np.mean(self.means, 0)).max() > self.cfg.l_mean:
            return True
        allr = np.stack(list(self.regions) + [r])
        return float(np.ptp(allr, 0).max()) > self.cfg.l_reg

    def push(self, bgr: np.ndarray) -> np.ndarray:
        """Add a BGR uint8 frame. Returns the mean picture (BGR uint8) in mode "pixels", the mean channel (float32,
        H x W) in mode "logratio"."""
        self.pushed += 1
        m = channel_means(bgr)
        r = region_residuals(bgr, m)
        if self.cfg.guard and self._changed(m, r):
            self._clear()
            self.resets += 1
        self.means.append(m)
        self.regions.append(r)
        x = logratio(bgr, self.cfg.offset) if self.cfg.mode == "logratio" else bgr
        if len(self.frames) == self.cfg.k:                 # the oldest frame leaves the sum
            self.sum -= self.frames[0]
        self.frames.append(x)
        if self.sum is None:
            self.sum = x.astype(np.float32)
        else:
            self.sum += x
        if len(self.frames) == 1:
            return x
        if self.cfg.mode == "logratio":
            return self.sum / len(self.frames)
        return np.rint(self.sum / len(self.frames)).astype(np.uint8)

    @property
    def n(self) -> int:
        """Frames in the last answer."""
        return len(self.frames)
