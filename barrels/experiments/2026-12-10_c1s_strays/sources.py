#!/usr/bin/env python3
"""Step 1: which step's boxes find barrels (a version's clean boxes, boxes.json of a check.py run), and what simple
persistence rules would do to the blinking strays of the census (offline, from the stored boxes; an estimate only,
the judged run decides).

    python sources.py [BOXES_JSON] [--census results/2026-12-10_c1s_strays/census_cal/C1s.json]
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
from barrels import counting as ct  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

SCENES = json.loads((ROOT / "results" / "2026-12-09_noise_calib" / "scenes.json").read_text())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("boxes", nargs="?", default=str(ROOT / "results/2026-12-09_noise_calib/versions_cal/C1s/boxes.json"))
    ap.add_argument("--census", default=str(ROOT / "results/2026-12-10_c1s_strays/census_cal/C1s.json"))
    a = ap.parse_args()
    d = json.loads(Path(a.boxes).read_text())
    stems = list(d)
    gts, clean = ct.load_gts(stems)
    fc, ex = Counter(), Counter()
    for s in stems:
        bs = [Barrel(color=c, bbox=tuple(bb), source=src) for c, bb, src in d[s]]
        cf = ct.classify_frame(s, bs, gts[s], clean[s])
        for b, st in zip(bs, cf.boxes):
            (fc if st == ct.FOUND else ex)[(b.source, st)] += 1
    print("clean photos, boxes that find a barrel, by step:", dict(fc))
    print("clean photos, other boxes, by step and kind:", dict(ex))
    cen = json.loads(Path(a.census).read_text())["frames"]
    for rule, srcs, k in (("none", (), 1), ("stage12 seen 2 in a row", ("stage12",), 2), ("stage12 seen 3 in a row", ("stage12",), 3),
                          ("stage12, body, contrast, edge 2 in a row", ("stage12", "body", "contrast", "contrast_edge"), 2),
                          ("every box 2 in a row", None, 2)):
        tot = Counter()
        for s, r in cen.items():
            for g in r["strays"]:
                runs = set(g["runs"])
                src = {x[0]: x[2] for x in g["boxes"]}
                if srcs is None or all(src[x] in srcs for x in runs):
                    runs = {x for x in runs if x < k - 1 or all(x - j in runs for j in range(k))}
                if runs and len(runs) < r["n"]:
                    tot[SCENES[s]["scene"]] += 1
        print(f"{rule:45s} blinking strays {sum(tot.values()):3d}  {dict(tot)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
