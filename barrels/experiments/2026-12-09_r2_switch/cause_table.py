#!/usr/bin/env python3
"""One table of causes over several versions, from the tracer's files (``switch_trace.py``). Reads only JSON.

    python cause_table.py today R1 N10S1 [--out causes.md]
Per cause and version: the flickering barrels it explains (F) and the boxes with an edge moving over 10 % of the height
(J), brightness 1 left out. Then the families, and how different the two masks of a pair are.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
OUT = HERE.parents[1] / "results" / "2026-12-09_r2_switch"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
FAMS = ("a switch between two answers", "a measured extent moved", "a pass/fail check", "the paint (color step, stage 11, stage 12)")


def family(label: str) -> str:
    if "<->" in label or label.startswith(("2.5 ", "2.6 ", "2 join", "11 yield")):
        return FAMS[0]
    if " moved" in label or "side measure" in label or label.startswith(("1 piece ", "6 cap box", "8 half stripe box", "7 pair box")):
        return FAMS[1]
    if label.startswith(("11", "12", "E")) or label.startswith("2 no stripe in the sandwich"):
        return FAMS[3]
    return FAMS[2]


def barrels(rows: list, which: str) -> list[dict]:
    by: dict = {}
    for r in rows:
        if r["set"] == which and not any(d in r["stem"] for d in DIM1):
            by.setdefault((r["stem"], r["gi"]), []).append(r)
    out = []
    for rs in by.values():
        lab = Counter(r["label"] for r in rs).most_common(1)[0][0]
        out.append({"label": lab, "gone": any(r["outcome"] == "gone" for r in rs), "rows": rs})
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--out", default="causes.md")
    a = ap.parse_args()
    F, J, tot, pairs = {}, {}, {}, {}
    for n in a.names:
        res = json.loads((OUT / f"trace_{n}.json").read_text())
        rows = [r for o in res for r in o["rows"]]
        F[n], J[n] = barrels(rows, "F"), barrels(rows, "J")
        tot[n] = sum(o["ever"] for o in res if not any(d in o["stem"] for d in DIM1))
        pairs[n] = [r for r in rows if not any(d in r["stem"] for d in DIM1)]
    labs = sorted({b["label"] for n in a.names for b in F[n] + J[n]},
                  key=lambda k: -sum(sum(b["label"] == k for b in F[n]) + 0.5 * sum(b["label"] == k for b in J[n]) for n in a.names))
    L = ["# Why boxes flicker on a still photo: the causes, by version (brightness 1 left out)", "",
         "F = flickering barrels (found in some of the 11 runs, not in others) this cause explains. J = boxes with an edge moving over 10 % of the barrel's "
         "height that it explains. A barrel's cause = the most common one over its pairs of runs (`switch_trace.py`).", "",
         "| | " + " | ".join(f"{n} F | {n} J" for n in a.names) + " |", "|---|" + "---|---|" * len(a.names),
         "| barrels ever found | " + " | ".join(f"{tot[n]} | " for n in a.names) + " |",
         "| **all causes** | " + " | ".join(f"**{len(F[n])}** ({sum(b['gone'] for b in F[n])} box gone, {sum(not b['gone'] for b in F[n])} box moved) | **{len(J[n])}**" for n in a.names) + " |"]
    for fam in FAMS:
        L.append(f"| **{fam}** | " + " | ".join(f"**{sum(family(b['label']) == fam for b in F[n])}** | **{sum(family(b['label']) == fam for b in J[n])}**" for n in a.names) + " |")
        for lab in labs:
            if family(lab) != fam:
                continue
            L.append(f"| {lab} | " + " | ".join(f"{sum(b['label'] == lab for b in F[n]) or ''} | {sum(b['label'] == lab for b in J[n]) or ''}" for n in a.names) + " |")
    L += ["", "## How different are the two masks of a pair?", "",
          "The color mask of the two runs, inside the barrel's label box grown 15 %: the number of pixels that differ, and as a share of that area.", "",
          "| version | pairs | pixels that differ: 10th pct | median | 90th pct | share of the area: median | box move when both have a box: median px | share of H |", "|---|---|---|---|---|---|---|---|"]
    for n in a.names:
        px = np.array([r["mask_px"] for r in pairs[n]])
        sh = np.array([r["mask_px"] / max(1, r["mask_area"]) for r in pairs[n]])
        mv = np.array([r["move_px"] for r in pairs[n] if "move_px" in r])
        mh = np.array([r["move_h"] for r in pairs[n] if "move_h" in r])
        L.append(f"| {n} | {len(px)} | {np.percentile(px, 10):.0f} | {np.median(px):.0f} | {np.percentile(px, 90):.0f} | {100 * np.median(sh):.1f} % | {np.median(mv):.0f} | {100 * np.median(mh):.0f} % |")
    text = "\n".join(L) + "\n"
    (OUT / a.out).write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
