#!/usr/bin/env python3
"""Pictures for looking only: one row per frame, one picture per version, with the version's boxes (thick, in the
barrel's color, the step that made it written above) and the true barrels (thin green). ``--dave`` adds Dave's two
frames from ~/Downloads (no labels; looking only, never for a number).

    python look.py C1s,C1s_O STEM [STEM ...] [--dave] [--out results/2026-12-12_lce_closeup/look]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import versions as V  # noqa: E402

from barrels import counting as ct, io, judge as jg, pipeline as pl  # noqa: E402

COL = {1: (0, 140, 255), 2: (255, 120, 0)}
DAVE = (Path.home() / "Downloads" / "robot_snap0.png", Path.home() / "Downloads" / "robot_snap2.png")


def boxes_of(d, frame):
    if getattr(d, "still", None):
        return d.still([frame])
    if hasattr(d, "reset"):
        d.reset()
    return d(frame)


def main() -> int:
    cv2.setNumThreads(1)
    ap = argparse.ArgumentParser()
    ap.add_argument("names")
    ap.add_argument("stems", nargs="*")
    ap.add_argument("--dave", action="store_true")
    ap.add_argument("--out", default=str(ROOT / "results" / "2026-12-12_lce_closeup" / "look"))
    a = ap.parse_args()
    names = a.names.split(",")
    D = {n: V.make(n) for n in names}
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    items = [(s, jg.load_frame(s), ct.load_gts([s])[0][s]) for s in a.stems]
    if a.dave:
        items += [(p.stem, pl.Frame.from_image(io.load_image(p)), []) for p in DAVE if p.exists()]
    for stem, frame, gts in items:
        pics = []
        for n in names:
            img = np.ascontiguousarray(frame.bgr).copy()
            for g in gts:
                cv2.rectangle(img, g.bbox[:2], g.bbox[2:], (0, 200, 0), 1)
            bs = boxes_of(D[n], frame)
            for b in bs:
                x0, y0, x1, y1 = b.bbox
                cv2.rectangle(img, (x0, y0), (x1 - 1, y1 - 1), COL[b.color], 2)
                cv2.putText(img, b.source, (x0 + 3, max(12, y0 + 14)), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)
            cv2.putText(img, n, (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            pics.append(img)
            print(f"{stem[5:] if stem.startswith('4A8B_') else stem:34s} {n:10s} " + ", ".join(f"{'orange' if b.color == 1 else 'blue'} {list(b.bbox)} {b.source}" for b in bs))
        cv2.imwrite(str(out / f"{stem}.jpg"), np.hstack(pics), [cv2.IMWRITE_JPEG_QUALITY, 85])
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
