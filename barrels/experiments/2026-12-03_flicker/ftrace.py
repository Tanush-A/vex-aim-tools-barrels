"""One frame through today's ``detect_frame``, step by step, with everything the flicker diagnosis needs: the final
boxes with the stage that drew each, the reason log of stages 1-10 (first run and the re-run on the painted mask), the
contrast candidates, and the contrast response (share and strength) for looking up any barrel. Same boxes as
``pipeline.detect_frame`` (checked by ``run.py --check``). Measuring only."""
from __future__ import annotations

from dataclasses import replace

import numpy as np

from barrels import contrast as cn, counting as ct, detector as det, geometry as geo, pipeline as pl

CAM = geo.AIM_4A8B6118_BOXFIT
DCFG = det.DetConfig()
CCFG = cn.ContrastConfig()
MODEL = None


def _model():
    global MODEL
    if MODEL is None:
        MODEL = pl.default_model()
    return MODEL


def stage_of(box, log) -> str:
    """The rule that drew ``box``: the "kept" entry whose box it is (stage 3 rules carry their rule name), else a
    close-up (stage 4 writes no kept entry)."""
    for e in log:
        if e.get("why") == "kept" and tuple(e.get("box", ())) == tuple(box):
            return f"{e['stage']}:{e.get('rule', '')}".rstrip(":")
    return "closeup"


def trace(frame) -> dict:
    mask = pl.segment(frame, _model())[0]
    log1: list = []
    boxes = det.detect(mask, DCFG, CAM, log1)
    resp = cn.respond(frame.rgb, CAM, CCFG)
    cands = cn.find(frame.rgb, CAM, CCFG, resp=resp)
    out = mask.copy()
    free = out == cn.OTHER
    feat = None
    skip = tuple(b.bbox for b in boxes)
    for c in cands:
        if any(cn._inside(b, c.x, c.row) for b in skip):
            c.info = {"reasons": ["found_already"], "painted": 0}
            continue
        if feat is None:
            feat = cn.features(frame.rgb, CCFG.feat_offset, CCFG.bright)
        cn.measure(c, resp, feat, CCFG)
        c.info["painted"] = cn.paint(c, feat, resp.good, out, CCFG, free)
    log2: list = []
    final = list(boxes)
    if any(c.info.get("painted") for c in cands):
        new = det.detect(out, DCFG, CAM, log2)
        final += [replace(b, source=cn.SOURCE) for b in new if not any(ct.is_on(b, o) for o in boxes)]
    final = sorted(final, key=lambda b: b.bbox[0])
    stages = [("11/" + stage_of(b.bbox, log2)) if b.source == cn.SOURCE else stage_of(b.bbox, log1) for b in final]
    return {"mask": mask, "painted": out, "boxes": final, "stages": stages, "log1": log1, "log2": log2,
            "cands": cands, "resp": resp}


def color_shares(mask, bbox, color) -> tuple[float, float]:
    x0, y0, x1, y1 = (int(v) for v in bbox)
    x0, y0 = max(0, x0), max(0, y0)
    box = mask[y0:y1, x0:x1]
    if box.size == 0:
        return 0.0, 0.0
    h = box.shape[0]
    stripe = box[int(0.38 * h):int(0.62 * h)]
    other = cn.BLUE if color == cn.ORANGE else cn.ORANGE
    return float((box == color).mean()), float((stripe == other).mean()) if stripe.size else 0.0


def best_response(resp, bbox, color, shape) -> tuple[float, float]:
    """The best contrast strength (among points whose share passes) and the best share, in the barrel's stripe rows."""
    x0, y0, x1, y1 = bbox
    h = y1 - y0
    ra, rb = int(max(0, y0 + 0.3 * h)), int(min(shape[0], y0 + 0.7 * h))
    ca, cb = int(max(0, x0)), int(min(shape[1], x1))
    sh = resp.share[color][ra:rb, ca:cb]
    st = resp.strength[color][ra:rb, ca:cb]
    if sh.size == 0:
        return 0.0, 0.0
    ok = sh >= CCFG.width_share
    return (float(st[ok].max()) if ok.any() else 0.0), float(sh.max())
