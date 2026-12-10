#!/usr/bin/env python3
"""The tables of the ENTRY: C1s against the fixes, under both noises (reads check.py's and census.py's outputs).

    python compare.py > results/2026-12-10_c1s_strays/compare.md
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
from barrels import flicker as fk  # noqa: E402

R = ROOT / "results" / "2026-12-10_c1s_strays"
NC = ROOT / "results" / "2026-12-09_noise_calib"
SCENES = json.loads((NC / "scenes.json").read_text())
NAMES = ("C1s", "C1s_px", "C1s_bx", "C1s_no12")


def vdir(name, noise):
    return (NC / f"versions_{noise}" / name) if name == "C1s" else (R / f"versions_{noise}" / name)


def boxes_same(name, noise) -> str:
    a = json.loads((vdir("C1s", noise) / "boxes.json").read_text())
    b = json.loads((vdir(name, noise) / "boxes.json").read_text())
    diff = [s for s in a if sorted(map(tuple, map(lambda x: (x[0], tuple(x[1])), a[s]))) != sorted(map(tuple, map(lambda x: (x[0], tuple(x[1])), b.get(s, []))))]
    return "identical" if not diff else f"{len(diff)} frames differ"


def gate_line(name, noise) -> str:
    p = vdir(name, noise) / "gate.md"
    if not p.exists():
        return ("?", "?")
    t = p.read_text()
    counts = "PASS" if "RESULT: PASS" in t else ("FAIL" if "RESULT: FAIL" in t else "?")
    fl = [l.strip()[len("FLICKER: "):] for l in t.splitlines() if l.strip().startswith("FLICKER:")]
    return counts, (fl[-1].split(".")[0] + (" (" + fl[-1].split("(")[-1] if "(" in fl[-1] else "") if fl else "?")


def main() -> int:
    L = ["# C1s and the fixes, both noises", ""]
    for noise in ("old", "cal"):
        L += [f"## noise {noise}", "",
              "| version | clean boxes vs C1s | clean found (vs today 168.08) | seeds vs today (PASS of 6; found change min..max) | boxes off a barrel, worst seed | steady | flickering | blinking strays (bright / dim) | shown strays blinking | count gate | flicker clause |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for n in NAMES:
            d = vdir(n, noise)
            if not (d / "judge_vs_today.json").exists():
                continue
            j = json.loads((d / "judge_vs_today.json").read_text())
            seeds = j["noise"]
            ok = sum(1 for s in seeds if s["verdict"] == "PASS")
            dd = [s["d_found"] for s in seeds]
            ex = max(s["extra"] for s in seeds)
            f = json.loads((d / "flicker.json").read_text()) if (d / "flicker.json").exists() else None
            if f:
                fr = [r for r in f["snapshot"]["frames"] if fk.is_gated(r["stem"])]
                s = fk.summarize(fr)
                split = {k: fk.summarize([r for r in fr if SCENES[r["stem"]]["scene"] == k])["strays_blinking"] for k in ("bright", "dim")}
                fl = f"{s['steady']} | {s['flickering']} of {s['ever_found']} ({100 * s['share']:.1f} %) | {s['strays_blinking']} ({split['bright']} / {split['dim']}) | {s['shown_strays_blinking']}"
            else:
                fl = "- | - | - | -"
            same = "-" if n == "C1s" else boxes_same(n, noise)
            L.append(f"| {n} | {same} | {j['clean']['found']} ({j['clean']['verdict']}) | {ok} ({min(dd):+.2f} .. {max(dd):+.2f}) | {ex} | {fl} | {' | '.join(gate_line(n, noise))} |")
        L.append("")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
