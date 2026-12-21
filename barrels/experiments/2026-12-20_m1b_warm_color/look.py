#!/usr/bin/env python3
"""M1b: pictures of every train frame where a judged version differs from its base in a barrel's state or in a box that
is not the one box on its barrel. For looking (the pictures are not committed). Train frames only.

    python look.py "<version>" [--base "No-correction"]     -> results/2026-12-20_m1b_warm_color/cache/look/<version>/<stem>.png

Drawn: the photo dimmed; the rule's new paint in cyan (``warmcolor.extra_blue`` on the base's color mask); the labels thin
green; the base's boxes thin white; the version's boxes in their color, a box the base does not have drawn thick.
"""
from __future__ import annotations

import argparse
import json

import cv2
import numpy as np

import common as C
from common import V, ct, jg

from barrels import geometry as geo, warmcolor as wc  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
BGR = {1: (0, 140, 255), 2: (255, 120, 0)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("version")
    ap.add_argument("--base", default=None)
    ap.add_argument("--all", action="store_true", help="every frame whose boxes differ, not only state changes and boxes off a barrel")
    a = ap.parse_args()
    base = a.base or a.version.split("+")[0]
    folder = C.OUT / f"clean_vs_{base}"
    vb = json.loads((folder / a.version / "boxes.json").read_text())
    bb = json.loads((folder / base / "boxes.json").read_text())
    truth = jg.load_truth(C.train_stems(scope_only=False))
    spec = V.spec(a.version)
    cfg = wc.from_spec(spec["warm"])
    base_spec = {k: v for k, v in spec.items() if k != "warm"}
    arms = V._arms()
    out = C.CACHE / "look" / a.version
    out.mkdir(parents=True, exist_ok=True)
    n = 0
    for s in C.train_stems():
        key = lambda d: [(int(c), tuple(int(v) for v in b)) for c, b, _ in d[s]]
        if key(vb) == key(bb):
            continue
        mk = lambda d: [C.Barrel(color=c, bbox=tuple(b), source=src) for c, b, src in d[s]]      # common.Barrel = detect_types.Barrel
        cb, cv_ = ct.classify_frame(s, mk(bb), truth.gts[s], truth.clean[s]), ct.classify_frame(s, mk(vb), truth.gts[s], truth.clean[s])
        if not a.all and cb.gt == cv_.gt and cb.extra == cv_.extra:
            continue
        fr = jg.load_frame(s)
        info = {}
        ext = wc.extra_blue(fr, arms.color_mask(base_spec, fr), cfg, CAM, None, info)
        vis = (np.asarray(fr.bgr) * 0.6).astype(np.uint8)
        vis[ext] = (255, 255, 0)
        for g in truth.gts[s]:
            x0, y0, x1, y1 = (int(v) for v in g.bbox)
            cv2.rectangle(vis, (x0, y0), (x1 - 1, y1 - 1), (0, 255, 0), 1)
        had = set(key(bb))
        for c, b, _ in bb[s]:
            cv2.rectangle(vis, (int(b[0]) + 2, int(b[1]) + 2), (int(b[2]) - 3, int(b[3]) - 3), (255, 255, 255), 1)
        for (c, b, src), st in zip(vb[s], cv_.boxes):
            new = (int(c), tuple(int(v) for v in b)) not in had
            cv2.rectangle(vis, (int(b[0]), int(b[1])), (int(b[2]) - 1, int(b[3]) - 1), BGR[int(c)], 3 if new else 1)
            if new:
                cv2.putText(vis, f"{src}: {st}", (int(b[0]), max(12, int(b[1]) - 4)), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1, cv2.LINE_AA)
        cv2.putText(vis, f"{s[5:]}  w {info.get('w', 0):.3f} limits {info.get('limits')}  paint {info.get('kept', 0)} of {info.get('raw', 0)}  barrels {''.join(x[0] for x in cb.gt)} -> {''.join(x[0] for x in cv_.gt)}",
                    (6, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1, cv2.LINE_AA)
        cv2.imwrite(str(out / f"{s}.png"), vis)
        n += 1
        print(s, "".join(x[0] for x in cb.gt), "->", "".join(x[0] for x in cv_.gt), "extra", cb.extra, "->", cv_.extra, info)
    print(n, "pictures ->", out)


if __name__ == "__main__":
    main()
