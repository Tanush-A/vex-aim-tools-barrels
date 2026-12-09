#!/usr/bin/env python3
"""R4: Dave's two frames (the vendor-failing frames; a TEST: looked at, never used to choose a number). For each base
and its half-pass version: the boxes, and what the half pass's candidates were and why each was refused.

    python dave.py [--arm HP] [~/Downloads/robot_snap0.png ~/Downloads/robot_snap2.png]
Writes results/2026-12-09_r4_half/dave_<arm>_<frame>.jpg (ignored by git) and prints. DIAGNOSIS ONLY."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import contrast as cn, pipeline as pl  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r4_half"
COL = {1: (0, 140, 255), 2: (255, 120, 0)}
_LOG: list = []
_NAMES = ("rgb", "base", "painted", "boxes", "cands", "cam", "det_cfg", "cfg", "log")


def _wrap(orig):
    def half_pass(*args, **kw):
        kw = {**dict(zip(_NAMES, args)), **kw}
        mine = []
        kw["log"] = mine
        out = orig(**kw)
        _LOG.extend(mine)
        return out
    return half_pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frames", nargs="*", default=[str(Path.home() / "Downloads" / "robot_snap0.png"), str(Path.home() / "Downloads" / "robot_snap2.png")])
    ap.add_argument("--arm", default="HP")
    a = ap.parse_args()
    cn.half_pass = _wrap(cn.half_pass)
    for path in a.frames:
        bgr = cv2.imread(path)
        f = pl.Frame.from_image(bgr)
        tiles = []
        for base in ("today", "R1", "N10S1"):
            B = V.make(base)(f)
            _LOG.clear()
            C = V.make(f"{base}_{a.arm}")(f)
            print(f"{Path(path).name} {base}: {[(b.color, b.bbox, b.source) for b in B]}")
            print(f"   + {a.arm}: {[(b.color, b.bbox) for b in C if b.source == cn.HALF_SOURCE] or 'nothing added'}")
            for e in _LOG:
                n = e.get("run", {})
                print(f"     half candidate color {e['color']} at ({e['x']}, {e['row']}) strength {e['strength']}: {e['reasons'] or 'kept'}, painted {e['painted']}, "
                      f"run width {n.get('width', 0):.2f} W, in one run {n.get('main', 0):.2f}")
            im = bgr.copy()
            for b in C:
                cv2.rectangle(im, tuple(b.bbox[:2]), tuple(b.bbox[2:]), (0, 255, 0) if b.source == cn.HALF_SOURCE else COL[b.color], 2)
            cv2.putText(im, f"{base}_{a.arm}", (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            tiles.append(im)
        OUT.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(OUT / f"dave_{a.arm}_{Path(path).stem}.jpg"), cv2.resize(np.hstack(tiles), None, fx=0.6, fy=0.6), [cv2.IMWRITE_JPEG_QUALITY, 85])


if __name__ == "__main__":
    main()
