#!/usr/bin/env python3
"""R2 burst audit (PREREG.md, part A): the real camera's frame-to-frame noise on the recordings we own, against the
judge's simulated photo noise. Measuring only; nothing in the repo is changed.

    python barrels/experiments/2026-12-09_r2_average/audit.py [--jobs 3]

Writes results/2026-12-09_r2_average/audit/{audit.json, audit.md} and prints audit.md.
"""
from __future__ import annotations

import argparse
import json
import sys
import zlib
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np

from barrels import counting as ct, io, pipeline as pl, tracker as trk

ROOT = Path(__file__).resolve().parents[2]
RECS = ROOT / "data" / "recordings"
OUT = ROOT / "results" / "2026-12-09_r2_average" / "audit"
ROW0 = 50                                   # the detector's first row (horizon gate)
SHIFT_MAX, CHANGE_LV, CHANGE_SHARE, MIN_LEN = 0.5, 20.0, 0.002, 6
MOTION = 30.0
SIM = {"full": (0.03, 2.0), "half": (0.015, 1.0)}     # (gain half-range, sigma): the judge's model and half of it


def noisy_bgr(bgr: np.ndarray, seed: int, stem: str, gain: float, sigma: float) -> np.ndarray:
    """metric.noisy with its two numbers as arguments (the same random stream for the same seed and stem)."""
    rng = np.random.default_rng([seed, zlib.crc32(stem.encode())])
    x = bgr.astype(np.float32) * rng.uniform(1 - gain, 1 + gain) + rng.normal(0, sigma, bgr.shape)
    return np.clip(np.rint(x), 0, 255).astype(np.uint8)


def clips() -> list[dict]:
    out = []
    for d in sorted(p for p in RECS.glob("*/*") if p.is_dir()):
        meta = json.loads((d / "frames.json").read_text())["frames"] if (d / "frames.json").exists() else []
        files = sorted(d.glob("frame_*.png"))
        by = {m["file"]: m for m in meta}
        out.append({"name": f"{d.parent.name}/{d.name}", "files": [str(f) for f in files],
                    "t": [by.get(f.name, {}).get("t") for f in files], "fc": [by.get(f.name, {}).get("frame_count") for f in files]})
    return out


def _small(gray: np.ndarray) -> np.ndarray:
    return cv2.blur(gray.astype(np.float32), (9, 9))[ROW0::4, ::4]


def pair_still(a: np.ndarray, b: np.ndarray) -> dict:
    ga, gb = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY).astype(np.float32)
    win = cv2.createHanningWindow(ga.shape[::-1], cv2.CV_32F)
    (sx, sy), _ = cv2.phaseCorrelate(ga, gb, win)
    d = _small(gb) - _small(ga)
    d -= np.median(d)
    share = float(np.mean(np.abs(d) > CHANGE_LV))
    shift = float(np.hypot(sx, sy))
    return {"shift": round(shift, 3), "share": round(share, 5), "still": shift <= SHIFT_MAX and share <= CHANGE_SHARE,
            "identical": bool(np.array_equal(a, b))}


def stretches(pairs: list[dict]) -> list[tuple[int, int]]:
    """Maximal runs of frames [i0, i1) whose consecutive pairs are all still, at least MIN_LEN frames."""
    out, i0 = [], 0
    n = len(pairs) + 1
    for i in range(n - 1):
        if not pairs[i]["still"]:
            if i + 1 - i0 >= MIN_LEN:
                out.append((i0, i + 1))
            i0 = i + 1
    if n - i0 >= MIN_LEN:
        out.append((i0, n))
    return out


def corr(a: np.ndarray, b: np.ndarray) -> float:
    a = a.astype(np.float64).ravel(); b = b.astype(np.float64).ravel()
    a -= a.mean(); b -= b.mean()
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))


def noise_stats(frames: list[np.ndarray]) -> dict:
    """Statistics 2 and 4 to 6 of PREREG part A on one still stretch (BGR uint8 frames)."""
    F = np.stack([f[ROW0:].astype(np.float32) for f in frames])           # n x H x W x 3
    n = len(F)
    whole = np.stack([f.reshape(-1, 3).mean(0) for f in frames])         # channel means, whole frame
    m = F.mean(axis=(1, 2))                                              # channel means, detector rows
    M = F.mean(0)
    g = np.array([(F[t] * M).sum() / (M * M).sum() for t in range(n)])
    R = F - m[:, None, None, :]
    R -= R.mean(0)
    valid = ~(np.abs(R) > MOTION).any(axis=(0, 3))                       # H x W: no motion at any time, any channel
    S = R.std(0, ddof=1)                                                 # per-pixel spread over time
    out = {"frames": n, "motion_share": round(float(1 - valid.mean()), 4),
           "gain_sd_pct": round(float(g.std(ddof=1) / g.mean() * 100), 3),
           "chan_mean_sd": [round(float(x), 3) for x in whole.std(0, ddof=1)],
           "chan_mean_range": [round(float(x), 3) for x in np.ptp(whole, 0)],
           "chan_mean_level": [round(float(x), 2) for x in whole.mean(0)],
           "chan_mean_step_sd": [round(float(x), 3) for x in np.diff(whole, axis=0).std(0, ddof=1)] if n > 2 else None,
           "pixel_sd": {}, "pixel_sd_by_bin": {}}
    for c, nm in enumerate("BGR"):
        sc = S[..., c][valid]
        out["pixel_sd"][nm] = round(float(np.sqrt(np.mean(sc ** 2))), 3)
        mv = M[..., c][valid]
        bins = {}
        for lo in range(0, 256, 32):
            sel = (mv >= lo) & (mv < lo + 32)
            if sel.sum() >= 200:
                bins[f"{lo}-{lo + 31}"] = [round(float(np.sqrt(np.mean(sc[sel] ** 2))), 3), int(sel.sum())]
        out["pixel_sd_by_bin"][nm] = bins
    out["pixel_sd_all"] = round(float(np.sqrt(np.mean(S[valid] ** 2))), 3)
    sp = {}
    for d in (1, 2, 4, 8):
        vh = valid[:, :-d] & valid[:, d:]
        vv = valid[:-d] & valid[d:]
        sp[f"h{d}"] = round(corr(R[:, :, :-d][:, vh], R[:, :, d:][:, vh]), 3)
        sp[f"v{d}"] = round(corr(R[:, :-d][:, vv], R[:, d:][:, vv]), 3)
    vh = valid[:, :-1] & valid[:, 1:]
    xs = np.arange(R.shape[2] - 1)
    border = vh & ((xs % 8) == 7)[None, :]
    inner = vh & ((xs % 8) != 7)[None, :]
    sp["h1_block_border"] = round(corr(R[:, :, :-1][:, border], R[:, :, 1:][:, border]), 3)
    sp["h1_block_inner"] = round(corr(R[:, :, :-1][:, inner], R[:, :, 1:][:, inner]), 3)
    out["spatial"] = sp
    out["temporal_lag1"] = round(corr(R[:-1][:, valid], R[1:][:, valid]), 3)
    out["temporal_expected_indep"] = round(-1 / (n - 1), 3)
    out["temporal_corrected"] = round(out["temporal_lag1"] - out["temporal_expected_indep"], 3)
    ng = n // 4
    if ng >= 2:
        G = R[: ng * 4].reshape(ng, 4, *R.shape[1:]).mean(1)
        gs = G.std(0, ddof=1)
        # the single-frame spread over the same frames, same estimator (pixel std over time of single frames)
        out["avg4_ratio"] = round(float(np.sqrt(np.mean(gs[valid] ** 2)) / np.sqrt(np.mean(S[valid] ** 2))), 3)
    else:
        out["avg4_ratio"] = None
    # region means for the guard limit: 8 x 6 grid of 80 x 80 px on the full frame
    full = np.stack([f.astype(np.float32) for f in frames])
    fm = full.mean(axis=(1, 2))
    reg = full[:, :480, :640].reshape(n, 6, 80, 8, 80, 3).mean(axis=(2, 4)) - fm[:, None, None, :]
    out["region_sd"] = round(float(np.sqrt(np.mean(reg.std(0, ddof=1) ** 2))), 4)
    return out


def flicker(per_frame: list[list]) -> dict:
    """Clusters of boxes over a still stretch (same color, on each other): come and go, flips, one-frame; tracker."""
    n = len(per_frame)
    clusters: list[list] = []
    for t, r in enumerate(per_frame):
        for b in r:
            for cl in clusters:
                if cl[0][1].color == b.color and ct.is_on(cl[0][1], b):
                    cl.append((t, b))
                    break
            else:
                clusters.append([(t, b)])
    pres = [len({t for t, _ in cl}) for cl in clusters]
    T = trk.Tracker()
    shown = [T.update(list(r)) for r in per_frame]
    on = lambda a, b: a.color == b.color and ct.is_on(a, b)
    s_on = s_jump = 0
    for p, q in zip(shown, shown[1:]):
        s_on += sum(1 for b in q if not any(on(a, b) for a in p)) + sum(1 for a in p if not any(on(b, a) for b in q))
        for b in q:
            mm = [a for a in p if on(a, b)]
            if mm and max(abs(mm[0].bbox[k] - b.bbox[k]) for k in range(4)) > 0.1 * (b.bbox[3] - b.bbox[1]):
                s_jump += 1
    return {"frames": n, "clusters": len(clusters), "always": sum(1 for k in pres if k == n),
            "come_go": sum(1 for k in pres if 0 < k < n), "flips": sum(min(k, n - k) for k in pres),
            "one_frame": sum(1 for k in pres if k == 1), "boxes_per_frame": round(sum(len(r) for r in per_frame) / n, 3),
            "shown_onoff": s_on, "shown_jumps": s_jump}


def det_task(args):
    kind, name, files, src, level = args
    if kind == "real":
        frames = [io.load_image(f) for f in files]
    else:
        base = io.load_image(files[src])
        gain, sigma = SIM[level]
        frames = [noisy_bgr(base, s, f"{name}:{src}", gain, sigma) for s in range(1, len(files) + 1)]
    per = [list(pl.detect_frame(pl.Frame.from_image(f))) for f in frames]
    return (kind, name, src, level), flicker(per)


def settle(whole: np.ndarray) -> int | None:
    """First index from which every channel mean stays within max(1.5, 1 %) of the final value (median of the last 3)."""
    fin = np.median(whole[-3:], 0)
    tol = np.maximum(1.5, 0.01 * fin)
    ok = (np.abs(whole - fin) <= tol).all(1)
    for i in range(len(ok)):
        if ok[i:].all():
            return i
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    C = clips()
    res = {"clips": [], "stretches": []}
    tasks = []
    for c in C:
        imgs = [io.load_image(f) for f in c["files"]]
        pairs = [pair_still(imgs[i], imgs[i + 1]) for i in range(len(imgs) - 1)]
        st = stretches(pairs)
        fc = c["fc"]
        steps = [fc[i + 1] - fc[i] for i in range(len(fc) - 1)] if all(x is not None for x in fc) else []
        still_pairs = [i for i in range(len(pairs)) if pairs[i]["still"]]
        res["clips"].append({"clip": c["name"], "frames": len(imgs), "still_pairs": len(still_pairs),
                             "identical_still_pairs": sum(pairs[i]["identical"] for i in still_pairs),
                             "same_count_still_pairs": sum(1 for i in still_pairs if steps and steps[i] == 0),
                             "fc_steps": {str(k): steps.count(k) for k in sorted(set(steps))},
                             "fps": round((len(imgs) - 1) / (c["t"][-1] - c["t"][0]), 2) if c["t"][0] is not None else None,
                             "pairs": pairs, "stretches": st})
        for (i0, i1) in st:
            fr = imgs[i0:i1]
            whole = np.stack([f.reshape(-1, 3).mean(0) for f in fr])
            s_i = settle(whole)
            ts = c["t"][i0:i1]
            name = f"{c['name']}[{i0}:{i1}]"
            ns = noise_stats(fr)
            mid = (i1 - i0) // 2
            sim = noise_stats([noisy_bgr(fr[mid], s, f"{name}:{mid}", *SIM["full"]) for s in range(1, i1 - i0 + 1)])
            res["stretches"].append({"stretch": name, "clip": c["name"], "i0": i0, "i1": i1, "after_disturbance": i0 > 0,
                                     "settle_frames": s_i, "settle_s": round(ts[s_i] - ts[0], 2) if (s_i is not None and ts[0] is not None) else None,
                                     "chan_means": [[round(float(v), 2) for v in w] for w in whole],
                                     "real": ns, "sim_full": sim})
            files = c["files"][i0:i1]
            tasks.append(("real", name, files, None, None))
            for src in (0, mid, len(files) - 1):
                for lvl in SIM:
                    tasks.append(("sim", name, files, src, lvl))
        del imgs
    det = {}
    with Pool(a.jobs) as pool:
        for key, out in pool.imap_unordered(det_task, tasks):
            det[key] = out
    for s in res["stretches"]:
        nm = s["stretch"]
        s["det_real"] = det[("real", nm, None, None)]
        n = s["i1"] - s["i0"]
        srcs = (0, n // 2, n - 1)
        for lvl in SIM:
            rows = [det[("sim", nm, k, lvl)] for k in srcs]
            s[f"det_sim_{lvl}"] = {"per_source": rows, **{k: round(float(np.mean([r[k] for r in rows])), 2)
                                                          for k in ("come_go", "flips", "one_frame", "shown_onoff", "shown_jumps", "boxes_per_frame")}}
    md = report(res)                          # also adds res["pooled"], res["det_totals"], res["verdict"]
    (OUT / "audit.json").write_text(json.dumps(res, indent=1, default=float))
    (OUT / "audit.md").write_text(md)
    print(md)
    return 0


def _pool(vals, w):
    w = np.asarray(w, float)
    return float(np.sqrt(np.sum(np.asarray(vals, float) ** 2 * w) / w.sum()))


def report(res: dict) -> str:
    S = res["stretches"]
    L = ["# R2 burst audit (PREREG part A)", "", "## Clips", "",
         "| clip | frames | rate (frames/s) | still pairs | identical | same frame_count | camera-frame steps between recorded frames | still stretches |",
         "|---|---|---|---|---|---|---|---|"]
    for c in res["clips"]:
        L.append(f"| {c['clip']} | {c['frames']} | {c['fps']} | {c['still_pairs']} | {c['identical_still_pairs']} | {c['same_count_still_pairs']} | "
                 f"{c['fc_steps']} | {c['stretches']} |")
    L += ["", "## Noise per still stretch (rows 50 and below; residual = pixel minus its frame's channel mean minus its own mean over the stretch)", "",
          "| stretch | n | motion px | settle (frames / s) | gain sd % | channel-mean sd B,G,R | channel-mean range | pixel sd B,G,R | pixel sd all | neighbour corr h1 / v1 | h2 / h4 / h8 | across / inside JPEG block | temporal lag 1 (corrected) | 4-frame mean ratio | region sd |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for s in S:
        for tag, r in (("real", s["real"]), ("sim", s["sim_full"])):
            sp = r["spatial"]
            L.append(f"| {s['stretch']} {tag} | {r['frames']} | {r['motion_share']} | {(str(s['settle_frames']) + ' / ' + str(s['settle_s'])) if tag == 'real' else ''} | "
                     f"{r['gain_sd_pct']} | {r['chan_mean_sd']} | {r['chan_mean_range']} | {[r['pixel_sd'][k] for k in 'BGR']} | {r['pixel_sd_all']} | "
                     f"{sp['h1']} / {sp['v1']} | {sp['h2']} / {sp['h4']} / {sp['h8']} | {sp['h1_block_border']} / {sp['h1_block_inner']} | "
                     f"{r['temporal_lag1']} ({r['temporal_corrected']:+.3f}) | {r['avg4_ratio']} | {r['region_sd']} |")
    W = [s["real"]["frames"] for s in S]
    pooled = {"pixel_sd_real": _pool([s["real"]["pixel_sd_all"] for s in S], W),
              "pixel_sd_sim": _pool([s["sim_full"]["pixel_sd_all"] for s in S], W),
              "gain_sd_real": float(np.average([s["real"]["gain_sd_pct"] for s in S], weights=W)),
              "gain_sd_sim": float(np.average([s["sim_full"]["gain_sd_pct"] for s in S], weights=W)),
              "h1_real": float(np.average([s["real"]["spatial"]["h1"] for s in S], weights=W)),
              "v1_real": float(np.average([s["real"]["spatial"]["v1"] for s in S], weights=W)),
              "temporal_corr_real": float(np.average([s["real"]["temporal_corrected"] for s in S], weights=W)),
              "avg4_ratio_real": float(np.average([s["real"]["avg4_ratio"] for s in S if s["real"]["avg4_ratio"]], weights=[s["real"]["frames"] for s in S if s["real"]["avg4_ratio"]])),
              "avg4_ratio_sim": float(np.average([s["sim_full"]["avg4_ratio"] for s in S if s["sim_full"]["avg4_ratio"]], weights=[s["sim_full"]["frames"] for s in S if s["sim_full"]["avg4_ratio"]]))}
    steps = [x for s in S if s["real"]["chan_mean_step_sd"] for x in s["real"]["chan_mean_step_sd"]]
    stepw = [s["real"]["frames"] for s in S if s["real"]["chan_mean_step_sd"] for _ in range(3)]
    pooled["chan_step_sd"] = _pool(steps, stepw)
    pooled["L_mean"] = max(0.5, 3 * pooled["chan_step_sd"])
    pooled["region_sd"] = _pool([s["real"]["region_sd"] for s in S], W)
    pooled["L_reg"] = max(2.0, 5 * pooled["region_sd"])
    res["pooled"] = pooled
    L += ["", "## Pixel spread by brightness (real, pooled over stretches; sd per channel, levels)", "", "| bin | B | G | R |", "|---|---|---|---|"]
    for lo in range(0, 256, 32):
        k = f"{lo}-{lo + 31}"
        cells = []
        for c in "BGR":
            v = [(s["real"]["pixel_sd_by_bin"][c][k][0], s["real"]["pixel_sd_by_bin"][c][k][1]) for s in S if k in s["real"]["pixel_sd_by_bin"][c]]
            cells.append(f"{_pool([x for x, _ in v], [w for _, w in v]):.2f} ({sum(w for _, w in v) // 1000}k px)" if v else "")
        L.append(f"| {k} | " + " | ".join(cells) + " |")
    L += ["", "## Detector flicker on the still stretches (today) and the simulator's prediction (mean of 3 source frames)", "",
          "| stretch | n | real: come and go / flips / one-frame / boxes per frame / shown on-off / shown jumps | sim sigma 2: same | sim half (sigma 1): same |",
          "|---|---|---|---|---|"]
    tot = {k: [0.0, 0.0, 0.0] for k in ("come_go", "flips", "one_frame", "shown_onoff", "shown_jumps")}
    for s in S:
        r, f, h = s["det_real"], s["det_sim_full"], s["det_sim_half"]
        cell = lambda x: f"{x['come_go']} / {x['flips']} / {x['one_frame']} / {x['boxes_per_frame']} / {x['shown_onoff']} / {x['shown_jumps']}"
        L.append(f"| {s['stretch']} | {r['frames']} | {cell(r)} | {cell(f)} | {cell(h)} |")
        for k in tot:
            tot[k][0] += r[k]; tot[k][1] += f[k]; tot[k][2] += h[k]
    L.append(f"| **all** | {sum(W)} | " + " | ".join(" / ".join(f"{tot[k][j]:g}" for k in tot) for j in range(3)) + " |")
    res["det_totals"] = tot
    P = pooled
    size_ok = 0.67 <= P["pixel_sd_real"] / P["pixel_sd_sim"] <= 1.5 and 0.5 <= P["gain_sd_real"] / 1.73 <= 2
    struct_ok = max(P["h1_real"], P["v1_real"]) < 0.3 and P["temporal_corr_real"] < 0.3
    rc, sc = tot["come_go"][0], tot["come_go"][1]
    pred = "too few to tell" if rc < 5 else ("matches" if 0.5 <= sc / rc <= 2 else f"differs (sim/real {sc / max(rc, 1e-9):.2f})")
    s1 = sum(c["identical_still_pairs"] + c["same_count_still_pairs"] for c in res["clips"]) / max(1, sum(c["still_pairs"] for c in res["clips"]))
    long_ = [s for s in S if s["real"]["frames"] >= 10]
    unsettled = [s for s in long_ if s["settle_frames"] is None or s["settle_frames"] > s["real"]["frames"] - 4]
    static = [s for s in S if "r1_static" in s["clip"]]
    static_range = max((max(r / l for r, l in zip(s["real"]["chan_mean_range"], s["real"]["chan_mean_level"])) for s in static), default=0)
    verdict = {"size_matches": size_ok, "structure_matches": struct_ok, "flicker_prediction": pred,
               "S1_repeat_share": round(s1, 4), "S1": s1 > 0.10,
               "S2_temporal": round(P["temporal_corr_real"], 3), "S2_avg4_ratio": round(P["avg4_ratio_real"], 3),
               "S2": P["temporal_corr_real"] > 0.5 or P["avg4_ratio_real"] > 0.75,
               "S3_unsettled": f"{len(unsettled)} of {len(long_)}", "S3_static_range_share": round(static_range, 4),
               "S3": len(unsettled) > len(long_) / 2 or static_range > 0.03}
    res["verdict"] = verdict
    L += ["", "## Pooled (weighted by frames)", "", "| quantity | real | simulator (sigma 2.0, gain ±3 %) |", "|---|---|---|",
          f"| pixel sd after frame means removed (levels) | {P['pixel_sd_real']:.3f} | {P['pixel_sd_sim']:.3f} |",
          f"| per-frame gain sd (%) | {P['gain_sd_real']:.3f} | {P['gain_sd_sim']:.3f} (model: 1.73) |",
          f"| neighbour correlation h1 / v1 | {P['h1_real']:.3f} / {P['v1_real']:.3f} | about 0 |",
          f"| temporal lag-1 correlation, bias-corrected | {P['temporal_corr_real']:.3f} | about 0 |",
          f"| 4-frame mean spread / single (0.5 if independent) | {P['avg4_ratio_real']:.3f} | {P['avg4_ratio_sim']:.3f} |",
          f"| sd of a channel mean's frame-to-frame change (levels) | {P['chan_step_sd']:.3f} | |",
          f"| region mean residual sd (80 x 80 px, levels) | {P['region_sd']:.4f} | |",
          "", f"Guard limits (formulas of PREREG part A): L_mean = {P['L_mean']:.2f} levels, L_reg = {P['L_reg']:.2f} levels.",
          "", "## Verdict words and stop conditions", "", "```", json.dumps(verdict, indent=1), "```", ""]
    return "\n".join(L)


if __name__ == "__main__":
    sys.exit(main())
