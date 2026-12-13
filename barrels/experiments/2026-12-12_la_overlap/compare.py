#!/usr/bin/env python3
"""L-a step 5 (2026-12-12): the judged runs in one page, clause by clause as PREREG.md asks. Reads results only.

    python compare.py            # writes results/2026-12-12_la_overlap/compare.md and prints it

For each version (today_ov, C1s_ov, N10S1_ov) against its base and under both noise models: the clean judge, the noise
seeds against today and against the base, the count gate, the flicker clause against today's stored run and against
the base's own flicker run, the boxes off a barrel, and frame by frame what changed on the clean photos (from
``boxes.json`` with the judge's own counting).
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
NOISES = ("old", "cal")
CN = {1: "orange", 2: "blue"}
RANK = {ct.MISSED: 0, ct.OFF: 1, ct.FOUND: 2}
ORDER = {jg.FAIL: 0, jg.NO_CLEAR: 1, jg.PASS: 2}
EXAMPLE = ("4A8B_lampcool3_wood_occl_04", 2)            # the train example: its blue barrel


def jload(p):
    p = Path(p)
    return json.loads(p.read_text()) if p.exists() else None


def stored(base: str, noise: str, name: str) -> Path:
    return (ROOT / "results" / "versions" / base if noise == "old" else CAL / "versions_cal" / base) / name


def flick_files(noise: str):
    if noise == "old":
        return fk.FLICKER_PATH, fk.MARGINS_PATH
    return CAL / "baseline_cal" / "flicker.json", CAL / "baseline_cal" / "flicker_margins.json"


def base_snap(base: str, noise: str):
    if base == "today":
        return fk.load_baseline(flick_files(noise)[0])
    j = jload(stored(base, noise, "flicker.json"))
    return j["snapshot"] if j else None


def classify(boxes: dict, truth, stems) -> dict:
    return {s: ct.classify_frame(s, [Barrel(c, tuple(b), source=src) for c, b, src in boxes.get(s, [])], truth.gts[s], truth.clean[s]) for s in stems}


def seeds(j) -> str:
    v = [r["verdict"] for r in j["noise"]]
    d = [r["d_found"] for r in j["noise"]]
    return f"{v.count(jg.PASS)} PASS, {v.count(jg.NO_CLEAR)} no clear difference, {v.count(jg.FAIL)} FAIL ({min(d):+.2f} to {max(d):+.2f})"


def main() -> int:
    stems = jg.train_frames()[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    ng = fk.load_margins().not_gated
    census = jload(R / "census.json")
    L = ["# L-a: the add-only overlap rule, judged (2026-12-12)", "",
         "Made by `experiments/2026-12-12_la_overlap/compare.py` from the runs of `run.sh`. Plan and pass rule: `PREREG.md`. "
         "old = the judge's photo noise, cal = the camera-matched noise. Found is out of 219 placements.", ""]
    T = ["| version | noise | found (clean) | seeds PASS of 6 vs today | count gate | flicker clause | boxes off a barrel (clean) | boxes off a barrel, mean of 11 noisy runs | stray boxes that come and go |",
         "|---|---|---|---|---|---|---|---|---|"]
    D: list[str] = []
    for name, base in PAIRS:
        vb_boxes, bb_boxes = jload(R / "versions_old" / name / "boxes.json"), jload(stored(base, "old", "boxes.json"))
        if vb_boxes is None:
            D += [f"## {name}", "", "not run yet", ""]
            continue
        fa, fb = classify(bb_boxes, truth, stems), classify(vb_boxes, truth, stems)
        up, down, moved, d_extra, d_found = [], [], 0, 0, 0
        for s in stems:
            a, b = fa[s], fb[s]
            scope = "" if fk.is_gated(s, ng) else " (brightness 1)"
            for i, (x, y) in enumerate(zip(a.gt, b.gt)):
                if x != y:
                    (up if RANK[y] > RANK[x] else down).append(f"{s}{scope}: {CN[truth.gts[s][i].color]} #{i} {x} -> {y}")
            d_found += b.n_gt(ct.FOUND) - a.n_gt(ct.FOUND)
            if b.extra != a.extra:
                d_extra += b.extra - a.extra
                (down if b.extra > a.extra else up).append(f"{s}{scope}: boxes off a barrel {a.extra} -> {b.extra} ({''.join(sorted(b.boxes))} from {''.join(sorted(a.boxes))})")
            if [(c, tuple(q)) for c, q, _ in bb_boxes.get(s, [])] != [(c, tuple(q)) for c, q, _ in vb_boxes.get(s, [])]:
                moved += 1
        ex = fb[EXAMPLE[0]].gt[[i for i, g in enumerate(truth.gts[EXAMPLE[0]]) if g.color == EXAMPLE[1]][0]]
        want = {(d["stem"], d["color"], d["label"]) for d in census["records"].get(base, []) if cl.let_in(d) and d["kind"] == "loss"} if census else set()
        got = sorted(k for k in want if fb[k[0]].gt[k[2]] == ct.FOUND)
        ok: dict[str, list] = {str(i): [] for i in range(1, 7)}
        for noise in NOISES:
            jt = jload(R / f"versions_{noise}" / name / "judge_vs_today.json")
            if jt is None:
                T.append(f"| {name} | {noise} | not run yet | | | | | | |")
                continue
            vsb = jt if base == "today" else jload(R / f"vs_{base}_{noise}" / name / f"judge_vs_{base}.json")
            bj = None if base == "today" else jload(stored(base, noise, "judge_vs_today.json"))
            gate_text = (R / f"versions_{noise}" / name / "gate.md").read_text() if (R / f"versions_{noise}" / name / "gate.md").exists() else ""
            gate = "PASS" if "RESULT: PASS" in gate_text else "FAIL" if "RESULT" in gate_text else "not run"
            bgate = ""
            if base != "today" and stored(base, noise, "gate.md").exists():
                bgate = "PASS" if "RESULT: PASS" in stored(base, noise, "gate.md").read_text() else "FAIL"
            fpath, mpath = flick_files(noise)
            M = fk.load_margins(mpath)
            snap = jload(R / f"versions_{noise}" / name / "flicker.json")["snapshot"]
            bsnap = base_snap(base, noise)
            res_t = fk.compare(fk.load_baseline(fpath), snap, M)
            res_bt = None if base == "today" else fk.compare(fk.load_baseline(fpath), bsnap, M)
            res_b = fk.compare(bsnap, snap, M)
            clause = "PASS" if res_t.passed else "FAIL (" + ", ".join(r.measure.short for r in res_t.rows if r.status == fk.WORSE) + (res_t.why and "; " + res_t.why) + ")"
            bclause = "PASS" if res_bt is None or res_bt.passed else "FAIL (" + ", ".join(r.measure.short for r in res_bt.rows if r.status == fk.WORSE) + ")"
            gb, gc = res_b.gated
            c = jt["clean"]
            sv = [r["verdict"] for r in jt["noise"]]
            bsv = [r["verdict"] for r in bj["noise"]] if bj else []
            if base == "today":
                if noise == "old":
                    T.append(f"| today | both | {c['base_found']} | | | | {c['base_extra']} | {gb['extra_mean']:.2f} (old) | {gb['strays_blinking']} (old) |")
            else:
                T.append(f"| {base} | {noise} | {bj['clean']['found']} | {bsv.count(jg.PASS)} | {bgate} | {bclause} | {bj['clean']['extra']} | {gb['extra_mean']:.2f} | {gb['strays_blinking']} |")
            T.append(f"| **{name}** | {noise} | {c['found']} | {sv.count(jg.PASS)} | {gate} | {clause} | {c['extra']} | {gc['extra_mean']:.2f} | {gc['strays_blinking']} |")
            worse = [f"{r.measure.short} ({r.describe()})" for r in res_b.rows if r.status == fk.WORSE]
            D += [f"### {name} against {base}, {noise} noise", "",
                  f"- Clean, against today: {c['verdict']}, found {c['base_found']} -> {c['found']} ({c['d_found']:+.2f}), gained / lost {c['gained']} / {c['lost']}, boxes off a barrel {c['base_extra']} -> {c['extra']}, boxes on clean empty frames {c['clean_empty']}.",
                  f"- Seeds against today: {seeds(jt)}" + (f"; the base {base}: {seeds(bj)}." if bj else "."),
                  f"- Against {base}, clean: {vsb['clean']['verdict']}, found {vsb['clean']['base_found']} -> {vsb['clean']['found']} ({vsb['clean']['d_found']:+.2f}), gained / lost {vsb['clean']['gained']} / {vsb['clean']['lost']}, boxes off a barrel {vsb['clean']['base_extra']} -> {vsb['clean']['extra']}.",
                  f"- Against {base}, seeds: {seeds(vsb)}; boxes off a barrel per seed " + ", ".join(f"{r['base_extra']} -> {r['extra']}" for r in vsb["noise"]) + ".",
                  f"- Count gate: {gate}. Flicker clause against today's stored run: {clause}" + (f" (the base: {bclause})." if base != "today" else "."),
                  f"- Flicker against {base}'s own run (brightness 1 out): " + "; ".join(f"{r.measure.short} {r.describe()}" for r in res_b.rows) + (f". NOT COMPARABLE: {res_b.why}" if res_b.why else "."),
                  f"- Found, mean of 11 runs {gb['found_mean']:.1f} -> {gc['found_mean']:.1f}; steady barrels {gb['steady']} -> {gc['steady']}; boxes off a barrel, mean {gb['extra_mean']:.2f} -> {gc['extra_mean']:.2f}; boxes on clean empty frames in the 11 runs {gc['clean_empty']}.", ""]
            ok["1"].append(vsb["clean"]["lost"] == 0 and d_found > d_extra and c["clean_empty"] == 0 and gc["clean_empty"] == 0)
            ok["2"].append(ex == ct.FOUND)
            ok["3"].append(all(r["verdict"] != jg.FAIL for r in vsb["noise"]))
            ok["4"].append(ORDER[c["verdict"]] >= (ORDER[bj["clean"]["verdict"]] if bj else ORDER[jg.NO_CLEAR]) and sv.count(jg.FAIL) <= (bsv.count(jg.FAIL) if bj else 0))
            ok["5"].append(gate == "PASS")
            ok["6"].append((res_t.passed == (res_bt.passed if res_bt is not None else True)) and not worse and not res_b.why)
        verdict = " ".join(f"{k}: {'yes' if v and all(v) else 'NO' if v else '-'}" for k, v in ok.items())
        D += [f"## {name} (base {base}): the clean photos, frame by frame", "",
             f"**Clauses of the pass rule, both noises together:** {verdict}.", "",
             f"Per frame, all {len(stems)} judged frames: strict hits {d_found:+d}, boxes off a barrel {d_extra:+d}; frames whose boxes differ at all: {moved}. "
             f"The census's barrels found: {len(got)} of {len(want)}" + (f" (not found: {', '.join(k[0] + ' ' + CN[k[1]] for k in sorted(want - set(got)))})" if want - set(got) else "") + f". The train example's blue barrel: {ex}.", "",
             "Better: " + ("; ".join(up) if up else "nothing") + ".", "", "Worse: " + ("; ".join(down) if down else "nothing") + ".", ""]
    text = "\n".join(L + T + [""] + D) + "\n"
    (R / "compare.md").write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
