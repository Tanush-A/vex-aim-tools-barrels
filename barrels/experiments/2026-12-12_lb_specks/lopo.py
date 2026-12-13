#!/usr/bin/env python3
"""Step 1: is the choice among the candidate rules stable when a place is left out? (reads whatif.py's output; runs
no detector). The candidates' numbers come from the barrel's geometry and the detector's own numbers, so nothing is
fitted; but ONE rule is picked among them on train frames, and that pick is a choice. For each place left out, the
pick is made again on the other places by the fixed criterion, and then read on the place left out.

    python lopo.py C1s [--noise cal] [--tag _scan] [--md]

Criterion (PREREG.md): among the rules that lose at most ``--lose`` (default 5 %) of the distinct barrels only stage 12
finds, the one that removes the most of stage 12's stray boxes that come and go; a tie goes to the rule earlier in
``candidates.json``. Barrels: per labelled barrel, found by a stage 12 box in at least one of the 11 runs. Strays:
grouped over the runs as ``flicker.stray_runs`` does, counted when not in every run.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
from barrels import counting as ct, flicker as fk  # noqa: E402

R = ROOT / "results" / "2026-12-12_lb_specks"


class _B:
    def __init__(self, color, bb):
        self.color, self.bbox = color, tuple(bb)


def per_place(recs: dict, rule: str) -> dict:
    """place -> (set of barrels (stem, label index), number of stray boxes that come and go)."""
    out: dict = {}
    for stem, rec in recs.items():
        p = out.setdefault(ct.place_of(stem), [set(), 0])
        runs = rec["rules"][rule]["runs"]
        for r in runs:
            for c, bb, st, gi in (r["added"] if r else []):
                if st in "FO":
                    p[0].add((stem, gi))
        g = fk.stray_runs([[_B(c, bb) for c, bb, st, gi in (r["added"] if r else []) if st == "N"] for r in runs])
        p[1] += sum(1 for n in g if n < rec["n"])
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--tag", default="_scan")
    ap.add_argument("--lose", type=float, default=0.05)
    ap.add_argument("--md", action="store_true")
    a = ap.parse_args()
    J = json.loads((R / f"whatif_{a.noise}" / f"{a.name}{a.tag}.json").read_text())
    recs, rules = J["frames"], list(J["rules"])
    P = {rule: per_place(recs, rule) for rule in rules}
    places = sorted(P["none"])

    def score(rule, keep_places):
        base = set().union(*(P["none"][p][0] for p in keep_places)) if keep_places else set()
        kept = set().union(*(P[rule].get(p, [set(), 0])[0] for p in keep_places)) & base if keep_places else set()
        strays0 = sum(P["none"][p][1] for p in keep_places)
        strays = sum(P[rule].get(p, [set(), 0])[1] for p in keep_places)
        return len(kept), len(base), strays0 - strays, strays0

    def pick(keep_places):
        best = None
        for rule in rules:
            k, n, rem, s0 = score(rule, keep_places)
            if n and (n - k) > a.lose * n + 1e-9:
                continue
            if best is None or rem > best[1]:
                best = (rule, rem)
        return best[0]

    L = [f"# The pick among the candidate rules with one place left out, {a.name}, noise {a.noise}", "",
         f"Criterion: loses at most {100 * a.lose:.0f} % of the distinct barrels only stage 12 finds; then the most stray boxes that come and go removed.", "",
         "| place left out | pick on the other places | there: barrels kept | there: strays removed | on the place left out: barrels kept | strays removed |", "|---|---|---:|---:|---:|---:|"]
    k, n, rem, s0 = score(pick(places), places)
    L.append(f"| none (all places) | {pick(places)} | {k} of {n} | {rem} of {s0} | | |")
    for out in places:
        rest = [p for p in places if p != out]
        r = pick(rest)
        k, n, rem, s0 = score(r, rest)
        k2, n2, rem2, s2 = score(r, [out])
        L.append(f"| {out} | {r} | {k} of {n} | {rem} of {s0} | {k2} of {n2} | {rem2} of {s2} |")
    L += ["", "Every rule on all places (barrels kept of the version's; stray boxes that come and go removed):", "", "| rule | barrels kept | strays removed | by place: barrels kept / strays removed |", "|---|---:|---:|---|"]
    for rule in rules:
        k, n, rem, s0 = score(rule, places)
        by = "; ".join(f"{p} {score(rule, [p])[0]} of {score(rule, [p])[1]} / {score(rule, [p])[2]} of {score(rule, [p])[3]}" for p in places)
        L.append(f"| {rule} `{json.dumps(J['rules'][rule])}` | {k} of {n} | {rem} of {s0} | {by} |")
    print("\n".join(L))
    if a.md:
        (R / f"whatif_{a.noise}" / f"{a.name}{a.tag}_lopo.md").write_text("\n".join(L) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
