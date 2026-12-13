"""A version's steps on ONE clean photo, with everything kept (L-d, 2026-12-12). MEASURING ONLY: nothing that runs by
default imports this, and it changes no box.

``run(spec, frame)`` follows, line for line, what ``versions.make(name)`` runs on one clean still photo
(``arms.make`` -> ``stack.run`` -> the body proposer), and keeps for every pass of stages 1 to 10:

- the class mask the pass read (after the horizon clip, where the version has it);
- its reason log (``detector.detect(mask, log=[])``);
- its boxes, and for each one its fate: kept, added, or dropped with the rule that dropped it.

A box "made" by a pass is a box the pass returned, or one its log marks ``kept`` that it did not return (dropped inside
the pass: verify, duplicate, replaced by a half stripe). It also keeps stage 11's candidates with their reasons, the
frame-edge rule's candidates, stage 12's own notes and the body proposer's rows.

The spec keys it knows: ``stack``, ``det``, ``contrast``, ``color``, ``sized``, ``yield``, ``cutout``, ``body``,
``x_mask`` (sticky) and ``avg``. On one photo of a fresh still scene the last two change nothing (``tavg.Still`` gives
the frame back; the sticky color step has no frame before), so the photo is read as it is and the sticky step runs with
an empty memory. Any other key raises. ``run.py`` checks on every frame that the boxes here equal the clean judge's.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, field, replace
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import versions as V  # noqa: E402

from barrels import bodytable as bt, contrast as cn, counting as ct, detector as det, pipeline as pl, stage12 as s12  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402
from barrels.io import OTHER  # noqa: E402

KNOWN = {"stack", "det", "contrast", "color", "sized", "yield", "cutout", "body", "x_mask", "avg"}
ALREADY = "add-only: already there"
STEP_WORDS = {"fixed": "the fixed colors", "corrected": "the fixed colors on the corrected picture", "sized": "the wider colors in barrel-sized patches",
              "color": "the version's color step", "contrast": "stage 11", "edge": "the frame-edge rule", "stage12": "stage 12",
              "body": "the body proposer"}


@dataclass
class Fate:
    box: Barrel
    what: str                       # "kept" (the first pass) | "added" | "dropped"
    rule: str = ""                  # why it was dropped
    on: tuple = ()                  # the add-only rule: the existing boxes it is on


@dataclass
class Pass:
    name: str                       # the step whose mask this pass read: fixed / sized / contrast / edge / stage12 / body
    mask: np.ndarray                # that mask
    log: list                       # detector.detect's reason log on it
    boxes: list                     # the boxes detect returned
    fates: list                     # one Fate per box made (returned, or kept in the log and dropped inside the pass)


@dataclass
class Trace:
    boxes: list                     # the version's final boxes
    passes: list
    steps: list                     # (step, class mask after it), in the order the steps ran
    cands: list                     # stage 11's candidates (contrast.Candidate, measured)
    edge: list                      # the frame-edge rule's candidates
    s12: dict                       # stage 12's notes (refs, d, flood, painted, refused)
    body: list                      # the body proposer's rows
    rgb: np.ndarray                 # the picture stage 11 read
    cam: object
    ccfg: object
    _resp: object = field(default=None, repr=False)

    def resp(self):
        if self._resp is None:
            self._resp = cn.respond(self.rgb, self.cam, self.ccfg)
        return self._resp


def key(b) -> tuple:
    return (int(b.color), tuple(int(v) for v in b.bbox))


def _read(mask: np.ndarray, cfg, cam) -> np.ndarray:
    """The mask as stages 1-10 read it: with the horizon clip of ``detect`` where the version has it."""
    m = np.asarray(mask).copy()
    if cfg.x_horizon_clip:
        m[:det._horizon_rows(cam)] = 0
    return m


def _inside(log: list, returned: list) -> list[Fate]:
    """The boxes a pass made (``kept`` in its log) and did not return: dropped inside the pass, with the rule."""
    out = {key(b) for b in returned}
    fates, seen = [], set()
    for i, e in enumerate(log):
        if e.get("why") != "kept" or "box" not in e or "body" not in e:
            continue
        k = (int(e["body"]), tuple(int(v) for v in e["box"]))
        if k in out or k in seen:
            continue
        seen.add(k)
        rule = "inside the pass: replaced by a half stripe (stage 8)"      # the one drop the log does not write
        for l in log[i + 1:]:
            if l.get("body") != k[0]:
                continue
            if l["stage"] == "verify" and tuple(int(v) for v in l["bbox"]) == k[1]:
                rule = f"inside the pass: verify, {l['why']}"
                break
            if l["why"] == "duplicate" and "box" in l and tuple(int(v) for v in l["box"]) == k[1]:
                rule = f"inside the pass: {l['stage']} duplicate"
                break
        fates.append(Fate(Barrel(color=k[0], bbox=k[1], source="inside"), "dropped", rule))
    return fates


def _add(b, existing) -> Fate:
    on = tuple(o for o in existing if ct.is_on(b, o))
    return Fate(b, "dropped", ALREADY, on) if on else Fate(b, "added")


def run(spec: dict, frame) -> Trace:
    bad = set(spec) - KNOWN
    if bad:
        raise ValueError(f"steptrace.py does not know the spec keys {sorted(bad)}")
    A = V._arms()
    stack = A.stack
    gaps = stack.gaps
    cam = A.CAM
    dcfg = replace(det.DetConfig(), **spec.get("det", {}))
    ccfg = replace(cn.ContrastConfig(), **spec.get("contrast", {}))
    if ccfg.x_half:
        raise ValueError("steptrace.py does not follow the half pass")
    model = A.model_for(spec.get("color", {}))
    corr_mode, edge, stage12 = spec.get("stack") or (None, False, False)

    # ---- the color step, as arms.make builds it
    xm = spec.get("x_mask")
    mem: dict = {}                                  # a fresh still scene: the sticky step has no frame before
    segfn = (lambda fr, mdl: A._r2_maskx().segment(fr, mdl, xm, mem)) if xm else None
    seg = None
    if "sized" in spec:
        wide = A.model_for(spec["sized"]["win"])
        kw = {k: v for k, v in spec["sized"].items() if k != "win"}
        seg = lambda fr: A.colorx.sized(fr, model, wide, cam, segment=segfn, **kw)       # noqa: E731
    elif xm:
        seg = lambda fr: segfn(fr, model)                                                   # noqa: E731
    d = dcfg
    if spec.get("cutout"):
        seg, d = A._cutout().prepare(frame, spec["cutout"], model, cam, dcfg, ccfg, seg, corrected=bool(corr_mode))

    # ---- stack.run, with everything kept
    if corr_mode is None:
        fc = later = frame
    else:
        fc = pl.Frame.from_image(stack.corr.exposure_then_half_gray(np.asarray(frame.bgr)))
        later = fc if corr_mode == "W" else frame
    rgb = later.rgb
    h, w = rgb.shape[:2]
    mask0 = np.asarray(seg(fc) if seg is not None else pl.segment(fc, model)[0])
    fixed = pl.segment(frame, model)[0]
    steps: list = []
    if np.array_equal(fixed, mask0):
        steps.append(("fixed", mask0))
    else:
        steps.append(("fixed", fixed))
        if corr_mode is not None:
            mc = pl.segment(fc, model)[0]
            if not np.array_equal(mc, mask0):
                steps.append(("corrected", mc))
        steps.append(("sized" if "sized" in spec else "corrected" if corr_mode is not None else "color", mask0))
    passes: list[Pass] = []
    log0: list = []
    b10 = det.detect(mask0, d, cam, log0)
    first = Pass(steps[-1][0], _read(mask0, d, cam), log0, list(b10), [Fate(b, "kept") for b in b10] + _inside(log0, b10))
    passes.append(first)

    y = spec.get("yield", False)
    ymode = {True: "closeup", False: None}.get(y, y)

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
    painted, cands = cn.contrast_mask(rgb, mask0, cam, ccfg, skip_boxes=tuple(b.bbox for b in skip), hints=())
    gone = [b for b in b10 if yields(b) and loses(b)]
    kept10 = [b for b in b10 if b not in gone]
    out = list(kept10)
    if any(c.info.get("painted") for c in cands):
        log2: list = []
        run2 = det.detect(painted, d, cam, log2)
        new = [replace(b, source=cn.SOURCE) for b in run2 if not any(ct.is_on(b, o) for o in kept10)]
        out += new
        back = [g for g in gone if not any(ct.is_on(n, g) or ct.is_on(g, n) for n in new)]
        out += back
        for f in first.fates:
            if f.what == "kept" and any(f.box is g for g in gone) and not any(f.box is g for g in back):
                f.what, f.rule = "dropped", "yield: a box of stages 1-10 gave way to stage 11's"
        passes.append(Pass("contrast", _read(painted, d, cam), log2, list(run2), [_add(b, kept10) for b in run2] + _inside(log2, run2)))
    else:
        out = list(b10)
    b10 = [b for b in b10 if b in out]
    out = sorted(out, key=lambda b: b.bbox[0])
    mask = painted
    steps.append(("contrast", painted))

    keep: list = []
    if edge:
        resp = cn.respond(rgb, cam, ccfg)
        er = gaps.edge_response(resp, stack.EDGE)
        for c in cn.find(rgb, cam, ccfg, resp=er):
            if not gaps.window_cut(c, er.rb, w):
                continue
            if any(gaps._inside(b.bbox, c.x, c.row) for b in out) or any(gaps._inside(k.box, c.x, c.row) for k in cands) \
                    or any(gaps._inside(k.box, c.x, c.row) for k in keep):
                continue
            keep.append(c)
        if keep:
            painted2 = painted.copy()
            free = painted2 == OTHER
            feat = cn.features(rgb, ccfg.feat_offset, ccfg.bright)
            for c in keep:
                cn.measure(c, resp, feat, ccfg)
                c.info["painted"] = cn.paint(c, feat, resp.good, painted2, ccfg, free)
            if any(c.info.get("painted") for c in keep):
                log3: list = []
                final = det.detect(painted2, d, cam, log3)
                passes.append(Pass("edge", _read(painted2, d, cam), log3, list(final), [_add(b, out) for b in final] + _inside(log3, final)))
                out = out + [replace(b, source="contrast_edge") for b in final if not any(ct.is_on(b, o) for o in out)]
                mask = painted2
                steps.append(("edge", painted2))
        out = sorted(out, key=lambda b: b.bbox[0])

    s12_info: dict = {"ran": False}
    if stage12:
        base = s12.Base(mask0, mask, list(out), list(b10))
        st12 = s12.Stage12(stack.G1, model, cam, d)
        st12.hints = ()
        res12 = st12.run(later, base)
        s12_info = {"ran": True} | {k: v for k, v in res12.info.items() if not k.startswith("_") and k != "refused"}
        s12_info["refused"] = [[list(int(v) for v in bb), why] for bb, why in res12.info.get("refused", [])]
        if res12.mask is not None:
            log4: list = []
            second = det.detect(res12.mask, d, cam, log4)
            refused = {tuple(int(v) for v in bb): why for bb, why in res12.info.get("refused", [])}
            fates = []
            for nb in second:
                f = _add(nb, base.boxes)
                if f.what == "added":
                    r = s12._clip(*nb.bbox, h, w)
                    if r is None or int(res12.new_paint[r[1]:r[3], r[0]:r[2]].sum()) < stack.G1.min_new_px:
                        f = Fate(nb, "dropped", "stage 12: under min_new_px of its own paint")
                    elif tuple(int(v) for v in nb.bbox) in refused:
                        f = Fate(nb, "dropped", f"stage 12 guard: {refused[tuple(int(v) for v in nb.bbox)]}")
                fates.append(f)
            s12_info["consistent"] = sorted(key(f.box) for f in fates if f.what == "added") == sorted(key(b) for b in res12.added)
            passes.append(Pass("stage12", _read(res12.mask, d, cam), log4, list(second), fates + _inside(log4, second)))
            steps.append(("stage12", res12.mask))
        out = res12.boxes

    body_rows: list = []
    if spec.get("body") is not None:                # arms._with_body: on the version's plain color mask, with the base DetConfig
        pcfg = replace(bt.ProposeConfig(), **spec["body"])
        cm = np.asarray(A.color_mask(spec, frame))
        seen: list = []
        real = det.detect

        def spy(m, *a, **k):                        # propose's own stages 1-10 read the mask it painted: keep it (as gallery.py)
            seen.append(np.asarray(m).copy())
            return real(m, *a, **k)
        det.detect = spy
        try:
            out2 = list(bt.propose(frame.rgb, cm, out, cam, dcfg, pcfg, ccfg, log=body_rows))
        finally:
            det.detect = real
        if seen:
            logb: list = []
            runb = det.detect(seen[-1], dcfg, cam, logb)
            pts = [(r["x"], r["row"]) for r in body_rows if r["why"] == "painted"]
            fates = []
            for b in runb:
                f = _add(b, out)
                if f.what == "added" and not any(cn._inside(b.bbox, x, yy) for x, yy in pts):
                    f = Fate(b, "dropped", "body proposer: the box holds no candidate's stripe point")
                fates.append(f)
            passes.append(Pass("body", _read(seen[-1], dcfg, cam), logb, list(runb), fates + _inside(logb, runb)))
            steps.append(("body", seen[-1]))
        out = out2
    return Trace(list(out), passes, steps, list(cands), keep, s12_info, body_rows, rgb, cam, ccfg)
