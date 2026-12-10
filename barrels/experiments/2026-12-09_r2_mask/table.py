#!/usr/bin/env python3
"""The short results table of ENTRY.md: every R2 "mask" version against its base, and the pre-registered rule.

    python experiments/2026-12-09_r2_mask/table.py      (writes results/2026-12-09_r2_mask/table.md)
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
V = ROOT / "results" / "versions"
SPECS = ROOT / "experiments" / "versions" / "specs"
FIXES = ("med3", "avg3", "med5", "avg5", "hystA", "hystB", "stick", "med3stick")


def main() -> int:
    L = ["| version | clean: found (change), gained / lost, stray boxes | seeds: change in found min / mean, verdicts | seeds: stray, mean change | gate | flickering barrels (share) | edge moves over 10 % | shown on/off | shown jumps | the rule |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for b in ("today", "R1", "N10S1"):
        fb = json.loads((V / b / "flicker.json").read_text())["summary"]["in_scope"]
        for fx in FIXES:
            n = f"{b}_{fx}"
            j = json.loads((V / n / f"judge_vs_{b}.json").read_text())
            c, s = j["clean"], j["noise"]
            d = [x["d_found"] for x in s]
            ver = "".join({"PASS": "P", "FAIL": "F"}.get(x["verdict"], "n") for x in s)
            f = json.loads((V / n / "flicker.json").read_text())["summary"]["in_scope"]
            sp = json.loads((SPECS / f"{n}.json").read_text())["spec"]
            byc = bool(sp.get("avg")) or (sp.get("x_mask") or {}).get("kind") == "sticky"
            gp = V / n / "gate.md"
            g = None
            if gp.exists():
                line = [l for l in gp.read_text().splitlines() if l.startswith("RESULT")]
                g = "PASS" if line and "PASS" in line[0] else "FAIL"
            gate = (g + " (= base)" if g else "= base") if byc else (g or "not run")
            c1 = c["verdict"] != "FAIL" and all(x["verdict"] != "FAIL" for x in s) and c["d_found"] >= -1.0 and np.mean(d) >= -1.0
            c2 = byc or g == "PASS"
            c3 = c["clean_empty"] + sum(x["clean_empty"] for x in s) == 0 and f["clean_empty"] <= fb["clean_empty"]
            c4 = fb["flickering"] - f["flickering"] > math.sqrt(fb["flickering"]) and f["shown_onoff"] <= fb["shown_onoff"] and f["shown_jumps"] <= fb["shown_jumps"]
            why = [w for w, ok in (("found", c1), ("gate", c2), ("clean-empty box", c3), ("flicker", c4)) if not ok]
            L.append(f"| {n} | {c['found']} ({c['d_found']:+.2f}), {c['gained']} / {c['lost']}, {c['base_extra']} -> {c['extra']} | {min(d):+.2f} / {np.mean(d):+.2f} {ver} | "
                     f"{np.mean([x['extra'] - x['base_extra'] for x in s]):+.2f} | {gate} | {fb['flickering']} -> {f['flickering']} ({100 * fb['share']:.1f} -> {100 * f['share']:.1f} %) | "
                     f"{fb['edge_moves_over_10']} -> {f['edge_moves_over_10']} | {fb['shown_onoff']} -> {f['shown_onoff']} | {fb['shown_jumps']} -> {f['shown_jumps']} | "
                     f"{'**WORKS**' if not why else 'no: ' + ', '.join(why)} |")
    text = "\n".join(L)
    (ROOT / "results" / "2026-12-09_r2_mask" / "table.md").write_text(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
