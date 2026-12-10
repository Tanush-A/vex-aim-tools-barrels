#!/usr/bin/env python3
"""Where today's flicker comes from under each noise: today's stored flicker run (old noise, results/baseline/flicker.json)
against today's run under the calibrated noise (baseline_cal/flicker.json), by the scene kind the model reads
(scenes.json) and by place. Gated frames (brightness 1 left out). Reads stored runs only.

    python split.py  -> results/2026-12-09_noise_calib/split.md
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from barrels import counting as ct, flicker as fk

R = Path(__file__).resolve().parents[2] / "results" / "2026-12-09_noise_calib"
KEYS = ("steady", "flickering", "ever_found", "edge_moves", "boxes_compared", "strays_blinking", "shown_unsteady", "shown_barrels",
        "shown_jumpy", "shown_twice")


def main() -> int:
    old = {r["stem"]: r for r in fk.load_baseline()["frames"]}
    cal = {r["stem"]: r for r in fk.load_baseline(R / "baseline_cal" / "flicker.json")["frames"]}
    sc = json.loads((R / "scenes.json").read_text())
    stems = [s for s in sorted(cal) if fk.is_gated(s)]
    groups: dict = {"all gated": stems}
    for kind in ("bright", "dim"):
        groups[f"scene {kind}"] = [s for s in stems if sc[s]["scene"] == kind]
    for p, ss in ct.group_stems(stems, "place").items():
        groups[f"place {p}"] = ss
    L = ["# Today's flicker, old noise -> calibrated noise, by scene kind and place (gated frames)", "",
         "| group | frames | steady | flickering of ever found | edge moves of compared | strays that come and go | shown on/off of shown | shown jumps of twice |",
         "|---|---:|---|---|---|---|---|---|"]
    for g, ss in groups.items():
        a, b = fk.summarize(old[s] for s in ss), fk.summarize(cal[s] for s in ss)
        f = lambda k, d: f"{a[k]} of {a[d]} -> {b[k]} of {b[d]}"  # noqa: E731
        L.append(f"| {g} | {len(ss)} | {a['steady']} -> {b['steady']} | {f('flickering', 'ever_found')} | {f('edge_moves', 'boxes_compared')} | "
                 f"{a['strays_blinking']} -> {b['strays_blinking']} | {f('shown_unsteady', 'shown_barrels')} | {f('shown_jumpy', 'shown_twice')} |")
    (R / "split.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
