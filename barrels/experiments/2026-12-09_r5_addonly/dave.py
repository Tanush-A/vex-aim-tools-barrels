#!/usr/bin/env python3
"""Dave's two frames, DIAGNOSIS ONLY (a private test: no number is ever chosen on them). Prints, per frame, the light
numbers and every version's boxes, and saves one picture per version with its boxes drawn (not committed).

    python -I dave.py OUTDIR PICTURE [PICTURE ...] -- today R1 R1A ...

Run with ``-I`` (the pictures come from a downloads folder); the import paths are set here, not from the environment.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[1] / "src"), str(HERE), str(HERE.parent / "versions")]
os.environ.pop("R5_MEMO", None)

import cv2  # noqa: E402
import numpy as np  # noqa: E402

import addonly as ao  # noqa: E402
import versions as V  # noqa: E402

import barrels  # noqa: E402
from barrels import pipeline as pl  # noqa: E402

COL = {1: (0, 140, 255), 2: (255, 120, 0)}


def main() -> int:
    args = sys.argv[1:]
    cut = args.index("--")
    out, pics, names = Path(args[0]), args[1:cut], args[cut + 1:]
    out.mkdir(parents=True, exist_ok=True)
    print("barrels from", Path(barrels.__file__).parent)
    D = {n: V.make(n) for n in names}
    for p in pics:
        bgr = cv2.imread(p)
        m = ao.light(bgr)
        print(f"\n{Path(p).name}: gain {m['gain']:.2f} (p99 {m['p99']:.0f}), cast {m['cast']:.2f}, warm {m['warm']:+.2f}")
        tiles = []
        for n, d in D.items():
            boxes = d(pl.Frame.from_image(bgr))
            print(f"  {n:10s} " + "; ".join(f"{'orange' if b.color == 1 else 'blue'} {tuple(int(v) for v in b.bbox)} [{b.source}]" for b in boxes))
            im = bgr.copy()
            for b in boxes:
                cv2.rectangle(im, tuple(int(v) for v in b.bbox[:2]), tuple(int(v) for v in b.bbox[2:]), COL[b.color], 2)
            cv2.putText(im, n, (8, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
            tiles.append(im)
        cols = 3
        while len(tiles) % cols:
            tiles.append(np.zeros_like(tiles[0]))
        sheet = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])
        cv2.imwrite(str(out / f"{Path(p).stem}.jpg"), cv2.resize(sheet, None, fx=0.5, fy=0.5), [cv2.IMWRITE_JPEG_QUALITY, 85])
    return 0


if __name__ == "__main__":
    sys.exit(main())
