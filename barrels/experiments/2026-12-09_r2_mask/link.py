#!/usr/bin/env python3
"""Step 2c: do the barrels that flicker have more flickering pixels? And does noise by itself find barrels?

Joins, per true barrel, the pixel counts of ``cause.py`` (pixels of its truth box painted in any run, in every run,
in some) with the 11-run record of a version (``results/versions/<name>/flicker.json``: in how many runs the barrel
was found). Also: found per run, clean against the ten noisy runs (the "noise bonus" of EVAL.md section 5).

    python experiments/2026-12-09_r2_mask/link.py today:today N10S1:n10s1
(version : color step of cause.py). Writes results/2026-12-09_r2_mask/link.md. Measuring only.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "2026-12-09_r2_mask"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")


def main() -> int:
    L = ["# Barrels that flicker against their pixels (brightness 1 left out)", ""]
    for pair in sys.argv[1:]:
        ver, step = pair.split(":")
        px = {r["stem"]: r for r in json.loads((OUT / f"cause_{step}.json").read_text())}
        fl = json.loads((ROOT / "results" / "versions" / ver / "flicker.json").read_text())["noise"]
        groups = {"found in all 11 runs": [], "flickers (found in 1 to 10 runs)": [], "never found": []}
        found = np.zeros(11)
        for r in fl:
            if any(d in r["stem"] for d in DIM1):
                continue
            found += np.array(r["found"])
            for b, p in zip(r["barrels"], px[r["stem"]]["barrels"]):
                key = "found in all 11 runs" if b["n_found"] == 11 else "never found" if b["n_found"] == 0 else "flickers (found in 1 to 10 runs)"
                groups[key].append((p["flick"] / max(1, p["ever"]), p["ever"] / max(1, p["area"]), p["always"] / max(1, p["area"])))
        L += [f"## Version `{ver}`, color step `{step}`", "",
              "| barrels | how many | share of their painted pixels that flicker, median (quartiles) | share of the box painted in any run, median | share of the box painted in every run, median |",
              "|---|---|---|---|---|"]
        for k, v in groups.items():
            a = np.array(v) if v else np.zeros((1, 3))
            q = np.percentile(a[:, 0], [25, 50, 75])
            L.append(f"| {k} | {len(v)} | {100 * q[1]:.0f} % ({100 * q[0]:.0f} to {100 * q[2]:.0f} %) | {100 * np.median(a[:, 1]):.0f} % | {100 * np.median(a[:, 2]):.0f} % |")
        L += ["", f"Found per run, all frames summed: the clean photo {int(found[0])}; the ten noisy runs {found[1:].mean():.1f} on average "
              f"({int(found[1:].min())} to {int(found[1:].max())}).", ""]
    (OUT / "link.md").write_text("\n".join(L))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
