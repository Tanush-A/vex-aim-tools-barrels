"""Stage 12 through the still camera (experiment 2026-12-10_c1s_strays; plan PREREG.md). EXPERIMENT ONLY: reached
through ``"s12_persist"`` in a version spec (``arms.make``); nothing that runs by default imports this.

Stage 12 decides pixel by pixel (nearest reference in feature space), with no idea of camera noise. In a dim scene
the noise moves a dark surface's pixels in and out of the barrel color's reach from frame to frame; stages 1-10 close
the speckle into blobs and a box comes and goes. A barrel stage 12 paints is a solid region that is there in every
frame. The still camera (the detector runs only while the robot stands still) gives k readings of the same scene, so:

- ``level: "pixel"``: a pixel keeps stage 12's paint only when stage 12 painted it the same color in each of the last
  k frames (this one included). The opposite of the sticky color step (R2): there a pixel already painted is easy to
  keep, because the fixed colors are the base; here stage 12 only ADDS, so its paint must be steady to count.
- ``level: "box"``: a box stage 12 adds is kept only when, in each of the k - 1 frames before, some box of its color
  on it was proposed (by any step before stage 12, or by stage 12 itself before this rule).

k is the still camera's window (``avg.k``, 3 in C1s): no new number. Until k frames have come in, the frames there are
so far are used; one still photo (the judge's clean run) is read exactly as without this rule. ``mem`` is emptied
with the rest of the version's memory when the scene is new (``versions.make``'s ``reset``).
"""
from __future__ import annotations

import numpy as np

from barrels import counting as ct, stage12 as s12
from barrels.io import OTHER


class Persist12(s12.Stage12):
    def __init__(self, cfg, model, cam, dcfg, *, mem: dict, k: int, level: str):
        super().__init__(cfg, model, cam, dcfg)
        assert level in ("pixel", "box") and k >= 1
        self.mem, self.k, self.level = mem, k, level
        self._raw = None

    def filter_paint(self, paint: np.ndarray) -> np.ndarray:
        self._raw = paint.copy()
        if self.level != "pixel":
            return paint
        out = paint.copy()
        for p in self.mem.get("paint", [])[-(self.k - 1):] if self.k > 1 else []:
            out[p != out] = OTHER
        return out

    def run(self, frame, b=None):
        self._raw = None
        res = super().run(frame, b)
        keep_n = self.k - 1
        if self.level == "pixel":
            raw = self._raw if self._raw is not None else np.zeros(res.base.painted.shape, np.uint8)   # nothing painted
            hist = self.mem.setdefault("paint", [])
            hist.append(raw)
            del hist[: max(0, len(hist) - keep_n)]
            return res
        hist = self.mem.setdefault("boxes", [])
        cands = list(res.added)
        keep = [a for a in cands if all(any(o.color == a.color and ct.is_on(a, o) for o in prev) for prev in hist[-keep_n:])] if keep_n else cands
        hist.append(list(res.base.boxes) + cands)
        del hist[: max(0, len(hist) - keep_n)]
        res.added = keep
        res.boxes = sorted(list(res.base.boxes) + keep, key=lambda x: x.bbox[0])
        return res
