#!/usr/bin/env python3
"""The check table of R6 body: one row per version, from what check.py wrote (results/versions/<name>/). Reading only.

    python experiments/2026-12-09_r6_body/table.py     -> results/2026-12-09_r6_body/checks.md
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
V = ROOT / "results" / "versions"
PAIRS = [("today_q2p", "today"), ("today_q2g", "today"), ("R1_q2p", "R1"), ("R1_q2g", "R1"), ("N10S1_q2p", "N10S1"), ("N10S1_q2g", "N10S1")]
SHORT = {"PASS": "PASS", "FAIL": "FAIL", "NO CLEAR DIFFERENCE": "NCD"}


def gate(name: str) -> str:
    p = V / name / "gate.md"
    if not p.exists():
        return "not run"
    m = re.search(r"RESULT: (\w+)\.([^\n]*)", p.read_text())
    return f"{m.group(1)}{' (' + m.group(2).strip() + ')' if m and m.group(1) == 'FAIL' else ''}" if m else "?"


def flick(name: str) -> dict | None:
    p = V / name / "flicker.json"
    return json.loads(p.read_text())["summary"]["in_scope"] if p.exists() else None


def main() -> int:
    L = ["# R6 body: the checks (train frames; check.py; brightness 1 out of the flicker numbers)", "",
         "found = placements found (of 219), clean photo. Seeds: verdict and change in found on photo-noise seeds 1-6.",
         "Off a barrel = boxes not on their barrel (per arrangement). Empty = boxes on clean empty frames / with clutter.",
         "Flicker (still frames, 11 runs, brightness 1 left out): share of flickering barrels, shown on/off, shown jumps: version (base).", "",
         "| version | base | clean verdict | found | seeds | gate | flicker share | shown on/off | shown jumps | off a barrel | empty clean / clutter |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for n, b in PAIRS:
        jp = V / n / f"judge_vs_{b}.json"
        if not jp.exists():
            L.append(f"| {n} | {b} | not run | | | | | | | | |")
            continue
        j = json.loads(jp.read_text())
        c = j["clean"]
        seeds = ", ".join(f"{SHORT[r['verdict']]} {r['d_found']:+.2f}" for r in j["noise"])
        f, fb = flick(n), flick(b)
        fl = lambda k: "-" if f is None or fb is None else f"{f[k]} ({fb[k]})"
        L.append(f"| {n} | {b} | {c['verdict']} | {c['base_found']} -> {c['found']} ({c['d_found']:+.2f}; {c['gained']} gained / {c['lost']} lost) | {seeds} | "
                 f"{gate(n)} | {fl('share')} | {fl('shown_onoff')} | {fl('shown_jumps')} | {c['base_extra']} -> {c['extra']} | {c['clean_empty']} / {c['base_cluttered_empty']} -> {c['cluttered_empty']} |")
    text = "\n".join(L) + "\n"
    (ROOT / "results" / "2026-12-09_r6_body" / "checks.md").write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
