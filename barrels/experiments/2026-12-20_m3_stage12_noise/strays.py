#!/usr/bin/env python3
"""The stray boxes that come and go of a flicker replay kept by ``measure.py``, split bright / dim and by the step that
drew them (the census of 2026-12-10_c1s_strays, read from ``_runs.json``; no detector run).

    python strays.py No-correction [MORE ...] --noise cal --cache DIR

A stray box is followed over the 11 runs as ``flicker.stray_runs`` does (same color, one on the other). It is "stage
12's" when stage 12 drew it in at least one run (alone or with another step).
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

from barrels import counting as ct  # noqa: E402

SCENES = json.loads((ROOT / "results" / "2026-12-09_noise_calib" / "scenes.json").read_text())
STEPS = ("stage 12 (alone or with another step)", "stage 11 (contrast, frame edge)", "stages 1-10", "body proposer")


class _B:
    def __init__(self, color, bb):
        self.color, self.bbox = color, tuple(bb)


def step_of(sources: set) -> str:
    if "stage12" in sources:
        return STEPS[0]
    if sources & {"contrast", "contrast_edge"}:
        return STEPS[1]
    if "body" in sources and not any(s.startswith("det") for s in sources):
        return STEPS[3]
    return STEPS[2]


def groups(rec: dict) -> list:
    """Per distinct stray box of a frame: (first box, runs, sources)."""
    out: list = []
    for i, r in enumerate(rec["runs"]):
        for c, bb, src, st in r["boxes"]:
            if st != "N":
                continue
            b = _B(c, bb)
            for g in out:
                if g[0].color == b.color and ct.is_on(g[0], b):
                    g[1].add(i)
                    g[2].add(src)
                    break
            else:
                out.append([b, {i}, {src}])
    return out


def census(frames: dict) -> dict:
    by, place, where = Counter(), Counter(), []
    for stem, rec in frames.items():
        for b, runs, srcs in groups(rec):
            if len(runs) < rec["n"]:
                k = (step_of(srcs), SCENES[stem]["scene"])
                by[k] += 1
                place[(ct.place_of(stem), k[0] == STEPS[0])] += 1
                where.append((stem, k[0], k[1], b.color, list(b.bbox), sorted(runs)))
    return {"by": by, "place": place, "where": where}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--cache", required=True)
    ap.add_argument("--list", action="store_true", help="also every stray box of stage 12")
    ap.add_argument("--json", default=None, help="also write (or add to) this file: per version, per step, [bright, dim]")
    a = ap.parse_args()
    C = {n: census(json.loads((Path(a.cache) / f"{n}_{a.noise}_flicker" / "_runs.json").read_text())["frames"]) for n in a.names}
    if a.json:
        p = Path(a.json)
        old = json.loads(p.read_text()) if p.exists() else {}
        for n in a.names:
            old[n] = {"by": {s: [C[n]["by"][(s, "bright")], C[n]["by"][(s, "dim")]] for s in STEPS}}
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(old, indent=1))
    L = [f"# Stray boxes that come and go, by the step that drew them (bright / dim), noise {a.noise}, the gated train frames, 11 runs each", "",
         "| step | " + " | ".join(a.names) + " |", "|---|" + "---|" * len(a.names)]
    for s in STEPS:
        L.append(f"| {s} | " + " | ".join(f"{C[n]['by'][(s, 'bright')] + C[n]['by'][(s, 'dim')]} ({C[n]['by'][(s, 'bright')]} / {C[n]['by'][(s, 'dim')]})" for n in a.names) + " |")
    tot = {n: (sum(v for (s, k), v in C[n]["by"].items() if k == "bright"), sum(v for (s, k), v in C[n]["by"].items() if k == "dim")) for n in a.names}
    L.append("| all | " + " | ".join(f"{sum(tot[n])} ({tot[n][0]} / {tot[n][1]})" for n in a.names) + " |")
    L += ["", "By place: all (of them stage 12's):", "", "| place | " + " | ".join(a.names) + " |", "|---|" + "---|" * len(a.names)]
    for p in sorted({p for n in a.names for (p, _) in C[n]["place"]}):
        L.append(f"| {p} | " + " | ".join(f"{C[n]['place'][(p, True)] + C[n]['place'][(p, False)]} ({C[n]['place'][(p, True)]})" for n in a.names) + " |")
    if a.list:
        for n in a.names:
            L += ["", f"## {n}: every stray box of stage 12 that comes and goes", "", "| frame | scene | color | first box | runs |", "|---|---|---|---|---|"]
            L += [f"| {s.replace('4A8B_', '')} | {k} | {c} | {bb} | {runs} |" for s, st, k, c, bb, runs in sorted(C[n]["where"]) if st == STEPS[0]]
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
