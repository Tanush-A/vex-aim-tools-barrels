#!/usr/bin/env python3
"""PREREG step 4, parts 2 to 4 and 6 (part 1 is tools/judge.py itself; part 5 is gate.py):

- leave one place out, brightness 1 out (the in-scope verdict);
- leave one light out, brightness 1 out;
- six noise seeds, both sides on the same noisy photo, leave-one-place-out templates, brightness 1 out and all frames;
- boxes on clean empty frames (none allowed).

    python judged.py [--versions today,N10S1]   -> results/2026-12-09_hog_verifier/judged.json, judged.md, judge_*/
"""
from __future__ import annotations

import argparse
import json

import numpy as np

import common as C
import data as D
import hog_fit as H

jg, ct, cnd = C.jg, C.ct, C.cnd


def frames_of(stems):
    return {cnd.ORDINARY: list(stems), cnd.EXTREME: [], cnd.EXCLUDED: [], cnd.UNLISTED: []}


def row(j) -> dict:
    b, c = j.total
    lost = [x for x in j.changes if x.judged and x.kind == "lost"]
    gained = [x for x in j.changes if x.judged and x.kind == "gained"]
    return {"verdict": j.result, "found": round(c.found_w, 2), "base_found": round(b.found_w, 2), "d_found": round(c.found_w - b.found_w, 2),
            "lost": len(lost), "gained": len(gained), "lost_list": [f"{x.stem}#{x.index + 1}" for x in lost],
            "extra": round(c.extra_w, 2), "base_extra": round(b.extra_w, 2), "clean_empty": c.clean_empty, "base_clean_empty": b.clean_empty,
            "cluttered_empty": round(c.cluttered_empty_w, 2), "base_cluttered_empty": round(b.cluttered_empty_w, 2),
            "places": {p: [round(bb.found_w, 2), round(cc.found_w, 2)] for p, (bb, cc) in j.places.items()},
            "reason": j.verdict.reason}


def run_from(name, stems, truth, boxes_of) -> "jg.Run":
    r = jg.Run(name)
    for s in stems:
        preds = boxes_of(s)
        r.boxes[s] = preds
        r.counts[s] = ct.classify_frame(s, preds, truth.gts[s], truth.clean[s])
    return r


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--versions", default=",".join(C.VERSIONS))
    a = ap.parse_args()
    vers = a.versions.split(",")
    allst = C.ordinary_stems()
    stems = C.in_scope(allst)
    truth = jg.load_truth(allst)
    fz = np.load(C.OUT / "fits_lopo.npz")
    W = {k[3:]: fz[k] for k in fz.files if k.startswith("w__")}
    T = {k[3:]: float(fz[k]) for k in fz.files if k.startswith("t__")}
    out = json.loads((C.OUT / "judged.json").read_text()) if (C.OUT / "judged.json").exists() else {}
    for v in vers:
        vi = C.VERSIONS.index(v)
        res = out.setdefault(v, {})
        # sanity: the stored states are what the judge's counting gives on the rebuilt boxes
        for s in allst:
            st = ct.classify_frame(s, D.barrels_of(s, vi), truth.gts[s], truth.clean[s]).boxes
            assert tuple(st) == tuple(D.props(s, 0, vi)["state"]), s
        # 2. leave one place out, in scope (fits recomputed by the judge's own loop, live HOG on the photo)
        j = jg.judge(fit=getattr(H, f"fit_{v}"), baseline=getattr(H, f"base_{v}"), name=f"hog_{v}", base_name=v,
                     report_only=False, frames=frames_of(stems), truth=jg.load_truth(stems), out_dir=C.OUT / f"judge_inscope_{v}")
        res["lopo_in_scope"] = row(j)
        print(v, "LOPO in scope:", res["lopo_in_scope"]["verdict"], res["lopo_in_scope"]["d_found"], res["lopo_in_scope"]["base_extra"], "->", res["lopo_in_scope"]["extra"], flush=True)
        # 3. leave one light out, in scope
        lights = sorted({C.light_of(s) for s in stems})
        fl = {L: D.fit([s for s in stems if C.light_of(s) != L]) for L in lights}
        tr = jg.load_truth(stems)
        base = run_from(v, stems, tr, lambda s: D.barrels_of(s, vi))
        cand = run_from(f"hog_{v}_lolo", stems, tr, lambda s: [b for b, x in zip(D.barrels_of(s, vi), (D.props(s, 0, vi)["f"] @ fl[C.light_of(s)].w)) if x >= fl[C.light_of(s)].t])
        j = jg.compare(base, cand, frames_of(stems), tr, lopo=True)
        jg.write(j, C.OUT / f"judge_lolo_{v}")
        res["lolo_in_scope"] = row(j) | {"thresholds": {L: f.t for L, f in fl.items()}}
        print(v, "LOLO:", res["lolo_in_scope"]["verdict"], res["lolo_in_scope"]["d_found"], flush=True)
        # 4. six noise seeds (stored HOG of each box on its noisy photo), LOPO templates
        for scope, ss in (("in_scope", stems), ("all", allst)):
            trs = jg.load_truth(ss)
            rows = []
            for seed in C.SEEDS:
                base = run_from(f"{v} seed {seed}", ss, trs, lambda s: D.barrels_of(s, vi, seed))

                def keep(s, seed=seed):
                    p = C.ct.place_of(s)
                    q = D.props(s, seed, vi)
                    sc = q["f"] @ W[p] if len(q["f"]) else []
                    return [b for b, x in zip(D.barrels_of(s, vi, seed), sc) if x >= T[p]]
                cand = run_from(f"hog_{v} seed {seed}", ss, trs, keep)
                rows.append({"seed": seed} | row(jg.compare(base, cand, frames_of(ss), trs, lopo=True)))
            res[f"seeds_{scope}"] = rows
            print(v, scope, "seeds:", [(r["seed"], r["verdict"], r["d_found"], r["base_extra"], r["extra"]) for r in rows], flush=True)
        out[v] = res
        (C.OUT / "judged.json").write_text(json.dumps(out, indent=1))
    if H.TIMES:
        n = sum(b for b, _ in H.TIMES); sec = np.array([t / b for b, t in H.TIMES])
        out["_time"] = {"boxes": n, "ms_per_box_mean": float(1000 * sum(t for _, t in H.TIMES) / n), "ms_per_box_p95": float(1000 * np.percentile(sec, 95)),
                        "ms_per_frame_mean": float(1000 * np.mean([t for _, t in H.TIMES]))}
        print("time", out["_time"])
    (C.OUT / "judged.json").write_text(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
