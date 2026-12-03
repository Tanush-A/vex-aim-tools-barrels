"""Flicker, part (b) (TODO F1; Tanush 2026-12-02): which checks flip a barrel between frames. Measuring only.

Two sources of "the same scene, a tiny change":
1. **Photo noise** on every train frame: the clean photo and seeds 1..N of the camera-like noise of
   experiments/2026-12-01_noise_contrast (one gain 0.97..1.03 a frame, Gaussian sigma 2 per channel). A true barrel
   flickers when it is found in some runs and not in others.
2. **The tm rec sequences** (data/recordings, not in any split, no labels): a barrel flickers when it has a box in
   frame t-1 and in frame t+1 (same color, on each other) and none on it in frame t (a gap). The box of frame t-1 is
   taken as the barrel's place in frame t.

For every flip (a run or frame where the barrel is not found, while it is found in others) the attribution names
- the stage that draws its box when it is found (stage 3 with its rule, close-up, cap, pair, half, or 11/... = stage 11);
- what happened in the run where it is lost: its box moved off (which edge), a wrong-color box, or no box, and then
  the check that dropped it: the color step lost a color (under 0.1 of the box), the reason log of stages 1-10 on it
  (with the numbers compared), and for stage-11 barrels the contrast candidate (none: best strength and share there;
  refused: the reasons; painted: the re-run's reason).
Also: boxes on no barrel that come and go, and how much a found box's edges move between runs.

    python barrels/experiments/2026-12-03_flicker/run.py [--seeds 10] [--jobs 8] [--check]
Writes results/2026-12-03_flicker/{summary.md,flips.csv,jitter.csv}.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import zlib
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ftrace as tr  # noqa: E402

from barrels import contrast as cn, counting as ct, io, judge, pipeline as pl  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "2026-12-03_flicker"
RECS = ROOT / "data" / "recordings"
GAIN, SIGMA = 0.03, 2.0
NAMES = {cn.ORANGE: "orange", cn.BLUE: "blue"}
ORDER = ("barrel", "stripe", "half", "piece", "cap", "verify", "pair")
SKIP = {"kept", "found", "duplicate"}


def noisy(frame, seed: int, stem: str):
    rng = np.random.default_rng([seed, zlib.crc32(stem.encode())])
    x = frame.bgr.astype(np.float32) * rng.uniform(1 - GAIN, 1 + GAIN) + rng.normal(0, SIGMA, frame.bgr.shape)
    return pl.Frame.from_image(np.clip(np.rint(x), 0, 255).astype(np.uint8))


def on_true(bbox, g) -> bool:
    return ct.on_share(tuple(bbox), tuple(g)) >= ct.ON_SHARE


def _vals(e: dict) -> str:
    return " ".join(f"{k}={round(v, 2) if isinstance(v, float) else v}" for k, v in e.items()
                    if k not in ("stage", "why", "bbox", "body", "box", "evidence") and not isinstance(v, (list, tuple, dict)))


def telling(log, gbox) -> tuple[str, str]:
    hits = [e for e in log if "bbox" in e and e["why"] not in SKIP and on_true(e["bbox"], gbox)]
    if not hits:
        return "no entry", ""
    rank = {k: i for i, k in enumerate(ORDER)}
    e = min(hits, key=lambda e: rank.get(e["stage"], len(ORDER)))
    return f"{e['stage']}/{e['why']}", _vals(e)


def attribute(t: dict, gbox, color, shape) -> dict:
    """Why a barrel at ``gbox`` has no good box in the run traced in ``t``."""
    body, stripe = tr.color_shares(t["mask"], gbox, color)
    on_same = [(b, s) for b, s in zip(t["boxes"], t["stages"]) if b.color == color and on_true(b.bbox, gbox)]
    on_other = [(b, s) for b, s in zip(t["boxes"], t["stages"]) if b.color != color and on_true(b.bbox, gbox)]
    out = {"body_share": round(body, 2), "stripe_share": round(stripe, 2)}
    if on_same:
        b, s = on_same[0]
        d = [b.bbox[i] - gbox[i] for i in range(4)]
        h = gbox[3] - gbox[1]
        edges = [n for n, v in zip(("left", "top", "right", "bottom"), d) if abs(v) > 0.1 * h]
        return {**out, "what": "box off", "check": f"edges moved: {'+'.join(edges) or 'iou'}", "values": f"d={d} by {s}"}
    what = "wrong color box" if on_other else "no box"
    if body < 0.1 or stripe < 0.1:
        check = "color step: " + " and ".join(k for k, v in (("body", body), ("stripe", stripe)) if v < 0.1) + " lost"
        vals = ""
    else:
        check, vals = telling(t["log1"], gbox)
        check = "1-10 " + check
    mine = [c for c in t["cands"] if c.color == color and cn._inside(gbox, c.x, c.row)]
    if not mine:
        st, sh = tr.best_response(t["resp"], gbox, color, shape)
        c11 = "11 no candidate" if not (sh >= tr.CCFG.width_share and st >= tr.CCFG.strength_min) else "11 suppressed"
        v11 = f"best strength={st:.2f} (min {tr.CCFG.strength_min}) best share={sh:.2f} (min {tr.CCFG.width_share})"
    else:
        c = max(mine, key=lambda c: c.strength)
        if not c.info.get("painted"):
            c11, v11 = "11 refused: " + "+".join(c.info.get("reasons", []) or ["nothing painted"]), f"strength={c.strength:.2f}"
        else:
            r2, v2 = telling(t["log2"], gbox)
            c11, v11 = f"11 painted, re-run: {r2}", f"strength={c.strength:.2f} {v2}"
    return {**out, "what": what, "check": check, "values": vals, "c11": c11, "v11": v11}


def found_stage(t: dict, gbox, color) -> tuple[str, tuple] | None:
    for b, s in zip(t["boxes"], t["stages"]):
        if b.color == color and on_true(b.bbox, gbox):
            return s, b.bbox
    return None


# ---------------------------------------------------------------- 1. photo noise on train frames

def noise_work(args) -> list[dict]:
    stem, gts, clean, seeds = args
    frame = judge.load_frame(stem)
    runs = {}
    for s in [0] + list(seeds):
        f = frame if s == 0 else noisy(frame, s, stem)
        t = tr.trace(f)
        fc = ct.classify_frame(stem, t["boxes"], gts, clean)
        runs[s] = (t, fc)
    shape = frame.rgb.shape
    rows = []
    for gi, g in enumerate(gts):
        states = {s: fc.gt[gi] for s, (t, fc) in runs.items()}
        found = [s for s, v in states.items() if v == ct.FOUND]
        stages = Counter()
        boxes = []
        for s in found:
            fs = found_stage(runs[s][0], g.bbox, g.color)
            if fs:
                stages[fs[0]] += 1
                boxes.append(fs[1])
        jit = np.ptp(np.array(boxes), axis=0).tolist() if len(boxes) > 1 else [0, 0, 0, 0]
        base = {"stem": stem, "place": ct.place_of(stem), "condition": ct.condition_of(stem), "color": NAMES[g.color],
                "gt": list(g.bbox), "height": g.bbox[3] - g.bbox[1], "n_runs": len(runs), "n_found": len(found),
                "found_by": "|".join(f"{k}x{v}" for k, v in stages.most_common()), "jitter": jit}
        if 0 < len(found) < len(runs):
            for s, v in states.items():
                if v != ct.FOUND:
                    rows.append({**base, "kind": "flip", "seed": s, **attribute(runs[s][0], g.bbox, g.color, shape)})
        else:
            rows.append({**base, "kind": "steady" if found else "never"})
    # boxes on no barrel that come and go
    extra = defaultdict(list)
    for s, (t, fc) in runs.items():
        for b, st, state in zip(t["boxes"], t["stages"], fc.boxes):
            if state == ct.NOTHING:
                extra[(b.color,) + tuple(int(round(v / 8)) for v in b.bbox)].append((s, st))
    for k, v in extra.items():
        rows.append({"stem": stem, "place": ct.place_of(stem), "kind": "extra", "color": NAMES[k[0]],
                     "n_runs": len(runs), "n_found": len({s for s, _ in v}), "found_by": "|".join(sorted({st for _, st in v}))})
    return rows


# ---------------------------------------------------------------- 2. the recordings

def rec_work(seq: Path) -> list[dict]:
    files = sorted(seq.glob("frame_*.png"))
    traces = []
    for f in files:
        frame = pl.Frame.from_image(io.load_image(f))
        t = tr.trace(frame)
        t["shape"] = frame.rgb.shape
        traces.append(t)
    rows = []
    name = f"{seq.parent.name}/{seq.name}"
    for i in range(1, len(traces) - 1):
        a, b, c = traces[i - 1], traces[i], traces[i + 1]
        for ba, sa in zip(a["boxes"], a["stages"]):
            if not any(bc.color == ba.color and ct.is_on(bc, ba) for bc in c["boxes"]):
                continue
            hit = [(bb, sb) for bb, sb in zip(b["boxes"], b["stages"]) if bb.color == ba.color and ct.is_on(bb, ba)]
            base = {"seq": name, "frame": i, "color": NAMES[ba.color], "gt": list(ba.bbox), "found_by": sa,
                    "height": ba.bbox[3] - ba.bbox[1]}
            if hit:
                bb, sb = hit[0]
                rows.append({**base, "kind": "kept", "stage_now": sb, "move": [bb.bbox[k] - ba.bbox[k] for k in range(4)]})
            else:
                rows.append({**base, "kind": "gap", **attribute(b, ba.bbox, ba.color, b["shape"])})
        for bb, sb in zip(b["boxes"], b["stages"]):
            if not any(x.color == bb.color and ct.is_on(x, bb) for x in a["boxes"] + c["boxes"]):
                rows.append({"seq": name, "frame": i, "kind": "blip", "color": NAMES[bb.color], "gt": list(bb.bbox), "found_by": sb})
    # what the 3-of-4 tracker shows: on/off changes of shown tracks
    from barrels import tracker as trk
    T = trk.Tracker()
    shown_prev: set = set()
    flips = 0
    for t in traces:
        shown = T.update(t["boxes"])
        ids = {(b.color,) + tuple(int(round(v / 20)) for v in b.bbox) for b in shown}
        flips += len(ids ^ shown_prev)
        shown_prev = ids
    rows.append({"seq": name, "kind": "summary", "frames": len(traces), "raw_boxes": sum(len(t["boxes"]) for t in traces)})
    return rows


def _arm_init(arm):
    if arm:
        import dataclasses
        import arms as A
        sp = A.ARMS[arm]
        tr.DCFG = dataclasses.replace(tr.DCFG, **sp.get("det", {}))
        tr.CCFG = dataclasses.replace(tr.CCFG, **sp.get("contrast", {}))


def check(stems) -> int:
    bad = 0
    for s in stems:
        f = judge.load_frame(s)
        a = [(b.color, tuple(b.bbox)) for b in tr.trace(f)["boxes"]]
        b = [(b.color, tuple(b.bbox)) for b in pl.detect_frame(f)]
        if a != b:
            bad += 1
            print("MISMATCH", s, a, b)
    print(f"check: {len(stems) - bad} of {len(stems)} frames identical")
    return bad


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=10)
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--arm", default=None, help="trace an arm of arms.py (its DetConfig and ContrastConfig numbers; no hints)")
    a = ap.parse_args()
    global OUT
    if a.arm:
        OUT = OUT / f"diag_{a.arm}"
    stems = sorted(judge.train_frames()["ordinary"])
    if a.check:
        return 1 if check(stems) else 0
    truth = judge.load_truth(stems)
    seeds = list(range(1, a.seeds + 1))
    work = [(s, truth.gts[s], truth.clean[s], seeds) for s in stems]
    seqs = sorted(p for p in RECS.glob("*/*") if p.is_dir())
    with Pool(a.jobs, initializer=_arm_init, initargs=(a.arm,)) as pool:
        rec_rows = [r for rs in pool.map(rec_work, seqs) for r in rs]
        rows = [r for rs in pool.imap_unordered(noise_work, work, chunksize=2) for r in rs]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "noise_rows.json").write_text(json.dumps(rows, default=str))
    (OUT / "rec_rows.json").write_text(json.dumps(rec_rows, default=str))
    print(f"{len(rows)} noise rows, {len(rec_rows)} recording rows written to {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
