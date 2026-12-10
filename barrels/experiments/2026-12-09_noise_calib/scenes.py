#!/usr/bin/env python3
"""Which kind of scene (bright / dim) the calibrated noise model reads from each ordinary train frame (``camnoise.scene``).
Nothing is fitted on these frames: the rule and its numbers come from the recordings (PREREG.md).

    python scenes.py  -> results/2026-12-09_noise_calib/scenes.json, scenes.md
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

from barrels import camnoise as cnz, conditions as cnd, judge as jg

OUT = Path(__file__).resolve().parents[2] / "results" / "2026-12-09_noise_calib"


def main() -> int:
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    rows = {}
    for s in stems:
        b = jg.load_frame(s).bgr
        rows[s] = {"scene": cnz.scene(b), "fine_sd": round(cnz.fine_sd(b), 3), "mean_luma": round(cnz.mean_luma(b), 1)}
    by = collections.defaultdict(collections.Counter)
    for s, r in rows.items():
        by["_".join(s.split("_")[1:3])][r["scene"]] += 1
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "scenes.json").write_text(json.dumps(rows, indent=1))
    tot = collections.Counter(r["scene"] for r in rows.values())
    L = ["# The scene kind the calibrated noise reads from each ordinary train frame", "",
         f"{len(rows)} frames: bright {tot['bright']}, dim {tot['dim']}.", "", "| condition | bright | dim |", "|---|---:|---:|"]
    L += [f"| {k} | {v['bright']} | {v['dim']} |" for k, v in sorted(by.items())]
    (OUT / "scenes.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
