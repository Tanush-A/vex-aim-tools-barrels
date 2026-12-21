#!/usr/bin/env python3
"""M1b: every judged version in one table, from the boxes ``check.py --clean`` stored (no detector runs here).

    python compare.py     -> results/2026-12-20_m1b_warm_color/compare.md, compare.json

Reads results/2026-12-20_m1b_warm_color/clean_vs_<base>/<name>/boxes.json (the version and the base itself, run in the
same call) and clean_vs_Current/<name>/judge_vs_today.json. Counts with ``counting.classify_frame`` and
``counting.tally``, twice: over all 261 train frames (the judge's count, brightness 1 averaged in) and over the 231
in-scope frames (brightness 1 out: what the entry rule of the finalists reads). A gained barrel is one that becomes a
strict hit, a lost one was a strict hit (``judge.Change.kind``), counted per frame.

Held out: rule 1's numbers are the same in every leave-one-place-out fit (fit.md), so its versions are their own
held-out runs. A version with rule 2 is put together from two runs: the wood desk's frames from the run with the
numbers fitted without the wood desk, every other frame from the named version (the other nine fits equal it).
"""
from __future__ import annotations

import json
from collections import defaultdict

import common as C
from common import ct, jg

from barrels.detect_types import Barrel  # noqa: E402

BASES = {"No-correction": "2026-12-13_c2/clean_vs_today/C2", "With-correction": "2026-12-13_c2/clean_vs_today/N2"}
ADDS = [("+light-following-blue", "rule 1 (blue follows the light), size guard, add-only pass: the primary", None),
        ("+light-following-blue-no-size-guard", "rule 1 without the size guard, add-only pass", None),
        ("+light-following-blue-in-color-step", "rule 1 with the size guard, painted in the color step", None),
        ("+light-following-blue+bluer-than-sides", "rules 1 and 2, size guard, add-only pass", "+light-following-blue+bluer-than-sides-fit-without-wooddesk")]
HELD_PLACE = "home_wooddesk"
NAME = {1: "orange", 2: "blue"}
GROUPS = [("lampwarm6_wood", ("lampwarm6_wood",)), ("lampwarm3_wood", ("lampwarm3_wood",)), ("lampwarm6_bathtile", ("lampwarm6_bathtile",)),
          ("lampwarm6_ottoman", ("lampwarm6_ottoman",)), ("lampwarm6_glass", ("lampwarm6_glass",)), ("mid lamps (8 sets)", "mid"), ("cool lamps (5 sets)", "cool"),
          ("window, overhead (7 sets)", "other")]


def load_run(folder: str, name: str, truth, stems) -> jg.Run:
    d = json.loads((C.OUT / folder / name / "boxes.json").read_text())
    r = jg.Run(name)
    for s in stems:
        r.boxes[s] = [Barrel(color=c, bbox=tuple(b), source=src) for c, b, src in d[s]]
        r.counts[s] = ct.classify_frame(s, r.boxes[s], truth.gts[s], truth.clean[s])
    return r


def held_out(a: jg.Run, b: jg.Run, stems) -> jg.Run:
    r = jg.Run(a.name + " (held out)")
    for s in stems:
        src = b if ct.place_of(s) == HELD_PLACE else a
        r.boxes[s], r.counts[s] = src.boxes[s], src.counts[s]
    return r


def measure(base: jg.Run, cand: jg.Run, truth, stems) -> dict:
    tb, tc = ct.tally(base.counts, stems, truth.placements), ct.tally(cand.counts, stems, truth.placements)
    ch = []
    for s in stems:
        for i, (x, y) in enumerate(zip(base.counts[s].gt, cand.counts[s].gt)):
            if x != y:
                g = truth.gts[s][i]
                ch.append({"stem": s, "i": i, "color": NAME[int(g.color)], "flags": sorted(g.flags), "before": x, "after": y,
                           "kind": "gained" if y == ct.FOUND else "lost" if x == ct.FOUND else "other"})
    newbox = []
    for s in stems:
        had = {(int(b.color), tuple(int(v) for v in b.bbox)) for b in base.boxes[s]}
        for b, st in zip(cand.boxes[s], cand.counts[s].boxes):
            if (int(b.color), tuple(int(v) for v in b.bbox)) not in had:
                newbox.append({"stem": s, "color": NAME[int(b.color)], "bbox": [int(v) for v in b.bbox], "source": b.source, "state": st,
                               "empty": not truth.gts[s], "clean": bool(truth.clean[s])})
    return {"placements": tc.placements, "base_found": tb.found_w, "found": tc.found_w, "base_per_frame": tb.found, "per_frame": tc.found, "barrels": tc.barrels,
            "gained": sum(c["kind"] == "gained" for c in ch), "lost": sum(c["kind"] == "lost" for c in ch), "changes": ch,
            "base_extra": tb.extra_w, "extra": tc.extra_w, "base_clean_empty": tb.clean_empty, "clean_empty": tc.clean_empty,
            "base_cluttered": tb.cluttered_empty_w, "cluttered": tc.cluttered_empty_w, "new_boxes": newbox,
            "frames_changed": sum([(int(b.color), tuple(b.bbox)) for b in base.boxes[s]] != [(int(b.color), tuple(b.bbox)) for b in cand.boxes[s]] for s in stems)}


def enters(m: dict) -> tuple[bool, str]:
    why = []
    if m["found"] - m["base_found"] < 0.5:
        why.append(f"found {m['found'] - m['base_found']:+.2f}, under +0.5")
    if m["gained"] < 3 * m["lost"] or m["gained"] == 0:
        why.append(f"gained {m['gained']} against lost {m['lost']}")
    if m["clean_empty"] > 0:
        why.append(f"{m['clean_empty']} box(es) on a clean empty frame")
    if m["extra"] - m["base_extra"] > 0.5:
        why.append(f"boxes off a barrel {m['extra'] - m['base_extra']:+.2f}")
    if m["cluttered"] > m["base_cluttered"] + 1e-9:
        why.append(f"cluttered-empty boxes {m['base_cluttered']:.2f} -> {m['cluttered']:.2f}")
    return (not why), "; ".join(why)


def main():
    all_stems = C.train_stems(scope_only=False)
    scope = C.train_stems()
    truth = jg.load_truth(all_stems)
    by_group = {}
    for label, key in GROUPS:
        by_group[label] = [s for s in scope if (ct.condition_of(s) in key if isinstance(key, tuple) else (C.lamp_of(ct.condition_of(s)) == key and ct.condition_of(s) not in C.WARM))]
    L = ["# M1b: the judged versions on the clean train photos (stage 1 only)", "",
         "Made by `experiments/2026-12-20_m1b_warm_color/compare.py` from the boxes `check.py --clean` stored. No noise copies, no gate, no flicker run (the coordinator's triage).",
         "Found is out of 219 placements, each barrel once. \"Judge's\" averages brightness 1 in (261 frames); \"in scope\" leaves it out (231 frames) and is what the entry rule reads.",
         "Gained / lost are barrels per frame, in scope. Rule 1's numbers are the same in every leave-one-place-out fit, so its rows are held-out rows as they stand.", ""]
    out = {}
    rows, sets, details, ident = [], [], [], []
    for base, stored in BASES.items():
        folder = f"clean_vs_{base}"
        if not (C.OUT / folder / base / "boxes.json").exists():
            continue
        rb = load_run(folder, base, truth, all_stems)
        st = json.loads((C.ROOT / "results" / stored / "boxes.json").read_text())
        same = sum([(int(b.color), [int(v) for v in b.bbox]) for b in rb.boxes[s]] == [(int(c), [int(v) for v in bb]) for c, bb, _ in st[s]] for s in all_stems)
        ident.append(f"{base}: this run's boxes equal the boxes stored on 2026-12-13 on {same} of {len(all_stems)} frames.")
        mb = measure(rb, rb, truth, scope)
        sets.append(f"| {base} | " + " | ".join(f"{ct.tally(rb.counts, ss, truth.placements).found} of {ct.tally(rb.counts, ss, truth.placements).barrels}" for ss in by_group.values()) + " |")
        rows.append(f"| **{base}** (the base) | - | {ct.tally(rb.counts, all_stems, truth.placements).found_w:.2f} | {mb['found']:.2f} | - | {mb['extra']:.2f} | {mb['clean_empty']} | {mb['cluttered']:.2f} | - | - | - |")
        for add, what, held in ADDS:
            name = base + add
            if not (C.OUT / folder / name / "boxes.json").exists():
                continue
            rc = load_run(folder, name, truth, all_stems)
            variants = [(name, rc, "yes (every fold gives these numbers)" if held is None else "no: fitted on all ten places")]
            if held is not None and (C.OUT / folder / (base + held) / "boxes.json").exists():
                variants.append((name + " (held out)", held_out(rc, load_run(folder, base + held, truth, all_stems), all_stems), "yes (wood desk from the fit without it)"))
            for vname, run, ho in variants:
                mj, ms = measure(rb, run, truth, all_stems), measure(rb, run, truth, scope)
                ok, why = enters(ms)
                cur = C.OUT / "clean_vs_Current" / name / "judge_vs_today.json"
                vs_cur = "-"
                if cur.exists() and "held out" not in vname:
                    j = json.loads(cur.read_text())["clean"]
                    vs_cur = f"{j['verdict']}, {j['base_found']} -> {j['found']} ({j['gained']} / {j['lost']})"
                rows.append(f"| {vname} | {what} | {mj['base_found']:.2f} -> {mj['found']:.2f} ({mj['found'] - mj['base_found']:+.2f}) | {ms['base_found']:.2f} -> {ms['found']:.2f} ({ms['found'] - ms['base_found']:+.2f}) | "
                            f"{ms['gained']} / {ms['lost']} | {ms['base_extra']:.2f} -> {ms['extra']:.2f} | {ms['clean_empty']} | {ms['base_cluttered']:.2f} -> {ms['cluttered']:.2f} | {vs_cur} | {ho} | "
                            f"{'YES' if ok else 'no: ' + why} |")
                sets.append(f"| {vname} | " + " | ".join(f"{ct.tally(run.counts, ss, truth.placements).found} of {ct.tally(run.counts, ss, truth.placements).barrels}" for ss in by_group.values()) + " |")
                details += [f"### {vname} against {base}", "", f"Frames whose boxes differ from the base's: {ms['frames_changed']} of {len(scope)} in scope ({mj['frames_changed']} of {len(all_stems)} with brightness 1).", ""]
                if ms["changes"]:
                    details += ["| frame | barrel | flags | before -> after |", "|---|---|---|---|"]
                    details += [f"| {c['stem']} | {c['i']} {c['color']} | {' '.join(c['flags'])} | {c['before']} -> {c['after']} ({c['kind']}) |" for c in ms["changes"]]
                else:
                    details.append("No barrel changes state.")
                nb = [b for b in ms["new_boxes"] if b["state"] in ct.EXTRA_STATES]
                details += ["", f"New or moved boxes: {len(ms['new_boxes'])}; of them not the one box on their barrel: {len(nb)}." + ("" if not nb else " They are:"), ""]
                details += [f"- {b['stem']}: {b['color']} {b['bbox']} ({b['source']}), {b['state']}" + (", EMPTY FRAME" + (" (clean)" if b["clean"] else " (cluttered)") if b["empty"] else "") for b in nb]
                by_src = defaultdict(int)
                for b in ms["new_boxes"]:
                    by_src[b["source"]] += 1
                details += ["", "New or moved boxes by the step that drew them: " + (", ".join(f"{k} {v}" for k, v in sorted(by_src.items())) or "none") + ".", ""]
                out[vname] = {"base": base, "judge": {k: v for k, v in mj.items() if k not in ("changes", "new_boxes")}, "scope": ms, "enters": ok, "why_not": why, "held_out": ho}
    L += ["| version | what it adds | found, judge's | found, in scope | gained / lost | boxes off a barrel | clean-empty boxes | cluttered-empty boxes | against Current (judge's verdict, found, gained / lost) | held out | enters the finalists by the rule |",
          "|---|---|---|---|---|---|---|---|---|---|---|"] + rows
    L += ["", "The entry rule (fixed by the coordinator before any item had a result): against its own base, brightness 1 out: found up by at least 0.5; gained at least three times lost; no box on a clean empty frame; boxes off a barrel up by at most 0.5; cluttered-empty boxes not up.",
          "The last column applies that rule's numbers only. By this item's own plan (PREREG.md) the versions with rule 2 are STOPPED all the same: they find nothing the primary does not and add a box off a barrel; and no variant is proposed beyond the primary.", "",
          "## Barrels found per frame, by warm-lamp set (in scope)", "", "| version | " + " | ".join(by_group) + " |", "|---|" + "---|" * len(by_group)] + sets
    L += ["", "## Checks", ""] + [f"- {x}" for x in ident]
    L += ["", "## Every change, version by version (in scope)", ""] + details
    (C.OUT / "compare.md").write_text("\n".join(L) + "\n")
    (C.OUT / "compare.json").write_text(json.dumps(out, indent=1))
    print("\n".join(L))


if __name__ == "__main__":
    main()
