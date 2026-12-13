#!/usr/bin/env python3
"""L-d2 (2026-12-12): one page from the judged runs. Reads what ``experiments/versions/check.py`` wrote; runs no detector.

    python compare.py

The runs are staged (PREREG.md, amendment 1; ``run_judged.py``):
    clean_vs_today/, clean_vs_C1s/, clean_vs_N10S1/   stage 1, clean photos only, all three ``_low`` versions
    full_old/                                          stage 2, C1s_low alone: six seeds, the count gate, the flicker run
    seeds_cal/                                         stage 3, C1s_low alone: its six seeds under the camera-matched noise
Writes results/2026-12-12_ld2_bottom/compare.md: the table, the stage-1 decision, the four side-cut barrels, how many
boxes the rule moves, the items of the pass rule, and every barrel gained and lost against each base. A stage that was
not run reads "not run".
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-12_ld2_bottom"
STORED = {"old": ROOT / "results" / "versions", "cal": ROOT / "results" / "2026-12-09_noise_calib" / "versions_cal"}
EDGE_MARGIN = 0.0225                                    # the stored margin of edge_share under the old noise (PREREG.md)
FOUND_LOSS, EXTRA_RISE = 4.75, 6.17                     # the judge's margins (results/baseline/margins.json)
VERSIONS = (("today_low", "today"), ("C1s_low", "C1s"), ("N10S1_low", "N10S1"))
COL = {1: "orange", 2: "blue"}
TARGETS = [("4A8B_both_abpgray_edge_01", "blue", (588, 150, 640, 260)), ("4A8B_window_black_clutter_02", "orange", (530, 144, 640, 247)),
           ("4A8B_lampcool6_wood_core_01", "orange", (0, 168, 78, 309)), ("4A8B_lampwarm3_wood_core_01", "orange", (0, 168, 78, 309))]
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")


def load(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def on_share(a, b) -> float:
    iw = max(0, min(a[2], b[2]) - max(a[0], b[0])); ih = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    small = min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1]))
    return iw * ih / small if small > 0 else 0.0


def iou(a, b) -> float:
    iw = max(0, min(a[2], b[2]) - max(a[0], b[0])); ih = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - iw * ih
    return iw * ih / u if u else 0.0


def edge(summary: dict | None):
    """(edge moves, boxes compared) of a flicker summary's gated part, in either stored format."""
    if not summary:
        return None
    s = summary.get("in_scope", summary)
    m = s.get("edge_moves", s.get("edge_moves_over_10"))
    return (m, s.get("boxes_compared")) if m is not None else None


def gate_lines(p: Path) -> tuple[str, str]:
    """(the counts' RESULT, the flicker clause's last line) of a gate.md."""
    if not p.exists():
        return "not run", "not run"
    text = p.read_text().splitlines()
    res = next((l for l in text if l.startswith("RESULT")), "?")
    fl = [l.strip() for l in text if l.strip().startswith("FLICKER: ")]
    return res.replace("RESULT: ", ""), (fl[-1].replace("FLICKER: ", "") if fl else "not checked")


def failed_measures(line: str) -> set[str]:
    m = re.search(r"FAIL\..*?\((.*)\)", line)
    return {x.strip() for x in m.group(1).split(",")} if m else set()


def word(s: str) -> str:
    head = s.split(".")[0]
    return "PASS" if "PASS" in head else "FAIL" if "FAIL" in head else s[:24]


def own(boxes, color: str, label):
    c = [b for b in boxes if COL.get(b[0], b[0]) == color and on_share(tuple(b[1]), label) >= 0.5]
    return max(c, key=lambda b: iou(tuple(b[1]), label)) if c else None


def box_moves(base: dict, new: dict) -> dict:
    """Box by box on the clean photos (brightness 1 left out): the same, moved (same color, overlap at least a half), gone, new."""
    out = {"frames": 0, "frames_changed": 0, "same": 0, "moved": 0, "gone": 0, "new": 0, "bottoms": [], "moved_list": []}
    for stem in sorted(base):
        if "_".join(stem.split("_")[1:3]) in DIM1:
            continue
        a, b = [tuple(x[1]) + (x[0],) for x in base[stem]], [tuple(x[1]) + (x[0],) for x in new.get(stem, [])]
        out["frames"] += 1
        if sorted(a) == sorted(b):
            out["same"] += len(a)
            continue
        out["frames_changed"] += 1
        left = list(b)
        for x in a:
            if x in left:
                left.remove(x); out["same"] += 1
                continue
            cand = [y for y in left if y[4] == x[4] and y not in a and iou(x[:4], y[:4]) >= 0.5]
            if cand:
                y = max(cand, key=lambda y: iou(x[:4], y[:4]))
                left.remove(y); out["moved"] += 1
                out["bottoms"].append(y[3] - x[3])
                out["moved_list"].append((stem, list(x[:4]), list(y[:4])))
            else:
                out["gone"] += 1
        out["new"] += len([y for y in left if y not in a])
    return out


def main() -> int:
    md = ["# L-d2: the nearer of two readings of a stripe (`x_low_seam`), judged (2026-12-13)", "",
          "Made by `experiments/2026-12-12_ld2_bottom/compare.py` from the runs of `experiments/versions/check.py`. Train frames. The plan, the pass rule and",
          "the stages: `PREREG.md` with amendment 1. \"Not run\" = dropped by the compute triage of amendment 1, not by a result.", ""]
    # ---------------------------------------------------------------- stage 1
    clean = {}
    for name, base in VERSIONS:
        jt = load(OUT / "clean_vs_today" / name / "judge_vs_today.json")
        jb = jt if base == "today" else load(OUT / f"clean_vs_{base}" / name / f"judge_vs_{base}.json")
        jj = load((OUT / "clean_vs_today" / name / "judge_vs_today" / "judge.json") if base == "today" else (OUT / f"clean_vs_{base}" / name / f"judge_vs_{base}" / "judge.json"))
        clean[name] = (jt, jb, jj)
    full = load(OUT / "full_old" / "C1s_low" / "judge_vs_today.json")
    res, fl = gate_lines(OUT / "full_old" / "C1s_low" / "gate.md")
    fj = load(OUT / "full_old" / "C1s_low" / "flicker.json")
    e = edge(fj["summary"] if fj else None)
    bj = load(STORED["old"] / "C1s" / "flicker.json")
    eb = edge(bj["summary"] if bj else None)
    cal = load(OUT / "seeds_cal" / "C1s_low" / "judge_vs_today.json")

    md += ["## The table", "",
           "| version | noise | found on clean photos (today 168.08) | against its base, clean | seeds PASS against today | count gate | flicker clause | edge moves |",
           "|---|---|---|---|---|---|---|---|"]

    def clean_cells(name):
        jt, jb, _ = clean[name]
        if jt is None:
            return "not run", "not run"
        c = jb["clean"] if jb else None
        return (f"{jt['clean']['found']:.2f} ({jt['clean']['verdict']} against today)",
                f"{c['base_found']:.2f} -> {c['found']:.2f} ({c['d_found']:+.2f}; gained {c['gained']}, lost {c['lost']}; {c['verdict']})" if c else "not run")
    for name, base in VERSIONS:
        a, b = clean_cells(name)
        if name != "C1s_low":
            md.append(f"| {name} | none (stage 1 only) | {a} | {b} | not run | not run | not run | not run |")
            continue
        if full is None:
            md.append(f"| {name} | old | {a} | {b} | not run | not run | not run | not run |")
        else:
            sv = [r["verdict"] for r in full["noise"]]
            d = [r["d_found"] for r in full["noise"]]
            es = f"{e[0]} of {e[1]} ({e[0] / e[1]:.3f})" if e else "not run"
            ebs = f"{eb[0]} of {eb[1]} ({eb[0] / eb[1]:.3f})" if eb else "?"
            md.append(f"| {name} | old | {a} | {b} | {sv.count('PASS')} of 6 ({min(d):+.2f} to {max(d):+.2f}) | {word(res)} | {word(fl)} | {es}; C1s {ebs} |")
        if cal is None:
            md.append(f"| {name} | camera-matched | the same photos | the same | not run | not run | not run | not run |")
        else:
            sv = [r["verdict"] for r in cal["noise"]]
            d = [r["d_found"] for r in cal["noise"]]
            md.append(f"| {name} | camera-matched | the same photos | the same | {sv.count('PASS')} of 6 ({min(d):+.2f} to {max(d):+.2f}) | not run | not run | not run |")
    md += ["", "\"Edge moves\" = barrels whose box edge moves over 10 % of the height across the eleven re-shot copies, of those with a box in two or more.", ""]

    # ---------------------------------------------------------------- against its own base, and the entry rule of the C2 plan
    md += ["## Against its own base on the clean photos (and the entry rule of the C2 plan)", "",
           "The C2 plan (`origin/wip/exp-c2`, `experiments/2026-12-13_c2/PREREG.md`) lets a piece in when, against its own base on the clean photos: found +0.5 or",
           "more, gained at least three times lost, no box on a clean empty frame, boxes off a barrel up by at most 0.5, cluttered-empty boxes not up.", "",
           "| version | base | found | gained / lost (barrels per frame) | boxes off a barrel | boxes on clean empty frames | cluttered-empty boxes | verdict | enters C2? |",
           "|---|---|---|---|---|---|---|---|---|"]
    for name, base in VERSIONS:
        jb = clean[name][1]
        if jb is None:
            md.append(f"| {name} | {base} | not run | | | | | | |")
            continue
        c = jb["clean"]
        why = [w for w, bad in (("found under +0.5", c["d_found"] < 0.5), ("gained under three times lost", c["gained"] < 3 * c["lost"]),
                                ("a box on a clean empty frame", c["clean_empty"] > 0), ("boxes off a barrel up by over 0.5", c["extra"] - c["base_extra"] > 0.5),
                                ("cluttered-empty boxes up", c["cluttered_empty"] > c["base_cluttered_empty"])) if bad]
        md.append(f"| {name} | {base} | {c['base_found']:.2f} -> {c['found']:.2f} ({c['d_found']:+.2f}) | {c['gained']} / {c['lost']} | {c['base_extra']:.2f} -> {c['extra']:.2f} | "
                  f"{c['clean_empty']} | {c['base_cluttered_empty']:.2f} -> {c['cluttered_empty']:.2f} | {c['verdict']} | {'yes' if not why else 'no: ' + '; '.join(why)} |")
    md.append("")

    # ---------------------------------------------------------------- the four barrels
    md += ["## The four side-cut barrels (clean photos)", "",
           "| frame, barrel | label bottom | allowed | version | base: box, bottom error | with the rule: box, bottom error | counts with the rule |", "|---|---|---|---|---|---|---|"]
    fixed: dict = {}
    for name, base in VERSIONS:
        nb = load(OUT / "clean_vs_today" / name / "boxes.json")
        bb = load(STORED["old"] / base / "boxes.json")
        for stem, color, lab in TARGETS:
            tol = max(3.0, 0.1 * (lab[3] - lab[1]))

            def cell(boxes):
                if boxes is None:
                    return "not run", False
                b = own(boxes.get(stem, []), color, lab)
                if b is None:
                    return "no box", False
                err = b[1][3] - lab[3]
                return f"{list(b[1])} {b[2]}, {err:+d}", abs(err) <= tol and iou(tuple(b[1]), lab) >= 0.5
            a, was = cell(bb)
            c, good = cell(nb)
            fixed[(name, stem)] = (was, good)
            md.append(f"| `{stem.replace('4A8B_', '')}`, {color} | {lab[3]} | {tol:.1f} | {name} | {a} | {c} | {'yes' if good else 'no'}{'' if good == was else ' (was ' + ('yes' if was else 'no') + ')'} |")
    n_fixed = sum(fixed.get(("C1s_low", t[0]), (False, False))[1] for t in TARGETS)
    md += ["", f"C1s_low: {n_fixed} of the four count with the rule (the pass rule asks for at least two).", ""]

    # ---------------------------------------------------------------- stage 1 decision
    jt, jb, jj = clean["C1s_low"]
    if jb is not None:
        c = jb["clean"]
        go = c["d_found"] >= -1e-9 and c["verdict"] != "FAIL" and c["gained"] > c["lost"] and c["clean_empty"] == 0 and n_fixed >= 2
        md += ["## Stage 1: does C1s_low go on to the full check?", "",
               f"Against C1s on the clean photos: found {c['base_found']:.2f} -> {c['found']:.2f} ({c['d_found']:+.2f}), gained {c['gained']}, lost {c['lost']} (barrels per frame), "
               f"boxes off a barrel {c['base_extra']:.2f} -> {c['extra']:.2f}, boxes on clean empty frames {c['clean_empty']}, verdict {c['verdict']}; {n_fixed} of the four barrels count.",
               "", f"**{'Yes' if go else 'No'}.** The amendment asks for: found not lower, not FAIL, more gained than lost, no box on a clean empty frame, at least two of the four.", ""]

    # ---------------------------------------------------------------- how many boxes the rule moves
    md += ["## How many boxes the rule moves (clean photos, brightness 1 left out)", "",
           "| version | frames with any change | boxes the same | moved (same barrel, other edges) | gone | new | bottom edge of the moved boxes: down / up, median move |", "|---|---|---|---|---|---|---|"]
    for name, base in VERSIONS:
        nb, bb = load(OUT / "clean_vs_today" / name / "boxes.json"), load(STORED["old"] / base / "boxes.json")
        if nb is None or bb is None:
            md.append(f"| {name} | not run | | | | | |")
            continue
        m = box_moves(bb, nb)
        bt = sorted(m["bottoms"])
        medb = bt[len(bt) // 2] if bt else 0
        md.append(f"| {name} | {m['frames_changed']} of {m['frames']} | {m['same']} | {m['moved']} | {m['gone']} | {m['new']} | "
                  f"{sum(x > 0 for x in bt)} / {sum(x < 0 for x in bt)}, {medb:+d} px |")
        (OUT / f"moved_{name}.json").write_text(json.dumps(m["moved_list"]))
    md.append("")

    # ---------------------------------------------------------------- the moved bottoms against the labels
    md += ["## The box bottoms the rule moves, against the labels (clean photos, brightness 1 left out)", "",
           "Every labelled barrel with a box of its color on it before and after, where the box's bottom row changed. \"In\" = within the scorer's tolerance of the",
           "label's bottom (a tenth of its height, at least 3 px). Barrels whose label bottom was estimated by hand are counted apart. Labels are read, never written.", "",
           "| version | label bottom | bottoms moved | nearer the label | farther from it | out -> in (right) | in -> out (wrong) | in before and after | out before and after |",
           "|---|---|---|---|---|---|---|---|---|"]
    try:
        sys.path.insert(0, str(ROOT / "src"))
        from barrels import counting as ct
    except ImportError:
        ct = None
    for name, base in VERSIONS:
        nb, bb = load(OUT / "clean_vs_today" / name / "boxes.json"), load(STORED["old"] / base / "boxes.json")
        if nb is None or bb is None or ct is None:
            md.append(f"| {name} | not run | | | | | | | |")
            continue
        stems = [s for s in sorted(bb) if "_".join(s.split("_")[1:3]) not in DIM1]
        gts = ct.load_gts(stems)[0]
        rows = {"seen": [0] * 7, "estimated by hand": [0] * 7}
        for s in stems:
            for g in gts[s]:
                color, lab = COL[int(g.color)], tuple(int(v) for v in g.bbox)
                a, b = own(bb[s], color, lab), own(nb.get(s, []), color, lab)
                if a is None or b is None or a[1][3] == b[1][3]:
                    continue
                tol = max(3.0, 0.1 * (lab[3] - lab[1]))
                ea, en = abs(a[1][3] - lab[3]), abs(b[1][3] - lab[3])
                row = rows["estimated by hand" if "bottom_estimated" in g.flags else "seen"]
                row[0] += 1; row[1] += en < ea; row[2] += en > ea
                row[3] += ea > tol >= en; row[4] += ea <= tol < en; row[5] += ea <= tol and en <= tol; row[6] += ea > tol and en > tol
        for tag, row in rows.items():
            md.append(f"| {name} | {tag} | " + " | ".join(str(int(v)) for v in row) + " |")
    md.append("")

    # ---------------------------------------------------------------- the pass rule, C1s_low
    md += ["## The pass rule for C1s_low (PREREG.md as amended), item by item", ""]
    if jb is None:
        md.append("Stage 1 was not run.")
    else:
        c = jb["clean"]
        ok1 = c["d_found"] >= -1e-9 and c["verdict"] != "FAIL" and n_fixed >= 2
        md.append(f"1. Clean photos against C1s: found not lower, not FAIL, at least two of the four barrels: **{'yes' if ok1 else 'NO'}** ({c['d_found']:+.2f}, {c['verdict']}, {n_fixed} of four).")
        for tag, run, noise in (("old noise", full, "old"), ("camera-matched noise", cal, "cal")):
            if run is None:
                md.append(f"2. and 3. Seeds, {tag}: **not run**.")
                continue
            bt_ = load(STORED[noise] / "C1s" / "judge_vs_today.json")
            rows = []
            for r in run["noise"]:
                b = next((x for x in bt_["noise"] if x["seed"] == r["seed"]), None) if bt_ else None
                rows.append((r["seed"], r["verdict"], r["found"], None if b is None else r["found"] - b["found"], None if b is None else r["extra"] - b["extra"]))
            ok2 = all(x[3] is not None and x[3] >= -FOUND_LOSS and x[4] <= EXTRA_RISE for x in rows)
            base_fail = [x["verdict"] for x in bt_["noise"]].count("FAIL") if bt_ else 0
            nf = [x[1] for x in rows].count("FAIL")
            md.append(f"2. Seeds against C1s, {tag}, read from the stored run of C1s on the same re-shot photos (found not lower by more than {FOUND_LOSS}, boxes off a barrel "
                      f"not higher by more than {EXTRA_RISE}; the per-place clauses are not checked): **{'yes' if ok2 else 'NO'}**. Per seed, found and boxes against C1s: "
                      + "; ".join(f"seed {s}: {df:+.2f}, {dx:+.2f}" if df is not None else f"seed {s}: ?" for s, _, _, df, dx in rows) + ".")
            if noise == "old":
                ok3 = nf <= base_fail and word(res) == "PASS" and run["clean"]["clean_empty"] == 0
                md.append(f"3. Against today, {tag}: FAIL seeds {nf} (C1s has {base_fail}), the count gate {word(res)}, boxes on clean empty frames {run['clean']['clean_empty']}: **{'yes' if ok3 else 'NO'}**.")
                bres, bfl = gate_lines(STORED["old"] / "C1s" / "gate.md")
                newf = failed_measures(fl) - failed_measures(bfl)
                ok4a = bool(e and eb) and e[0] / e[1] <= eb[0] / eb[1] + EDGE_MARGIN
                md.append(f"4. Flicker, {tag}: edge share {e[0] / e[1]:.3f} against C1s {eb[0] / eb[1]:.3f} + {EDGE_MARGIN} ({'within' if ok4a else 'OVER'}); the flicker clause {word(fl)} "
                          f"(C1s: {word(bfl)}); measures that fail now and not for C1s: {', '.join(sorted(newf)) or 'none'}: **{'yes' if ok4a and not newf else 'NO'}**." if e and eb
                          else f"4. Flicker, {tag}: **not run**.")
            else:
                md.append(f"3. Against today, {tag}: FAIL seeds {nf} (C1s has {base_fail}): **{'yes' if nf <= base_fail else 'NO'}**. The gate and the flicker run under this noise: **not run**.")
    md += ["", "today_low and N10S1_low: items 2, 3 and 4 were not run (stage 1 only).", ""]

    # ---------------------------------------------------------------- gained and lost
    md += ["## Barrels gained and lost against each base (clean photos)", ""]
    for name, base in VERSIONS:
        jj = clean[name][2]
        if jj is None:
            md += [f"### {name} against {base}", "", "not run", ""]
            continue
        ch = [c for c in jj["changes"] if c.get("judged")]
        md += [f"### {name} against {base}", "", f"Gained {sum(c['kind'] == 'gained' for c in ch)}, lost {sum(c['kind'] == 'lost' for c in ch)} (barrels per frame). Every change of a barrel's state:", ""]
        md += [f"- {c['kind']}: `{c['stem'].replace('4A8B_', '')}` {c['color']} {c['bbox']}: {c['before']} -> {c['after']}" for c in ch] or ["- none"]
        bc = [c for c in jj.get("box_changes", []) if c.get("judged")]
        if bc:
            md += ["", "Frames where the boxes that are not the one box on a barrel changed:", ""]
            md += [f"- `{c['stem'].replace('4A8B_', '')}`: {c['before']} -> {c['after']}" for c in bc]
        md.append("")
    (OUT / "compare.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
