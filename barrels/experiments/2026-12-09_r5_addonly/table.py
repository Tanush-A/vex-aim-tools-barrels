#!/usr/bin/env python3
"""One table of everything check.py wrote for a list of versions (results/versions/<name>/), for ENTRY.md.

    python table.py R1A:R1 todayA:today R1K:R1 ...        # NAME:BASE (the base is 'today' when left out)

Reads judge_vs_today.json, judge_vs_<base>.json, gate.md, flicker.json, boxes.json and this folder's timing.json.
Adds the per-frame counts with brightness 1 left out (from boxes.json and the labels). Measuring only.
Writes results/2026-12-09_r5_addonly/table.md and prints it.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
VER = ROOT / "results" / "versions"
OUT = ROOT / "results" / "2026-12-09_r5_addonly"

from barrels import counting as ct, judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")


def _j(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def in_scope(name: str, truth_cache: dict) -> dict | None:
    bx = _j(VER / name / "boxes.json")
    if bx is None:
        return None
    stems = sorted(bx)
    if "t" not in truth_cache:
        truth_cache["t"] = jg.load_truth(stems)
    t = truth_cache["t"]
    out = {"all": [0, 0, 0, 0], "scope": [0, 0, 0, 0]}          # found, barrels, stray boxes, stray on empty frames
    for s in stems:
        fc = ct.classify_frame(s, [Barrel(color=c, bbox=tuple(b), source=src) for c, b, src in bx[s]], t.gts[s], t.clean[s])
        for k in ("all",) + (("scope",) if not any(d in s for d in DIM1) else ()):
            out[k][0] += fc.n_gt(ct.FOUND); out[k][1] += len(fc.gt); out[k][2] += fc.extra; out[k][3] += fc.extra if fc.negative else 0
    return out


def noise_line(J) -> str:
    d = [r["d_found"] for r in J["noise"]]
    v = [r["verdict"] for r in J["noise"]]
    short = {"PASS": "P", "FAIL": "F", "NO CLEAR DIFFERENCE": "n"}
    return f"{min(d):+.2f} / {np.mean(d):+.2f} ({''.join(short[x] for x in v)})"


def main() -> int:
    pairs = [(a.split(":") + ["today"])[:2] for a in sys.argv[1:]]
    tim = (_j(OUT / "timing.json") or {}).get("versions", {})
    cache: dict = {}
    L = ["# R5, every version on one page (from results/versions/<name>/, written by check.py)", "",
         "Found = strict, per placement, of 219. Stray = boxes not on their barrel, per arrangement. Noise = the six photo-noise seeds: smallest / mean change in found, "
         "then the six verdicts (P = PASS, n = NO CLEAR DIFFERENCE, F = FAIL). Flicker: still frames, brightness 1 left out.", "",
         "## Against today", "",
         "| version | found | change | gained / lost | stray (today 3.02) | stray, mean of seeds (today's) | clean verdict | noise min / mean | clean-empty boxes: clean, seeds, flicker runs | cluttered-empty | gate | ms per frame (x today) |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for name, base in pairs:
        J = _j(VER / name / "judge_vs_today.json")
        if J is None:
            continue
        c = J["clean"]
        F = _j(VER / name / "flicker.json")
        g = VER / name / "gate.md"
        gate = "—"
        if g.exists():
            res = [l for l in g.read_text().splitlines() if l.startswith("RESULT")]
            gate = "PASS" if res and all("PASS" in l for l in res) else ("FAIL" if res else "?")
        fl_ce = F["summary"]["all"]["clean_empty"] if F else "—"
        ms = f"{tim[name]['mean_ms']} ({tim[name].get('x_today', '')})" if name in tim else "—"
        L.append(f"| {name} | {c['found']} | {c['d_found']:+.2f} | {c['gained']} / {c['lost']} | {c['extra']} | {np.mean([r['extra'] for r in J['noise']]):.2f} ({np.mean([r['base_extra'] for r in J['noise']]):.2f}) | "
                 f"{c['verdict']} | {noise_line(J)} | {c['clean_empty']}, {sum(r['clean_empty'] for r in J['noise'])}, {fl_ce} | {c['base_cluttered_empty']} -> {c['cluttered_empty']} | {gate} | {ms} |")
    L += ["", "## Against its own base", "",
          "| version | base | found | change | gained / lost | stray: base -> version | stray, mean of seeds: base -> version | clean verdict | noise min / mean | cluttered-empty |", "|---|---|---|---|---|---|---|---|---|---|"]
    for name, base in pairs:
        J = _j(VER / name / f"judge_vs_{base}.json")
        if J is None or base == "today":
            continue
        c = J["clean"]
        L.append(f"| {name} | {base} | {c['base_found']} -> {c['found']} | {c['d_found']:+.2f} | {c['gained']} / {c['lost']} | {c['base_extra']} -> {c['extra']} | "
                 f"{np.mean([r['base_extra'] for r in J['noise']]):.2f} -> {np.mean([r['extra'] for r in J['noise']]):.2f} | {c['verdict']} | {noise_line(J)} | {c['base_cluttered_empty']} -> {c['cluttered_empty']} |")
    L += ["", "## Per frame, brightness 1 left out (clean run)", "", "| version | found of barrels | stray boxes | of them on empty frames | every frame: found, stray |", "|---|---|---|---|---|"]
    for name, base in [("today", "today")] + pairs:
        s = in_scope(name, cache)
        if s:
            L.append(f"| {name} | {s['scope'][0]} of {s['scope'][1]} | {s['scope'][2]} | {s['scope'][3]} | {s['all'][0]} of {s['all'][1]}, {s['all'][2]} |")
    L += ["", "## Flicker on still frames, brightness 1 left out (11 runs a frame)", "",
          "| version | flickering barrels / ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | stray, mean | boxes on clean empty frames, 11 runs |",
          "|---|---|---|---|---|---|---|---|---|"]
    for name, base in [("today", "today")] + pairs:
        F = _j(VER / name / "flicker.json")
        if F:
            s = F["summary"]["in_scope"]
            L.append(f"| {name} | {s['flickering']} / {s['ever_found']} | {100 * s['share']:.1f} % | {s['edge_moves_over_10']} | {s['shown_onoff']} | {s['shown_jumps']} | {s['found_mean']} | {s['stray_mean']} | {s['clean_empty']} |")
    places = None
    rows = []
    for name, base in pairs:
        J = _j(VER / name / "judge_vs_today.json")
        if J is None:
            continue
        places = places or list(J["clean"]["places"])
        rows.append((name, J["clean"]["places"]))
    if rows:
        L += ["", "## Found per place (placements, clean run)", "", "| place | today | " + " | ".join(n for n, _ in rows) + " |", "|---|---|" + "---|" * len(rows)]
        for p in places:
            L.append(f"| {p} | {rows[0][1][p][0]} | " + " | ".join(str(r[p][1]) for _, r in rows) + " |")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "table.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
