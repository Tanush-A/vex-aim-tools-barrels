#!/usr/bin/env python3
"""L-a step 5 (2026-12-12, staged 2026-12-13): the judged runs in one page, clause by clause as PREREG.md and its
amendment 1 ask. Reads results only; a stage that was not run is written as "not run".

    python compare.py            # writes results/2026-12-12_la_overlap/compare.md and prints it

Stage 1 (clean photos, all three versions): the judge against today and against the base, and frame by frame what
changed (from ``boxes.json`` with the judge's own counting). Stage 2 (C1s_ov, old noise): the six seeds, the count
gate, the flicker clause against today's stored run and against C1s's stored run. Stage 3 (C1s_ov, calibrated noise):
the six seeds. Seeds against the base are read as the difference of two runs against today on the same re-shot
photos (this run and the base's stored run), not as a judge verdict of their own.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ceiling as cl  # noqa: E402

from barrels import conditions as cnd, counting as ct, flicker as fk, judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

ROOT = HERE.parents[1]
R = ROOT / "results" / "2026-12-12_la_overlap"
CAL = ROOT / "results" / "2026-12-09_noise_calib"
PAIRS = (("today_ov", "today"), ("C1s_ov", "C1s"), ("N10S1_ov", "N10S1"))
CN = {1: "orange", 2: "blue"}
RANK = {ct.MISSED: 0, ct.OFF: 1, ct.FOUND: 2}
ORDER = {jg.FAIL: 0, jg.NO_CLEAR: 1, jg.PASS: 2}
EXAMPLE = ("4A8B_lampcool3_wood_occl_04", 2)            # the train example: its blue barrel
STAGE = {"old": "stage2_old", "cal": "stage3_cal"}
NOT_RUN = "not run"


def jload(p):
    p = Path(p)
    return json.loads(p.read_text()) if p.exists() else None


def stored(base: str, noise: str, name: str) -> Path:
    return (ROOT / "results" / "versions" / base if noise == "old" else CAL / "versions_cal" / base) / name


def classify(boxes: dict, truth, stems) -> dict:
    return {s: ct.classify_frame(s, [Barrel(c, tuple(b), source=src) for c, b, src in boxes.get(s, [])], truth.gts[s], truth.clean[s]) for s in stems}


def same_boxes(a: dict, b: dict, stems) -> list[str]:
    return [s for s in stems if [(c, tuple(q)) for c, q, _ in a.get(s, [])] != [(c, tuple(q)) for c, q, _ in b.get(s, [])]]


def gate_of(path: Path) -> str:
    if not path.exists():
        return NOT_RUN
    t = path.read_text()
    return "PASS" if "RESULT: PASS" in t else "FAIL" if "RESULT" in t else NOT_RUN


def clause_of(res) -> str:
    return "PASS" if res.passed else "FAIL (" + ", ".join(r.measure.short for r in res.rows if r.status == fk.WORSE) + (("; " + res.why) if res.why else "") + ")"


def main() -> int:
    stems = jg.train_frames()[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    ng = fk.load_margins().not_gated
    M = jg.load_margins()
    census = jload(R / "census.json")
    L = ["# L-a: the add-only overlap rule, stage 1 (the clean photos), 2026-12-13", "",
         "Made by `experiments/2026-12-12_la_overlap/compare.py` from the runs of `run.sh stage1`. Plan, pass rule and the staging: `PREREG.md` "
         "(amendments 1 and 2). Found is out of 219 placements. **Only the clean photos were judged.** The noise seeds, the count gate, the "
         "flicker clause and everything under the calibrated noise are \"not run\": dropped by the coordinator's compute triage, not by a result. "
         "The rows of the bases in the second table are their stored runs, for reference (old = the judge's photo noise, cal = the camera-matched noise).", ""]
    T = ["| version | noise | found (clean) | seeds PASS of 6 vs today | count gate | flicker clause | boxes off a barrel (clean) | boxes off a barrel, seeds (min to max) | stray boxes that come and go |",
         "|---|---|---|---|---|---|---|---|---|"]
    D: list[str] = []
    S = ["### Stage 1: the clean photos, each version against its own base", "",
         "| version | base | found, of 219 | found, base -> version | gained / lost | boxes off a barrel | boxes on clean empty frames | cluttered-empty boxes | the judge against its base | enters the combined finalist (the coordinator's rule) |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for b in ("C1s", "N10S1"):                      # with the rule off the bases must give their stored boxes
        nb, sb = jload(R / "stage1" / b / "boxes.json"), jload(stored(b, "old", "boxes.json"))
        if nb is not None and sb is not None:
            diff = same_boxes(nb, sb, stems)
            L.append(f"- Rule off, `{b}`: boxes equal to the stored `results/versions/{b}/boxes.json` on {len(stems) - len(diff)} of {len(stems)} frames" + (f"; DIFFERENT: {diff}" if diff else "") + ".")
    L.append("")
    for name, base in PAIRS:
        jt = jload(R / "stage1" / name / "judge_vs_today.json")
        if jt is None:
            D += [f"## {name}", "", "stage 1 not run yet", ""]
            continue
        vsb = jt if base == "today" else jload(R / f"stage1_vs_{base}" / name / f"judge_vs_{base}.json")
        vb_boxes, bb_boxes = jload(R / "stage1" / name / "boxes.json"), jload(stored(base, "old", "boxes.json"))
        fa, fb = classify(bb_boxes, truth, stems), classify(vb_boxes, truth, stems)
        up, down, d_extra, d_found = [], [], 0, 0
        for s in stems:
            a, b = fa[s], fb[s]
            scope = "" if fk.is_gated(s, ng) else " (brightness 1)"
            for i, (x, y) in enumerate(zip(a.gt, b.gt)):
                if x != y:
                    (up if RANK[y] > RANK[x] else down).append(f"`{s}`{scope}: {CN[truth.gts[s][i].color]} #{i} {x} -> {y}")
            d_found += b.n_gt(ct.FOUND) - a.n_gt(ct.FOUND)
            if b.extra != a.extra:
                d_extra += b.extra - a.extra
                (down if b.extra > a.extra else up).append(f"`{s}`{scope}: boxes off a barrel {a.extra} -> {b.extra}")
        moved = same_boxes(bb_boxes, vb_boxes, stems)
        ex = fb[EXAMPLE[0]].gt[[i for i, g in enumerate(truth.gts[EXAMPLE[0]]) if g.color == EXAMPLE[1]][0]]
        want = {(d["stem"], d["color"], d["label"]) for d in census["records"].get(base, []) if cl.let_in(d) and d["kind"] == "loss"} if census else set()
        got = {k for k in want if fb[k[0]].gt[k[2]] == ct.FOUND}
        c, cb = jt["clean"], vsb["clean"] if vsb else None
        bj = {n: (None if base == "today" else jload(stored(base, n, "judge_vs_today.json"))) for n in ("old", "cal")}
        base_verdict = bj["old"]["clean"]["verdict"] if bj["old"] else jg.NO_CLEAR
        c1 = cb is not None and cb["lost"] == 0 and d_found > d_extra and c["clean_empty"] == 0
        c2 = ex == ct.FOUND
        c4 = ORDER[c["verdict"]] >= ORDER[base_verdict]
        real_gain = cb is not None and cb["gained"] > cb["lost"] and c["clean_empty"] == 0 and d_extra < cb["gained"]
        # the coordinator's entry rule for the combined finalists (origin/wip/exp-c2, experiments/2026-12-13_c2/PREREG.md)
        c2 = {"found up by 0.5 or more": cb["d_found"] >= 0.5 - 1e-9, "gained at least three times lost": cb["gained"] >= 3 * cb["lost"] and cb["gained"] > 0,
              "no box on a clean empty frame": cb["clean_empty"] == 0, "boxes off a barrel up by at most 0.5": cb["extra"] - cb["base_extra"] <= 0.5 + 1e-9,
              "cluttered-empty boxes not up": cb["cluttered_empty"] <= cb["base_cluttered_empty"] + 1e-9} if cb else {}
        S.append(f"| **{name}** | {base} | {c['found']} | {cb['base_found']} -> {cb['found']} ({cb['d_found']:+.2f}) | {cb['gained']} / {cb['lost']} | {cb['base_extra']} -> {cb['extra']} | "
                 f"{cb['clean_empty']} | {cb['base_cluttered_empty']} -> {cb['cluttered_empty']} | {cb['verdict']} | {'yes' if c2 and all(c2.values()) else 'NO: ' + ', '.join(k for k, v in c2.items() if not v)} |")
        D += [f"## {name} (base {base})", "",
              f"**Stage 1, clean photos.** Against today: {c['verdict']}, found {c['base_found']} -> {c['found']} ({c['d_found']:+.2f}), gained / lost {c['gained']} / {c['lost']}, "
              f"boxes off a barrel {c['base_extra']} -> {c['extra']}, boxes on clean empty frames {c['clean_empty']}, cluttered-empty boxes {c['base_cluttered_empty']} -> {c['cluttered_empty']}."
              + (f" Against {base}: {cb['verdict']}, found {cb['base_found']} -> {cb['found']} ({cb['d_found']:+.2f}), gained / lost {cb['gained']} / {cb['lost']}, "
                 f"boxes off a barrel {cb['base_extra']} -> {cb['extra']}, cluttered-empty boxes {cb['base_cluttered_empty']} -> {cb['cluttered_empty']}." if base != "today" and cb else ""), "",
              "By place, against its base: " + ("; ".join(f"{p} {a} -> {b}" for p, (a, b) in cb["places"].items() if a != b) or "no place changes") + ".", "",
              f"Per frame, all {len(stems)} judged frames, against {base}: strict hits {d_found:+d}, boxes off a barrel {d_extra:+d}; frames whose boxes differ at all: {len(moved)}. "
              f"The census's barrels found: {len(got)} of {len(want)}" + (f" (not found: {', '.join('`' + k[0] + '` ' + CN[k[1]] for k in sorted(want - got))})" if want - got else "")
              + f". The train example's blue barrel: {ex}.", "",
              "Better: " + ("; ".join(up) if up else "nothing") + ".", "", "Worse: " + ("; ".join(down) if down else "nothing") + ".", "",
              f"Clause 1 (nothing lost, more barrels gained than new boxes off a barrel, no box on a clean empty frame): {'yes' if c1 else 'NO'}. "
              f"Clause 2 (the train example): {'yes' if c2 else 'NO'}. Clause 4, clean half (verdict against today not below {base}'s, {base_verdict}): {'yes' if c4 else 'NO'}. "
              f"A real gain against {base} (the test for stage 2): {'yes' if real_gain else 'no'}.", ""]
        if base == "today":
            T.append(f"| today | clean | {c['base_found']} | | | | {c['base_extra']} | | |")
        for noise in ("old", "cal"):
            js = jload(R / STAGE[noise] / name / "judge_vs_today.json")
            b = bj[noise]
            bsv = [r["verdict"] for r in b["noise"]] if b else []
            bex = f"{min(r['extra'] for r in b['noise'])} to {max(r['extra'] for r in b['noise'])}" if b else ""
            bfl = None if base == "today" else jload(stored(base, noise, "flicker.json"))
            if bfl is not None and "snapshot" not in bfl:          # an older stored file: the snapshot itself, or the numbers only
                bfl = {"snapshot": bfl, "summary": {"in_scope": fk.summarize(fk.gated(bfl["frames"], ng))}} if "frames" in bfl else None
            fpath, mpath = (fk.FLICKER_PATH, fk.MARGINS_PATH) if noise == "old" else (CAL / "baseline_cal" / "flicker.json", CAL / "baseline_cal" / "flicker_margins.json")
            FM = fk.load_margins(mpath)
            if b:
                bres = fk.compare(fk.load_baseline(fpath), bfl["snapshot"], FM) if bfl else None
                T.append(f"| {base} | {noise} | {b['clean']['found']} | {bsv.count(jg.PASS)} | {gate_of(stored(base, noise, 'gate.md'))} | {clause_of(bres) if bres else ''} | {b['clean']['extra']} | {bex} | "
                         f"{bfl['summary']['in_scope']['strays_blinking'] if bfl else ''} |")
            if js is None:
                T.append(f"| **{name}** | {noise} | {c['found']} | {NOT_RUN} | {NOT_RUN} | {NOT_RUN} | {c['extra']} | {NOT_RUN} | {NOT_RUN} |")
                D += [f"**{noise} noise: not run** (seeds, count gate, flicker clause).", ""]
                continue
            sv = [r["verdict"] for r in js["noise"]]
            fl = jload(R / STAGE[noise] / name / "flicker.json")
            gate = gate_of(R / STAGE[noise] / name / "gate.md")
            res_t = fk.compare(fk.load_baseline(fpath), fl["snapshot"], FM) if fl else None
            res_b = fk.compare(bfl["snapshot"], fl["snapshot"], FM) if fl and bfl else None
            T.append(f"| **{name}** | {noise} | {js['clean']['found']} | {sv.count(jg.PASS)} | {gate} | {clause_of(res_t) if res_t else NOT_RUN} | {js['clean']['extra']} | "
                     f"{min(r['extra'] for r in js['noise'])} to {max(r['extra'] for r in js['noise'])} | {fl['summary']['in_scope']['strays_blinking'] if fl else NOT_RUN} |")
            D += [f"**{noise} noise ({STAGE[noise]}).** Seeds against today: {sv.count(jg.PASS)} PASS, {sv.count(jg.NO_CLEAR)} no clear difference, {sv.count(jg.FAIL)} FAIL "
                  f"(found {min(r['d_found'] for r in js['noise']):+.2f} to {max(r['d_found'] for r in js['noise']):+.2f})"
                  + (f"; {base}'s stored run: {bsv.count(jg.PASS)} PASS, {bsv.count(jg.NO_CLEAR)} no clear difference, {bsv.count(jg.FAIL)} FAIL." if b else "."), ""]
            if b:
                rows, worst_f, worst_e, same_today = [], 0.0, 0.0, True
                for r in js["noise"]:
                    o = next(x for x in b["noise"] if x["seed"] == r["seed"])
                    same_today &= abs(o["base_found"] - r["base_found"]) < 1e-6 and abs(o["base_extra"] - r["base_extra"]) < 1e-6
                    df, de = r["found"] - o["found"], r["extra"] - o["extra"]
                    worst_f, worst_e = min(worst_f, df), max(worst_e, de)
                    rows.append(f"| {r['seed']} | {r['verdict']} | {o['verdict']} | {o['found']} -> {r['found']} ({df:+.2f}) | {o['extra']} -> {r['extra']} ({de:+.2f}) |")
                JM = M if noise == "old" else jg.load_margins(CAL / "baseline_cal" / "margins.json")
                c3 = worst_f >= -JM.found_loss - 1e-9 and worst_e <= JM.extra_rise + 1e-9
                D += [f"Seed by seed against {base}'s stored run (both against today; today's own numbers on the seeds are {'the same in both runs' if same_today else 'NOT the same in both runs: the two are not one measurement'}):", "",
                      f"| seed | {name} vs today | {base} vs today | found, {base} -> {name} | boxes off a barrel, {base} -> {name} |", "|---|---|---|---|---|"] + rows
                D += ["", f"Clause 3 read this way: found never lower than {base}'s by more than {abs(worst_f):.2f} (margin {JM.found_loss:g}), boxes off a barrel never higher by more than {worst_e:.2f} (margin {JM.extra_rise:g}): "
                      f"{'yes' if c3 else 'NO'}. Clause 4, seeds (no more FAILs than {base}: {bsv.count(jg.FAIL)}): {'yes' if sv.count(jg.FAIL) <= bsv.count(jg.FAIL) else 'NO'}.", ""]
            if res_t is not None:
                D += [f"Count gate: {gate} (clause 5: {'yes' if gate == 'PASS' else 'NO'}). Flicker clause against today's stored run: {clause_of(res_t)}"
                      + (f"; {base}'s: {clause_of(bres)}." if b and bres else "."), ""]
                if res_b is not None:
                    gb, gc = res_b.gated
                    worse = [r.measure.short for r in res_b.rows if r.status == fk.WORSE]
                    D += [f"Flicker against {base}'s own stored run (brightness 1 out): " + "; ".join(f"{r.measure.short} {r.describe()}" for r in res_b.rows)
                          + (f". NOT COMPARABLE: {res_b.why}" if res_b.why else "."), "",
                          f"Found, mean of 11 runs {gb['found_mean']:.1f} -> {gc['found_mean']:.1f}; steady barrels {gb['steady']} -> {gc['steady']}; boxes off a barrel, mean of 11 runs "
                          f"{gb['extra_mean']:.2f} -> {gc['extra_mean']:.2f}; boxes on clean empty frames in the 11 runs {gc['clean_empty']}.", "",
                          f"Clause 6 (the same flicker verdict as {base}, and no measure worse than {base}'s by more than its margin): "
                          f"{'yes' if res_t.passed == bres.passed and not worse and not res_b.why else 'NO' + (' (' + ', '.join(worse) + ')' if worse else '')}.", ""]
    T = ["### Every check, and what was not run", ""] + T
    text = "\n".join(L + S + [""] + T + [""] + D) + "\n"
    (R / "compare.md").write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
