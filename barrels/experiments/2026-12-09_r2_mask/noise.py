#!/usr/bin/env python3
"""Step 1b: the camera's REAL noise on the truly still stretches (still.py), against the judge's synthetic noise
(``metric.noisy``: one gain from 0.97 to 1.03 per frame, Gaussian noise of sigma 2.0 per channel, every pixel and
channel on its own).

For each still stretch of at least 12 frames, and for a synthetic stretch of the same length made from its mean picture:

- gain: each frame's brightness against the stretch's mean, per channel (drift, white balance), and per band of 40 rows
  (bands that come and go: lamp flicker under a rolling shutter);
- the noise of one pixel over time once the frame's gain is taken out, by brightness level and channel, on flat
  pixels; and on edge pixels (where a camera that trembles by a fraction of a pixel adds to it);
- shape in space: how alike the noise of a pixel and its neighbour 1, 2, 3, 4, 8, 16 px away is; the noise of an
  8 x 8 block mean against what independent pixels would give; how alike the three channels' noise is;
- shape in time: how alike the noise of one pixel in two frames in a row is, and what the mean of k frames in a row
  really buys against 1 / sqrt(k);
- what it does to hue and saturation: their spread over time by chroma (max - min) and by brightness.

    python experiments/2026-12-09_r2_mask/noise.py
Writes results/2026-12-09_r2_mask/noise.json (everything) and noise_model.json (the calibrated model that
``realnoise.py`` reads). Measuring only; the judge's noise is not changed.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "2026-12-03_flicker"))
import metric as M  # noqa: E402

from barrels import pipeline as pl  # noqa: E402

RECS = ROOT / "data" / "recordings"
OUT = ROOT / "results" / "2026-12-09_r2_mask"
MIN_LEN = 2
LEVELS = (0, 32, 64, 96, 128, 160, 192, 224, 256)
CHROMA = (20, 40, 70, 110, 256)
VBINS = (40, 80, 120, 180, 256)
LAGS = (1, 2, 3, 4, 8, 16)
CH = ("B", "G", "R")


def load(seq, a, b) -> np.ndarray:
    files = sorted(Path(seq).glob("frame_*.png"))[a:b + 1]
    return np.stack([cv2.imread(str(p)) for p in files])


def _rms(x) -> float:
    """Root of the mean variance: right for any number of frames (the median of a spread from 2 or 4 frames reads low)."""
    return float(np.sqrt(np.mean(np.square(x, dtype=np.float64))))


def _corr(a, b, m) -> float:
    x, y = a[:, m], b[:, m]
    return float((x * y).mean() / np.sqrt((x * x).mean() * (y * y).mean() + 1e-12))


def lag_corr(R, flat, d, axis) -> float:
    if axis == 1:
        return _corr(R[:, :, :-d], R[:, :, d:], flat[:, :-d] & flat[:, d:])
    return _corr(R[:, :-d], R[:, d:], flat[:-d] & flat[d:])


def circ_std(hue) -> np.ndarray:
    """Circular spread of OpenCV hue (0..179, 2 degrees a unit) over the first axis, in hue units."""
    ang = hue.astype(np.float32) * (2 * np.pi / 180.0)
    r = np.hypot(np.cos(ang).mean(0), np.sin(ang).mean(0)).clip(1e-6, 1.0)
    return np.sqrt(-2 * np.log(r)) * (180.0 / (2 * np.pi))


def stats(frames: np.ndarray) -> dict:
    """``frames``: T x H x W x 3 uint8 (BGR) of one still stretch."""
    F = frames.astype(np.float32)
    T, H, W, _ = F.shape
    M0 = F.mean(0)
    gray = M0.mean(-1)
    sm = cv2.GaussianBlur(gray, (0, 0), 1.5)
    gy, gx = np.gradient(sm)
    grad = np.hypot(gx, gy)
    flat = (grad < 1.5) & (M0.min(-1) > 4) & (M0.max(-1) < 250)
    edge = (grad > 12) & (M0.max(-1) < 250)
    mid = flat & (M0.min(-1) >= 30) & (M0.max(-1) <= 220)
    out: dict = {"frames": T, "flat_share": float(flat.mean()), "edge_share": float(edge.mean()), "mid_share": float(mid.mean())}
    # gain per frame and channel
    g = np.stack([F[t][mid].mean(0) for t in range(T)]) / M0[mid].mean(0)            # T x 3
    common = g.mean(1)
    out["gain_std_pct"] = {c: float(100 * g[:, i].std(ddof=1)) for i, c in enumerate(CH)}
    out["gain_common_std_pct"] = float(100 * common.std(ddof=1))
    out["gain_common_range_pct"] = [float(100 * (common.min() - 1)), float(100 * (common.max() - 1))]
    out["gain_step_std_pct"] = float(100 * np.diff(common).std(ddof=1)) if T > 2 else 0.0   # frame to frame
    out["wb_std_pct"] = {"R/G": float(100 * (g[:, 2] / g[:, 1]).std(ddof=1)), "B/G": float(100 * (g[:, 0] / g[:, 1]).std(ddof=1))}
    # bands of 40 rows: gain of the band against the frame's own gain
    band = []
    for r0 in range(0, H, 40):
        mb = np.zeros_like(mid)
        mb[r0:r0 + 40] = mid[r0:r0 + 40]
        if mb.sum() < 500:
            continue
        band.append(np.array([F[t][mb].mean() for t in range(T)]) / M0[mb].mean() / common)
    out["band_gain_std_pct"] = float(100 * np.mean([b.std(ddof=1) for b in band])) if band else 0.0
    # residual once the frame's gain per channel is out
    Fg = F / g[:, None, None, :]
    Mg = Fg.mean(0)
    R = Fg - Mg
    sd = R.std(0, ddof=1)                                                           # H x W x 3
    sd_raw = (F - M0).std(0, ddof=1)
    by_level = {}
    for i, c in enumerate(CH):
        rows = []
        for lo, hi in zip(LEVELS, LEVELS[1:]):
            m = flat & (Mg[..., i] >= lo) & (Mg[..., i] < hi)
            rows.append({"level": f"{lo}-{hi - 1}", "n": int(m.sum()), "std": _rms(sd[..., i][m]) if m.sum() > 200 else None,
                         "std_with_gain": _rms(sd_raw[..., i][m]) if m.sum() > 200 else None})
        by_level[c] = rows
    out["std_by_level"] = by_level
    out["std_flat"] = {c: _rms(sd[..., i][flat]) for i, c in enumerate(CH)}
    out["std_flat_with_gain"] = {c: _rms(sd_raw[..., i][flat]) for i, c in enumerate(CH)}
    out["std_edge"] = {c: _rms(sd[..., i][edge]) if edge.sum() > 200 else None for i, c in enumerate(CH)}
    # shape in space (flat pixels): per channel mean, luma, and the two color differences hue is made of
    comp = {"channel mean": None, "luma": R.mean(-1), "R-G": R[..., 2] - R[..., 1], "B-G": R[..., 0] - R[..., 1]}
    sp = {}
    for name, x in comp.items():
        sp[name] = {}
        for d in LAGS:
            if x is None:
                v = float(np.mean([0.5 * (lag_corr(R[..., i], flat, d, 1) + lag_corr(R[..., i], flat, d, 0)) for i in range(3)]))
            else:
                v = 0.5 * (lag_corr(x, flat, d, 1) + lag_corr(x, flat, d, 0))
            sp[name][str(d)] = v
    out["space_corr"] = sp
    out["space_corr_h_v_lag1"] = [float(np.mean([lag_corr(R[..., i], flat, 1, 1) for i in range(3)])), float(np.mean([lag_corr(R[..., i], flat, 1, 0) for i in range(3)]))]
    # 8 x 8 block means against independent pixels (1.0 = independent, 8.0 = the whole block moves as one)
    hb, wb = H // 8, W // 8
    fb = flat[:hb * 8, :wb * 8].reshape(hb, 8, wb, 8).all((1, 3))
    blk = {}
    for name, x in (("luma", R.mean(-1)), ("R-G", R[..., 2] - R[..., 1]), ("B-G", R[..., 0] - R[..., 1])):
        bm = x[:, :hb * 8, :wb * 8].reshape(T, hb, 8, wb, 8).mean((2, 4))
        px = x[:, :hb * 8, :wb * 8].reshape(T, hb, 8, wb, 8).transpose(0, 1, 3, 2, 4)[:, fb]
        blk[name] = float(8 * bm[:, fb].std() / (px.std() + 1e-9)) if fb.sum() > 20 else None
    out["block8_ratio"] = blk
    # blockiness of the picture itself: steps across an 8-px boundary against steps inside a block (1.0 = no blocks)
    dxs = np.abs(np.diff(F.mean(-1), axis=2))[:, flat[:, 1:] & flat[:, :-1]] if False else None
    step = np.abs(np.diff(F.mean(-1), axis=2)).mean(0)
    cols = np.arange(W - 1)
    ok = flat[:, 1:] & flat[:, :-1]
    onb = ok & (cols % 8 == 7)[None, :]
    inb = ok & (cols % 8 != 7)[None, :]
    out["blockiness"] = float(step[onb].mean() / (step[inb].mean() + 1e-9)) if onb.sum() > 100 else None
    # channels against each other, same pixel
    out["channel_corr"] = {"R,G": _corr(R[..., 2], R[..., 1], flat), "B,G": _corr(R[..., 0], R[..., 1], flat), "R,B": _corr(R[..., 2], R[..., 0], flat)}
    # shape in time
    out["time_corr"] = {str(d): float(np.mean([_corr(R[:-d, ..., i], R[d:, ..., i], flat) for i in range(3)])) for d in (1, 2) if T > d + 2}
    avg = {}
    one = float(np.sqrt((R[:, flat] ** 2).mean()))
    for k in (2, 3, 4, 5):
        if T >= 2 * k:
            run = sum(R[j:T - k + 1 + j] for j in range(k)) / k
            avg[str(k)] = {"measured": float(np.sqrt((run[:, flat] ** 2).mean()) / one), "ideal": float(1 / np.sqrt(k))}
    out["mean_of_k"] = avg
    out["mean_of_k_note"] = "noise of the mean of k frames in a row / noise of one frame, gain taken out, against the stretch's mean picture"
    # hue and saturation over time
    hsv = np.stack([cv2.cvtColor(f, cv2.COLOR_BGR2HSV) for f in frames])
    hs = circ_std(hsv[..., 0])
    ss = hsv[..., 1].astype(np.float32).std(0, ddof=1)
    C = M0.max(-1) - M0.min(-1)
    V = M0.max(-1)
    sig = float(np.mean(list(out["std_flat"].values())))
    out["hue_by_chroma"] = []
    for lo, hi in zip(CHROMA, CHROMA[1:]):
        m = flat & (C >= lo) & (C < hi) & (V >= 40)
        if m.sum() > 200:
            out["hue_by_chroma"].append({"chroma": f"{lo}-{hi - 1}", "n": int(m.sum()), "hue_std": float(np.median(hs[m])),
                                         "predicted_40_sigma_over_C": float(40 * sig / np.median(C[m]))})
    out["sat_by_value"] = []
    for lo, hi in zip(VBINS, VBINS[1:]):
        m = flat & (V >= lo) & (V < hi) & (C >= 20)
        if m.sum() > 200:
            out["sat_by_value"].append({"value": f"{lo}-{hi - 1}", "n": int(m.sum()), "sat_std": float(np.median(ss[m])),
                                        "predicted_255_sigma_over_V": float(255 * sig / np.median(V[m]))})
    return out


def synthetic(frames: np.ndarray, name: str) -> np.ndarray:
    clean = pl.Frame.from_image(np.clip(np.rint(frames.astype(np.float32).mean(0)), 0, 255).astype(np.uint8))
    return np.stack([np.asarray(M.noisy(clean, s, name).bgr) for s in range(1, len(frames) + 1)])


def show(tag: str, real: dict, syn: dict) -> None:
    f = lambda v: "-" if v is None else f"{v:.2f}"
    print(f"\n### {tag} ({real['frames']} frames; flat pixels {100 * real['flat_share']:.0f} %)\n")
    print("| | real camera | judge's synthetic noise |\n|---|---|---|")
    print(f"| gain of a frame, all channels together: spread | {real['gain_common_std_pct']:.2f} % (range {real['gain_common_range_pct'][0]:+.1f} to {real['gain_common_range_pct'][1]:+.1f} %) | {syn['gain_common_std_pct']:.2f} % |")
    print(f"| gain change from one frame to the next: spread | {real['gain_step_std_pct']:.2f} % | {syn['gain_step_std_pct']:.2f} % |")
    print(f"| white balance drift, R/G and B/G | {real['wb_std_pct']['R/G']:.2f} % / {real['wb_std_pct']['B/G']:.2f} % | {syn['wb_std_pct']['R/G']:.2f} % / {syn['wb_std_pct']['B/G']:.2f} % |")
    print(f"| bands of 40 rows against the frame | {real['band_gain_std_pct']:.2f} % | {syn['band_gain_std_pct']:.2f} % |")
    print(f"| pixel noise, flat areas, gain out (B / G / R) | {' / '.join(f(real['std_flat'][c]) for c in CH)} | {' / '.join(f(syn['std_flat'][c]) for c in CH)} |")
    print(f"| pixel noise, flat areas, gain left in (B / G / R) | {' / '.join(f(real['std_flat_with_gain'][c]) for c in CH)} | {' / '.join(f(syn['std_flat_with_gain'][c]) for c in CH)} |")
    print(f"| pixel noise at edges (B / G / R) | {' / '.join(f(real['std_edge'][c]) for c in CH)} | {' / '.join(f(syn['std_edge'][c]) for c in CH)} |")
    for name in ("channel mean", "luma", "R-G", "B-G"):
        print(f"| alike in space, {name}, 1 / 2 / 4 / 8 / 16 px away | {' / '.join(f(real['space_corr'][name][d]) for d in ('1', '2', '4', '8', '16'))} | {' / '.join(f(syn['space_corr'][name][d]) for d in ('1', '2', '4', '8', '16'))} |")
    print(f"| 8 x 8 block mean against independent pixels (luma / R-G / B-G) | {' / '.join(f(real['block8_ratio'][k]) for k in ('luma', 'R-G', 'B-G'))} | {' / '.join(f(syn['block8_ratio'][k]) for k in ('luma', 'R-G', 'B-G'))} |")
    print(f"| step across an 8-px block line against inside a block | {f(real['blockiness'])} | {f(syn['blockiness'])} |")
    print(f"| channels alike, same pixel (R,G / B,G / R,B) | {' / '.join(f(v) for v in real['channel_corr'].values())} | {' / '.join(f(v) for v in syn['channel_corr'].values())} |")
    print(f"| alike in time, next frame / the one after | {' / '.join(f(v) for v in real['time_corr'].values())} | {' / '.join(f(v) for v in syn['time_corr'].values())} |")
    for k, v in real["mean_of_k"].items():
        print(f"| noise of the mean of {k} frames / one frame (ideal {v['ideal']:.2f}) | {v['measured']:.2f} | {syn['mean_of_k'][k]['measured']:.2f} |")
    print("\n| level | real B | real G | real R | synthetic (mean of B, G, R) |\n|---|---|---|---|---|")
    for j in range(len(LEVELS) - 1):
        r = [real["std_by_level"][c][j]["std"] for c in CH]
        s = [syn["std_by_level"][c][j]["std"] for c in CH]
        s = [x for x in s if x is not None]
        print(f"| {real['std_by_level']['B'][j]['level']} | {f(r[0])} | {f(r[1])} | {f(r[2])} | {f(float(np.mean(s))) if s else '-'} |")
    print("\n| chroma (max - min) | hue spread, real | hue spread, synthetic | 40 x noise / chroma (real noise) |\n|---|---|---|---|")
    sy = {r["chroma"]: r for r in syn["hue_by_chroma"]}
    for r in real["hue_by_chroma"]:
        print(f"| {r['chroma']} | {r['hue_std']:.2f} | {f(sy.get(r['chroma'], {}).get('hue_std'))} | {r['predicted_40_sigma_over_C']:.2f} |")
    print("\n| brightness (max channel) | saturation spread, real | synthetic | 255 x noise / brightness (real noise) |\n|---|---|---|---|")
    sy = {r["value"]: r for r in syn["sat_by_value"]}
    for r in real["sat_by_value"]:
        print(f"| {r['value']} | {r['sat_std']:.2f} | {f(sy.get(r['value'], {}).get('sat_std'))} | {r['predicted_255_sigma_over_V']:.2f} |")


def main() -> int:
    runs = json.loads((OUT / "still.json").read_text())
    res = {}
    for r in runs:
        if r["still_len"] < MIN_LEN:
            continue
        a, b = r["still_run"]
        fr = load(RECS / r["seq"], a, b)
        real = stats(fr)
        syn = stats(synthetic(fr, r["seq"]))
        res[r["seq"]] = {"run": [a, b], "real": real, "synthetic": syn}
        show(f"{r['seq']}, frames {a} to {b}", real, syn)
    (OUT / "noise.json").write_text(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
