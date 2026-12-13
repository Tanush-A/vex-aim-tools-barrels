#!/usr/bin/env python3
"""L-a: a version and its ``_ov`` twin on a few TRAIN frames, side by side: the boxes and the judge's states. For
checking a build on the frames the census names; not a judged run.

    python look.py today,C1s,N10S1 STEM [STEM ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import counting as ct, detect_types as dtp, io, judge as jg  # noqa: E402

NAME = {1: "orange", 2: "blue"}


def run(d, f):
    if getattr(d, "still", None):
        return list(d.still([f]))
    if hasattr(d, "reset"):
        d.reset()
    return list(d(f))


def main() -> int:
    names = sys.argv[1].split(",")
    D = {m: V.make(m) for n in names for m in (n, n + "_ov")}
    for stem in sys.argv[2:]:
        f = jg.load_frame(stem)
        gts = dtp.barrels_from_boxes(io.load_boxes(stem, check_image=False))
        print(f"\n=== {stem}   labels: " + ", ".join(f"{NAME[g.color]} {tuple(g.bbox)}" for g in gts))
        for n in names:
            a, b = run(D[n], f), run(D[n + "_ov"], f)
            fa, fb = ct.classify_frame(stem, a, gts), ct.classify_frame(stem, b, gts)
            ka, kb = [(x.color, tuple(x.bbox)) for x in a], [(x.color, tuple(x.bbox)) for x in b]
            print(f"  {n:6s} labels {list(fa.gt)} boxes {list(fa.boxes)}")
            print(f"  {n + '_ov':9s} labels {list(fb.gt)} boxes {list(fb.boxes)}" + ("   (same boxes)" if ka == kb else ""))
            for x in b:
                if (x.color, tuple(x.bbox)) not in ka:
                    print(f"      + {NAME[x.color]} {tuple(int(v) for v in x.bbox)} source={x.source}")
            for x in a:
                if (x.color, tuple(x.bbox)) not in kb:
                    print(f"      - {NAME[x.color]} {tuple(int(v) for v in x.bbox)} source={x.source}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
