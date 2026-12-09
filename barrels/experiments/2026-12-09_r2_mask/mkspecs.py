#!/usr/bin/env python3
"""Write the version specs of R2 "mask" (experiments/versions/specs/<base>_<fix>.json), each fix on three bases.

    python experiments/2026-12-09_r2_mask/mkspecs.py
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPECS = HERE.parent / "versions" / "specs"
BASES = ("today", "R1", "N10S1")
AVG = {"med3": ({"k": 3, "how": "median"}, "each pixel reads the middle value of its last 3 frames (still camera)"),
       "avg3": ({"k": 3, "how": "mean"}, "each pixel reads the mean of its last 3 frames (still camera, still scene)"),
       "med5": ({"k": 5, "how": "median"}, "each pixel reads the middle value of its last 5 frames (still camera)"),
       "avg5": ({"k": 5, "how": "mean"}, "each pixel reads the mean of its last 5 frames (still camera, still scene)")}
MASK = {"hystA": ({"kind": "hyst", "lo": -2.0, "hi": 0.0}, "pixel hysteresis: today's pixels are seeds; a pixel up to 2 noise units outside a limit counts when joined to a seed"),
        "hystB": ({"kind": "hyst", "lo": -1.0, "hi": 1.0}, "pixel hysteresis, centred: seeds 1 noise unit inside the limits; up to 1 unit outside counts when joined to a seed")}


STICK = {"kind": "sticky", "z0": 2.0}
STICK_WORDS = "a painted pixel stays painted until its reading is 2 noise units outside a limit (hysteresis in time; the first frame is today's mask)"


def main() -> int:
    for b in BASES:
        base = json.loads((SPECS / f"{b}.json").read_text())
        for key, table in (("avg", AVG), ("x_mask", MASK)):
            for name, (cfg, words) in table.items():
                out = {"note": f"{b} + {words} (R2 mask, 2026-12-09)", "from": "2026-12-09_r2_mask", "spec": {**base["spec"], key: cfg}}
                (SPECS / f"{b}_{name}.json").write_text(json.dumps(out, indent=1) + "\n")
                print(f"{b}_{name}")
        for name, extra, words in (("stick", {}, STICK_WORDS), ("med3stick", {"avg": AVG["med3"][0]}, AVG["med3"][1] + "; and " + STICK_WORDS)):
            out = {"note": f"{b} + {words} (R2 mask, 2026-12-09)", "from": "2026-12-09_r2_mask", "spec": {**base["spec"], **extra, "x_mask": STICK}}
            (SPECS / f"{b}_{name}.json").write_text(json.dumps(out, indent=1) + "\n")
            print(f"{b}_{name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
