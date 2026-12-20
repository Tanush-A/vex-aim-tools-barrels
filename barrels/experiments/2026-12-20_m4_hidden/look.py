#!/usr/bin/env python3
"""M4 (2026-12-20): pictures of one barrel in one version, for looking. MEASURING ONLY, train frames only.

    python look.py VERSION STEM GI [STEM GI ...] [--pad 45] [--zoom 4]

One PNG per barrel in results/2026-12-20_m4_hidden/look/: the photo around the label (green: the label; thick: the
version's final boxes in their colors), then one panel per pass of stages 1 to 10 (``find.Spy``): that pass's mask
(orange and blue on dark gray) with the boxes the pass returned (white) and the label (green).
"""
from __future__ import annotations

import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import find as F  # noqa: E402

from barrels import counting as ct, judge as jg  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

BGR = {ORANGE: (0, 140, 255), BLUE: (255, 120, 0)}


def panel(img, x0, y0, x1, y1, zoom):
    return cv2.resize(img[y0:y1, x0:x1], None, fx=zoom, fy=zoom, interpolation=cv2.INTER_NEAREST)


def rect(p, box, x0, y0, zoom, color, thick=1):
    cv2.rectangle(p, ((box[0] - x0) * zoom, (box[1] - y0) * zoom), ((box[2] - x0) * zoom - 1, (box[3] - y0) * zoom - 1), color, thick)


def main() -> int:
    opt = {sys.argv[i][2:]: int(sys.argv[i + 1]) for i in range(1, len(sys.argv) - 1) if sys.argv[i].startswith("--")}
    name = sys.argv[1]
    pad, zoom = opt.get("pad", 45), opt.get("zoom", 4)
    pairs = []
    i = 0
    toks = sys.argv[2:]
    while i < len(toks):
        if toks[i].startswith("--"):
            i += 2
            continue
        pairs.append((toks[i], int(toks[i + 1])))
        i += 2
    out = F.OUT / "look"
    out.mkdir(parents=True, exist_ok=True)
    d = F._detector(name)
    for stem, gi in pairs:
        frame = jg.load_frame(stem)
        gts, _ = ct.load_gts([stem])
        g = gts[stem][gi]
        with F.Spy() as spy:
            boxes = F.clean_boxes(d, frame)
        h, w = frame.shape
        x0, y0, x1, y1 = max(0, g.bbox[0] - pad), max(0, g.bbox[1] - pad), min(w, g.bbox[2] + pad), min(h, g.bbox[3] + pad)
        ps = []
        p = panel(np.ascontiguousarray(frame.bgr), x0, y0, x1, y1, zoom)
        for o in gts[stem]:
            rect(p, o.bbox, x0, y0, zoom, (0, 255, 0) if o is g else (0, 120, 0), 1)
        for b in boxes:
            rect(p, b.bbox, x0, y0, zoom, BGR[b.color], 2)
        cv2.putText(p, f"{name}: final", (4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)
        ps.append(p)
        raw = panel(np.ascontiguousarray(frame.bgr), x0, y0, x1, y1, zoom)
        ps.insert(0, raw)
        for k, pa in enumerate(spy.passes):
            m = pa["mask"]
            img = np.full((h, w, 3), 40, np.uint8)
            img[m == ORANGE] = BGR[ORANGE]
            img[m == BLUE] = BGR[BLUE]
            p = panel(img, x0, y0, x1, y1, zoom)
            rect(p, g.bbox, x0, y0, zoom, (0, 255, 0), 1)
            for b in pa["boxes"]:
                rect(p, b.bbox, x0, y0, zoom, (255, 255, 255), 1)
            cv2.putText(p, f"pass {k}", (4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)
            ps.append(p)
        path = out / f"{stem}_{gi}_{name}.png"
        cv2.imwrite(str(path), np.concatenate(ps, axis=1))
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
