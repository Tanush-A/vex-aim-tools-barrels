#!/usr/bin/env python3
"""R4: one table per base from what ``check.py`` and ``collect_half.py`` wrote (results/versions/<name>/,
results/2026-12-09_r4_half/half_<arm>.json). Prints markdown; writes results/2026-12-09_r4_half/summary.md.

    python summarize.py [--arms H0,HW,HP,HPR,HPB] [--bases today,R1,N10S1]"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import whatif as wi  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r4_half"
VER = ROOT / "results" / "versions"
BAD = ("nothing", "second", "wrong_color")
KINDS = ("jar", "tin", "lozenges", "pin_by_barrel")


def load(p):
    return json.loads(p.read_text()) if p.exists() else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arms", default="H0,HW,HP,HPR,HPB")
    ap.add_argument("--bases", default="today,R1,N10S1")
    a = ap.parse_args()
    arms, bases = a.arms.split(","), a.bases.split(",")
    K = wi.kinds()
    L = []
    for base in bases:
        L += [f"## On `{base}`", "", "| version | clean verdict | found (of 219) | gained / lost | boxes off a barrel | clean-empty | cluttered-empty | noise seeds: change min / mean / max | noise verdicts | noise: boxes off a barrel, base -> version | gate |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for arm in arms:
            n = f"{base}_{arm}"
            J = load(VER / n / f"judge_vs_{base}.json")
            if J is None:
                L.append(f"| `{n}` | (not run) | | | | | | | | | |")
                continue
            c = J["clean"]
            d = [r["d_found"] for r in J["noise"]]
            v = Counter(r["verdict"] for r in J["noise"])
            g = (VER / n / "gate.md")
            gate = "-"
            if g.exists():
                res = [x for x in g.read_text().splitlines() if x.startswith("RESULT")]
                gate = res[0].replace("RESULT:", "").strip()[:60] if res else "?"
            L.append(f"| `{n}` | {c['verdict']} | {c['base_found']} -> {c['found']} ({c['d_found']:+.2f}) | {c['gained']} / {c['lost']} | {c['base_extra']} -> {c['extra']} | {c['clean_empty']} | "
                     f"{c['base_cluttered_empty']} -> {c['cluttered_empty']} | {min(d):+.2f} / {np.mean(d):+.2f} / {max(d):+.2f} | "
                     + ", ".join(f"{k} {x}" for k, x in v.items()) + f" | {np.mean([r['base_extra'] for r in J['noise']]):.2f} -> {np.mean([r['extra'] for r in J['noise']]):.2f} "
                     f"(clean-empty {sum(r['clean_empty'] for r in J['noise'])}) | {gate} |")
        L += ["", "Half-pass boxes by what they are on (clean frames; then the sum over noise seeds 1 to 6):", "",
              "| version | on a barrel, found | on a barrel, box off | " + " | ".join(KINDS) + " | other |", "|---|---|---|" + "---|" * (len(KINDS) + 1)]
        for arm in arms:
            H = load(OUT / f"half_{arm}.json")
            if H is None or base not in H["bases"]:
                continue
            cells = []
            for part in (lambda r: r["seed"] == 0, lambda r: r["seed"] != 0):
                kc = Counter(wi.kind_of(r, K) for r in H["rows"] if r["base"] == base and part(r))
                other = sum(x for k, x in kc.items() if k not in KINDS + ("found", "off"))
                cells.append([kc["found"], kc["off"]] + [kc[k] for k in KINDS] + [other])
            L.append(f"| `{base}_{arm}` | " + " | ".join(f"{x}; {y}" for x, y in zip(*cells)) + " |")
            names = sorted({f"{r['stem'][5:]} (seed {r['seed']})" for r in H["rows"] if r["base"] == base and wi.kind_of(r, K) not in KINDS + ("found", "off")})
            if names:
                L.append(f"| | other: {', '.join(names[:8])} | | | | | | |")
        L += ["", "Flicker on still frames, brightness 1 left out (11 runs a frame):", "",
              "| version | flickering barrels / ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |",
              "|---|---|---|---|---|---|---|---|---|"]
        for n in [base] + [f"{base}_{arm}" for arm in arms]:
            F = load(VER / n / "flicker.json")
            if F is None:
                continue
            s = F["summary"]["in_scope"]
            L.append(f"| `{n}` | {s['flickering']} / {s['ever_found']} | {100 * s['share']:.1f} % | {s['edge_moves_over_10']} | {s['shown_onoff']} | {s['shown_jumps']} | {s['found_mean']} | {s['stray_mean']} | {s['clean_empty']} |")
        L.append("")
    text = "\n".join(L)
    (OUT / "summary.md").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
