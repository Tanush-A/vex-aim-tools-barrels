#!/usr/bin/env python3
"""R4 Part 1: the structure numbers of every new box ``collect.py`` listed, one line per box.

    python table.py P_clean [--base today] [--seeds 0] [--states found,off,nothing,second,wrong_color]
MEASURING ONLY."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "results" / "2026-12-09_r4_half"


def f(v, n=2):
    return "  - " if v is None else f"{v:4.{n}f}"


def b(v):
    return "Y" if v else "."


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tag")
    ap.add_argument("--base", default="today")
    ap.add_argument("--seeds", default="0")
    ap.add_argument("--states", default="found,off,nothing,second,wrong_color")
    a = ap.parse_args()
    J = json.loads((OUT / f"collect_{a.tag}.json").read_text())
    seeds = {int(s) for s in a.seeds.split(",")}
    states = a.states.split(",")
    rows = [r for r in J["rows"] if r["base"] == a.base and r["seed"] in seeds and r["state"] in states]
    rows.sort(key=lambda r: (states.index(r["state"]), r["stem"], r["seed"], r["box"]["bbox"][0]))
    print("stem                       s state   rule         |  sh s_all s_pas | runW rn main lo hi | fail: out found unrd  up  low  nei weak | L fr nr body blw | R fr nr body blw |"
          " off L    R    A    B | box wrel edgL edgR oLb  oRb  fill | fix up  low  str | d    orng")
    for r in rows:
        c, x = r["cand"], r["box"]
        s = f"{r['stem'][5:][:26]:26s} {r['seed']} {r['state'][:7]:7s} {(x.get('rule') or '-')[:12]:12s} |"
        if not c or "n_runs" not in c:
            print(s + "  (no stage 11 candidate)")
            continue
        off = c.get("off") or {}
        s += (f" {c['share']:.2f} {c['s_all']:.2f} {c['s_pass']:.2f} | {c['run_w']:.2f} {c['n_runs2']:2d} {c['main_share']:.2f}  {b(c['at_lo'])}  {b(c['at_hi'])} |"
              f"      {c['fail_out']:.2f} {c['fail_found']:.2f} {c['fail_unread']:.2f} {c['fail_up_only']:.2f} {c['fail_low_only']:.2f} {c['fail_neither']:.2f} {c['fail_weak']:.2f} |"
              f"    {b(c['L_frame'])}  {b(c['L_nearer'])} {f(c['L_body'])} {f(c['L_below'])} |    {b(c['R_frame'])}  {b(c['R_nearer'])} {f(c['R_body'])} {f(c['R_below'])} |"
              f"  {f(off.get('left'))} {f(off.get('right'))} {f(off.get('above'))} {f(off.get('below'))} |"
              f"     {f(x.get('w_rel'))} {f(x.get('edge_L'))} {f(x.get('edge_R'))} {f(x.get('out_L_body'))} {f(x.get('out_R_body'))} {f(x.get('fill'))} |"
              f"   {c['body_up']:.2f} {c['body_low']:.2f} {c['stripe_fix']:.2f} | {f(c.get('d'))} {f(c.get('orange_part'))}")
        print(s)
    ch = [c for c in J["changes"] if c["base"] == a.base and c["seed"] in seeds and c["before"] == "found"]
    print(f"\nlost ({len(ch)}):")
    for c in ch:
        print(f"   {c['stem'][5:]:30s} seed {c['seed']} gt {c['gt']} {c['gt_box']} {c['before']} -> {c['after']}")
    gone = [r for r in J["rows"] if r["base"] == a.base and r["seed"] in seeds and r["state"].startswith("GONE")]
    print(f"boxes of the base that are gone ({len(gone)}):")
    for r in gone:
        print(f"   {r['stem'][5:]:30s} seed {r['seed']} {r['state']} {r['box']['bbox']} {r['box']['src']} {','.join(r['box']['flags'])}")


if __name__ == "__main__":
    main()
