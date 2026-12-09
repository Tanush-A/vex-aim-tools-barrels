#!/usr/bin/env python3
"""Look at add-only frames by eye. Per frame one row of four tiles: the picture with the base's boxes (thin) and the
added boxes (thick, with the pass tag), true barrels in thin white; the base's color mask; the corrected picture; the
add pass's color mask. ``python look.py OUTDIR VERSION stem1 stem2 ...``. Train frames only. Measuring only."""
from __future__ import annotations

import os
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
os.environ.setdefault("R5_MEMO", str(ROOT / "results" / "2026-12-09_r5_addonly" / "_memo"))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "versions"))
import addonly as ao  # noqa: E402
import versions as V  # noqa: E402

from barrels import judge as jg  # noqa: E402

COL = {1: (0, 140, 255), 2: (255, 120, 0)}


def mask_tile(m, shape):
    v = np.full(shape, 40, np.uint8)
    v[m == 1] = COL[1]; v[m == 2] = COL[2]; v[:50] //= 3
    return v


def main() -> int:
    out, name, stems = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]
    out.mkdir(parents=True, exist_ok=True)
    spec = V.spec(name)
    base_spec, passes = ao.split(spec)
    A = V._arms()
    d = V.make(name)
    for stem in stems:
        f = jg.load_frame(stem)
        bgr = np.asarray(f.bgr)
        gts = jg.load_truth([stem]).gts[stem]
        im = bgr.copy()
        for g in gts:
            cv2.rectangle(im, tuple(g.bbox[:2]), tuple(g.bbox[2:]), (255, 255, 255), 1)
        for b in d(f):
            add = b.source.startswith("add:")
            cv2.rectangle(im, tuple(int(v) for v in b.bbox[:2]), tuple(int(v) for v in b.bbox[2:]), COL[b.color], 3 if add else 1)
            if add:
                cv2.putText(im, b.source.split(":")[2], (int(b.bbox[0]), int(b.bbox[1]) - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)
        m = ao.light(bgr)
        cv2.putText(im, f"{name} gain {m['gain']:.2f} cast {m['cast']:.2f}", (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        corrected = ao.corr.exposure_then_half_gray(bgr)
        tiles = [im, mask_tile(A.color_mask(base_spec, f), bgr.shape), corrected, mask_tile(A.color_mask(passes[-1]["spec"], f), bgr.shape)]
        cv2.imwrite(str(out / f"{stem}.jpg"), cv2.resize(np.vstack([np.hstack(tiles[:2]), np.hstack(tiles[2:])]), None, fx=0.6, fy=0.6), [cv2.IMWRITE_JPEG_QUALITY, 85])
        print(stem)
    return 0


if __name__ == "__main__":
    sys.exit(main())
