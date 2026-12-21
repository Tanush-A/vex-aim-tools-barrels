#!/usr/bin/env python3
"""The one table of M3 (reads stored results; no detector run): each new version beside its base.

    python compare.py > results/2026-12-20_m3_stage12_noise/compare.md

Sources: the bases' full checks of 2026-12-13 (``results/2026-12-13_c2/versions_<noise>/``), the new versions' checks
(``results/2026-12-20_m3_stage12_noise/versions_<noise>/`` and ``clean_vs_base/``), and the split of the stray boxes by
step (``strays_<noise>.json``, written by ``strays.py --json`` from the replays ``measure.py`` kept).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import scope as SC  # noqa: E402

from barrels import flicker as fk  # noqa: E402

R = ROOT / "results"
MINE = R / "2026-12-20_m3_stage12_noise"
BASES = R / "2026-12-13_c2"
SCENES = json.loads((R / "2026-12-09_noise_calib" / "scenes.json").read_text())
NEW = {"No-correction": "No-correction+stage12-in-noise-units", "With-correction": "With-correction+stage12-in-noise-units"}
ALIAS = {"Current": "today", "No-correction": "C2", "With-correction": "N2"}
BLACK = "home_black"
S12 = "stage 12 (alone or with another step)"


def folder(name: str, noise: str) -> Path:
    return (BASES / f"versions_{noise}" / ALIAS[name]) if name in ALIAS else (MINE / f"versions_{noise}" / name)


def strays_of(flicker_json: Path) -> tuple[int, int] | None:
    if not flicker_json.exists():
        return None
    js = json.loads(flicker_json.read_text())
    fr = js["snapshot"]["frames"] if "snapshot" in js else js["frames"]
    b = {"bright": 0, "dim": 0}
    for r in fr:
        if fk.is_gated(r["stem"]):
            b[SCENES[r["stem"]]["scene"]] += sum(1 for x in r["strays"] if x < r["runs"])
    return b["bright"], b["dim"]


def gate_of(gate_md: Path) -> tuple[str, str]:
    if not gate_md.exists():
        return "not run", "not run"
    t = gate_md.read_text()
    m = re.search(r"^RESULT: (PASS|FAIL)", t, re.M)
    f = re.findall(r"FLICKER: (PASS|FAIL)[^\n]*", t)
    why = ""
    if f and f[-1] == "FAIL":
        w = re.search(r"FLICKER: FAIL\.?([^\n]*)", t)
        why = (" (" + w.group(1).strip()[:80] + ")") if w and w.group(1).strip() else ""
    return (m.group(1) if m else "?"), ((f[-1] + why) if f else "not checked")


def row(name: str, noise: str, s12: dict) -> str:
    d = folder(name, noise)
    j = json.loads((d / "judge_vs_today.json").read_text()) if (d / "judge_vs_today.json").exists() else None
    if name == "Current":                       # read from a base's run: the base side of its judge
        jb = json.loads((BASES / f"versions_{noise}" / "C2" / "judge_vs_today.json").read_text())
        found, scope = f"{jb['clean']['base_found']}", "172.5"
        black = f"{jb['clean']['places'][BLACK][0]:g} / " + " ".join(f"{r['places'][BLACK][0]:g}" for r in jb["noise"])
        copies, gate, flick = "", "", ""
        cl = " ".join(f"{r['base_cluttered_empty']:g}" for r in jb["noise"])
    elif j is None:
        return f"| {name} | {noise} | not judged (the stop bar was hit in the scan, below) | | | | | | | | |"
    else:
        n = SC.numbers(d / "boxes.json") if (d / "boxes.json").exists() else None
        found, scope = f"{j['clean']['found']}", (f"{n['scope']}" if n else "?")
        black = f"{j['clean']['places'][BLACK][1]:g} / " + " ".join(f"{r['places'][BLACK][1]:g}" for r in j["noise"])
        fails = [str(r["seed"]) for r in j["noise"] if r["verdict"] == "FAIL"]
        copies = f"{sum(1 for r in j['noise'] if r['verdict'] == 'PASS')} of {len(j['noise'])}" + (f" (FAIL: copy {', '.join(fails)})" if fails else "")
        gate, flick = gate_of(d / "gate.md")
        cl = " ".join(f"{r['cluttered_empty']:g}" for r in j["noise"])
    st = strays_of(d / "flicker.json")
    strays = f"{st[0] + st[1]} ({st[0]} / {st[1]})" if st else "not run"
    k = s12.get(name)
    mine = "0 (0 / 0)" if name == "Current" else (f"{k[0] + k[1]} ({k[0]} / {k[1]})" if k else "not split")
    return f"| {name} | {noise} | {found} | {scope} | {black} | {copies} | {gate} | {flick} | {strays} | {mine} | {cl} |"


def main() -> int:
    L = ["# M3, stage 12 in noise units: each new version beside its base", "",
         "Found = placements of 219 on the clean photos: every train frame (what `check.py` prints), then with brightness 1 left out (the headline). "
         "Black table = found of 26: the clean photo / the six noise copies. Strays = stray boxes that come and go on the gated train frames "
         "(11 runs each), bright / dim scenes; the margin under the camera-matched noise is 11 over Current's 36. Cluttered-empty = boxes on "
         "cluttered empty frames on each of the six noise copies (copy 4 is the fourth number).", ""]
    for noise, title in (("cal", "The camera-matched noise"), ("old", "The judge's noise")):
        sp = MINE / f"strays_{noise}.json"
        s12 = {k: v["by"].get(S12, [0, 0]) for k, v in json.loads(sp.read_text()).items()} if sp.exists() else {}
        names = ["Current"]
        for b, n in NEW.items():
            names += [b, n]
        L += [f"## {title}", "",
              "| version | noise | found, every frame | found, brightness 1 out | black table: clean / copies | noise copies PASS | count gate | flicker clause | "
              "strays that come and go (bright / dim) | of them stage 12's | cluttered-empty boxes per copy |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        L += [row(n, noise, s12) for n in names]
        L.append("")
    L += ["## Clean photos, each new version against its base (`check.py --clean`)", "",
          "| version | base | verdict | found | change | gained / lost | boxes off a barrel | on clean empty frames | on cluttered empty frames | black table |", "|---|---|---|---|---|---|---|---|---|---|"]
    for b, n in NEW.items():
        p = MINE / "clean_vs_base" / n / f"judge_vs_{b}.json"
        if not p.exists():
            L.append(f"| {n} | {b} | not judged (the stop) | | | | | | | |")
            continue
        c = json.loads(p.read_text())["clean"]
        L.append(f"| {n} | {b} | {c['verdict']} | {c['base_found']} -> {c['found']} | {c['d_found']:+.2f} | {c['gained']} / {c['lost']} | {c['base_extra']} -> {c['extra']} | "
                 f"{c['clean_empty']} | {c['base_cluttered_empty']} -> {c['cluttered_empty']} | {c['places'][BLACK][0]:g} -> {c['places'][BLACK][1]:g} |")
    L += whatif_lines()
    print("\n".join(L))
    return 0


def whatif_lines() -> list[str]:
    """The what-if scan (stage 12 alone again with each rule, from the stored masks; NOT a judged run), both bases."""
    L = ["", "## The what-if scan under the camera-matched noise (stage 12 alone with each rule; measuring, not a judged run)", "",
         "Kept = of the distinct barrels only stage 12 finds in the base's flicker replay, how many some run still finds. Strays = stray boxes that "
         "come and go in that replay (11 runs a frame). Black table and empty frames: counted per frame on the judge's noise copies "
         "(the clean photo / copies 1 to 6; raw box counts, not the judge's weighted ones). The bar of PREREG.md: at least 95 % kept; the "
         "black table on the judge's copies at least 95 % of the base's in sum and not lower on the clean photo; and at least a third of "
         "stage 12's strays removed. The column says which part fails.", "",
         "| base | rule | barrels kept | stage 12's strays (removed) | meets the bar | the version's strays (bright / dim) | found, flicker replay: clean / mean of 10 re-shots | "
         "black table, judge copies | boxes on empty frames, judge copies |", "|---|---|---|---|---|---|---|---|---|"]
    for base in NEW:
        pf, pj = MINE / "whatif_cal_flicker" / f"{base}.json", MINE / "whatif_cal_judge" / f"{base}.json"
        if not pf.exists():
            L.append(f"| {base} | not run | | | | | | | |")
            continue
        F = json.loads(pf.read_text())
        J = json.loads(pj.read_text())["summary"] if pj.exists() else {}
        none = F["summary"]["none"]
        for lab, s in F["summary"].items():
            nb, ns = len(none["barrel_keys"]), none["s12_stray_blinking"]
            kept = len(set(s["barrel_keys"]) & set(none["barrel_keys"]))
            rem = ns - s["s12_stray_blinking"]
            vb = s["version_blinking"]
            j, j0 = J.get(lab), J.get("none")
            why = []                                    # the bar of PREREG.md, both halves
            if kept < 0.95 * nb:
                why.append("barrels")
            if j and j0 and (j["black"][0] < j0["black"][0] or sum(j["black"]) < 0.95 * sum(j0["black"])):
                why.append("black table")
            if rem < ns / 3:
                why.append("strays")
            meets = "" if lab == "none" else ("yes" if not why else "no: " + ", ".join(why))
            black = f"{j['black'][0]} / {' '.join(str(v) for v in j['black'][1:])}" if j else "not run"
            empty = f"{j['empty'][0]} / {' '.join(str(v) for v in j['empty'][1:])}" if j else "not run"
            rule = json.dumps(F["rules"][lab].get("noise") or {})
            L.append(f"| {base} | {lab} `{rule}` | {kept} of {nb} | {s['s12_stray_blinking']} ({rem}) | {meets} | {vb['bright'] + vb['dim']} ({vb['bright']} / {vb['dim']}) | "
                     f"{s['found'][0]} / {sum(s['found'][1:]) / max(1, len(s['found']) - 1):.1f} | {black} | {empty} |")
    return L


if __name__ == "__main__":
    sys.exit(main())
