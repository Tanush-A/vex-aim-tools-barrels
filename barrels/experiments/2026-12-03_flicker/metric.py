"""The flicker yardstick (plan: PROPOSALS.md). For each arm of ``arms.py``:

1. **Photo noise as a sequence:** each train frame played as 11 frames (clean, then noise seeds 1..10), through the
   arm and the live 3-of-4 tracker (``tracker.Tracker``; an arm with hints gets the boxes the tracker showed on the
   frame before). Raw: true barrels found in some runs and not others ("flickering"), the flip count (per barrel the
   smaller of found and not found), found per run, boxes on no barrel that come and go, edge jitter of a found box
   (largest edge range over the runs / its height). Shown (the tracker, runs 4..11): barrels whose shown state
   changes, and shown boxes that jump more than 10 % of their height from one run to the next.
2. **The recordings** (data/recordings): raw gaps (a box at t-1 and t+1, none on it at t), blips (a box at t only),
   big moves (a barrel's box moves over 15 % of its height between frames); shown on/off changes and shown jumps.

    python barrels/experiments/2026-12-03_flicker/metric.py base F1a ... [--jobs 9]
Writes results/2026-12-03_flicker/metric_<arm>.json and prints one table.
"""
from __future__ import annotations

import argparse
import json
import sys
import zlib
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import arms as A  # noqa: E402

from barrels import counting as ct, io, judge, pipeline as pl, tracker as trk  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "2026-12-03_flicker"
RECS = ROOT / "data" / "recordings"
GAIN, SIGMA, SEEDS = 0.03, 2.0, tuple(range(1, 11))


def noisy(frame, seed: int, stem: str):
    rng = np.random.default_rng([seed, zlib.crc32(stem.encode())])
    x = frame.bgr.astype(np.float32) * rng.uniform(1 - GAIN, 1 + GAIN) + rng.normal(0, SIGMA, frame.bgr.shape)
    return pl.Frame.from_image(np.clip(np.rint(x), 0, 255).astype(np.uint8))


def play(detect, frames) -> tuple[list, list]:
    """Raw boxes and shown boxes per frame, the arm fed the tracker's last shown boxes as hints."""
    T = trk.Tracker(trk.TrackConfig(**getattr(detect, "track", {})))
    shown: list = []
    raw_all, shown_all = [], []
    for f in frames:
        raw = list(detect(f, hints=tuple(b.bbox for b in shown)))
        shown = T.update(raw)
        raw_all.append(raw)
        shown_all.append(shown)
    return raw_all, shown_all


def _on(a, b) -> bool:
    return a.color == b.color and ct.is_on(a, b)


def noise_task(args):
    arm, stem = args
    detect = A.make(arm)
    f0 = judge.load_frame(stem)
    truth = judge.load_truth([stem])
    gts, clean = truth.gts[stem], truth.clean[stem]
    frames = [f0] + [noisy(f0, s, stem) for s in SEEDS]
    raw, shown = play(detect, frames)
    counts = [ct.classify_frame(stem, r, gts, clean) for r in raw]
    out = {"stem": stem, "found": [c.n_gt(ct.FOUND) for c in counts], "extra": [c.extra for c in counts],
           "clean_empty": sum(c.extra for c in counts) if (not gts and clean) else 0, "barrels": [], "blink": 0, "blink_mass": 0}
    n = len(frames)
    for gi, g in enumerate(gts):
        st = [c.gt[gi] == ct.FOUND for c in counts]
        boxes = []
        for r in raw:
            on = [b for b in r if b.color == g.color and ct.on_share(b.bbox, g.bbox) >= ct.ON_SHARE]
            if on:
                boxes.append(max(on, key=lambda b: ct.on_share(b.bbox, g.bbox)).bbox)
        jit = float(np.ptp(np.array(boxes), axis=0).max()) / (g.bbox[3] - g.bbox[1]) if len(boxes) > 1 else 0.0
        sh = []
        sb = []
        for s in shown[3:]:
            on = [b for b in s if b.color == g.color and ct.on_share(b.bbox, g.bbox) >= ct.ON_SHARE]
            sh.append(bool(on))
            sb.append(on[0].bbox if on else None)
        sflips = sum(1 for a, b in zip(sh, sh[1:]) if a != b)
        sjump = sum(1 for a, b in zip(sb, sb[1:]) if a and b and max(abs(a[k] - b[k]) for k in range(4)) > 0.1 * (g.bbox[3] - g.bbox[1]))
        out["barrels"].append({"n_found": sum(st), "jitter": jit, "shown_flips": sflips, "shown_jumps": sjump, "shown": sum(sh)})
    # boxes on no barrel: cluster across runs (same color, on each other)
    clusters: list[list] = []
    for r, c in zip(raw, counts):
        for b, s in zip(r, c.boxes):
            if s != ct.NOTHING:
                continue
            for cl in clusters:
                if _on(cl[0], b):
                    cl.append(b)
                    break
            else:
                clusters.append([b])
    for cl in clusters:
        if len(cl) < n:
            out["blink"] += 1
            out["blink_mass"] += min(len(cl), n - len(cl))
    return arm, "noise", out


def rec_task(args):
    arm, seq = args
    detect = A.make(arm)
    frames = [pl.Frame.from_image(io.load_image(f)) for f in sorted(Path(seq).glob("frame_*.png"))]
    raw, shown = play(detect, frames)
    gaps = blips = moves = 0
    for i in range(1, len(raw) - 1):
        for a in raw[i - 1]:
            if any(_on(c, a) for c in raw[i + 1]):
                hit = [b for b in raw[i] if _on(b, a)]
                if not hit:
                    gaps += 1
                elif max(abs(hit[0].bbox[k] - a.bbox[k]) for k in range(4)) > 0.15 * (a.bbox[3] - a.bbox[1]):
                    moves += 1
        for b in raw[i]:
            if not any(_on(x, b) for x in raw[i - 1] + raw[i + 1]):
                blips += 1
    lag = []
    for r_, s_ in zip(raw, shown):
        for b in s_:
            m = [a for a in r_ if _on(a, b)]
            if m:
                lag.append(max(abs(m[0].bbox[k] - b.bbox[k]) for k in range(4)) / (b.bbox[3] - b.bbox[1]))
    s_on = s_jump = 0
    for p, q in zip(shown, shown[1:]):
        s_on += sum(1 for b in q if not any(_on(a, b) for a in p)) + sum(1 for a in p if not any(_on(b, a) for b in q))
        for b in q:
            m = [a for a in p if _on(a, b)]
            if m and max(abs(m[0].bbox[k] - b.bbox[k]) for k in range(4)) > 0.1 * (b.bbox[3] - b.bbox[1]):
                s_jump += 1
    return arm, "rec", {"seq": f"{Path(seq).parent.name}/{Path(seq).name}", "frames": len(frames), "gaps": gaps, "blips": blips,
                        "moves": moves, "lag": float(np.mean(lag)) if lag else 0.0, "lag_over_10": float(np.mean(np.array(lag) > 0.1)) if lag else 0.0, "shown_onoff": s_on, "shown_jumps": s_jump, "raw_boxes": sum(len(r) for r in raw),
                        "shown_boxes": sum(len(s) for s in shown)}


def summarize(arm: str, noise: list, rec: list) -> dict:
    if not noise:
        return {"arm": arm, "rec": rec}
    B = [b for r in noise for b in r["barrels"]]
    found = np.array([r["found"] for r in noise]).sum(0)
    extra = np.array([r["extra"] for r in noise]).sum(0)
    return {"arm": arm, "found_clean": int(found[0]), "found_mean": float(found.mean()), "found_min": int(found.min()),
            "extra_clean": int(extra[0]), "extra_mean": float(extra.mean()),
            "clean_empty": int(sum(r["clean_empty"] for r in noise)),
            "flickering": sum(1 for b in B if 0 < b["n_found"] < 11), "flip_mass": sum(min(b["n_found"], 11 - b["n_found"]) for b in B),
            "blink": sum(r["blink"] for r in noise), "blink_mass": sum(r["blink_mass"] for r in noise),
            "jitter_mean": float(np.mean([b["jitter"] for b in B if b["n_found"] > 1])),
            "jitter_over_10": float(np.mean([b["jitter"] > 0.1 for b in B if b["n_found"] > 1])),
            "shown_flips": sum(b["shown_flips"] for b in B), "shown_jumps": sum(b["shown_jumps"] for b in B),
            "rec": rec, "rec_gaps": sum(r["gaps"] for r in rec), "rec_blips": sum(r["blips"] for r in rec),
            "rec_moves": sum(r["moves"] for r in rec), "rec_shown_onoff": sum(r["shown_onoff"] for r in rec),
            "rec_shown_jumps": sum(r["shown_jumps"] for r in rec)}


COLS = [("found_clean", "found (clean, per frame)"), ("found_mean", "found, mean of 11 runs"), ("found_min", "worst run"),
        ("extra_mean", "boxes not on barrel, mean"), ("clean_empty", "clean-empty boxes"), ("flickering", "flickering barrels"),
        ("flip_mass", "flips"), ("blink", "blinking stray boxes"), ("jitter_mean", "edge jitter /H"), ("jitter_over_10", "share jitter >10%"),
        ("shown_flips", "shown on/off (noise)"), ("shown_jumps", "shown jumps (noise)"), ("rec_gaps", "rec gaps"), ("rec_blips", "rec blips"),
        ("rec_moves", "rec big moves"), ("rec_shown_onoff", "rec shown on/off"), ("rec_shown_jumps", "rec shown jumps")]


def table(rows: list[dict]) -> str:
    L = ["| " + " | ".join(["arm"] + [c[1] for c in COLS]) + " |", "|" + "---|" * (len(COLS) + 1)]
    for r in rows:
        L.append("| " + " | ".join([r["arm"]] + [f"{r[k]:.3f}" if isinstance(r[k], float) else str(r[k]) for k, _ in COLS]) + " |")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("arms", nargs="+")
    ap.add_argument("--jobs", type=int, default=9)
    ap.add_argument("--rec-only", action="store_true")
    a = ap.parse_args()
    stems = sorted(judge.train_frames()["ordinary"])
    if a.rec_only:
        stems = []
    seqs = [str(p) for p in sorted(RECS.glob("*/*")) if p.is_dir()]
    tasks = [(arm, s) for arm in a.arms for s in seqs]
    ntasks = [(arm, s) for arm in a.arms for s in stems]
    res: dict = {arm: {"noise": [], "rec": []} for arm in a.arms}
    with Pool(a.jobs) as pool:
        for arm, kind, out in pool.imap_unordered(rec_task, tasks):
            res[arm]["rec"].append(out)
        for arm, kind, out in pool.imap_unordered(noise_task, ntasks, chunksize=2):
            res[arm]["noise"].append(out)
    rows = []
    OUT.mkdir(parents=True, exist_ok=True)
    for arm in a.arms:
        s = summarize(arm, res[arm]["noise"], sorted(res[arm]["rec"], key=lambda r: r["seq"]))
        if not a.rec_only:
            (OUT / f"metric_{arm}.json").write_text(json.dumps({"summary": s, "noise": res[arm]["noise"]}, default=float))
        rows.append(s)
    if a.rec_only:
        for r in rows:
            R_ = r["rec"]
            (OUT / f"rec_{r['arm']}.json").write_text(json.dumps(R_, default=float))
            print(f"{r['arm']:10s} gaps {sum(x['gaps'] for x in R_):3d}  blips {sum(x['blips'] for x in R_):3d}  big moves {sum(x['moves'] for x in R_):3d}  "
                  f"shown on/off {sum(x['shown_onoff'] for x in R_):3d}  shown jumps {sum(x['shown_jumps'] for x in R_):3d}  | per recording "
                  f"(gaps, blips, on/off, jumps, lag over 10 %): {[(x['seq'][-12:], x['gaps'], x['blips'], x['shown_onoff'], x['shown_jumps'], round(x['lag_over_10'], 2)) for x in R_]}")
        return 0
    print(table(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
