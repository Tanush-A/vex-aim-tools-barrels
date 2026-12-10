#!/usr/bin/env python3
"""R2 flicker yardstick (PREREG part B): a fair comparison of a version with and without frame averaging.

**Still frames (simulated).** Every train frame is its own still scene, played as W warm-up frames (noise seeds
101..100+W, not counted) and then C counted frames (seeds 1..C). No clean frame anywhere: a noise-free frame in an
averaging buffer would flatter it. Every version sees the same frames. The live tracker runs over the whole sequence
(an arm with hints gets the boxes shown on the frame before). Counted over the C counted frames: per labelled
barrel, found in some and not all ("flickering"), of those found at least once; boxes whose edge moves over 10 % of the
height; shown on/off changes and shown jumps (the tracker); found per run (mean); boxes off a barrel (mean); boxes on
clean empty frames. The warm-up frames are reported apart: found per frame index 1..W (what is seen just after a stop).
Noise: ``--noise full`` = the judge's model (gain within ±3 %, sigma 2.0), ``half`` = gain ±1.5 %, sigma 1.0.

**Recordings (real).** The still stretches of the burst audit (results/2026-12-09_r2_average/audit/audit.json), each
played from its first frame with a fresh detector (empty buffer) and tracker; counted from its 4th frame on (index
3, so a four-frame buffer is full), for every version alike. A "barrel" is a cluster of boxes (same color, on each
other); counted: clusters that come and go, flips, one-frame boxes, shown on/off, shown jumps; and guard resets.

    python yard.py today today_avg4 ... [--noise full|half] [--warm 7] [--count 10] [--jobs 3] [--tag NAME] [--rec-only|--sim-only]
Writes results/2026-12-09_r2_average/yard_<tag>.json and prints the tables.
"""
from __future__ import annotations

import argparse
import json
import sys
import zlib
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
sys.path.insert(0, str(HERE))
import versions as V  # noqa: E402
import audit as AU  # noqa: E402

from barrels import conditions as cnd, counting as ct, io, judge as jg, pipeline as pl, tracker as trk  # noqa: E402

ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-09_r2_average"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
CFG = {"noise": "full", "warm": 7, "count": 10, "rec_from": 3}


REAL = {"gain": 0.012, "sigma": 2.0, "blur": 1.06, "phi": 0.27}   # the "real" model, from the burst audit (PREREG part B)


def real_noise_seq(bgr: np.ndarray, seeds, stem: str) -> list[np.ndarray]:
    """Frames of one still scene with noise shaped like the burst audit's: a gain within ±1.2 % per frame (sd 0.69 %);
    pixel noise of sd 2.0 correlated between neighbours (white noise blurred with a Gaussian of sigma 1.06 px:
    neighbour correlation about 0.8) and between consecutive frames (each frame's noise is 0.27 times the last one's
    plus fresh noise, so a mean of 4 keeps about 0.61 of it, as measured). Seeded per frame by (seed, stem)."""
    import cv2
    h = zlib.crc32(stem.encode())
    phi = REAL["phi"]
    out, e = [], None
    for seed in seeds:
        rng = np.random.default_rng([seed, h])
        g = rng.uniform(1 - REAL["gain"], 1 + REAL["gain"])
        z = cv2.GaussianBlur(rng.normal(0, 1, bgr.shape).astype(np.float32), (0, 0), REAL["blur"])
        z /= z.std()
        e = z if e is None else phi * e + np.sqrt(1 - phi ** 2) * z
        out.append(np.clip(np.rint(bgr.astype(np.float32) * g + REAL["sigma"] * e), 0, 255).astype(np.uint8))
    return out


def noisy_seq(bgr, seeds, stem, noise) -> list[np.ndarray]:
    if noise == "real":
        return real_noise_seq(bgr, seeds, stem)
    return [AU.noisy_bgr(bgr, s, stem, *AU.SIM[noise]) for s in seeds]


def make(name: str):
    """A registered version, or ``BASE+avgK`` = any registered version with the guarded mean of K frames on top,
    built on the fly (no spec file needed): ``yard.py today_rc25 today_rc25+avg4``."""
    if "+avg" in name:
        base, k = name.split("+avg")
        sp = {**V.spec(base), "favg": int(k)}
        d = V.make(sp)
        d.track = sp.get("track", {})
        return d
    return V.make(name)


def _on(a, b) -> bool:
    return a.color == b.color and ct.is_on(a, b)


def play(detect, frames):
    T = trk.Tracker(trk.TrackConfig(**getattr(detect, "track", {})))
    shown: list = []
    raw_all, shown_all = [], []
    for f in frames:
        raw = list(detect(f, hints=tuple(b.bbox for b in shown)))
        shown = T.update(raw)
        raw_all.append(raw)
        shown_all.append(shown)
    return raw_all, shown_all


def sim_task(args):
    name, stem, noise, W, C = args
    detect = make(name)
    f0 = jg.load_frame(stem)
    truth = jg.load_truth([stem])
    gts, clean = truth.gts[stem], truth.clean[stem]
    seeds = [100 + i for i in range(1, W + 1)] + list(range(1, C + 1))
    frames = [pl.Frame.from_image(x) for x in noisy_seq(f0.bgr, seeds, stem, noise)]
    raw, shown = play(detect, frames)
    counts = [ct.classify_frame(stem, r, gts, clean) for r in raw]
    av = getattr(detect, "averager", None)
    out = {"stem": stem, "found": [c.n_gt(ct.FOUND) for c in counts], "extra": [c.extra for c in counts],
           "clean_empty": [c.extra if (not gts and clean) else 0 for c in counts], "barrels": [], "blink": 0,
           "guard_resets": av.resets if av else 0, "shown_n": [len(s) for s in shown]}
    cnt = range(W, W + C)
    for gi, g in enumerate(gts):
        st = [counts[t].gt[gi] == ct.FOUND for t in cnt]
        H = g.bbox[3] - g.bbox[1]
        boxes = []
        for t in cnt:
            on = [b for b in raw[t] if b.color == g.color and ct.on_share(b.bbox, g.bbox) >= ct.ON_SHARE]
            if on:
                boxes.append(max(on, key=lambda b: ct.on_share(b.bbox, g.bbox)).bbox)
        jit = float(np.ptp(np.array(boxes), axis=0).max()) / H if len(boxes) > 1 else 0.0
        sh, sb = [], []
        for t in cnt:
            on = [b for b in shown[t] if b.color == g.color and ct.on_share(b.bbox, g.bbox) >= ct.ON_SHARE]
            sh.append(bool(on))
            sb.append(on[0].bbox if on else None)
        warm_found = [counts[t].gt[gi] == ct.FOUND for t in range(W)]
        warm_shown = [any(b.color == g.color and ct.on_share(b.bbox, g.bbox) >= ct.ON_SHARE for b in shown[t]) for t in range(W)]
        out["barrels"].append({"n_found": sum(st), "jitter": jit,
                               "shown_flips": sum(1 for a, b in zip(sh, sh[1:]) if a != b),
                               "shown_jumps": sum(1 for a, b in zip(sb, sb[1:]) if a and b and max(abs(a[k] - b[k]) for k in range(4)) > 0.1 * H),
                               "warm_found": warm_found, "warm_shown": warm_shown})
    clusters: list[list] = []
    for t in cnt:
        for b, s in zip(raw[t], counts[t].boxes):
            if s != ct.NOTHING:
                continue
            for cl in clusters:
                if _on(cl[0], b):
                    cl.append(b)
                    break
            else:
                clusters.append([b])
    out["blink"] = sum(1 for cl in clusters if len(cl) < C)
    return name, out


def rec_task(args):
    name, sname, files, start = args
    detect = make(name)
    frames = [pl.Frame.from_image(io.load_image(f)) for f in files]
    raw, shown = play(detect, frames)
    av = getattr(detect, "averager", None)
    per = raw[start:]
    fl = AU.flicker(per)               # come and go, flips, one-frame, and its own tracker over the counted frames
    sh = shown[start:]
    s_on = s_jump = 0
    for p, q in zip(sh, sh[1:]):
        s_on += sum(1 for b in q if not any(_on(a, b) for a in p)) + sum(1 for a in p if not any(_on(b, a) for b in q))
        for b in q:
            mm = [a for a in p if _on(a, b)]
            if mm and max(abs(mm[0].bbox[k] - b.bbox[k]) for k in range(4)) > 0.1 * (b.bbox[3] - b.bbox[1]):
                s_jump += 1
    fl["shown_onoff"], fl["shown_jumps"] = s_on, s_jump       # the version's own tracker (its hold), run from frame 0
    fl["guard_resets"] = av.resets if av else 0
    return name, {"stretch": sname, **fl}


def part(rows: list[dict], C: int) -> dict:
    B = [b for r in rows for b in r["barrels"]]
    ever = sum(1 for b in B if b["n_found"] > 0)
    fl = sum(1 for b in B if 0 < b["n_found"] < C)
    many = [b for b in B if b["n_found"] > 1]
    W = len(rows[0]["found"]) - C
    found = np.array([r["found"][W:] for r in rows]).sum(0)
    extra = np.array([r["extra"][W:] for r in rows]).sum(0)
    wf = np.array([[b["warm_found"][t] for b in B] for t in range(W)]).sum(1) if B else []
    ws = np.array([[b["warm_shown"][t] for b in B] for t in range(W)]).sum(1) if B else []
    return {"frames": len(rows), "barrels": len(B), "ever_found": ever, "flickering": fl, "share": round(fl / max(1, ever), 4),
            "flips": sum(min(b["n_found"], C - b["n_found"]) for b in B),
            "edge_moves_over_10": sum(1 for b in many if b["jitter"] > 0.1),
            "shown_onoff": sum(b["shown_flips"] for b in B), "shown_jumps": sum(b["shown_jumps"] for b in B),
            "found_mean": round(float(found.mean()), 2), "found_min": int(found.min()), "stray_mean": round(float(extra.mean()), 2),
            "stray_blinking": sum(r["blink"] for r in rows), "clean_empty": int(sum(sum(r["clean_empty"]) for r in rows)),
            "guard_resets": int(sum(r["guard_resets"] for r in rows)),
            "warm_found": [int(x) for x in wf], "warm_shown": [int(x) for x in ws]}


SIMCOLS = [("flickering", "flickering"), ("ever_found", "ever found"), ("share", "share"), ("flips", "flips"),
           ("edge_moves_over_10", "edge moves >10 %"), ("shown_onoff", "shown on/off"), ("shown_jumps", "shown jumps"),
           ("found_mean", "found, mean"), ("stray_mean", "off a barrel, mean"), ("stray_blinking", "blinking strays"),
           ("clean_empty", "clean-empty boxes"), ("guard_resets", "guard resets")]
RECCOLS = [("come_go", "come and go"), ("flips", "flips"), ("one_frame", "one-frame"), ("boxes_per_frame", "boxes/frame"),
           ("shown_onoff", "shown on/off"), ("shown_jumps", "shown jumps"), ("guard_resets", "guard resets")]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--noise", default="full", choices=sorted(AU.SIM) + ["real"])
    ap.add_argument("--warm", type=int, default=7)
    ap.add_argument("--count", type=int, default=10)
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--tag", default="")
    ap.add_argument("--rec-only", action="store_true")
    ap.add_argument("--sim-only", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="smoke test: about this many frames")
    a = ap.parse_args()
    tag = a.tag or f"{a.noise}_{'_'.join(a.names)}"
    stems = [] if a.rec_only else sorted(jg.train_frames()[cnd.ORDINARY])
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    aud = json.loads((OUT / "audit" / "audit.json").read_text())
    files_of = {c["clip"]: [str(p) for p in sorted((AU.RECS / c["clip"]).glob("frame_*.png"))] for c in aud["clips"]}
    rec_tasks = [] if a.sim_only else [(n, s["stretch"], files_of[s["clip"]][s["i0"]:s["i1"]], CFG["rec_from"])
                                       for n in a.names for s in aud["stretches"]]
    sim_tasks = [(n, s, a.noise, a.warm, a.count) for n in a.names for s in stems]
    got = {n: {"sim": [], "rec": []} for n in a.names}
    with Pool(a.jobs) as pool:
        for n, out in pool.imap_unordered(rec_task, rec_tasks):
            got[n]["rec"].append(out)
        for n, out in pool.imap_unordered(sim_task, sim_tasks, chunksize=2):
            got[n]["sim"].append(out)
    res = {"cfg": {"noise": a.noise, "warm": a.warm, "count": a.count, "rec_from": CFG["rec_from"], "limit": a.limit}, "versions": {}}
    L = []
    for n in a.names:
        r = {}
        if got[n]["sim"]:
            S = got[n]["sim"]
            r["sim"] = {"in_scope": part([x for x in S if not any(d in x["stem"] for d in DIM1)], a.count), "all": part(S, a.count)}
        if got[n]["rec"]:
            R = sorted(got[n]["rec"], key=lambda x: x["stretch"])
            r["rec"] = R
            r["rec_total"] = {k: round(sum(x[k] for x in R), 3) for k, _ in RECCOLS}
        res["versions"][n] = r
        (OUT / "yard").mkdir(parents=True, exist_ok=True)
        (OUT / "yard" / f"{tag}__{n}.json").write_text(json.dumps({"cfg": res["cfg"], "summary": r, "sim": got[n]["sim"]}, default=float))
    if not a.rec_only:
        for sc, title in (("in_scope", "brightness 1 left out"), ("all", "every train frame")):
            L += [f"## Still frames, noise {a.noise}, {a.warm} warm-up + {a.count} counted, {title}", "",
                  "| version | " + " | ".join(t for _, t in SIMCOLS) + " |", "|" + "---|" * (len(SIMCOLS) + 1)]
            for n in a.names:
                L.append(f"| {n} | " + " | ".join(str(res['versions'][n]['sim'][sc][k]) for k, _ in SIMCOLS) + " |")
            L += ["", "Warm-up (found per frame index 1..W; shown per frame index):", ""]
            for n in a.names:
                v = res["versions"][n]["sim"][sc]
                L.append(f"- {n}: found {v['warm_found']}; shown {v['warm_shown']}")
            L.append("")
    if not a.sim_only:
        L += ["## Recordings: still stretches (counted from the 4th frame)", "", "| version | " + " | ".join(t for _, t in RECCOLS) + " |",
              "|" + "---|" * (len(RECCOLS) + 1)]
        for n in a.names:
            L.append(f"| {n} | " + " | ".join(str(res['versions'][n]['rec_total'][k]) for k, _ in RECCOLS) + " |")
        L += ["", "Per stretch (come and go / flips / one-frame / shown on-off / shown jumps / guard resets):", ""]
        for i, s in enumerate(aud["stretches"]):
            L.append(f"- {s['stretch']}: " + "; ".join(
                f"{n} {x['come_go']}/{x['flips']}/{x['one_frame']}/{x['shown_onoff']}/{x['shown_jumps']}/{x['guard_resets']}"
                for n in a.names for x in res["versions"][n]["rec"] if x["stretch"] == s["stretch"]))
    text = "\n".join(L)
    (OUT / "yard" / f"{tag}.md").write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
