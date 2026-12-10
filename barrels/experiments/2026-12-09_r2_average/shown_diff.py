#!/usr/bin/env python3
"""R2: where averaging changes the shown on/off count (the tracker's output), per train frame, from yard.py's saved
runs. Measuring only.   python shown_diff.py real N10S1_live R1_live R1 today"""
import json
import sys
from pathlib import Path

Y = Path(__file__).resolve().parents[2] / "results" / "2026-12-09_r2_average" / "yard"


def main(tag, bases):
    for base in bases:
        a = {r["stem"]: r for r in json.loads((Y / f"{tag}__{base}.json").read_text())["sim"]}
        b = {r["stem"]: r for r in json.loads((Y / f"{tag}__{base}_avg4.json").read_text())["sim"]}
        up = down = 0
        print(f"== {base} -> {base}_avg4 ({tag})")
        for s in sorted(a):
            fa = sum(x["shown_flips"] for x in a[s]["barrels"])
            fb = sum(x["shown_flips"] for x in b[s]["barrels"])
            if fa == fb:
                continue
            up += max(0, fb - fa); down += max(0, fa - fb)
            print(f"  {s:44s} shown on/off {fa} -> {fb}; guard resets {b[s]['guard_resets']}; "
                  f"found per barrel of 10 {[x['n_found'] for x in a[s]['barrels']]} -> {[x['n_found'] for x in b[s]['barrels']]}")
        print(f"  more {up}, fewer {down}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
