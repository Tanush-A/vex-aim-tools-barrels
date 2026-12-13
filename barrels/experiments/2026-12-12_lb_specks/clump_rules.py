#!/usr/bin/env python3
"""Step 1, the stop condition at the level of clumps (reads clumps.py's output; runs no detector): for each candidate
rule that acts on clumps (``candidates.json``: core, floor_w, of, fit), what it keeps of the paint in the boxes of
barrels only stage 12 finds, and what it removes of the paint in stage 12's stray boxes.

    python clump_rules.py C1s [--noise cal] [--md]   -> results/2026-12-12_lb_specks/clumps_<noise>/<name>_rules.md

Per rule, over every run of every gated train frame:
- barrels only stage 12 finds: the share of their boxes whose MAIN clump (most pixels inside the box) keeps its paint,
  and the share of stage 12's pixels inside those boxes that stay;
- stray boxes: the share whose main clump loses its paint, the share of their clumps removed, the share of stage 12's
  pixels inside those boxes removed.
A box whose main clump goes may still be drawn, and a box may fall when small clumps go: ``whatif.py`` re-runs stage 12
and counts boxes; this table is the clump-level view the plan's stop condition is written in.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import versions as V  # noqa: E402

R = ROOT / "results" / "2026-12-12_lb_specks"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--md", action="store_true")
    a = ap.parse_args()
    S = V._arms()._solid()
    cam = V._arms().CAM
    rules = {k: v for k, v in json.loads((HERE / "candidates.json").read_text()).items() if not ({"fill", "table"} & set(v))}
    J = json.loads((R / f"clumps_{a.noise}" / f"{a.name}.json").read_text())
    ix = {c: i + 3 for i, c in enumerate(J["cols"])}
    big = {}
    # one flat table of every clump that lies in a stage 12 box (fate A or B), with the box it belongs to
    rows, box_of, main_of, inside = [], [], [], []
    boxes = []                                  # (fate, [row indices], main row index)
    for stem, rec in J["frames"].items():
        for run in rec["runs"]:
            cl = {row[0]: row for row in run.get("clumps", [])}
            for b in run.get("s12", []):
                if b["kind"] != "added" or b["fate"] not in "AB":
                    continue
                idx = []
                best = (-1, None)
                for j, n_in in b["clumps"]:
                    if j not in cl:
                        continue
                    rows.append(cl[j])
                    inside.append(n_in)
                    idx.append(len(rows) - 1)
                    if n_in > best[0]:
                        best = (n_in, len(rows) - 1)
                boxes.append((b["fate"], idx, best[1]))
    arr = np.array([[float(v) for v in row[3:]] for row in rows])
    t = {c: arr[:, i - 3] for c, i in ix.items()}
    for y in np.unique(t["y0"]):
        big[y] = S.largest_barrel(cam, y)
    t["Wmax"] = np.array([big[y][0] for y in t["y0"]])
    t["Hmax"] = np.array([big[y][1] for y in t["y0"]])
    t = {k: np.concatenate([[0.0], v]) for k, v in t.items()}       # index 0 is not a clump (solid.kept's layout)
    inside = np.array(inside, float)
    nA, nB = sum(1 for f, _, _ in boxes if f == "A"), sum(1 for f, _, _ in boxes if f == "B")
    L = [f"# Candidate rules at the level of clumps, {a.name}, noise {a.noise} (every run of every gated train frame; no detector run)", "",
         f"Boxes stage 12 added: {nA} on barrels only stage 12 finds, {nB} stray (box-runs).", "",
         "| rule | barrels only stage 12 finds: main clump kept | their stage 12 pixels kept | stray boxes: main clump removed | their clumps removed | their stage 12 pixels removed |",
         "|---|---:|---:|---:|---:|---:|"]
    for name, rule in rules.items():
        keep = S.kept(t, rule, cam)[1:]
        res = {}
        for f in "AB":
            bx = [(idx, m) for ff, idx, m in boxes if ff == f]
            main = sum(1 for idx, m in bx if m is not None and keep[m])
            allidx = np.array([i for idx, _ in bx for i in idx], int)
            px_all = inside[allidx].sum()
            px_keep = inside[allidx][keep[allidx]].sum()
            res[f] = (main, len(bx), px_keep, px_all, int(keep[allidx].sum()), len(allidx))
        A, B = res["A"], res["B"]
        L.append(f"| {name} `{json.dumps(rule)}` | {A[0]} of {A[1]} ({100 * A[0] / max(1, A[1]):.0f} %) | {100 * A[2] / max(1, A[3]):.0f} % | "
                 f"{B[1] - B[0]} of {B[1]} ({100 * (B[1] - B[0]) / max(1, B[1]):.0f} %) | {B[5] - B[4]} of {B[5]} ({100 * (B[5] - B[4]) / max(1, B[5]):.0f} %) | "
                 f"{100 * (B[3] - B[2]) / max(1, B[3]):.0f} % |")
    print("\n".join(L))
    if a.md:
        (R / f"clumps_{a.noise}" / f"{a.name}_rules.md").write_text("\n".join(L) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
