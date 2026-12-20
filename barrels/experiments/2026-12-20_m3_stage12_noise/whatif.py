#!/usr/bin/env python3
"""Step 1, the stop condition (measuring; no judged claim): stage 12 alone run again with a rule, from what
``measure.py`` kept (the masks and boxes stage 12 started from in every frame and run). The picture is made again (the
re-shots are seeded; a version with the still camera gets its median picture) and checked against the stored checksum.
Everything before stage 12 is as it was; what runs after stage 12 in the version (the body proposer) is NOT run
again: its boxes are kept as they were. The judged run (``check.py``) is the real thing.

    python whatif.py No-correction --noise cal --mode flicker --cache DIR --rules candidates.json [--jobs 3]

A rule is ``{"noise": {...}}``: the dict a spec would carry as ``s12_noise`` (``noise12.kept``). The version's own
``s12_solid`` rule stays on, after it. Rule "none" must give back the version's own boxes (checked).

Per rule: the barrels only stage 12 finds (per labelled barrel, the runs it is found in), stage 12's stray boxes
(grouped over the runs as ``flicker.stray_runs`` does), the version's stray boxes that come and go with stage 12's
boxes replaced, found per run at the black table, boxes on the empty frames. Writes
results/2026-12-20_m3_stage12_noise/whatif_<noise>_<mode>/<name>.md and .json.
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
import measure as M  # noqa: E402

from barrels import counting as ct, flicker as fk, geometry as geo, judge as jg, stage12 as s12  # noqa: E402

OUT = ROOT / "results" / "2026-12-20_m3_stage12_noise"
CAM = geo.AIM_4A8B6118_BOXFIT
SCENES = json.loads((ROOT / "results" / "2026-12-09_noise_calib" / "scenes.json").read_text())
BLACK = "home_black"
_W: dict = {}


def _init(name, noise, mode, cache, rules):
    import cv2
    cv2.setNumThreads(1)
    spec = V.spec(name)
    V.make(name)                                # loads the modules the spec needs (the still camera's among them)
    _W.update(name=name, noise=noise, mode=mode, cache=Path(cache) / f"{name}_{noise}_{mode}", rules=rules, spec=spec,
              N=V._arms()._noise12(), memo=None)
    orig = s12.paint_feat

    def memo(frame, b, cfg, info):              # stage 12's paint is the same under every rule: computed once per picture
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
    return sys.modules["r2_tavg"].Still(int(sp["avg"].get("k", 3)), sp["avg"].get("how", "median"))


def one(stem: str) -> dict:
    N, mode = _W["N"], _W["mode"]
    cache = pickle.loads((_W["cache"] / f"{stem}.pkl").read_bytes())
    f0 = jg.load_frame(stem)
    gts, clean = ct.load_gts([stem])
    G = gts[stem]
    st = _still()
    k_still = max(3, st.k) if (st is not None or (_W["spec"].get("x_mask") or {}).get("kind") == "sticky") else 1
    out = {name: [] for name in _W["rules"]}
    for r, feed in enumerate(M.feeds(f0, stem, mode, _W["noise"], k_still)):
        if st is not None and mode == "judge":
            st.reset()
        pic = feed[-1]
        if st is not None:
            for f in feed:
                pic = st.push(f)
        k = cache.get(r)
        _W["memo"] = None
        if k is None:                           # stage 12 had nothing to paint with: the version's boxes stand (filled in by the caller)
            for name in _W["rules"]:
                out[name].append(None)
            continue
        assert M.crc(pic) == k["crc"], f"{stem} run {r}: the picture made again is not the one stage 12 read"
        base = s12.Base(M.unpack(k["mask0"]), M.unpack(k["painted"]), list(k["boxes"]), list(k["boxes10"]))
        others = [b for b in k["final"] if b.source != "stage12"]
        for name, rule in _W["rules"].items():
            res = N.Noise12(k["cfg"], None, CAM, k["det_cfg"], rule=rule.get("noise"), solid=_W["spec"].get("s12_solid")).run(pic, base)
            if not rule.get("noise"):
                was = sorted((tuple(b.bbox), b.color) for b in k["final"] if b.source == "stage12")
                now = sorted((tuple(b.bbox), b.color) for b in res.added)
                assert was == now, f"{stem} run {r}: stage 12 alone does not give back the version's boxes: {was} != {now}"
            boxes = sorted(others + list(res.added), key=lambda b: b.bbox[0])
            c = ct.classify_frame(stem, boxes, G, clean[stem])
            added = []
            for b, s in zip(boxes, c.boxes):
                if b.source != "stage12":
                    continue
                gi = None
                if s in (ct.FOUND, ct.OFF):
                    on = [(ct.on_share(b.bbox, g.bbox), i) for i, g in enumerate(G) if g.color == b.color and c.gt[i] == s and ct.is_on(b, g)]
                    gi = max(on)[1] if on else None
                added.append([int(b.color), [int(v) for v in b.bbox], M.CODE[s], gi])
            out[name].append({"added": added, "found": c.n_gt(ct.FOUND), "n_boxes": len(boxes), "painted": int(res.info.get("painted", 0) or 0),
                              "strays": [[int(b.color), [int(v) for v in b.bbox], b.source] for b, s in zip(boxes, c.boxes) if s == ct.NOTHING]})
    return {"stem": stem, "rules": out}


class _B:
    def __init__(self, color, bb):
        self.color, self.bbox = color, tuple(bb)


def fill(recs: dict, runs_json: dict) -> None:
    """A run stage 12 had nothing to paint with has the version's own boxes under every rule (from ``measure.py``)."""
    for stem, rec in recs.items():
        mine = runs_json[stem]["runs"]
        for name, runs in rec["rules"].items():
            for r, run in enumerate(runs):
                if run is None:
                    runs[r] = {"added": [], "found": mine[r]["found"], "n_boxes": len(mine[r]["boxes"]), "painted": 0,
                               "strays": [[c, bb, src] for c, bb, src, st in mine[r]["boxes"] if st == "N"]}


def summarize(recs: dict, rule: str, n_gt: dict, clean: dict) -> dict:
    a_runs: dict = {}
    s12_distinct = s12_blink = s12_boxes = 0
    s12_place: dict = {}
    v_blink = {"bright": 0, "dim": 0}
    v_blink_12 = {"bright": 0, "dim": 0}
    v_place: dict = {}
    n_runs = len(next(iter(recs.values()))["rules"][rule])
    found = [0] * n_runs
    black = [0] * n_runs
    empty = [0] * n_runs
    empty_cl = [0] * n_runs
    for stem, rec in recs.items():
        runs = rec["rules"][rule]
        place, scene = ct.place_of(stem), SCENES[stem]["scene"]
        for i, r in enumerate(runs):
            found[i] += r["found"]
            if place == BLACK:
                black[i] += r["found"]
            if n_gt[stem] == 0:
                empty[i] += r["n_boxes"]
                empty_cl[i] += r["n_boxes"] if clean[stem] else 0
            for c, bb, stt, gi in r["added"]:
                if stt in "FO" and gi is not None:
                    a_runs.setdefault((stem, gi), set()).add(i)
        g12 = fk.stray_runs([[_B(c, bb) for c, bb, stt, gi in r["added"] if stt == "N"] for r in runs])
        s12_boxes += sum(g12)
        s12_distinct += len(g12)
        s12_blink += sum(1 for n in g12 if n < len(runs))
        if g12:
            s12_place[place] = s12_place.get(place, 0) + len(g12)
        # the version's strays, grouped as the flicker run does; one is "stage 12's" when stage 12 drew it in some run
        groups: list = []
        for i, r in enumerate(runs):
            for c, bb, src in r["strays"]:
                b = _B(c, bb)
                for g in groups:
                    if g[0].color == b.color and ct.is_on(g[0], b):
                        g[1].add(i)
                        g[2].add(src)
                        break
                else:
                    groups.append([b, {i}, {src}])
        for g in groups:
            if len(g[1]) < len(runs):
                v_blink[scene] += 1
                v_place[place] = v_place.get(place, 0) + 1
                if "stage12" in g[2]:
                    v_blink_12[scene] += 1
    by_place: dict = {}
    for (stem, gi) in a_runs:
        by_place[ct.place_of(stem)] = by_place.get(ct.place_of(stem), 0) + 1
    return {"barrels": len(a_runs), "barrel_runs": sum(len(v) for v in a_runs.values()), "barrel_keys": {f"{s}|{g}": sorted(v) for (s, g), v in a_runs.items()},
            "barrels_by_place": by_place, "s12_stray_distinct": s12_distinct, "s12_stray_blinking": s12_blink, "s12_stray_boxes": s12_boxes,
            "s12_strays_by_place": s12_place, "version_blinking": v_blink, "version_blinking_s12": v_blink_12, "version_blinking_by_place": v_place,
            "found": found, "black": black, "empty": empty, "empty_clean": empty_cl}


def table(name: str, noise: str, mode: str, rules: dict, res: dict, n_frames: int) -> list[str]:
    none = res["none"]
    L = [f"# What stage 12 alone would add under each rule: {name}, noise {noise}, {mode} replay ({n_frames} train frames)", "",
         "Stage 12 alone is run again from the stored masks and boxes (whatif.py); what runs after stage 12 in the version is not. Not a judged run.", ""]
    if mode == "flicker":
        L += ["| rule | barrels only stage 12 finds | kept of the version's | at the black table (kept) | their found runs | stage 12's stray boxes that come and go | removed | the version's strays that come and go (bright / dim) | of them stage 12's | found, sum over frames: clean / mean of 10 re-shots | the same at the black table |",
              "|---|---:|---:|---:|---:|---:|---:|---|---:|---|---|"]
    else:
        L += ["| rule | barrels only stage 12 finds | kept of the version's | at the black table (kept) | found at the black table: clean / the six copies | boxes on empty frames: clean / the six copies | on clean empty frames |",
              "|---|---:|---:|---:|---|---|---|"]
    for lab, s in res.items():
        keys, nkeys = set(s["barrel_keys"]), set(none["barrel_keys"])
        kept = len(keys & nkeys)
        bl = sum(1 for k in keys & nkeys if ct.place_of(k.split("|")[0]) == BLACK)
        bl0 = sum(1 for k in nkeys if ct.place_of(k.split("|")[0]) == BLACK)
        rule = json.dumps(rules[lab].get("noise") or {})
        if mode == "flicker":
            vb, v12 = s["version_blinking"], s["version_blinking_s12"]
            rem = none["s12_stray_blinking"] - s["s12_stray_blinking"]
            mean = lambda v: sum(v[1:]) / max(1, len(v) - 1)     # noqa: E731
            L.append(f"| {lab} `{rule}` | {s['barrels']} | {kept} of {len(nkeys)} | {bl} of {bl0} | {s['barrel_runs']} | {s['s12_stray_blinking']} | {rem} | "
                     f"{vb['bright'] + vb['dim']} ({vb['bright']} / {vb['dim']}) | {v12['bright'] + v12['dim']} ({v12['bright']} / {v12['dim']}) | "
                     f"{s['found'][0]} / {mean(s['found']):.1f} | {s['black'][0]} / {mean(s['black']):.1f} |")
        else:
            L.append(f"| {lab} `{rule}` | {s['barrels']} | {kept} of {len(nkeys)} | {bl} of {bl0} | {s['black'][0]} / {' '.join(str(v) for v in s['black'][1:])} | "
                     f"{s['empty'][0]} / {' '.join(str(v) for v in s['empty'][1:])} | {s['empty_clean'][0]} / {' '.join(str(v) for v in s['empty_clean'][1:])} |")
    L.append("")
    for lab, s in res.items():
        L.append(f"- {lab}: barrels by place {s['barrels_by_place']}; stage 12's strays by place {s['s12_strays_by_place']}; the version's strays that come and go by place {s['version_blinking_by_place']}")
        lost = sorted(set(none["barrel_keys"]) - set(s["barrel_keys"]))
        if lost:
            L.append(f"  - barrels lost against none (frame|label index, runs it was found in): {[(k.replace('4A8B_', ''), len(none['barrel_keys'][k])) for k in lost]}")
        new = sorted(set(s["barrel_keys"]) - set(none["barrel_keys"]))
        if new:
            L.append(f"  - barrels new against none: {[(k.replace('4A8B_', ''), len(s['barrel_keys'][k])) for k in new]}")
    return L


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--mode", choices=("flicker", "judge"), default="flicker")
    ap.add_argument("--cache", required=True)
    ap.add_argument("--rules", required=True, help="json (a file or text): {label: {\"noise\": {...}}}")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--tag", default="")
    ap.add_argument("--stems", nargs="*", default=None)
    a = ap.parse_args()
    rules = {"none": {}} | json.loads(Path(a.rules).read_text() if a.rules.endswith(".json") else a.rules)
    cdir = Path(a.cache) / f"{a.name}_{a.noise}_{a.mode}"
    runs_json = json.loads((cdir / "_runs.json").read_text())["frames"]
    stems = [s for s in runs_json if not a.stems or s in set(a.stems) or s.replace("4A8B_", "") in set(a.stems)]
    with Pool(a.jobs, initializer=_init, initargs=(a.name, a.noise, a.mode, a.cache, rules)) as pool:
        recs = {r["stem"]: r for r in pool.imap_unordered(one, stems, chunksize=2)}
    recs = {s: recs[s] for s in stems}
    fill(recs, runs_json)
    gts, clean = ct.load_gts(stems)
    n_gt = {s: len(gts[s]) for s in stems}
    res = {lab: summarize(recs, lab, n_gt, clean) for lab in rules}
    L = table(a.name, a.noise, a.mode, rules, res, len(stems))
    print("\n".join(L))
    out = OUT / f"whatif_{a.noise}_{a.mode}"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{a.name}{a.tag}.md").write_text("\n".join(L) + "\n")
    (out / f"{a.name}{a.tag}.json").write_text(json.dumps({"name": a.name, "noise": a.noise, "mode": a.mode, "rules": rules, "summary": res}))
    (cdir / f"_whatif{a.tag}.json").write_text(json.dumps({"rules": rules, "frames": recs}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
