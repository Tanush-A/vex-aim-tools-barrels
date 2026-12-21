"""R2, fix (a): use the stillness. The last k camera frames become one picture before anything reads it.

EXPERIMENT ONLY (a wrapper around a detector version; nothing that runs by default imports this).

The detector is off while the robot moves (Dave, 2026-12-04), so while it runs the camera is still and k frames in a
row are k readings of the same scene. Camera noise is nearly independent from frame to frame (measured: ``noise.py``),
so combining k frames takes it down by about the square root of k, at EVERY pixel and at every limit at once.

Two ways to combine (``how``):
- ``"median"``: each pixel and channel takes the middle value of its last k frames. A thing that moves between two
  frames (a hand, a barrel being put down) is in the wrong place in only one of three frames, so the middle value is
  the picture without the ghost, one frame late. No number besides k.
- ``"mean"``: the plain mean. Lower noise than the median (0.58 against 0.67 of one frame for k = 3), but a moving
  thing leaves a ghost: only right when nothing moves. In the replay of a still photo nothing moves.

Until k frames have come in, the frames there are so far are used (one frame = that frame, unchanged). So a single
still photo is read exactly as without this wrapper.

Where it would go live: ``worldmap_bridge.BarrelDetectorHook.on_image`` (and so ``camview`` and ``live/barrel_live``),
right where the camera frame becomes a ``pipeline.Frame``: keep the last k frames in a ``Still``, pass
``still.push(frame)`` on to ``detect_frame``; ``reset()`` whenever the robot starts to move.
"""
from __future__ import annotations

from collections import deque

import numpy as np

from barrels import pipeline as pl


def middle3(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> np.ndarray:
    return np.maximum(np.minimum(a, b), np.minimum(np.maximum(a, b), c))


class Still:
    def __init__(self, k: int = 3, how: str = "median"):
        assert how in ("median", "mean") and k >= 1
        self.k, self.how = k, how
        self.buf: deque = deque(maxlen=k)

    def reset(self) -> None:
        self.buf.clear()

    def push(self, frame: pl.Frame) -> pl.Frame:
        """Take the newest frame in; give back the picture the detector should read."""
        self.buf.append(np.asarray(frame.bgr))
        n = len(self.buf)
        if n == 1:
            return frame
        if self.how == "median" and n == 3:
            img = middle3(*self.buf)
        elif self.how == "median":
            img = np.rint(np.median(np.stack(self.buf), axis=0)).astype(np.uint8)   # two frames: their mean
        else:
            img = np.rint(np.mean(np.stack(self.buf), axis=0, dtype=np.float32)).astype(np.uint8)
        return pl.Frame.from_image(np.ascontiguousarray(img))


def wrap(inner, cfg: dict):
    """``inner``: ``detect(frame, hints) -> boxes``. The same call, reading the last k frames as one picture."""
    st = Still(int(cfg.get("k", 3)), cfg.get("how", "median"))

    def detect(frame, hints=()):
        return inner(st.push(frame), hints)

    def still(frames, hints=()):
        """A fresh still scene: these frames in order (oldest first); the boxes on the last one. Leaves no memory."""
        st.reset()
        pic = None
        for f in frames:
            pic = st.push(f)
        st.reset()
        return inner(pic, hints)
    detect.reset, detect.still, detect.k = st.reset, still, st.k
    detect.buf = st.buf                     # the camera frames kept (M5a, 2026-12-20: read by a spec with still_gentle only)
    return detect
