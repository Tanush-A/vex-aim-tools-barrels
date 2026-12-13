#!/usr/bin/env python3
"""L-a step 1 (2026-12-12): which line drops a box that stage 11 made? Measuring only, today's path, nothing changed.

    python confirm.py STEM_OR_PATH [...]

For each frame: the boxes of stages 1-10, every stage 11 candidate with its reasons (and, for ``found_already``, the
box its stripe point lies in), the boxes of stages 1-10 on the painted mask, and for each of them the earlier box it
is "on" (``counting.on_share`` >= 0.5) = the reason ``contrast.add_boxes`` does not add it. A path that is not a train
stem (Dave's frames) is read as a picture, for looking only: no labels.
"""
from __future__ import annotations

import sys
from pathlib import Path

from barrels import contrast as cn, counting as ct, detect_types as dtp, detector as det, geometry as geo, io, judge as jg, pipeline as pl

CAM = geo.AIM_4A8B6118_BOXFIT
NAME = {1: "orange", 2: "blue"}


def show(tag, b):
    return f"{tag} {NAME[b.color]:6s} {tuple(int(v) for v in b.bbox)} source={b.source or '-'} flags={sorted(b.flags)}"


def one(arg: str) -> None:
    p = Path(arg).expanduser()
    if p.exists():
        frame, gts = pl.Frame.from_image(io.load_image(p)), None
    else:
        frame, gts = jg.load_frame(arg), dtp.barrels_from_boxes(io.load_boxes(arg, check_image=False))
    print(f"\n=== {arg}")
    if gts is not None:
        for g in gts:
            print(show("  label   ", g))
    dcfg, cfg = det.DetConfig(), cn.ContrastConfig()
    mask = pl.segment(frame, pl.default_model())[0]
    log: list = []
    b10 = det.detect(mask, dcfg, CAM, log)
    for b in b10:
        print(show("  stage1-10", b))
    painted, cands = cn.contrast_mask(frame.rgb, mask, CAM, cfg, skip_boxes=tuple(b.bbox for b in b10))
    for c in cands:
        inside = [tuple(int(v) for v in b.bbox) for b in b10 if cn._inside(b.bbox, c.x, c.row)]
        print(f"  cand     {NAME[c.color]:6s} stripe point ({c.x}, {c.row}) strength {c.strength:.2f} predicted box {tuple(int(round(v)) for v in c.box)} "
              f"reasons={c.info.get('reasons', [])} painted={c.info.get('painted', 0)}" + (f" INSIDE stage1-10 box {inside}" if inside else ""))
    if not any(c.info.get("painted") for c in cands):
        print("  nothing painted: stage 11 adds nothing")
    else:
        log2: list = []
        new = det.detect(painted, dcfg, CAM, log2)
        for b in new:
            on = [(tuple(int(v) for v in o.bbox), NAME[o.color], round(ct.on_share(b.bbox, o.bbox), 2)) for o in b10 if ct.is_on(b, o)]
            same = [o for o in b10 if o.bbox == b.bbox and o.color == b.color]
            verdict = "same box as stages 1-10" if same else ("DROPPED by add_boxes (contrast.py: `not any(ct.is_on(b, o) for o in boxes)`): on " + str(on) if on else "ADDED")
            print(show("  run2     ", b), "->", verdict)
    final = pl.detect_frame(frame)
    for b in final:
        print(show("  final    ", b))
    if gts is not None:
        fc = ct.classify_frame(arg, final, gts)
        print("  labels:", fc.gt, " boxes:", fc.boxes)


if __name__ == "__main__":
    for a in sys.argv[1:]:
        one(a)
