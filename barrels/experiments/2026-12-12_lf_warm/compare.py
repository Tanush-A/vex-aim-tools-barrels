#!/usr/bin/env python3
"""L-f: one page from the judged runs (PREREG.md, "Runs"). Reads the files ``check.py`` wrote; runs no detector.

    python compare.py           # writes results/2026-12-12_lf_warm/compare.md

Per version and noise model: found against today and against its base, the leave-one-place-out composition (the wood
desk from the ``_asymW`` fold), the warm-lamp sets, the seeds, the count gate, the flicker clause, the boxes off a
barrel, the clean and the cluttered empty frames, and every box the pass added on clean photos with what it is on.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import tables as T  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

OUT = T.OUT
BASES = ("today", "C1s", "N10S1")
STORED = {"old": ROOT / "results" / "versions", "cal": ROOT / "results" / "2026-12-09_noise_calib" / "versions_cal"}
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
WOOD = "home_wooddesk"
CN = {1: "orange", 2: "blue"}


def jload(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def vs_dir(base: str, noise: str) -> Path:
    return OUT / (f"versions_{noise}" if base == "today" else f"vs_{base}_{noise}")


def fold_dir(base: str, noise: str) -> Path:
    return OUT / (f"lopo_{noise}" if base == "today" else f"vs_{base}_{noise}")


def seeds(j: dict) -> str:
    c = Counter(r["verdict"] for r in j["noise"])
    d = [r["d_found"] for r in j["noise"]]
    return f"{c.get('PASS', 0)} PASS, {c.get('NO CLEAR DIFFERENCE', 0)} no clear, {c.get('FAIL', 0)} FAIL ({min(d):+.2f} to {max(d):+.2f})"


def gate_line(base: str, noise: str) -> tuple[str, str]:
    p = OUT / f"versions_{noise}" / f"{base}_asym" / "summary_vs_today.md"
    if not p.exists():
        return "not run", "not run"
    line = next((l for l in p.read_text().splitlines() if l.startswith("exit code")), "")
    count = "PASS" if "RESULT: PASS" in line else "FAIL" if "RESULT: FAIL" in line else "?"
    fl = line.split("FLICKER:")[-1].strip() if "FLICKER:" in line else "?"
    return count, fl


def boxes_of(p: Path) -> dict:
    j = jload(p)
    return {} if j is None else {s: [Barrel(color=c, bbox=tuple(b), source=src) for c, b, src in v] for s, v in j.items()}


def frame_counts(boxes: dict, truth, stems) -> dict:
    return {s: ct.classify_frame(s, boxes.get(s, []), truth.gts[s], truth.clean[s]) for s in stems}


def lopo(j_all: dict, j_fold: dict, row: str | int) -> float | None:
    """found of the composition: the all-places version everywhere but at the wood desk, the fold version there."""
    if j_all is None or j_fold is None:
        return None
    a = j_all["clean"] if row == "clean" else j_all["noise"][row]
    f = j_fold["clean"] if row == "clean" else j_fold["noise"][row]
    return a["found"] - a["places"][WOOD][1] + f["places"][WOOD][1]


def main():
    frames = jg.train_frames()
    stems = [s for s in frames[cnd.ORDINARY]]
    truth = jg.load_truth(stems)
    scope = [s for s in stems if ct.condition_of(s) not in DIM1]
    warm = [s for s in scope if ct.condition_of(s) in T.WARM]
    empties = {"clean": [s for s in scope if not truth.gts[s] and truth.clean[s]], "cluttered": [s for s in scope if not truth.gts[s] and not truth.clean[s]]}
    L = ["# L-f: the asymmetric sandwich, judged (one round; plan: `experiments/2026-12-12_lf_warm/PREREG.md`)", "",
         "Made by `experiments/2026-12-12_lf_warm/compare.py` from the files `check.py` wrote. `_asym` = upper side 1.15, lower side 0.95 (the all-places pick). "
         "Leave one place out = the same at nine places, the fold version `_asymW` (1.3, 0.8) at the wood desk. Found is in placements (of 219); "
         "the margins are +5.70 / -4.75 found and +6.17 boxes off a barrel.", ""]
    # ---- the one table
    L += ["## The one table", "",
          "| version | noise | found: base -> version | leave one place out | gained / lost (frames' barrels) | warm-lamp sets, found per frame: base -> version | seeds against today | seeds against its base | count gate | flicker clause | boxes off a barrel: base -> version |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    detail = []
    for base in BASES:
        name = f"{base}_asym"
        b0 = boxes_of(STORED["old"] / base / "boxes.json")
        for noise in ("old", "cal"):
            jt = jload(OUT / f"versions_{noise}" / name / "judge_vs_today.json")
            jb = jload(vs_dir(base, noise) / name / f"judge_vs_{base}.json")
            jf = jload(fold_dir(base, noise) / f"{base}_asymW" / f"judge_vs_{base}.json")
            if jb is None:
                L.append(f"| `{name}` | {noise} | not run | | | | | | | | |")
                continue
            c = jb["clean"]
            b1 = boxes_of(vs_dir(base, noise) / name / "boxes.json")
            cb, cv = frame_counts(b0, truth, warm), frame_counts(b1, truth, warm)
            nb = sum(len(truth.gts[s]) for s in warm)
            wf = f"{sum(x.n_gt(ct.FOUND) for x in cb.values())} -> {sum(x.n_gt(ct.FOUND) for x in cv.values())} of {nb}"
            lp = lopo(jb, jf, "clean")
            count, fl = gate_line(base, noise)
            L.append(f"| `{name}` | {noise} | {c['base_found']} -> {c['found']} ({c['d_found']:+.2f}, {c['verdict']}) | "
                     f"{'' if lp is None else f'{lp:.2f} ({lp - c['base_found']:+.2f})'} | {c['gained']} / {c['lost']} | {wf} | "
                     f"{seeds(jt) if jt else 'not run'} | {seeds(jb)} | {count} | {fl} | {c['base_extra']} -> {c['extra']} |")
            if noise == "old":
                detail.append((base, name, b0, b1, jb, jf))
    L.append("")
    # ---- the warm-lamp sets, each on its own (clean photos; per frame, not per placement)
    L += ["## The warm-lamp sets, each on its own (clean photos; barrels found per frame, strict rule): base -> `_asym`", "",
          "| set | barrels | " + " | ".join(f"`{b}`" for b in BASES) + " |", "|---|---|---|---|---|"]
    for cond in T.WARM + ["all mid-lamp sets", "all cool-lamp sets"]:
        group = T.MID if cond.startswith("all mid") else T.COOL if cond.startswith("all cool") else [cond]
        ss = [s for s in scope if ct.condition_of(s) in group]
        cells = []
        for base, name, b0, b1, jb, jf in detail:
            cb, cv = frame_counts(b0, truth, ss), frame_counts(b1, truth, ss)
            cells.append(f"{sum(x.n_gt(ct.FOUND) for x in cb.values())} -> {sum(x.n_gt(ct.FOUND) for x in cv.values())}")
        L.append(f"| {cond} | {sum(len(truth.gts[s]) for s in ss)} | " + " | ".join(cells) + " |")
    L.append("")
    # ---- empty frames, the added boxes
    L += ["## The empty frames (clean photos, brightness 1 out)", "",
          f"{len(empties['clean'])} clean empty frames, {len(empties['cluttered'])} cluttered empty frames.", "",
          "| version | boxes on clean empty frames: base -> version | boxes on cluttered empty frames: base -> version | which |", "|---|---|---|---|"]
    for base, name, b0, b1, jb, jf in detail:
        cells = []
        for k in ("clean", "cluttered"):
            cells.append(f"{sum(len(b0.get(s, [])) for s in empties[k])} -> {sum(len(b1.get(s, [])) for s in empties[k])}")
        which = "; ".join(f"{s[5:]} ({CN[b.color]}: {T.name_of(s, CN[b.color], (b.bbox[0] + b.bbox[2]) // 2, (b.bbox[1] + b.bbox[3]) // 2)})"
                          for k in ("clean", "cluttered") for s in empties[k] for b in b1.get(s, []) if b.source == "contrast_asym")
        L.append(f"| `{name}` | {cells[0]} | {cells[1]} | {which or 'none new'} |")
    L += ["", "## Every box the pass added on clean photos, and what it is on", "",
          "State by the counting rule: found (strict), off (on its barrel, fails the strict rule), second (a second box on a barrel), wrong color, nothing (on no barrel).", ""]
    for base, name, b0, b1, jb, jf in detail:
        rows, tally = [], Counter()
        for s in scope:
            fc = ct.classify_frame(s, b1.get(s, []), truth.gts[s], truth.clean[s])
            for b, st in zip(b1.get(s, []), fc.boxes):
                if b.source != "contrast_asym":
                    continue
                tally[st] += 1
                what = "" if st in (ct.FOUND, ct.OFF) else T.name_of(s, CN[b.color], (b.bbox[0] + b.bbox[2]) // 2, (b.bbox[1] + b.bbox[3]) // 2,
                                                                      "wrong" if st in (ct.WRONG, ct.SECOND) else "off")
                rows.append(f"| {s[5:]} | {ct.condition_of(s)} | {CN[b.color]} | {tuple(b.bbox)} | {st} | {what} |")
        lost = sum(1 for s in scope for g0, g1 in zip(ct.classify_frame(s, b0.get(s, []), truth.gts[s], truth.clean[s]).gt,
                                                        ct.classify_frame(s, b1.get(s, []), truth.gts[s], truth.clean[s]).gt)
                   if g0 == ct.FOUND and g1 != ct.FOUND)
        L += [f"### `{name}`: {sum(tally.values())} boxes added ({', '.join(f'{v} {k}' for k, v in tally.most_common())}); barrels found by `{base}` and not by `{name}`: {lost}", "",
              "| frame | set | color | box | state | what it is on |", "|---|---|---|---|---|---|"] + rows + [""]
    # ---- places, LOPO per seed
    L += ["## By place, clean photos (found, placements): base -> `_asym`; the wood desk fold in brackets", "", "| place | " + " | ".join(f"`{b}`" for b in BASES) + " |", "|---|---|---|---|"]
    places = list(detail[0][4]["clean"]["places"]) if detail else []
    for p in places:
        cells = []
        for base, name, b0, b1, jb, jf in detail:
            a = jb["clean"]["places"][p]
            cells.append(f"{a[0]} -> {a[1]}" + (f" [{jf['clean']['places'][p][1]}]" if jf and p == WOOD else ""))
        L.append(f"| {p} | " + " | ".join(cells) + " |")
    L += ["", "## Leave one place out, per run (found of the composition minus the base's found on the same photos)", "",
          "| version | noise | clean | seed 1 | seed 2 | seed 3 | seed 4 | seed 5 | seed 6 |", "|---|---|---|---|---|---|---|---|---|"]
    for base in BASES:
        for noise in ("old", "cal"):
            jb = jload(vs_dir(base, noise) / f"{base}_asym" / f"judge_vs_{base}.json")
            jf = jload(fold_dir(base, noise) / f"{base}_asymW" / f"judge_vs_{base}.json")
            if jb is None or jf is None:
                continue
            cells = [f"{lopo(jb, jf, 'clean') - jb['clean']['base_found']:+.2f}"] + [f"{lopo(jb, jf, i) - jb['noise'][i]['base_found']:+.2f}" for i in range(len(jb["noise"]))]
            L.append(f"| `{base}_asym` | {noise} | " + " | ".join(cells) + " |")
    # ---- flicker numbers
    L += ["", "## Flicker on still frames (brightness 1 out): base -> `_asym`", "",
          "| version | noise | steady barrels | flickering share | stray boxes that come and go | shown box goes on or off | shown box jumps | boxes on clean empty frames, 11 runs |", "|---|---|---|---|---|---|---|---|"]
    for base in BASES:
        for noise in ("old", "cal"):
            f1 = jload(OUT / f"versions_{noise}" / f"{base}_asym" / "flicker.json")
            f0 = jload(STORED[noise] / base / "flicker.json")
            if f1 is None:
                continue
            a = f1["summary"]["in_scope"]
            if f0 is not None and "summary" in f0:
                b = f0["summary"]["in_scope"]
            else:                                   # today's stored run is the gate's own snapshot: read it from this run's summary
                t = jload(OUT / f"versions_{noise}" / "today" / "flicker.json")
                b = t["summary"]["in_scope"] if t else None
            g = (lambda k: f"{b[k]} -> {a[k]}") if b else (lambda k: f"? -> {a[k]}")
            L.append(f"| `{base}_asym` | {noise} | {g('steady')} | {g('share')} | {g('strays_blinking')} | {g('shown_unsteady')} | {g('shown_jumpy')} | {g('clean_empty')} |")
    (OUT / "compare.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
