#!/usr/bin/env python3
"""Step 1, the stop condition (measuring; no judged claim): stage 12 alone re-run with a rule, from what ``clumps.py
--cache`` kept (the masks and boxes stage 12 started from in every frame and run of the flicker replay). The picture is
made again (the re-shots are seeded; a version with a still camera gets its median picture) and checked against the
stored checksum. Everything before stage 12 is as it was; what runs after stage 12 in the version (C1s's body proposer)
is NOT run again: its boxes are kept as they were. The judged run (``check.py``) is the real thing.

    python whatif.py C1s --noise cal --cache DIR --rules '{"none": {}, "solid": {"core": 1.0}}' [--jobs 3]

Per rule: the boxes stage 12 adds, split into barrels only stage 12 finds (per labelled barrel, the runs it is found
in) and stray boxes (grouped over the runs as ``flicker.stray_runs`` does); the version's stray boxes that come and go
with stage 12's boxes replaced; found at the black table per run. Writes results/2026-12-12_lb_specks/whatif_<noise>/<name>.json
and prints a table. Rule "none" must give back the version's own boxes (checked).
"""
from __future__ import annotations

import argparse
import json
import pickle
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
sys.path.insert(0, str(HERE))
import versions as V  # noqa: E402
import clumps as C  # noqa: E402

from barrels import counting as ct, flicker as fk, geometry as geo, judge as jg, stage12 as s12  # noqa: E402

OUT = ROOT / "results" / "2026-12-12_lb_specks"
CAM = geo.AIM_4A8B6118_BOXFIT
_W: dict = {}


def _init(name, noise, cache, rules):
    import cv2
    cv2.setNumThreads(1)
    _W.update(name=name, noise=noise, cache=Path(cache) / f"{name}_{noise}", rules=rules, spec=V.spec(name), solid=V._arms()._solid(), memo=None)
    orig = s12.paint_feat

    def memo(frame, b, cfg, info):          # stage 12's paint is the same under every rule: computed once per picture
        if _W["memo"] is None:
            i: dict = {}
            _W["memo"] = (orig(frame, b, cfg, i), i)
        p, i = _W["memo"]
        info.update(i)
        return None if p is None else p.copy()
    s12.paint_feat = memo


def _still():
    sp = _W["spec"]
    if not sp.get("avg"):
        return None
    V.make(_W["name"])                          # loads r2_tavg
    return sys.modules["r2_tavg"].Still(int(sp["avg"].get("k", 3)), sp["avg"].get("how", "median"))


def one(stem: str) -> dict:
    S = _W["solid"]
    cache = pickle.loads((_W["cache"] / f"{stem}.pkl").read_bytes())
    f0 = jg.load_frame(stem)
    frames = [f0] + [fk.reshot(f0, s, stem, _W["noise"]) for s in fk.SEEDS]
    gts, clean = ct.load_gts([stem])
    G = gts[stem]
    st = _still()
    out = {name: {"runs": []} for name in _W["rules"]}
    tables = []
    for r, f in enumerate(frames):
        pic = st.push(f) if st is not None else f
        k = cache.get(r)
        _W["memo"] = None
        base = None
        if k is not None:
            assert C.crc(pic) == k["crc"], f"{stem} run {r}: the picture made again is not the one stage 12 read"
            base = s12.Base(C.unpack(k["mask0"]), C.unpack(k["painted"]), list(k["boxes"]), list(k["boxes10"]))
        tables.append(S.table_near(pic, base, k["cfg"], CAM) if base is not None else None)
        for name, rule in _W["rules"].items():
            if k is None:                       # stage 12 had nothing to paint with: the version's boxes stand (not kept: no stage 12 box among them)
                out[name]["runs"].append(None)
                continue
            res = S.Solid12(k["cfg"], None, CAM, k["det_cfg"], rule=rule).run(pic, base)
            others = [b for b in k["final"] if b.source != "stage12"]
            boxes = sorted(others + list(res.added), key=lambda b: b.bbox[0])
            c = ct.classify_frame(stem, boxes, G, clean[stem])
            if not rule:
                was = sorted((tuple(b.bbox), b.color) for b in k["final"] if b.source == "stage12")
                now = sorted((tuple(b.bbox), b.color) for b in res.added)
                assert was == now, f"{stem} run {r}: stage 12 alone does not give back the version's boxes: {was} != {now}"
            added = []
            for b, s in zip(boxes, c.boxes):
                if b.source != "stage12":
                    continue
                gi = None
                if s in (ct.FOUND, ct.OFF):
                    on = [(ct.on_share(b.bbox, g.bbox), i) for i, g in enumerate(G) if g.color == b.color and c.gt[i] == s]
                    gi = max(on)[1] if on else None
                added.append([b.color, list(b.bbox), C.CODE[s], gi])
            out[name]["runs"].append({"added": added, "found": c.n_gt(ct.FOUND), "strays": [[b.color, list(b.bbox), b.source] for b, s in zip(boxes, c.boxes) if s == ct.NOTHING]})
    return {"stem": stem, "n": len(frames), "rules": out, "table": tables}


def table_lines(recs: dict) -> list[str]:
    """Option 2, measuring: per place, how near the table's color is to the nearer barrel color (``solid.table_near``),
    and how many of stage 12's boxes (the version's own, rule "none") are in frames with a near table."""
    import numpy as np
    by: dict = {}
    for stem, rec in recs.items():
        p = by.setdefault(ct.place_of(stem), {"n": 0, "two": 0, "ok": 0, "m": [], "A": [], "B": []})
        for r, tn in enumerate(rec["table"]):
            if tn is None:
                continue
            p["n"] += 1
            p["two"] += tn["refs"] == 2
            p["ok"] += bool(tn["ratio"])
            m = min(tn["ratio"].values()) if tn["ratio"] else None
            if m is not None:
                p["m"].append(m)
            run = rec["rules"]["none"]["runs"][r]
            for c, bb, st, gi in (run["added"] if run else []):
                if st in "FO":
                    p["A"].append(m)
                elif st == "N":
                    p["B"].append(m)

    def under(v, k):
        return sum(1 for x in v if x is not None and x < k)
    L = ["", "## Option 2, measuring: the table's color against the barrel colors stage 12 reads (distance to the nearer one, as a share of d)", "",
         "| place | frames x runs with stage 12 | two colors referenced | table read | nearest share: 10 / 50 / 90 % | barrels only stage 12 finds, box-runs | of them table within 0.35 / 0.5 | stray boxes of stage 12, box-runs | of them table within 0.35 / 0.5 |",
         "|---|---:|---:|---:|---|---:|---|---:|---|"]
    tot = {"n": 0, "two": 0, "ok": 0, "m": [], "A": [], "B": []}
    for place in sorted(by):
        for k, v in by[place].items():
            tot[k] += v
    for place, p in list(sorted(by.items())) + [("all", tot)]:
        q = " / ".join(f"{x:.2f}" for x in np.percentile(p["m"], [10, 50, 90])) if p["m"] else "-"
        L.append(f"| {place} | {p['n']} | {p['two']} | {p['ok']} | {q} | {len(p['A'])} | {under(p['A'], 0.35)} / {under(p['A'], 0.5)} | {len(p['B'])} | {under(p['B'], 0.35)} / {under(p['B'], 0.5)} |")
    return L


class _B:
    def __init__(self, color, bb):
        self.color, self.bbox = color, tuple(bb)


def summarize(recs: dict, rule: str, base_strays: dict | None = None) -> dict:
    """Numbers of one rule over the frames (runs without a stage 12 call have no stage 12 box under any rule)."""
    a_runs, a_clean, b_boxes, b_clean, b_groups, b_blink = {}, 0, 0, 0, 0, 0
    place_a, place_b = {}, {}
    for stem, rec in recs.items():
        runs = rec["rules"][rule]["runs"]
        per_run = [[_B(c, bb) for c, bb, st, gi in (r["added"] if r else []) if st == "N"] for r in runs]
        for i, r in enumerate(runs):
            for c, bb, st, gi in (r["added"] if r else []):
                if st in "FO":
                    a_runs.setdefault((stem, gi), set()).add(i)
                    a_clean += i == 0
        g = fk.stray_runs(per_run)
        b_boxes += sum(len(p) for p in per_run)
        b_clean += len(per_run[0])
        b_groups += len(g)
        b_blink += sum(1 for n in g if n < rec["n"])
        if g:
            place_b[ct.place_of(stem)] = place_b.get(ct.place_of(stem), 0) + len(g)
    for (stem, gi), rs in a_runs.items():
        place_a[ct.place_of(stem)] = place_a.get(ct.place_of(stem), 0) + 1
    return {"barrels": len(a_runs), "barrel_runs": sum(len(v) for v in a_runs.values()), "barrels_clean": a_clean, "barrel_keys": {f"{s}|{g}": sorted(v) for (s, g), v in a_runs.items()},
            "stray_boxes": b_boxes, "stray_clean": b_clean, "stray_distinct": b_groups, "stray_blinking": b_blink, "barrels_by_place": place_a, "strays_by_place": place_b}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--cache", required=True)
    ap.add_argument("--rules", required=True, help="json: {label: rule}")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--tag", default="")
    ap.add_argument("--only-s12", action="store_true", help="only the frames where the version's stage 12 added or refused a box in some run (reads clumps_<noise>/<name>.json)")
    a = ap.parse_args()
    rules = {"none": {}} | json.loads(Path(a.rules).read_text() if a.rules.endswith(".json") else a.rules)
    cdir = Path(a.cache) / f"{a.name}_{a.noise}"
    stems = [s for s in fk.gate_stems() if fk.is_gated(s) and (cdir / f"{s}.pkl").exists()]
    if a.only_s12:
        fr = json.loads((OUT / f"clumps_{a.noise}" / f"{a.name}.json").read_text())["frames"]
        stems = [s for s in stems if any(run.get("s12") for run in fr[s]["runs"])]
    with Pool(a.jobs, initializer=_init, initargs=(a.name, a.noise, a.cache, rules)) as pool:
        recs = {r["stem"]: r for r in pool.imap_unordered(one, stems, chunksize=2)}
    recs = {s: recs[s] for s in stems}
    res = {name: summarize(recs, name) for name in rules}
    none = res["none"]
    L = [f"# What stage 12 alone would add under each rule, {a.name}, noise {a.noise} ({len(stems)} gated train frames"
         f"{', only those with a stage 12 box in some run' if a.only_s12 else ''}, 11 runs each)", "",
         "Stage 12 alone is run again from the stored masks and boxes (whatif.py); what runs after stage 12 in the version is not. Not a judged run.", "",
         "| rule | barrels only stage 12 finds (distinct) | kept of the version's | their found runs | on the clean photo | stray boxes of stage 12 (distinct) | that come and go | stray boxes, all runs | on the clean photo |",
         "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for name, s in res.items():
        kept = len(set(s["barrel_keys"]) & set(none["barrel_keys"]))
        L.append(f"| {name} `{json.dumps(rules[name])}` | {s['barrels']} | {kept} of {none['barrels']} | {s['barrel_runs']} | {s['barrels_clean']} | {s['stray_distinct']} | {s['stray_blinking']} | {s['stray_boxes']} | {s['stray_clean']} |")
    L.append("")
    for name, s in res.items():
        L.append(f"- {name}: barrels by place {s['barrels_by_place']}; strays by place {s['strays_by_place']}")
        lost = sorted(set(none["barrel_keys"]) - set(s["barrel_keys"]))
        if lost:
            L.append(f"  - barrels lost against none (frame|label index, runs it was found in): {[(k, len(none['barrel_keys'][k])) for k in lost]}")
        new = sorted(set(s["barrel_keys"]) - set(none["barrel_keys"]))
        if new:
            L.append(f"  - barrels new against none: {[(k, len(s['barrel_keys'][k])) for k in new]}")
    L += table_lines(recs)
    print("\n".join(L))
    out = OUT / f"whatif_{a.noise}"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{a.name}{a.tag}.md").write_text("\n".join(L) + "\n")
    (out / f"{a.name}{a.tag}.json").write_text(json.dumps({"name": a.name, "noise": a.noise, "rules": rules, "summary": res, "frames": recs}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
