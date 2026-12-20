#!/usr/bin/env python3
"""M1a: a picture of what "far from the table" keeps and drops on one frame. For looking only; train frames (refused
otherwise) or, with ``--file``, a picture outside the data (Dave's two frames: looking only, nothing is chosen there).

    python look.py STEM [STEM ...] [--fam C|N] [--win w35] [--t 4] [--out DIR]
    python look.py --file ~/Downloads/robot_snap2.png

The photo dimmed to gray; every pixel the wider window adds is colored: kept by the rule (far from the table) in
yellow (orange class) or cyan (blue class); dropped (near the table) in dark red or dark violet. The fixed colors'
own paint is orange / blue. Green boxes: the labels. The white line: the top of the band the table is read from.
"""
from __future__ import annotations

import argparse
import dataclasses
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measure as M  # noqa: E402

from barrels import detector as det, io, judge as jg, pipeline as pl, tablefar as tf, tablerow as tr  # noqa: E402
from barrels.io import BLUE, ORANGE, OTHER  # noqa: E402

KEPT = {ORANGE: (0, 255, 255), BLUE: (255, 255, 0)}             # BGR
DROPPED = {ORANGE: (0, 0, 130), BLUE: (130, 0, 90)}
CORE = {ORANGE: (0, 140, 255), BLUE: (255, 120, 0)}


def render(frame, gts, fam: str, win: str, t: float, key: str = "hs") -> tuple[np.ndarray, dict]:
    A = M.V._arms()
    pic = frame if fam == "C" else M.lg.corrected(frame)
    m = pl.default_model()
    dcfg = dataclasses.replace(det.DetConfig(), **M.V.spec(M.BASES[fam]).get("det", {}))
    core = pl.segment(pic, m)[0]
    boxes = det.detect(core, dcfg, M.CAM)
    r = tr.read(pic.rgb, boxes, M.CAM)
    cl = tf.cloud(pic, r)
    D = tf.distances(pic, cl)[key]
    wide = pl.segment(pic, A.model_for(M.WINDOWS[win]))[0]
    gray = cv2.cvtColor(np.ascontiguousarray(pic.bgr), cv2.COLOR_BGR2GRAY)
    img = cv2.cvtColor((gray * 0.45).astype(np.uint8), cv2.COLOR_GRAY2BGR)
    info = {"ok": r.ok, "hsv": r.hsv, "cells_hs": cl.cells_hs}
    for c in (ORANGE, BLUE):
        img[core == c] = CORE[c]
        ext = (wide == c) & (core == OTHER)
        far = ext & (D >= t) & bool(r.ok)
        img[ext & ~far] = DROPPED[c]
        img[far] = KEPT[c]
        info[f"ext_{c}"] = int(ext.sum())
        info[f"kept_{c}"] = int(far.sum())
    for g in gts:
        x0, y0, x1, y1 = g.bbox
        cv2.rectangle(img, (x0, y0), (x1 - 1, y1 - 1), (0, 255, 0), 1)
    h = img.shape[0]
    cv2.line(img, (0, h - tr.TableRowConfig().band_rows), (img.shape[1] - 1, h - tr.TableRowConfig().band_rows), (255, 255, 255), 1)
    return np.hstack([np.ascontiguousarray(pic.bgr), img]), info


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("stems", nargs="*")
    ap.add_argument("--file", action="append", default=[])
    ap.add_argument("--fam", default="C")
    ap.add_argument("--win", default="w35")
    ap.add_argument("--t", type=float, default=4.0)
    ap.add_argument("--key", default="hs")
    ap.add_argument("--out", default=str(M.OUT / "look"))
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    jobs = []
    for s in a.stems:
        jg.require_train([s])
        jobs.append((s, jg.load_frame(s), jg.load_truth([s]).gts[s]))
    for f in a.file:
        p = Path(f).expanduser()
        jobs.append((p.stem, pl.Frame.from_image(io.load_image(p)), []))
    for name, frame, gts in jobs:
        img, info = render(frame, gts, a.fam, a.win, a.t, a.key)
        path = out / f"{name}_{a.fam}_{a.win}_{a.key}{a.t:g}.jpg"
        cv2.imwrite(str(path), img, [cv2.IMWRITE_JPEG_QUALITY, 88])
        print(path, info)
    return 0


if __name__ == "__main__":
    sys.exit(main())
