#!/usr/bin/env python3
"""M1a, the judged step (PREREG.md, section 5): the held-out result per base and the tables of compare.md, from the
clean boxes ``check.py --clean`` stored. Runs no detector.

    python heldout.py            # writes results/2026-12-20_m1a_table_far/compare.md and compare.json

Held-out: T was fitted leaving one place out; every fold picks 4 but two. So the candidate's held-out boxes are the
T = 4 version's, except on the glass table's frames (the T = 2 version's) and the wood desk's (the T = 6 version's).

Two counts per version, both from ``judge.compare`` on the same boxes: the judge's (all 261 train frames, found of 219,
brightness 1 averaged in) and in scope (the 231 frames without brightness 1: what the entry rule reads).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-20_m1a_table_far"
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
WARM = ["lampwarm6_wood", "lampwarm3_wood", "lampwarm6_ottoman", "lampwarm6_glass", "lampwarm6_bathtile"]
BASES = ("No-correction", "With-correction")
FOLD = {"home_glass": "-T2", "home_wooddesk": "-T6"}        # the place left out -> the version fitted without it
PATCH, NOGATE, PURE = "+table-far-colors-in-patches", "+wider-colors-in-patches", "+table-far-colors"


def boxes_of(folder: str, name: str) -> dict | None:
    p = OUT / folder / name / "boxes.json"
    if not p.exists():
        return None
    return {s: [Barrel(color=c, bbox=tuple(b), source=src) for c, b, src in v] for s, v in json.loads(p.read_text()).items()}


def run_of(name: str, boxes: dict, truth, stems) -> jg.Run:
    r = jg.Run(name)
    for s in stems:
        r.boxes[s] = boxes[s]
        r.counts[s] = ct.classify_frame(s, boxes[s], truth.gts[s], truth.clean[s])
    return r


def numbers(base: jg.Run, cand: jg.Run, stems, truth) -> dict:
    j = jg.compare(base, cand, {cnd.ORDINARY: list(stems)}, truth)
    b, c = j.total
    ch = [x for x in j.changes if x.judged]
    return {"found": round(c.found_w, 2), "base_found": round(b.found_w, 2), "d_found": round(c.found_w - b.found_w, 2), "placements": c.placements,
            "per_frame": [b.found, c.found, c.barrels],
            "gained": [f"{x.stem} #{x.index + 1} {x.color}" for x in ch if x.kind == "gained"],
            "lost": [f"{x.stem} #{x.index + 1} {x.color} ({x.before} -> {x.after})" for x in ch if x.kind == "lost"],
            "extra": round(c.extra_w, 2), "base_extra": round(b.extra_w, 2), "clean_empty": c.clean_empty, "base_clean_empty": b.clean_empty,
            "cluttered_empty": round(c.cluttered_empty_w, 2), "base_cluttered_empty": round(b.cluttered_empty_w, 2),
            "box_changes": [{"stem": x["stem"], "before": x["before"], "after": x["after"], "empty": x["empty"], "clean": x["clean"]} for x in j.box_changes if x["judged"]],
            "places": {p: [round(bb.found_w, 2), round(cc.found_w, 2)] for p, (bb, cc) in j.places.items()},
            "conditions": {k: [bb.found, cc.found, cc.barrels, bb.extra, cc.extra] for k, (bb, cc) in j.conditions.items()},
            "verdict": j.result}


def entry(n: dict) -> tuple[bool, list[str]]:
    """The coordinator's entry rule for a piece that adds barrels, on the in-scope count."""
    why = []
    if n["d_found"] < 0.5 - 1e-9:
        why.append(f"found {n['d_found']:+.2f} (needs +0.5)")
    if len(n["gained"]) < 3 * len(n["lost"]):
        why.append(f"gained {len(n['gained'])} is under three times lost {len(n['lost'])}")
    if n["clean_empty"]:
        why.append(f"{n['clean_empty']} box(es) on a clean empty frame")
    if n["extra"] - n["base_extra"] > 0.5 + 1e-9:
        why.append(f"boxes off a barrel {n['base_extra']} -> {n['extra']} (limit +0.5)")
    if n["cluttered_empty"] - n["base_cluttered_empty"] > 1e-9:
        why.append(f"cluttered-empty boxes {n['base_cluttered_empty']} -> {n['cluttered_empty']}")
    return (not why), why


def main() -> int:
    frames = jg.train_frames()
    stems = sorted(frames[cnd.ORDINARY])
    scope = [s for s in stems if ct.condition_of(s) not in DIM1]
    truth = jg.load_truth(stems)
    res: dict = {"frames": len(stems), "in_scope": len(scope), "bases": {}}
    L = ["# M1a: wider colors only far from the table's own colors, the judged step (clean train photos; stage 1 only)", "",
         "Made by `experiments/2026-12-20_m1a_table_far/heldout.py` from the clean boxes `check.py --clean` stored. Plan: `PREREG.md`, committed before any of these runs.",
         f"Two counts: **the judge's** (all {len(stems)} train frames, found of 219, brightness 1 averaged in) and **in scope** ({len(scope)} frames, brightness 1 out: what the entry rule reads).",
         "Gained and lost are barrels per frame, in scope. Held-out = T fitted without the frame's place (T 2 on the glass table, 6 on the wood desk, 4 elsewhere).", ""]
    head = ("| version | role | found, the judge's | found, in scope | against its base, in scope | gained / lost | boxes off a barrel | clean-empty | cluttered-empty | entry rule |",
            "|---|---|---|---|---|---|---|---|---|---|")
    table, detail = list(head), []
    for base in BASES:
        folder = f"clean_vs_{base}"
        bb = boxes_of(folder, base)
        if bb is None:
            L.append(f"**{base}: not run yet** (`{folder}` has no boxes).")
            continue
        B = run_of(base, bb, truth, stems)
        tb = ct.tally(B.counts, scope, truth.placements)
        ta = ct.tally(B.counts, stems, truth.placements)
        table.append(f"| **{base}** | base | {ta.found_w:.2f} | {tb.found_w:.2f} | | | {tb.extra_w:.2f} | {tb.clean_empty} | {tb.cluttered_empty_w:.2f} | |")
        out = res["bases"].setdefault(base, {"found": round(ta.found_w, 2), "found_scope": round(tb.found_w, 2), "versions": {}})
        got = {suffix: boxes_of(folder, base + suffix) for suffix in (PATCH, PATCH + "-T2", PATCH + "-T6", NOGATE, PURE)}
        todo = []
        if all(got[k] is not None for k in (PATCH, PATCH + "-T2", PATCH + "-T6")):
            held = {s: got[PATCH + FOLD.get(ct.place_of(s), "")][s] for s in stems}
            role = "candidate, HELD-OUT (what counts)" if base == "With-correction" else "reference (stopped by stop 1), held-out"
            todo.append((base + PATCH + " (held-out)", role, held))
        for suffix, role in ((PATCH, "the same, in-sample (T 4 everywhere)"), (NOGATE, "reference: the same patches, no table test"), (PURE, "reference: the stopped per-pixel rule")):
            if got[suffix] is not None:
                todo.append((base + suffix, role, got[suffix]))
        for name, role, boxes in todo:
            C = run_of(name, boxes, truth, stems)
            full, sc = numbers(B, C, stems, truth), numbers(B, C, scope, truth)
            ok, why = entry(sc)
            out["versions"][name] = {"role": role, "judge": full, "scope": sc, "entry": ok, "why": why}
            table.append(f"| `{name}` | {role} | {full['found']:.2f} ({full['d_found']:+.2f}) | {sc['found']:.2f} | {sc['d_found']:+.2f} | {len(sc['gained'])} / {len(sc['lost'])} | "
                         f"{sc['base_extra']:.2f} -> {sc['extra']:.2f} | {sc['clean_empty']} | {sc['base_cluttered_empty']:.2f} -> {sc['cluttered_empty']:.2f} | "
                         f"{'**PASS**' if ok else 'fail: ' + '; '.join(why)} |")
            detail += [f"### `{name}` against {base}", "", f"Role: {role}. Judge's verdict on the counts (standard margins): {full['verdict']}.", ""]
            detail += [f"- gained ({len(sc['gained'])}): " + ("; ".join(sc["gained"]) or "none"), f"- lost ({len(sc['lost'])}): " + ("; ".join(sc["lost"]) or "none")]
            bc = sc["box_changes"]
            detail.append(f"- frames whose boxes off a barrel changed ({len(bc)}): " + ("; ".join(
                f"{x['stem']}{' (empty, ' + ('clean' if x['clean'] else 'cluttered') + ')' if x['empty'] else ''} {sum(x['before'].values())} -> {sum(x['after'].values())}" for x in bc) or "none"))
            detail.append("- by place, found (placements, in scope): " + "; ".join(f"{p} {a:.2f} -> {b:.2f}" for p, (a, b) in sc["places"].items() if abs(a - b) > 1e-9) or "- by place: no change")
            detail += ["", "| warm-lamp set | barrels found per frame, base -> version | of | boxes off a barrel, base -> version |", "|---|---|---|---|"]
            for w in WARM:
                if w in sc["conditions"]:
                    a, b, n, ea, eb = sc["conditions"][w]
                    detail.append(f"| {w} | {a} -> {b} | {n} | {ea} -> {eb} |")
            wa = [sc["conditions"][w] for w in WARM if w in sc["conditions"]]
            detail += [f"| **the five warm sets** | {sum(x[0] for x in wa)} -> {sum(x[1] for x in wa)} | {sum(x[2] for x in wa)} | {sum(x[3] for x in wa)} -> {sum(x[4] for x in wa)} |", ""]
    L += table + [""]
    # against Current (run 3 of the plan)
    tod = boxes_of("clean_vs_today", "today")
    if tod is not None:
        T = run_of("Current", tod, truth, stems)
        L += ["## Against Current (the default base `today`)", "", "| version | judge's verdict | found, the judge's | found, in scope | gained / lost (in scope) | boxes off a barrel (in scope) | clean-empty |", "|---|---|---|---|---|---|---|"]
        tt, ts = ct.tally(T.counts, stems, truth.placements), ct.tally(T.counts, scope, truth.placements)
        L.append(f"| **Current** | | {tt.found_w:.2f} | {ts.found_w:.2f} | | {ts.extra_w:.2f} | {ts.clean_empty} |")
        res["current"] = {"found": round(tt.found_w, 2), "found_scope": round(ts.found_w, 2), "versions": {}}
        for p in sorted((OUT / "clean_vs_today").iterdir()):
            if p.name == "today" or not (p / "boxes.json").exists():
                continue
            C = run_of(p.name, boxes_of("clean_vs_today", p.name), truth, stems)
            full, sc = numbers(T, C, stems, truth), numbers(T, C, scope, truth)
            res["current"]["versions"][p.name] = {"judge": full, "scope": sc}
            L.append(f"| `{p.name}` | {full['verdict']} | {full['found']:.2f} ({full['d_found']:+.2f}) | {sc['found']:.2f} | {len(sc['gained'])} / {len(sc['lost'])} | {sc['base_extra']:.2f} -> {sc['extra']:.2f} | {sc['clean_empty']} |")
        L.append("")
    L += ["## Each version against its base, frame by frame", ""] + detail
    (OUT / "compare.md").write_text("\n".join(L) + "\n")
    (OUT / "compare.json").write_text(json.dumps(res, indent=1))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
