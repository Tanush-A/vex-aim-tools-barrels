#!/usr/bin/env python3
"""One row per judged version of R2 "mask", from what ``check.py`` saved under results/versions/<name>/.

    python experiments/2026-12-09_r2_mask/show.py today_med3 today_hystA ... [--md results/2026-12-09_r2_mask/versions.md]

Columns: the base; clean change in found, gained / lost, stray boxes; the six noise seeds (change min / mean, verdicts);
the gate; boxes on clean empty frames; flicker in scope (brightness 1 left out) against the base; the pre-registered
four conditions (PREREG.md) and whether the fix WORKS on that base.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
VER = ROOT / "results" / "versions"


def load(name: str) -> dict:
    d = VER / name
    out = {"name": name}
    js = sorted(d.glob("judge_vs_*.json"))
    if js:
        out["judge"] = json.loads(js[-1].read_text())
    if (d / "gate.md").exists():
        line = [l for l in (d / "gate.md").read_text().splitlines() if l.startswith("RESULT")]
        out["gate"] = line[0] if line else "?"
    if (d / "flicker.json").exists():
        out["flicker"] = json.loads((d / "flicker.json").read_text())["summary"]
    return out


def row(name: str, by_construction: bool) -> tuple[str, str]:
    r = load(name)
    j = r.get("judge")
    if not j:
        return f"| {name} | not judged |", ""
    base = j["base"]
    b = load(base)
    c, seeds = j["clean"], j["noise"]
    d = [s["d_found"] for s in seeds]
    ex = [s["extra"] - s["base_extra"] for s in seeds]
    verd = "".join({"PASS": "P", "FAIL": "F"}.get(s["verdict"], "n") for s in seeds)
    gate = r.get("gate")
    g = "same as base (one photo is read unchanged)" if (gate is None and by_construction) else "not run" if gate is None else ("PASS" if "PASS" in gate else "FAIL")
    if gate and "Lower inside the margin" in gate:
        g += " (lower inside the margin: " + gate.split("Lower inside the margin:")[1].split(";")[0].strip() + ")"
    ce = c["clean_empty"] + sum(s["clean_empty"] for s in seeds)
    f, fb = r.get("flicker"), b.get("flicker")
    cells = [name, base, f"{c['base_found']} -> {c['found']} ({c['d_found']:+.2f})", f"{c['gained']} / {c['lost']}", f"{c['base_extra']} -> {c['extra']}", c["verdict"],
             f"{min(d):+.2f} / {np.mean(d):+.2f}", verd, f"{np.mean(ex):+.2f}", g, str(ce)]
    ok = None
    if f and fb:
        s, sb = f["in_scope"], fb["in_scope"]
        cells += [f"{sb['flickering']} / {sb['ever_found']} ({100 * sb['share']:.1f} %) -> {s['flickering']} / {s['ever_found']} ({100 * s['share']:.1f} %)",
                  f"{sb['edge_moves_over_10']} -> {s['edge_moves_over_10']}", f"{sb['shown_onoff']} -> {s['shown_onoff']}", f"{sb['shown_jumps']} -> {s['shown_jumps']}",
                  f"{sb['found_mean']} -> {s['found_mean']}", f"{sb['stray_mean']} -> {s['stray_mean']}", f"{sb['clean_empty']} -> {s['clean_empty']}"]
        c1 = c["verdict"] != "FAIL" and all(x["verdict"] != "FAIL" for x in seeds) and c["d_found"] >= -1.0 and np.mean(d) >= -1.0
        c2 = (gate is None and by_construction) or (gate is not None and "PASS" in gate)
        c3 = ce == 0 and s["clean_empty"] <= sb["clean_empty"]
        c4 = (sb["flickering"] - s["flickering"]) > math.sqrt(sb["flickering"]) and s["shown_onoff"] <= sb["shown_onoff"] and s["shown_jumps"] <= sb["shown_jumps"]
        ok = (c1, c2, c3, c4)
        cells += [" ".join("yes" if x else "NO" for x in ok), "WORKS" if all(ok) else "does not"]
    else:
        cells += ["flicker not measured"] + [""] * 8
    return "| " + " | ".join(str(x) for x in cells) + " |", ""


HEAD = ["version", "base", "found, clean", "gained / lost", "stray boxes, clean", "clean verdict", "six seeds: change in found, min / mean", "seed verdicts (P pass, n no clear difference, F fail)",
        "six seeds: stray boxes, mean change", "gate", "boxes on clean empty frames (clean + seeds)", "flickering barrels, in scope: base -> version", "boxes with an edge moving over 10 %",
        "shown on/off", "shown jumps", "found, mean of 11 runs", "stray, mean of 11 runs", "clean-empty boxes, 11 runs", "found holds / gate / no clean-empty box / flicker drops", "verdict"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--md", default="")
    a = ap.parse_args()
    L = ["| " + " | ".join(HEAD) + " |", "|" + "---|" * len(HEAD)]
    for n in a.names:
        spec = json.loads((ROOT / "experiments" / "versions" / "specs" / f"{n}.json").read_text())["spec"]
        byc = bool(spec.get("avg")) or (spec.get("x_mask") or {}).get("kind") == "sticky"
        L.append(row(n, byc)[0])
    text = "\n".join(L)
    if a.md:
        Path(a.md).write_text(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
