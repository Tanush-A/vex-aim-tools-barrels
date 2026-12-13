#!/usr/bin/env python3
"""Builds ``results/2026-12-12_lce_closeup/compare.md`` from the check results of this experiment. Reads files only.

One row per version and noise model: found on the clean photos, noise seeds that PASS against today, the count gate,
the flicker clause, boxes off a barrel, labelled close-up barrels found (in scope). Then each version against its
base, and which barrels the pieces gain together or apart (clean photos, per barrel and frame, brightness 1 out).

    python compare.py NAME:BASE [NAME:BASE ...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import closeups as cu  # noqa: E402

from barrels import conditions as cnd, counting as ct, flicker as fk, judge as jg  # noqa: E402

RES = ROOT / "results" / "2026-12-12_lce_closeup"
CALIB = ROOT / "results" / "2026-12-09_noise_calib"
STORED = {"old": (CALIB / "versions_old", ROOT / "results" / "versions"), "cal": (CALIB / "versions_cal",)}   # versions_old: the old noise with the flicker clause in the summary
NEW = {"old": RES / "versions_old", "cal": RES / "versions_cal"}
REF = ("today", "R1", "C1s", "N10S1")


def folder(name: str, noise: str) -> Path | None:
    for base in (NEW[noise], *STORED[noise]):
        if (base / name / "judge_vs_today.json").exists() or (name == "today" and (base / name).exists()):
            return base / name
    return None


def gate_line(d: Path) -> tuple[str, str]:
    p = d / "summary_vs_today.md"
    if not p.exists():
        return "?", "?"
    m = re.search(r"^exit code \d+: (.*)$", p.read_text(), re.M)
    if not m:
        return "?", "?"
    line = m.group(1)
    count = "PASS" if "RESULT: PASS" in line else "FAIL" if "RESULT: FAIL" in line else "?"
    f = re.search(r"FLICKER: (PASS|FAIL)[^(]*(\([^)]*\))?", line)
    flick = "not checked" if not f else f.group(1) + (" " + f.group(2) if f.group(2) and f.group(1) == "FAIL" else "")
    return count, flick


def row(name: str, noise: str, close: dict) -> str | None:
    d = folder(name, noise)
    if d is None or name == "today":
        return None
    j = json.loads((d / "judge_vs_today.json").read_text())
    c, seeds = j["clean"], j["noise"]
    v = [s["verdict"] for s in seeds]
    count, flick = gate_line(d)
    fl = json.loads((d / "flicker.json").read_text())["summary"]["in_scope"] if (d / "flicker.json").exists() else None
    stray = str(fl.get("strays_blinking", fl.get("stray_blinking", "?"))) if fl else "?"      # older stored runs used the second name
    share = f"{100 * fl['share']:.1f} %" if fl and "share" in fl else "?"
    ex = [s["extra"] for s in seeds]
    if not seeds:                               # stage 1 only (--clean): the pass rule on the clean photos, nothing else was run
        return (f"| {name} | {noise} | {c['found']} ({c['d_found']:+.2f}; {c['gained']} / {c['lost']}), {c['verdict']} | not run | not run | not run | not run | not run | "
                f"{c['extra']} | {c['clean_empty']} | {c['cluttered_empty']} | {close.get(name, '?')} |")
    return (f"| {name} | {noise} | {c['found']} ({c['d_found']:+.2f}; {c['gained']} / {c['lost']}), {c['verdict']} | {v.count('PASS')} PASS, {v.count('FAIL')} FAIL "
            f"({min(s['d_found'] for s in seeds):+.2f} to {max(s['d_found'] for s in seeds):+.2f}) | {count} | {flick} | {stray} | {share} | "
            f"{c['extra']} (seeds {min(ex)} to {max(ex)}) | {c['clean_empty']} | {c['cluttered_empty']} | {close.get(name, '?')} |")


def where(name: str) -> Path | None:
    """The results folder that holds a version's clean boxes (this experiment's first, then the stored ones)."""
    return next((b for b in (NEW["old"], NEW["cal"], *STORED["old"]) if (b / name / "boxes.json").exists()), None)


def box_changes(n: str, b: str) -> list[str]:
    """Every train frame on which two versions' boxes differ, with what was added and removed and what each box is."""
    if where(n) is None or where(b) is None:
        return []
    A, B = cu.stored(n, where(n)), cu.stored(b, where(b))
    stems = jg.train_frames()[cnd.ORDINARY]
    truth = jg.load_truth(stems)

    def side(mine, other, states) -> str:
        have = {(y.color, y.bbox) for y in other}
        return "; ".join(f"{'orange' if x.color == 1 else 'blue'} {list(x.bbox)} `{x.source}`: {st}" for x, st in zip(mine, states) if (x.color, x.bbox) not in have) or "none"
    L = []
    for s in sorted(stems):
        if [(x.color, x.bbox) for x in A[s]] == [(x.color, x.bbox) for x in B[s]]:
            continue
        gts = truth.gts[s]
        fa, fb = ct.classify_frame(s, A[s], gts, truth.clean[s]), ct.classify_frame(s, B[s], gts, truth.clean[s])
        kind = "barrels" if gts else ("clean empty" if truth.clean[s] else "cluttered empty")
        tag = "" if fk.is_gated(s) else " (brightness 1, out)"
        L.append(f"| {s[5:]}{tag} | {ct.place_of(s)} | {kind} | {side(A[s], B[s], fa.boxes)} | {side(B[s], A[s], fb.boxes)} | "
                 f"{sum(g == 'found' for g in fb.gt)} -> {sum(g == 'found' for g in fa.gt)} of {len(gts)} |")
    return L


def states(name: str) -> dict:
    """(stem, barrel index) -> state on the clean photo, in scope, from the version's boxes."""
    d = next((b / name for b in (NEW["old"], NEW["cal"], *STORED["old"]) if (b / name / "boxes.json").exists()), None)
    if d is None:
        return {}
    boxes = cu.stored(name, d.parent)
    stems = [s for s in jg.train_frames()[cnd.ORDINARY] if fk.is_gated(s)]
    truth = jg.load_truth(stems)
    out = {}
    for s in stems:
        for i, st in enumerate(ct.classify_frame(s, boxes[s], truth.gts[s], truth.clean[s]).gt):
            out[(s, i)] = st
    return out


def found(st: dict) -> set:
    return {k for k, v in st.items() if v == "found"}


def main() -> int:
    pairs = [a.split(":") for a in sys.argv[1:]]
    names = [n for n, _ in pairs]
    ST = {n: states(n) for n in dict.fromkeys(list(REF) + names)}
    rows_cu = {}
    for n in ST:
        if ST[n]:
            d = next(b for b in (NEW["old"], NEW["cal"], *STORED["old"]) if (b / n / "boxes.json").exists())
            sel = [r for r in cu.census([n], d) if r["in_scope"]]
            rows_cu[n] = f"{sum(r[n] == 'found' for r in sel)} of {len(sel)}"
    L = ["# L-e and L-c: every version of this experiment, both noise models", "",
         "Made by `experiments/2026-12-12_lce_closeup/compare.py` from the check results. Found is of 219 placements on the clean photos",
         "(change against today; barrels gained / lost). Seeds: six noise seeds against today. Stray boxes and the flickering share:",
         "flicker on still frames, brightness 1 left out. Close-up barrels: of the labelled close-ups in scope (35 on 35 frames, 15 placements).",
         "The rows of today's bases (R1, C1s, N10S1) are the stored results.", "",
         "**Stage 1 only for every version of this experiment.** \"not run\" = the six noise seeds, the count gate and the flicker clause were",
         "not run, and nothing was run under the camera-matched noise (`cal`). The reason is compute, not a result: the coordinator's staged",
         "protocol of 2026-12-13 (PREREG.md, Amendments 1 and 3). The full check goes to two combined finalists across the block.", "",
         "| version | noise | found, clean | seeds vs today | count gate | flicker clause | stray boxes that come and go | flickering share | boxes off a barrel, clean | boxes on clean empty | boxes on cluttered empty | close-up barrels found |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for noise in ("old", "cal"):
        for n in list(REF[1:]) + names:
            r = row(n, noise, rows_cu)
            if r:
                L.append(r)
    L += ["", "## Against the base", "", "| version | base | noise | clean | seeds |", "|---|---|---|---|---|"]
    for n, b in pairs:
        for noise in ("old", "cal"):
            p = NEW[noise] / n / f"judge_vs_{b}.json"
            if not p.exists():
                continue
            j = json.loads(p.read_text())
            c, v = j["clean"], [s["verdict"] for s in j["noise"]]
            d = [s["d_found"] for s in j["noise"]]
            L.append(f"| {n} | {b} | {noise} | {c['verdict']} {c['d_found']:+.2f} ({c['gained']} / {c['lost']}); boxes off a barrel {c['base_extra']} -> {c['extra']} | "
                     + (f"{v.count('PASS')} PASS, {v.count('NO CLEAR DIFFERENCE')} no clear difference, {v.count('FAIL')} FAIL ({min(d):+.2f} to {max(d):+.2f}) |" if d else "not run |"))
    L += ["", "## Which barrels (clean photos, in scope, per barrel and frame; found = the strict rule)", ""]

    def line(what: str, a: set, b: set) -> str:
        return f"- {what}: {len(a)} gained, {len(b)} lost."
    for n, b in pairs:
        if ST.get(n) and ST.get(b):
            g, lo = found(ST[n]) - found(ST[b]), found(ST[b]) - found(ST[n])
            L.append(line(f"`{n}` against `{b}`", g, lo) + (" Gained: " + ", ".join(sorted({s[5:] for s, _ in g})) + "." if 0 < len(g) <= 12 else "")
                     + (" Lost: " + ", ".join(sorted({s[5:] for s, _ in lo})) + "." if 0 < len(lo) <= 12 else ""))
    if all(ST.get(k) for k in ("R1", "C1s", "N10S1")):
        r1, c1, n1 = found(ST["R1"]), found(ST["C1s"]), found(ST["N10S1"])
        gc, gn = c1 - r1, n1 - r1
        L += ["", "### Do the two leads find the same barrels? (against R1, the package both are built on)", "",
              f"- C1s gains {len(gc)} barrels over R1; N10S1 gains {len(gn)}.",
              f"- Gained by both: {len(gc & gn)}. Only by C1s: {len(gc - gn)}. Only by N10S1: {len(gn - gc)}.",
              f"- Found by C1s and not by N10S1: {len(c1 - n1)}. Found by N10S1 and not by C1s: {len(n1 - c1)}."]
        for n in names:
            if ST.get(n):
                f = found(ST[n])
                L.append(f"- `{n}` finds {len(f)} barrels: of the {len(c1 - n1)} only C1s finds it has {len((c1 - n1) & f)}, of the {len(n1 - c1)} only N10S1 finds it has {len((n1 - c1) & f)}; "
                         f"{len(f - c1 - n1)} that neither lead finds; it misses {len((c1 & n1) - f)} that both find.")
    for n, b in pairs:
        if not n.endswith("O"):
            continue
        ch = box_changes(n, b)
        L += ["", f"### Every frame where `{n}` and `{b}` differ (the one-sided rule; clean photos, every train frame)", "",
              "| frame | place | kind | boxes added | boxes removed | barrels found |", "|---|---|---|---|---|---|"] + (ch or ["| none | | | | | |"])
    text = "\n".join(L) + "\n"
    (RES / "compare.md").write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
