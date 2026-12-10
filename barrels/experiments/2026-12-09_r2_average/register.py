#!/usr/bin/env python3
"""Write the R2 averaging versions into experiments/versions/specs/: <base>_avg<k> (guarded mean of k frames),
<base>_avg4ng (no guard), <base>_lr4 (no pixel changed: the mean of stage 11's channel over 4 frames).
Any other version gets averaging the same way: its spec plus "favg"."""
import json
import sys
from pathlib import Path

SPECS = Path(__file__).resolve().parents[1] / "versions" / "specs"
ARMS = {"avg4": (4, "the guarded mean of 4 frames before the color step"),
        "lr4": ({"k": 4, "mode": "logratio"}, "no pixel changed: stage 11 reads the mean of its channel over 4 frames (guarded)")}
EXTRA = {"today": {"avg2": (2, "the guarded mean of 2 frames"), "avg8": (8, "the guarded mean of 8 frames"),
                   "avg4ng": ({"k": 4, "guard": False}, "the mean of 4 frames, no guard")}}


def main(bases):
    for b in bases:
        base = json.loads((SPECS / f"{b}.json").read_text())
        for suf, (avg, note) in {**ARMS, **EXTRA.get(b, {})}.items():
            d = {"note": f"{b} + {note} (R2, 2026-12-09)", "from": "2026-12-09_r2_average", "spec": {**base["spec"], "favg": avg}}
            (SPECS / f"{b}_{suf}.json").write_text(json.dumps(d, indent=1) + "\n")
            print(f"{b}_{suf}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["today", "R1", "R1_live", "N10S1_live"])
