#!/usr/bin/env python3
"""PREREG step 4.5: the never-regress gate (``tools/report.py --gate`` of wip/exp-r4-half @ 6339508) with
``pipeline.detect_frame`` replaced in-process by version V, with or without the verifier. The verifier uses the
leave-one-place-out template of the frame's place (the frame recognised by its pixels among the 261 ordinary train
frames); any other frame gets the template fitted on all places.

    python gate.py today [--plain]      -> results/2026-12-09_hog_verifier/gate_<V>[_plain].md
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import importlib.util
import io as sio

import numpy as np

import common as C


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("version")
    ap.add_argument("--plain", action="store_true", help="the version without the verifier (its own gate, for reference)")
    a = ap.parse_args()
    from barrels import pipeline as pl
    keep = pl.detect_frame
    V = C.versions_module()
    d = V.make(a.version)
    fz = np.load(C.OUT / "fits_lopo.npz")
    fa = np.load(C.OUT / "fit_all.npz")
    W = {k[3:]: fz[k] for k in fz.files if k.startswith("w__")}
    T = {k[3:]: float(fz[k]) for k in fz.files if k.startswith("t__")}
    key = {}
    for s in C.ordinary_stems():
        key[hashlib.sha1(np.ascontiguousarray(C.jg.load_frame(s).bgr).tobytes()).hexdigest()] = C.ct.place_of(s)
    seen = {"lopo": 0, "all": 0, "removed": 0, "boxes": 0}

    inside = []

    def detect(frame, *args, **kw):
        if inside:                       # the version itself calls pipeline.detect_frame: give it the real one
            return keep(frame, *args, **kw)
        inside.append(1)
        try:
            boxes = list(d(frame))
        finally:
            inside.pop()
        if a.plain or not boxes:
            seen["boxes"] += len(boxes)
            return boxes
        p = key.get(hashlib.sha1(np.ascontiguousarray(frame.bgr).tobytes()).hexdigest())
        w, t = (W[p], T[p]) if p else (fa["w"], float(fa["t"]))
        seen["lopo" if p else "all"] += 1
        sc = C.feats(C.gray_of(frame), [b.bbox for b in boxes]) @ w
        kept = [b for b, x in zip(boxes, sc) if x >= t]
        seen["boxes"] += len(boxes); seen["removed"] += len(boxes) - len(kept)
        return kept

    pl.detect_frame = detect
    try:
        spec = importlib.util.spec_from_file_location("report_tool", C.VROOT / "tools" / "report.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        buf = sio.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = mod.main(["--gate"])
    finally:
        pl.detect_frame = keep
    name = f"gate_{a.version}{'_plain' if a.plain else ''}"
    text = f"# gate, {a.version}{' (no verifier)' if a.plain else ' + HOG verifier'}\n\nexit code {rc}; frames with boxes verified by the place's LOPO template: {seen['lopo']}, by the all-places template: {seen['all']}; boxes {seen['boxes']}, removed {seen['removed']}\n\n{buf.getvalue()}"
    (C.OUT / f"{name}.md").write_text(text)
    print(name, "exit", rc, seen, [l for l in buf.getvalue().splitlines() if l.startswith("RESULT")])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
