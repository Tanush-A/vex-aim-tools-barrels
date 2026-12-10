#!/usr/bin/env python3
"""Which barrels each R6-body version gained or lost, by place and light, and what step 1 measured on them.

    python experiments/2026-12-09_r6_body/breakdown.py today_q2p:today today_q2g:today R1_q2p:R1 ...

Reads results/versions/<name>/judge_vs_<base>/judge.json (written by check.py) and
results/2026-12-09_r6_body/measure.json; writes results/2026-12-09_r6_body/breakdown.md. Reading only.
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
from barrels import counting as ct  # noqa: E402

DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")


def main(pairs: list[str]) -> int:
    M = json.loads((ROOT / "results" / "2026-12-09_r6_body" / "measure.json").read_text())
    meas = {(r["stem"], tuple(r["bbox"])): r for r in M["barrels"]}
    L = ["# R6 body: barrels gained and lost, by place and light (per frame; clean photos)", "",
         "Per frame, so one barrel shot under three lights counts three times here (the judge counts it once). 'step 1' =",
         "the body-against-table score and the orange-against-table number measured on that barrel (measure.json).", ""]
    for pr in pairs:
        name, base = pr.split(":")
        j = json.loads((ROOT / "results" / "versions" / name / f"judge_vs_{base}" / "judge.json").read_text())
        ch = [c for c in j["changes"] if c["judged"] and c["kind"] in ("gained", "lost")]
        L += [f"## {name} against {base}: {j['verdict']}", ""]
        if not ch:
            L += ["No barrel gained or lost.", ""]
        else:
            L += ["| place | condition | gained | lost |", "|---|---|---|---|"]
            by = defaultdict(Counter)
            for c in ch:
                by[(ct.place_of(c["stem"]), ct.condition_of(c["stem"]))][c["kind"]] += 1
            for k in sorted(by):
                tag = " (brightness 1)" if k[1] in DIM1 else ""
                L.append(f"| {k[0]} | {k[1]}{tag} | {by[k]['gained']} | {by[k]['lost']} |")
            L += ["", "| kind | stem | color | flags | width | step 1 score | step 1 orange vs table | orange abs |", "|---|---|---|---|---|---|---|---|"]
            for c in sorted(ch, key=lambda c: (c["kind"], c["stem"])):
                r = meas.get((c["stem"], tuple(c["bbox"])), {})
                L.append(f"| {c['kind']} | {c['stem']} | {c['color']} | {','.join(r.get('flags', [])) or '-'} | {r.get('width')} | {r.get('score')} | {r.get('ovt')} | {r.get('orange_abs')} |")
            for kind in ("gained", "lost"):
                rs = [meas.get((c["stem"], tuple(c["bbox"])), {}) for c in ch if c["kind"] == kind]
                if rs:
                    fl = Counter(("+".join(r.get("flags", [])) or "plain") for r in rs)
                    w = [r["width"] for r in rs if r.get("width") is not None]
                    L.append(f"\n{kind}: {len(rs)}; seen as {dict(fl)}; width median {np.median(w) if w else None} px")
            L.append("")
        bx = [b for b in j["box_changes"] if b["judged"]]
        if bx:
            L += ["Frames whose boxes not on their barrel changed:", "", "| stem | empty | clean | before | after |", "|---|---|---|---|---|"]
            L += [f"| {b['stem']} | {b['empty']} | {b['clean']} | {b['before']} | {b['after']} |" for b in bx]
            L.append("")
    text = "\n".join(L)
    out = ROOT / "results" / "2026-12-09_r6_body" / "breakdown.md"
    out.write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
