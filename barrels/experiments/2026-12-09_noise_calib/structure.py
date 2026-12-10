#!/usr/bin/env python3
"""Step 1: do the train frames come out of the same camera path as the recordings (so that the burst audit's noise
structure applies to them)? Measuring only; nothing in the repo is changed. Train frames and recordings only.

Per image (every ordinary train frame; every recorded frame of data/recordings):

1. size and file type;
2. the JPEG fingerprint: the brightness Y (JFIF) cut into the 8 x 8 blocks of the frame, each block's DCT, and for
   five low-frequency coefficients the quantization step the coefficients sit on (the largest step q from 2 to 40 whose
   lattice the values cluster on, score = mean cos(2 pi c / q) > 0.5; 1 when none). The same steps = the same JPEG
   quality, the same encoder;
3. blockiness: on flat pixels, the mean absolute step between neighbouring pixels across an 8 px block border against
   inside a block, horizontally and vertically (1.0 = no block grid);
4. the single-frame fine residual (Y minus its 9 x 9 box mean) on flat pixels (9 x 9 spread of Y under 4 levels): how
   alike it is 1, 2, 4 and 8 px apart, horizontally. On one frame this mixes noise with fine texture, so it is only
   compared between the two sets, never read as the noise correlation itself.

    python barrels/experiments/2026-12-09_noise_calib/structure.py [--jobs 4]
Writes results/2026-12-09_noise_calib/structure.md and structure.json.
"""
from __future__ import annotations

import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np

BARRELS = Path(__file__).resolve().parents[2]
from barrels import conditions as cnd, counting as ct, io, judge as jg  # noqa: E402

OUT = BARRELS / "results" / "2026-12-09_noise_calib"
RECS = BARRELS / "data" / "recordings"
COEFS = ((0, 1), (1, 0), (1, 1), (0, 2), (2, 0))
LAGS = (1, 2, 4, 8)
FLAT = 4.0


def q_step(c: np.ndarray) -> int:
    c = c[np.abs(c) > 0.5]                        # zero coefficients sit on every lattice
    if len(c) < 200:
        return 0
    best = 1
    for q in range(2, 41):
        if np.mean(np.cos(2 * np.pi * c / q)) > 0.5:
            best = q
    return best


def stats(bgr: np.ndarray) -> dict:
    b, g, r = [bgr[..., k].astype(np.float32) for k in range(3)]
    Y = 0.299 * r + 0.587 * g + 0.114 * b
    H, W = Y.shape
    Hb, Wb = H // 8 * 8, W // 8 * 8
    blocks = (Y[:Hb, :Wb] - 128).reshape(Hb // 8, 8, Wb // 8, 8).transpose(0, 2, 1, 3).reshape(-1, 8, 8)
    D = np.stack([cv2.dct(blk) for blk in blocks])
    q = {f"{u}{v}": q_step(D[:, u, v]) for u, v in COEFS}
    m = cv2.blur(Y, (9, 9))
    sd = np.sqrt(np.maximum(cv2.blur(Y * Y, (9, 9)) - m * m, 0))
    flat = sd < FLAT
    dx = np.abs(np.diff(Y, axis=1)); fx = flat[:, :-1] & flat[:, 1:]
    dy = np.abs(np.diff(Y, axis=0)); fy = flat[:-1] & flat[1:]
    xs = np.arange(W - 1); ys = np.arange(H - 1)
    bx, by = (xs % 8) == 7, (ys % 8) == 7
    out = {"shape": list(bgr.shape), "q": q, "flat_share": round(float(flat.mean()), 3)}
    if fx[:, bx].sum() > 500 and fx[:, ~bx].sum() > 500:
        out["block_h"] = float(dx[:, bx][fx[:, bx]].mean() / max(1e-6, dx[:, ~bx][fx[:, ~bx]].mean()))
    if fy[by].sum() > 500 and fy[~by].sum() > 500:
        out["block_v"] = float(dy[by][fy[by]].mean() / max(1e-6, dy[~by][fy[~by]].mean()))
    R = Y - m
    for d in LAGS:
        v = flat[:, :-d] & flat[:, d:]
        if v.sum() > 500:
            a, bb = R[:, :-d][v].astype(np.float64), R[:, d:][v].astype(np.float64)
            a -= a.mean(); bb -= bb.mean()
            out[f"res_h{d}"] = float((a * bb).sum() / np.sqrt((a * a).sum() * (bb * bb).sum()))
    out["res_sd"] = float(R[flat].std()) if flat.sum() > 500 else None
    return out


def task(args):
    kind, key, path = args
    img = jg.load_frame(key).bgr if kind == "train" else io.load_image(path)
    return kind, key, Path(path).suffix if path else ".png", stats(img)


def summ(rows: list[dict]) -> dict:
    out = {"n": len(rows), "shapes": sorted({tuple(r["shape"]) for r in rows})}
    for k in ("q",):
        for c in rows[0]["q"]:
            vals = [r["q"][c] for r in rows if r["q"][c]]
            u, n = np.unique(vals, return_counts=True)
            out[f"q{c}"] = {int(a): int(b) for a, b in zip(u, n)}
    for k in ("block_h", "block_v", "res_sd") + tuple(f"res_h{d}" for d in LAGS):
        v = [r[k] for r in rows if r.get(k) is not None]
        out[k] = (round(float(np.median(v)), 3), round(float(np.percentile(v, 10)), 3), round(float(np.percentile(v, 90)), 3), len(v)) if v else None
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    jg.require_train(stems)
    recs = sorted(RECS.glob("*/*/frame_*.png"))
    tasks = [("train", s, None) for s in stems] + [("rec", f"{p.parent.parent.name}/{p.parent.name}/{p.name}", str(p)) for p in recs]
    raw_ext = sorted({io.find_image(s).suffix for s in stems})
    res = {"train": {}, "rec": {}}
    with Pool(a.jobs) as pool:
        for kind, key, ext, st in pool.imap_unordered(task, tasks, chunksize=4):
            res[kind][key] = st
    groups = {"recordings, all": list(res["rec"].values()),
              "train frames, all": list(res["train"].values())}
    for clip in sorted({k.rsplit("/", 1)[0] for k in res["rec"]}):
        groups[f"rec {clip}"] = [v for k, v in res["rec"].items() if k.startswith(clip + "/")]
    for place, ss in ct.group_stems(stems, "place").items():
        groups[f"train {place}"] = [res["train"][s] for s in ss]
    S = {g: summ(r) for g, r in groups.items()}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "structure.json").write_text(json.dumps({"summary": S, "per_image": res, "raw_ext": raw_ext}, indent=1, default=str))
    fmt = lambda x: "" if x is None else f"{x[0]:.3f} ({x[1]:.3f}..{x[2]:.3f})"
    L = ["# Step 1: train frames against the recordings (one camera path?)", "",
         f"Files: train frames {raw_ext}, recordings .png. Median (10th..90th percentile) over images.", "",
         "## JPEG quantization steps of brightness (8 x 8 DCT coefficient: step -> images)", "",
         "| group | images | sizes | " + " | ".join(f"q{u}{v}" for u, v in COEFS) + " |", "|---|---:|---|" + "---|" * len(COEFS)]
    for g, s in S.items():
        L.append(f"| {g} | {s['n']} | {', '.join('x'.join(map(str, sh)) for sh in s['shapes'])} | " + " | ".join(str(s[f'q{u}{v}']) for u, v in COEFS) + " |")
    L += ["", "## Block grid and the single-frame fine residual on flat pixels", "",
          "| group | block border / inside, horizontal | vertical | residual sd | residual alike 1 px | 2 px | 4 px | 8 px |", "|---|---|---|---|---|---|---|---|"]
    for g, s in S.items():
        L.append(f"| {g} | {fmt(s['block_h'])} | {fmt(s['block_v'])} | {fmt(s['res_sd'])} | " + " | ".join(fmt(s[f'res_h{d}']) for d in LAGS) + " |")
    (OUT / "structure.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
