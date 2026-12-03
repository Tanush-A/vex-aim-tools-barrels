"""Which edge is nearer the truth, the seen one or the predicted one? For every box stages 1-10 draw from a stripe
(first run and stage 11's re-run), on the clean train frames: the predicted top and bottom (from the stripe's row), the
seen ones (the body walked from the stripe), and the true ones (the label the box is found on). Measuring only."""
from __future__ import annotations

import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ftrace as tr  # noqa: E402

from barrels import counting as ct, detector as det, judge  # noqa: E402

REC: list = []
_orig = det.read_edges


def _spy(s, at, mask, cfg):
    e = _orig(s, at, mask, cfg)
    x0, y0, x1, y1 = s.bbox; ts, bs = det._body_extent(mask, s.body, x0, x1, y0, y1)
    REC.append({"stripe": tuple(s.bbox), "pt": at.top, "pb": at.bottom, "st": ts, "sb": bs, "tol": at.tol(cfg), "H": at.H,
                "edges": None if e is None else (e.top, e.bottom, sorted(e.inferred)), "h": mask.shape[0]})
    return e


det.read_edges = _spy


def work(stem):
    REC.clear()
    t = tr.trace(judge.load_frame(stem))
    truth = judge.load_truth([stem])
    gts = truth.gts[stem]
    out = []
    for r in REC:
        if r["edges"] is None:
            continue
        sx0, sy0, sx1, sy1 = r["stripe"]
        for b in t["boxes"]:
            if not (b.bbox[1] == max(0, r["edges"][0]) and b.bbox[3] == min(r["h"], r["edges"][1]) and b.bbox[0] <= sx1 and b.bbox[2] >= sx0):
                continue
            g = [g for g in gts if g.color == b.color and ct.is_on(b, g)]
            if g:
                g = max(g, key=lambda g: det.box_iou(g.bbox, b.bbox))
                out.append({**r, "gt": g.bbox, "stem": stem})
            break
    return out


def main():
    stems = sorted(judge.train_frames()["ordinary"])
    with Pool(9) as p:
        rows = [r for rs in p.map(work, stems) for r in rs]
    print(len(rows), "stripe boxes on a true barrel")
    for end, p, s, g in (("top", "pt", "st", 1), ("bottom", "pb", "sb", 3)):
        e_pred = np.array([r[p] - r["gt"][g] for r in rows]) / np.array([r["H"] for r in rows])
        e_seen = np.array([r[s] - r["gt"][g] for r in rows]) / np.array([r["H"] for r in rows])
        agree = np.array([abs(r[s] - r[p]) <= r["tol"] for r in rows])
        print(f"{end}: |error|/H median, predicted {np.median(abs(e_pred)):.3f} seen {np.median(abs(e_seen)):.3f}; "
              f"where they agree (seen used, {agree.sum()}): predicted {np.median(abs(e_pred[agree])):.3f} seen {np.median(abs(e_seen[agree])):.3f}; "
              f"p90 predicted {np.percentile(abs(e_pred[agree]),90):.3f} seen {np.percentile(abs(e_seen[agree]),90):.3f}")
        for wgt in (0.0, 0.25, 0.5, 0.75, 1.0):
            e = (1 - wgt) * e_pred[agree] + wgt * e_seen[agree]
            print(f"   blend {wgt}: median {np.median(abs(e)):.3f} p90 {np.percentile(abs(e),90):.3f} within 0.1: {np.mean(abs(e) <= 0.1):.3f}")
        near = np.array([abs(abs(r[s] - r[p]) - r["tol"]) <= 0.05 * r["H"] for r in rows])
        print(f"   boxes whose seen edge sits within 5% of H of the switch: {near.sum()}")
    by = defaultdict(list)
    for r in rows:
        by[ct.place_of(r["stem"])].append((r["pt"] - r["gt"][1]) / r["H"])
    print("predicted top error by place (median, /H):", {k: round(float(np.median(v)), 3) for k, v in by.items()})
    by = defaultdict(list)
    for r in rows:
        by[ct.place_of(r["stem"])].append((r["pb"] - r["gt"][3]) / r["H"])
    print("predicted bottom error by place (median, /H):", {k: round(float(np.median(v)), 3) for k, v in by.items()})


if __name__ == "__main__":
    main()
