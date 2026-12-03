"""Stacking (experiment 2026-12-02_stack; plan: PREREG.md). EXPERIMENT ONLY: nothing that runs by default imports this.

One frame, in this order (every piece copied from its own branch, unchanged):

1. **D** (``wip/exp-imgcorr``, ``corr.exposure_then_half_gray``): the corrected picture. The color step and stages 1-10
   always read it. Mode W: stage 11 contrast, E and stage 12 also read it; mode K: they read the original.
2. Stages 1-10 on the color step's mask; stage 11 (``contrast.contrast_mask`` with today's boxes skipped, stages 1-10
   again, boxes only added) - exactly ``pipeline.detect_frame``'s path.
3. **E** (``wip/exp-contrast-gaps-2``, ``gaps.detect`` with only ``edge`` on, 0.6): contrast candidates whose window
   the side of the frame cuts, counted inside the frame; kept when not inside a found box or a stage-11 candidate's
   box; painted into the stage-11 mask; stages 1-10 again; a box on no existing box is added.
4. **F_G1** (``wip/exp-stage12``, ``Stage12Config(g_extent=True)``): stage 12 on the mask after E, with every box so
   far as "found". Boxes only added.

Without D, E and F this is ``pipeline.detect_frame`` (checked by ``check.py``).
"""
from __future__ import annotations

import sys
from dataclasses import replace
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
BARRELS = HERE.parents[1]
sys.path.insert(0, str(BARRELS / "experiments" / "2026-12-02_imgcorr"))
sys.path.insert(0, str(BARRELS / "experiments" / "2026-11-27_contrast_gaps"))
import corr  # noqa: E402
import gaps  # noqa: E402

from barrels import contrast as cn, counting as ct, detector as det, geometry as geo, pipeline as pl, stage12 as s12  # noqa: E402
from barrels.io import OTHER  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
CFG = cn.ContrastConfig()
EDGE = 0.6                              # every leave-one-place-out fold of the 2026-12-02 re-judge picked 0.6
G1 = s12.Stage12Config(g_extent=True)


def run(frame: pl.Frame, corr_mode: str | None, edge: bool, stage12: bool, model=None, cam=None, det_cfg=None, hints: tuple = ()) -> list:
    """``corr_mode``: None (no correction), "W" or "K"."""
    model = model if model is not None else pl.default_model()
    cam = cam if cam is not None else CAM
    dcfg = det_cfg if det_cfg is not None else det.DetConfig()
    if corr_mode is None:
        fc = frame
        later = frame
    else:
        fc = pl.Frame.from_image(corr.exposure_then_half_gray(np.asarray(frame.bgr)))
        later = fc if corr_mode == "W" else frame
    rgb = later.rgb
    h, w = rgb.shape[:2]
    mask0 = pl.segment(fc, model)[0]
    b10 = det.detect(mask0, dcfg, cam)
    painted, cands = cn.contrast_mask(rgb, mask0, cam, CFG, skip_boxes=tuple(b.bbox for b in b10), hints=tuple(hints))   # hints: live only (2026-12-03)
    out = list(b10)
    if any(c.info.get("painted") for c in cands):
        run2 = det.detect(painted, dcfg, cam)
        out += [replace(b, source=cn.SOURCE) for b in run2 if not any(ct.is_on(b, o) for o in b10)]
    out = sorted(out, key=lambda b: b.bbox[0])
    mask = painted
    if edge:
        resp = cn.respond(rgb, cam, CFG)
        er = gaps.edge_response(resp, EDGE)
        keep = []
        for c in cn.find(rgb, cam, CFG, resp=er):
            if not gaps.window_cut(c, er.rb, w):
                continue
            if any(gaps._inside(b.bbox, c.x, c.row) for b in out) or any(gaps._inside(k.box, c.x, c.row) for k in cands) \
                    or any(gaps._inside(k.box, c.x, c.row) for k in keep):
                continue
            keep.append(c)
        if keep:
            painted2 = painted.copy()
            free = painted2 == OTHER
            feat = cn.features(rgb, CFG.feat_offset, CFG.bright)
            for c in keep:
                cn.measure(c, resp, feat, CFG)
                c.info["painted"] = cn.paint(c, feat, resp.good, painted2, CFG, free)
            if any(c.info.get("painted") for c in keep):
                final = det.detect(painted2, dcfg, cam)
                out += [replace(b, source="contrast_edge") for b in final if not any(ct.is_on(b, o) for o in out)]
                mask = painted2
        out = sorted(out, key=lambda b: b.bbox[0])
    if stage12:
        base = s12.Base(mask0, mask, list(out), list(b10))
        out = s12.Stage12(G1, model, cam, dcfg).run(later, base).boxes
    return out


ARMS = {                                # name -> (corr_mode, edge, stage12)
    "S1": ("K", True, False),
    "S2": ("W", True, False),
    "S3": ("K", True, True),
    "S4": ("W", True, True),
    "R_E": (None, True, False),         # reference: E alone (must give the re-judge's in-sample 0.6: 169.16)
    "R_F": (None, False, True),         # reference: F_G1 alone (must give stage 12 round 2: +6.00)
    "R_DK": ("K", False, False),        # reference: D-K (must give 173.97)
    "R_DW": ("W", False, False),        # reference: D-W (must give 175.44)
}


def detector(name: str):
    cm, e, s = ARMS[name]

    def detect_frame(stem: str, frame) -> list:
        return run(frame, cm, e, s)
    detect_frame.describe = f"{name}: correction {cm or 'none'}, E {'on' if e else 'off'}, F_G1 {'on' if s else 'off'}"
    return detect_frame


def patched_detect_frame(name: str):
    """A drop-in for ``pipeline.detect_frame`` for the gate (it passes its own model: the HOME re-fit)."""
    cm, e, s = ARMS[name]

    def detect_frame(frame, model=None, cam=None, det_cfg=None, *, contrast=True, mask=None, log=None):
        assert contrast, "the gate always runs with contrast"
        return run(frame, cm, e, s, model, cam, det_cfg)
    return detect_frame
