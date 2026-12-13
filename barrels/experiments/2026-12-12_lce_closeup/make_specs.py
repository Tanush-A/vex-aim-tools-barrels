#!/usr/bin/env python3
"""Writes the version specs of this experiment into experiments/versions/specs/ (L-e and L-c, 2026-12-12).

Every spec is built from the registered specs of C1s, N10S1 and R1P, so a piece is spelled exactly as it was judged.
Run again after changing this file; a spec that is already there is overwritten with the same text.

    python experiments/2026-12-12_lce_closeup/make_specs.py [--part2]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPECS = HERE.parent / "versions" / "specs"
FROM = HERE.name


def spec(name: str) -> dict:
    return json.loads((SPECS / f"{name}.json").read_text())["spec"]


def put(name: str, note: str, sp: dict) -> None:
    (SPECS / f"{name}.json").write_text(json.dumps({"note": note, "from": FROM, "spec": sp}, indent=1) + "\n")
    print(f"{name:10s} {json.dumps(sp, separators=(',', ':'))}")


def part1() -> None:
    c1s, n10, r1p = spec("C1s"), spec("N10S1"), spec("R1P")
    body, cut = c1s["body"], c1s["cutout"]
    still = {"avg": c1s["avg"], "x_mask": c1s["x_mask"]}
    two = {**c1s["det"], "x_closeup_two": n10["det"]["x_closeup_two"]}
    put("N10S1_C", "L-e: N10S1 + C1's two pieces: the body-against-table proposer and the stripe boundary between touching barrels (2026-12-12)",
        {**n10, "body": body, "cutout": cut})
    put("N10S1_Cs", "L-e: N10S1_C + the still camera: median of the last 3 frames and sticky pixels (2026-12-12)",
        {**n10, "body": body, "cutout": cut, **still})
    put("C1s_Y", "L-e: C1s + N10S1's close-up yield (a close-up box gives way when stage 11 paints a stripe of the other color inside it) (2026-12-12)",
        {**c1s, "yield": n10["yield"]})
    put("C1s_T", "L-e: C1s + N10S1's two-color close-up (x_closeup_two 0.4) (2026-12-12)", {**c1s, "det": two})
    put("C1s_YT", "L-e: C1s + N10S1's two close-up rules: close-up yield and the two-color close-up (2026-12-12)",
        {**c1s, "det": two, "yield": n10["yield"]})
    put("C1s_P", "L-e: C1s + the wider colors in barrel-sized patches (R1P's patches), no image correction (2026-12-12)",
        {**c1s, "sized": r1p["sized"]})


if __name__ == "__main__":
    part1()
    if "--part2" in sys.argv:
        import make_specs2
        make_specs2.part2(spec, put, extra=("N10S1_Cs",))      # the finalist of stage 1 (ENTRY.md), with the one-sided rule folded in
