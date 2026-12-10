#!/usr/bin/env python3
"""Step 1 tables: where the blinking stray boxes of a version come from (reads census.py's output).

    python tables.py C1s [--base today] [--noise cal]  > results/2026-12-10_c1s_strays/census_<noise>/<name>.md
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
from barrels import counting as ct, flicker as fk  # noqa: E402

R = ROOT / "results" / "2026-12-10_c1s_strays"
SCENES = json.loads((ROOT / "results" / "2026-12-09_noise_calib" / "scenes.json").read_text())


def load(name, noise):
    return json.loads((R / f"census_{noise}" / f"{name}.json").read_text())["frames"]


def blinking(frames):
    """(stem, stray) for every stray that comes and goes."""
    return [(s, g) for s, r in frames.items() for g in r["strays"] if len(g["runs"]) < r["n"]]


def src_of(g) -> str:
    c = Counter(x[2] for x in g["boxes"])
    return "+".join(sorted(c)) if len(c) > 1 else next(iter(c))


def size(g) -> tuple[int, int]:
    x0, y0, x1, y1 = g["first"]
    return x1 - x0, y1 - y0


def also_in(stem, g, other) -> bool:
    """Does the other version have a stray (any, steady or not) of this color on this one in this frame?"""
    class B:                                                    # counting.is_on reads .bbox
        def __init__(self, bb):
            self.bbox = tuple(bb)
    return any(o["color"] == g["color"] and any(ct.is_on(B(g["first"]), B(bb)) for _, bb, _ in o["boxes"])
               for o in other[stem]["strays"])


def runs_kind(g, n) -> str:
    r = g["runs"]
    if r == list(range(min(r), n)):
        return "from run %d on" % min(r) if min(r) > 0 else "all"
    if max(r) < n - 1 and r == list(range(0, max(r) + 1)):
        return "runs 0-%d only" % max(r)
    return "scattered"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--base", default="today")
    ap.add_argument("--noise", default="cal")
    a = ap.parse_args()
    v, b = load(a.name, a.noise), load(a.base, a.noise)
    bv, bb = blinking(v), blinking(b)
    L = [f"# Blinking stray boxes, {a.name} against {a.base}, noise {a.noise} (gated train frames, 11 runs each)", "",
         f"{a.name}: {len(bv)}; {a.base}: {len(bb)}.", ""]
    for title, rows, other in ((a.name, bv, b), (a.base, bb, v)):
        L += [f"## {title}: by scene kind and source", "", "| scene | source | count | also a stray of the other version there |", "|---|---|---:|---:|"]
        c = Counter((SCENES[s]["scene"], src_of(g)) for s, g in rows)
        oth = Counter((SCENES[s]["scene"], src_of(g)) for s, g in rows if also_in(s, g, other))
        for k in sorted(c):
            L.append(f"| {k[0]} | {k[1]} | {c[k]} | {oth[k]} |")
        L += ["", "| place | bright | dim |", "|---|---:|---:|"]
        pl = Counter((ct.place_of(s), SCENES[s]["scene"]) for s, _ in rows)
        for p in sorted({p for p, _ in pl}):
            L.append(f"| {p} | {pl[(p, 'bright')]} | {pl[(p, 'dim')]} |")
        L += ["", "| runs pattern | count |", "|---|---:|"]
        for k, n in Counter(runs_kind(g, 11) for _, g in rows).most_common():
            L.append(f"| {k} | {n} |")
        L.append("")
    L += [f"## Every blinking stray of {a.name}", "",
          "| frame | scene | color | box (first) | w x h | runs | source per run | stray of " + a.base + " here |", "|---|---|---|---|---|---|---|---|"]
    for s, g in sorted(bv, key=lambda t: (SCENES[t[0]]["scene"], t[0])):
        w, h = size(g)
        L.append(f"| {s} | {SCENES[s]['scene']} | {g['color']} | {g['first']} | {w} x {h} | {g['runs']} | "
                 f"{','.join(x[2] for x in g['boxes'])} | {'yes' if also_in(s, g, b) else 'no'} |")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
