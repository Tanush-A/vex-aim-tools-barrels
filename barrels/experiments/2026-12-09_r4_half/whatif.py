#!/usr/bin/env python3
"""R4 Part 1b: what would each structure check keep and drop? Counting on the boxes ``collect_half.py`` listed for the
half pass with no check (H0). NOT a judged run: a refused candidate is simply taken out of the list (in a real run its
paint is also gone, which can change a neighbour's box).

    python whatif.py [H0] [--list] [--widths] [--p24] [--lost part,run] [--part 0.7] [--run 1.0] [--reason 0.7] [--body 0.1] [--wmax 1.0]

The checks (numbers as ``contrast.half_checks`` reads them):
  part    the run is narrower than --part barrel widths (a stripe seen in part)
  run     the longest unbroken run holds at least --run of the window's passing columns
  wmax    the run is at most --wmax barrel widths wide
  body    a body band holds at least --body of the color step's own body color
  reason  a run narrower than --reason barrel widths has a reason at one end (frame, found box, unreadable)
``kinds.json`` (written by hand after looking at the pictures) names the things the false boxes are on."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "results" / "2026-12-09_r4_half"
BAD = ("nothing", "second", "wrong_color")
COMBOS = [(), ("part",), ("run",), ("wmax",), ("body",), ("reason",), ("part", "run"), ("part", "body"), ("part", "reason"), ("part", "run", "body"),
          ("wmax", "run"), ("wmax", "body"), ("run", "body"), ("wmax", "run", "body"), ("wmax", "run", "body", "reason")]


def kinds():
    p = HERE / "kinds.json"
    return json.loads(p.read_text())["kinds"] if p.exists() else []


def kind_of(r, K) -> str:
    if r["state"] in ("found", "off"):
        return r["state"]
    cx = (r["bbox"][0] + r["bbox"][2]) / 2
    for sub, lo, hi, kind in K:
        if sub in r["stem"] and lo <= cx < hi:
            return kind
    if r["empty"]:
        return "empty_clean" if r["clean"] else "empty_cluttered"
    return r["state"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("suffix", nargs="?", default="H0")
    ap.add_argument("--list", action="store_true", help="every false box, grouped by frame and place")
    ap.add_argument("--widths", action="store_true", help="the run widths of the found boxes and of the false ones")
    ap.add_argument("--p24", action="store_true", help="the barrels x_pass_mean gained on the clean frames: does the half pass add them?")
    ap.add_argument("--lost", default=None, help="name the found boxes this combination of checks drops")
    ap.add_argument("--part", type=float, default=0.7)
    ap.add_argument("--run", type=float, default=1.0)
    ap.add_argument("--wmax", type=float, default=1.0)
    ap.add_argument("--body", type=float, default=0.1)
    ap.add_argument("--reason", type=float, default=0.7)
    a = ap.parse_args()
    J = json.loads((OUT / f"half_{a.suffix}.json").read_text())
    K = kinds()
    rows = [r for r in J["rows"] if r["cand"] is not None]
    print(f"half boxes with no candidate: {len(J['rows']) - len(rows)}; frames not add-only: {len(J['not_add_only'])}")
    checks = {
        "part": lambda n: n["width"] < a.part,
        "run": lambda n: n["main"] >= a.run - 1e-9,
        "wmax": lambda n: n["width"] <= a.wmax,
        "body": lambda n: max(n["body_up"], n["body_low"]) >= a.body,
        "reason": lambda n: n["width"] >= a.reason or n["left"] or n["right"],
    }
    if a.list:
        for base in J["bases"]:
            groups = defaultdict(list)
            for r in rows:
                if r["base"] == base and r["state"] in BAD:
                    groups[(r["stem"], round((r["bbox"][0] + r["bbox"][2]) / 50))].append(r)
            print(f"\n== {base}: false boxes of the half pass, no check ({sum(len(v) for v in groups.values())} boxes at {len(groups)} places)")
            print("   frame                          kind             seeds    box                   | main      width     body_up   body_low  L R | fails")
            for (stem, _), rs in sorted(groups.items()):
                n = [r["cand"]["run"] for r in rs]
                rng = lambda k: f"{min(v[k] for v in n):.2f}-{max(v[k] for v in n):.2f}"   # noqa: E731
                fails = Counter(c for v in n for c, ok in checks.items() if not ok(v))
                print(f"   {stem[5:]:30s} {kind_of(rs[0], K):16s} {''.join(str(r['seed']) for r in sorted(rs, key=lambda r: r['seed'])):8s} {str(rs[0]['bbox']):21s} | "
                      f"{rng('main')} {rng('width')} {rng('body_up')} {rng('body_low')} {sum(v['left'] for v in n)} {sum(v['right'] for v in n)} | "
                      + ", ".join(f"{c} {k}/{len(rs)}" for c, k in fails.items()))
        return
    if a.widths:
        for base in J["bases"]:
            br = [r for r in rows if r["base"] == base]
            print(f"\n== {base}: run widths, in barrel widths")
            for name, sel in (("found, clean", lambda r: r["state"] == "found" and r["seed"] == 0), ("found, noise", lambda r: r["state"] == "found" and r["seed"] != 0),
                              ("off, all", lambda r: r["state"] == "off")):
                print(f"   {name:13s}: " + " ".join(f"{v:.2f}" for v in sorted(r["cand"]["run"]["width"] for r in br if sel(r))))
            by = defaultdict(list)
            for r in br:
                if r["state"] in BAD:
                    by[kind_of(r, K) + " " + r["stem"][5:]].append(r["cand"]["run"]["width"])
            for k, v in sorted(by.items()):
                print(f"   false {k:46s}: " + " ".join(f"{x:.2f}" for x in sorted(v)))
        return
    if a.p24:
        P = json.loads((OUT / "collect_P_clean.json").read_text())
        for base in P["bases"]:
            if base not in J["bases"]:
                continue
            print(f"\n== {base}: the barrels x_pass_mean gained on the clean frames, and the half pass")
            for p in sorted((r for r in P["rows"] if r["base"] == base and r["seed"] == 0 and r["state"] == "found"), key=lambda r: r["stem"]):
                cx = (p["box"]["bbox"][0] + p["box"]["bbox"][2]) / 2
                h = [r for r in rows if r["base"] == base and r["seed"] == 0 and r["stem"] == p["stem"] and r["state"] == "found"
                     and abs((r["bbox"][0] + r["bbox"][2]) / 2 - cx) < 15]
                c = p["cand"]
                why = "the half pass adds it" if h else ("not a half candidate: stage 11's own strength is above the floor; it came from the re-ranking" if c and not c["half"]
                                                         else "no stage 11 candidate (a later stage drew it)" if not c else "NOT added")
                n = h[0]["cand"]["run"] if h else None
                print(f"   {p['stem'][5:]:30s} {str(p['box']['bbox']):21s} " + (f"s_all {c['s_all']:.2f} share {c['share']:.2f} " if c else " " * 25)
                      + (f"width {n['width']:.2f} main {n['main']:.2f} body {n['body_up']:.2f}/{n['body_low']:.2f} L{int(n['left'])} R{int(n['right'])} " if n else "")
                      + "| " + why + ("" if not n else " | dropped by: " + (",".join(k for k, ok in checks.items() if not ok(n)) or "-")))
        return
    if a.lost is not None:
        combo = [c for c in a.lost.split(",") if c]
        for base in J["bases"]:
            print(f"\n== {base}: found boxes (clean frames) that [{' + '.join(combo)}] drops")
            for r in sorted(rows, key=lambda r: r["stem"]):
                if r["base"] == base and r["seed"] == 0 and r["state"] == "found":
                    bad = [c for c in combo if not checks[c](r["cand"]["run"])]
                    if bad:
                        n = r["cand"]["run"]
                        print(f"   {r['stem'][5:]:30s} {str(r['bbox']):21s} main {n['main']:.2f} width {n['width']:.2f} body {n['body_up']:.2f}/{n['body_low']:.2f} "
                              f"L{int(n['left'])} R{int(n['right'])}  fails {','.join(bad)}")
        return
    for base in J["bases"]:
        br = [r for r in rows if r["base"] == base]
        allk = sorted({kind_of(r, K) for r in br} - {"found", "off"})
        print(f"\n== {base} (part < {a.part}, run >= {a.run}, width <= {a.wmax}, body >= {a.body}, reason below {a.reason} W)")
        print(f"   {'checks':30s} | clean: found   off  | " + " ".join(f"{k[:12]:>12s}" for k in allk) + " || noise seeds 1-6, sums: found  off | " + " ".join(f"{k[:12]:>12s}" for k in allk))
        for combo in COMBOS:
            keep = [r for r in br if all(checks[c](r["cand"]["run"]) for c in combo)]
            cells = []
            for part in (lambda r: r["seed"] == 0, lambda r: r["seed"] != 0):
                kc = Counter(kind_of(r, K) for r in keep if part(r))
                tc = Counter(kind_of(r, K) for r in br if part(r))
                cells.append(f"{kc['found']:3d}/{tc['found']:<3d} {kc['off']:2d}/{tc['off']:<2d} | " + " ".join(f"{str(kc[k]) + '/' + str(tc[k]):>12s}" for k in allk))
            print(f"   {' + '.join(combo) or 'none':30s} |    {cells[0]} ||                    {cells[1]}")


if __name__ == "__main__":
    main()
