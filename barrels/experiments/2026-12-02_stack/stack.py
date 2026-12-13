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

from barrels import contrast as cn, counting as ct, detector as det, geometry as geo, overlap as ov, pipeline as pl, stage12 as s12  # noqa: E402
from barrels.io import OTHER  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
CFG = cn.ContrastConfig()
EDGE = 0.6                              # every leave-one-place-out fold of the 2026-12-02 re-judge picked 0.6
G1 = s12.Stage12Config(g_extent=True)


def run(frame: pl.Frame, corr_mode: str | None, edge: bool, stage12: bool, model=None, cam=None, det_cfg=None, hints: tuple = (), seg=None, ccfg=None, yield_closeups: bool = False, gray: dict | None = None, deep_hints: bool = False, trace: dict | None = None, s12_make=None) -> list:
    """``corr_mode``: None (no correction), "W" or "K".

    ``trace`` (2026-12-09, for ``experiments/versions/gallery.py``): pass a dict to get ``trace["masks"]``, the class mask
    after each step as ``(step name, mask)`` in the order the steps ran: ``fixed`` (the fixed colors on the original
    picture), ``corrected`` (the fixed colors on the corrected picture), the experiment's color step (``trace["seg_step"]``,
    else ``color``), ``contrast`` (stage 11), ``edge``, ``gray``, ``stage12``. For looking only: None (the default) does
    nothing, and a dict never changes the boxes."""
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
    mask0 = seg(fc) if seg is not None else pl.segment(fc, model)[0]   # seg: a color step of an experiment (2026-12-04)
    steps = trace.setdefault("masks", []) if trace is not None else None    # trace: see the docstring; never read below
    if steps is not None:
        if corr_mode is not None or seg is not None:
            steps.append(("fixed", pl.segment(frame, model)[0]))
        if corr_mode is not None and seg is not None:
            steps.append(("corrected", pl.segment(fc, model)[0]))
        steps.append((trace.get("seg_step", "color") if seg is not None else "corrected" if corr_mode is not None else "fixed", mask0))
    b10 = det.detect(mask0, dcfg, cam)
    CFG = ccfg if ccfg is not None else globals()["CFG"]
    # yield_closeups (2026-12-04), which boxes of stages 1-10 give way to stage 11: False none (today); True / "closeup" a
    # close-up box (stage 4, source det1) when stage 11 paints a stripe of the OTHER color inside it; "occl" also a box of
    # a partly seen stripe (flag "occluded") when stage 11 paints any stripe inside it; "all" every box, when the stripe
    # stage 11 paints inside it is of the other color or its predicted box overlaps the box by under 0.6; "all2" = "occl"
    # and "all". A box that gave way comes back when stages 1-10 on the painted mask draw nothing on its place.
    ymode = {True: "closeup", False: None}.get(yield_closeups, yield_closeups)

    def yields(b):
        return ymode is not None and (b.source == "det1" or ymode in ("all", "all2") or (ymode == "occl" and "occluded" in b.flags))

    def loses(b):
        for c in cands:
            if not c.info.get("painted") or not cn._inside(b.bbox, c.x, c.row):
                continue
            if c.color != b.color:
                return True
            if b.source == "det1":
                continue
            if ymode in ("occl", "all2") and "occluded" in b.flags:
                return True
            if ymode in ("all", "all2") and det.box_iou(b.bbox, tuple(c.box)) < 0.6:
                return True
        return False

    skip = [b for b in b10 if not yields(b)]
    painted, cands = cn.contrast_mask(rgb, mask0, cam, CFG, skip_boxes=tuple(b.bbox for b in skip), hints=tuple(hints),   # hints: live only (2026-12-03)
                                      found=tuple(skip), overlap=float(getattr(dcfg, "x_overlap", 0.0) or 0.0))          # L-a (2026-12-12), 0 = off
    gone = [b for b in b10 if yields(b) and loses(b)]
    kept10 = [b for b in b10 if b not in gone]
    out = list(kept10)
    if any(c.info.get("painted") for c in cands):
        run2 = det.detect(painted, dcfg, cam)
        new = [replace(b, source=cn.SOURCE) for b in run2 if not ov.blocked(b, kept10, dcfg, cam, "stage11")]
        out += new
        out += [g for g in gone if not any(ct.is_on(n, g) or ct.is_on(g, n) for n in new)]     # nothing took its place: it stays
    else:
        out = list(b10)
    b10 = [b for b in b10 if b in out]
    out = sorted(out, key=lambda b: b.bbox[0])
    mask = painted
    if steps is not None:
        steps.append(("contrast", painted))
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
                out += [replace(b, source="contrast_edge") for b in final if not ov.blocked(b, out, dcfg, cam, "edge")]
                mask = painted2
                if steps is not None:
                    steps.append(("edge", painted2))
        out = sorted(out, key=lambda b: b.bbox[0])
    if gray is not None:                 # stage 11b, the stripe by structure (2026-12-04, experiments/2026-12-04_color/gray.py)
        import gray as g11
        kept, rbg = g11.candidates(mask, np.asarray(fc.val), cam, CFG, tuple(b.bbox for b in out), **gray)
        if kept:
            m2 = g11.paint(mask, kept, rbg)
            run3 = det.detect(m2, dcfg, cam)
            new = [replace(b, source="gray") for b in run3 if not ov.blocked(b, out, dcfg, cam, "gray")]
            if new:
                out = sorted(out + new, key=lambda b: b.bbox[0])
                mask = m2
                if steps is not None:
                    steps.append(("gray", m2))
    if stage12:
        base = s12.Base(mask0, mask, list(out), list(b10))
        st12 = (s12_make or s12.Stage12)(G1, model, cam, dcfg)     # s12_make: an experiment's Stage12 (2026-12-10_c1s_strays)
        st12.hints = tuple(hints) if deep_hints else ()   # deep hints (2026-12-04): stage 12's guard is not asked inside a shown box
        res12 = st12.run(later, base)
        out = res12.boxes
        if steps is not None and res12.mask is not None:
            steps.append(("stage12", res12.mask))
    if getattr(CFG, "x_half", False):    # EXPERIMENT R4 (2026-12-09): the half pass, LAST (stage 12 never learns from its boxes); adds only
        out = cn.half_pass(rgb, mask0, mask, list(out), cands, cam, dcfg, CFG)
    if getattr(CFG, "x_asym", False):    # EXPERIMENT L-f (2026-12-12): the asymmetric sandwich, LAST (stage 12 never learns from its boxes); adds only
        from barrels import contrast_asym
        out = contrast_asym.asym_pass(rgb, mask, list(out), cands, cam, dcfg, CFG)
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
