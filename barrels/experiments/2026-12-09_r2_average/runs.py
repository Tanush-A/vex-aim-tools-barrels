#!/usr/bin/env python3
"""R2: does averaging turn scattered misses into runs? From cause.py's saved states (10 counted frames per barrel):
changes between found and not found, and the longest run of misses, base against averaged, for the barrels that
flicker in either. Measuring only.   python runs.py today today_avg4 real"""
import json
import sys
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parents[2] / "results" / "2026-12-09_r2_average"


def stats(s):
    ch = sum(1 for a, b in zip(s, s[1:]) if a != b)
    runs = [len(x) for x in s.split("F") if x]
    return ch, max(runs) if runs else 0


def main(base, arm, noise):
    rows = [r for r in json.loads((R / f"cause_{base}__{arm}_{noise}.json").read_text()) if not r["dim1"]]
    for side in ("base", "arm"):
        fl = [r for r in rows if 0 < r[side]["found"] < 10]
        quiet = [r for r in fl if r[side]["gone"] == 0 and max(r[side]["range"]) < 0.05]
        print(f"{side}: flickering {len(fl)}, of which a box is on the barrel in every frame and no edge moves 5 % of "
              f"the height (the score flips, the screen would not): {len(quiet)}")
    for grp in ("removed", "left", "new", "all"):
        G = rows if grp == "all" else [r for r in rows if r["group"] == grp]
        if not G:
            continue
        b = np.array([stats(r["base"]["states"]) for r in G]); a = np.array([stats(r["arm"]["states"]) for r in G])
        print(f"{base} -> {arm} ({noise}), {grp:7s} n={len(G):3d}: found/not-found changes {b[:, 0].sum()} -> {a[:, 0].sum()}; "
              f"mean longest miss run (of barrels that miss) {b[:, 1][b[:, 1] > 0].mean():.2f} -> {a[:, 1][a[:, 1] > 0].mean():.2f}")
        if grp == "removed":
            print(f"   removed: now always found {sum(r['arm']['found'] == 10 for r in G)}, now never found {sum(r['arm']['found'] == 0 for r in G)}")
        if grp == "new":
            print(f"   new: were always found {sum(r['base']['found'] == 10 for r in G)}, were never found {sum(r['base']['found'] == 0 for r in G)}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
