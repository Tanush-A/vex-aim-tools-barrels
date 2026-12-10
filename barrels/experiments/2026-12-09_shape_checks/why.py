#!/usr/bin/env python3
"""Looking only (after the census, no verdict): the barrels each rule removes, with the numbers that removed them, and
the reasons split by rule part. Reads results/2026-12-09_shape_checks/census.jsonl.

    python why.py
"""
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import analyze as A  # noqa: E402


def f(v):
    return "-" if v is None else f"{v:.2f}"


def main():
    print("# What each rule removes, box by box (looking only; made by why.py from census.jsonl)\n\n```text")
    rows = A.load()
    gts = [r for r in rows if r["kind"] == "gt" and r["m"] and not r["dim1"]]
    for c in A.CHECKS:
        print(f"\n== {c}: reasons on labelled barrels in scope, by group")
        for grp, sel in (("half-hidden", lambda r: r["occl"] == "half-hidden"), ("in a row", lambda r: r["row"]),
                         ("alone", lambda r: r["occl"] == "alone"), ("cut", lambda r: r["occl"] == "cut")):
            print(f"  {grp}:", dict(Counter(w for r in gts if sel(r) for w in r["why"][c])))
    print("\n== half-hidden barrels s2 removes")
    for r in gts:
        if r["occl"] == "half-hidden" and r["why"]["s2"]:
            m = r["m"]
            print(r["stem"][5:], r["bbox"], r["light"], f"W {m['W']:.0f}", "L", f(m["s_left"]), f(m["dec_left"]), "R", f(m["s_right"]), f(m["dec_right"]),
                  "base", f(m["s_base"]), f(m["dec_base"]), "su/sl", f(m["s_su"]), f(m["s_sl"]), "today", r["state_today"])
    print("\n== barrels in a row s3 removes")
    for r in gts:
        if r["row"] and r["why"]["s3"]:
            m = r["m"]
            print(r["stem"][5:], r["bbox"], r["light"], r["occl"], r["why"]["s3"], "layout", f(r["layout"]), "su/sl", f(m["s_su"]), f(m["s_sl"]),
                  "hw", f(m.get("hw")), "agree", f(m.get("agree")), "reach", f(m.get("reach_L")), f(m.get("reach_R")),
                  "above", f(m.get("above_L")), f(m.get("above_R")), "sides", f(m["s_left"]), f(m["s_right"]), "top m", f(m["m_top"]))
    print("\n== half-pass boxes (clean, in scope): every box with its decisions")
    for r in rows:
        if r["kind"] == "half" and r["seed"] == 0 and not r["dim1"] and r["m"]:
            print(r["base"], r["stem"][5:], r["bbox"], r["state"], r.get("trap"), "m2", f(r["m"]["m2"]), "layout", f(r["layout"]),
                  "soft", f(r["soft"]), {c: r["why"][c] for c in A.CHECKS})
    print("\n== patch boxes (clean, in scope)")
    for r in rows:
        if r["kind"] == "patch" and r["seed"] == 0 and not r["dim1"] and r["m"]:
            print(r["stem"][5:], r["bbox"], r["state"], r.get("source"), "m2", f(r["m"]["m2"]), "layout", f(r["layout"]), {c: r["why"][c] for c in A.CHECKS})
    print("```")


if __name__ == "__main__":
    main()
