#!/usr/bin/env python3
"""Where a version's stray boxes that come and go are, by place and by frame, beside its base's (reads the stored
flicker runs; runs no detector). The flicker run keeps, per frame, the number of runs each distinct stray box is in.

    python strays_by_place.py C1s_shape C1s [--noise cal] [--md]
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import compare as CP  # noqa: E402

from barrels import counting as ct, flicker as fk  # noqa: E402


def frames(name: str, noise: str) -> dict:
    if name == "today":
        fr = fk.load_baseline((CP.NC / "baseline_cal" / "flicker.json") if noise == "cal" else fk.FLICKER_PATH)["frames"]
    else:
        fr = json.loads((CP.vdir(name, noise) / "flicker.json").read_text())["snapshot"]["frames"]
    return {r["stem"]: sum(1 for n in r["strays"] if n < r["runs"]) for r in fr if fk.is_gated(r["stem"])}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("base")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--md", action="store_true")
    a = ap.parse_args()
    v, b, t = frames(a.name, a.noise), frames(a.base, a.noise), frames("today", a.noise)
    L = [f"# Stray boxes that come and go, {a.name} beside {a.base} and today, noise {a.noise} (gated train frames, 11 runs each)", "",
         f"today {sum(t.values())}, {a.base} {sum(b.values())}, {a.name} {sum(v.values())}.", "",
         f"| place | today | {a.base} | {a.name} | frames where {a.name} has fewer | frames where it has more |", "|---|---:|---:|---:|---:|---:|"]
    pl = sorted({ct.place_of(s) for s in v})
    for p in pl:
        ss = [s for s in v if ct.place_of(s) == p]
        L.append(f"| {p} | {sum(t[s] for s in ss)} | {sum(b[s] for s in ss)} | {sum(v[s] for s in ss)} | {sum(1 for s in ss if v[s] < b[s])} | {sum(1 for s in ss if v[s] > b[s])} |")
    L += ["", f"Frames that differ ({a.base} -> {a.name}):", ""]
    for s in sorted(v):
        if v[s] != b[s]:
            L.append(f"- {s} ({ct.place_of(s)}): {b[s]} -> {v[s]}")
    print("\n".join(L))
    if a.md:
        (CP.R / f"strays_by_place_{a.name}_{a.noise}.md").write_text("\n".join(L) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
