#!/usr/bin/env python3
"""Step 2: the numbers of the calibrated photo noise (``barrels.camnoise``), from the burst audit's still stretches of
the recordings, and the check that the model reproduces them. No train frame is read here.

    python calib.py measure    the real stretches -> results/2026-12-09_noise_calib/real.json
    python calib.py fit        the correlation shape fitted to the pooled real numbers -> fit.json (printed)
    python calib.py validate   each stretch's middle frame re-shot n times with the old and with the calibrated model,
                               measured exactly like the real frames -> validate.json, validate.md

The stretches are the audit's (``results/2026-12-09_r2_average/audit/audit.json``, 9 stretches, 154 frames). Two
residuals are measured, as the audit did: the audit's own (each frame's channel mean taken out, then each pixel's mean
over the stretch; ``audit.noise_stats``) and the supplement's (each frame fitted per channel as a * mean frame + b,
the rest is the noise; ``gain_free`` below). Pooled over stretches weighted by frames (scalars) or by pixels (the
brightness table), as the audit pooled.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
BARRELS = HERE.parents[1]
sys.path.insert(0, str(BARRELS / "experiments" / "2026-12-09_r2_average"))
import audit as AU  # noqa: E402

from barrels import camnoise as cnz, io  # noqa: E402

OUT = BARRELS / "results" / "2026-12-09_noise_calib"
AUDIT = BARRELS / "results" / "2026-12-09_r2_average" / "audit" / "audit.json"
LAGS = (1, 2, 3, 4, 6, 8, 12, 16)
BINS = tuple(range(0, 256, 32))
GRAD_FLAT = 1.5          # a pixel is "flat" when its channel's Sobel gradient in the mean frame is under this (levels / px)


def stretches() -> list[dict]:
    return [{"name": s["stretch"], "clip": s["clip"], "i0": s["i0"], "i1": s["i1"]} for s in json.loads(AUDIT.read_text())["stretches"]]


def load(s: dict) -> list[np.ndarray]:
    return [io.load_image(f) for f in sorted((AU.RECS / s["clip"]).glob("frame_*.png"))[s["i0"]:s["i1"]]]


def _corr(a: np.ndarray, b: np.ndarray) -> float:
    a = a.astype(np.float64); b = b.astype(np.float64)
    a = a - a.mean(); b = b - b.mean()
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))


def gain_free(frames: list[np.ndarray]) -> dict:
    """The supplement's residual (per frame and channel: frame = a * mean frame + b, the rest), measured more widely:
    spread, spread by brightness and channel (and flat / textured), how alike at lags 1..16 px horizontally and
    vertically, inside and across an 8 px block border, how alike the three channels are."""
    F = np.stack([f[AU.ROW0:].astype(np.float32) for f in frames])
    n = len(F)
    M = F.mean(0)
    R = np.empty_like(F)
    for t in range(n):
        for c in range(3):
            a, b = np.polyfit(M[..., c].ravel(), F[t, ..., c].ravel(), 1)
            R[t, ..., c] = F[t, ..., c] - (a * M[..., c] + b)
    R -= R.mean(0)
    valid = ~(np.abs(R) > AU.MOTION).any(axis=(0, 3))
    V = R.var(0, ddof=1)                                         # H x W x 3, per-pixel variance over time
    out = {"frames": n, "pixel_sd": float(np.sqrt(V[valid].mean())), "pixel_sd_ch": {}, "bins": {}, "bins_flat": {}, "bins_tex": {}}
    for c, nm in enumerate("BGR"):
        vc, mc = V[..., c][valid], M[..., c][valid]
        g = np.hypot(cv2.Sobel(M[..., c], cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(M[..., c], cv2.CV_32F, 0, 1, ksize=3)) / 8.0
        flat = g[valid] < GRAD_FLAT
        out["pixel_sd_ch"][nm] = float(np.sqrt(vc.mean()))
        for key, sel0 in (("bins", np.ones_like(flat)), ("bins_flat", flat), ("bins_tex", ~flat)):
            d = out[key].setdefault(nm, {})
            for lo in BINS:
                sel = sel0 & (mc >= lo) & (mc < lo + 32)
                if sel.sum():
                    d[str(lo)] = [float(vc[sel].sum()), int(sel.sum())]          # variance sum, pixels: pooled later
    for d in LAGS:
        vh = valid[:, :-d] & valid[:, d:]
        vv = valid[:-d] & valid[d:]
        out[f"h{d}"] = _corr(R[:, :, :-d][:, vh], R[:, :, d:][:, vh])
        out[f"v{d}"] = _corr(R[:, :-d][:, vv], R[:, d:][:, vv])
    xs = np.arange(R.shape[2] - 1)
    vh = valid[:, :-1] & valid[:, 1:]
    bd, inn = vh & ((xs % 8) == 7)[None, :], vh & ((xs % 8) != 7)[None, :]
    out["h1_border"] = _corr(R[:, :, :-1][:, bd], R[:, :, 1:][:, bd])
    out["h1_inner"] = _corr(R[:, :, :-1][:, inn], R[:, :, 1:][:, inn])
    for (i, j) in ((0, 1), (0, 2), (1, 2)):
        out["ch_" + "BGR"[i] + "BGR"[j]] = _corr(R[..., i][:, valid], R[..., j][:, valid])
    # region means: the spread of the mean of the noise over a k x k square, against what independent pixels would give
    for k in (4, 8, 16):
        Hh, Ww = (R.shape[1] // k) * k, (R.shape[2] // k) * k
        blk = R[:, :Hh, :Ww].reshape(n, Hh // k, k, Ww // k, k, 3).mean(axis=(2, 4))
        vb = valid[:Hh, :Ww].reshape(Hh // k, k, Ww // k, k).all(axis=(1, 3))
        out[f"mean{k}_sd"] = float(np.sqrt(blk.var(0, ddof=1)[vb].mean())) if vb.any() else None
    return out


def row(frames: list[np.ndarray]) -> dict:
    a = AU.noise_stats(frames)
    return {"audit": {"gain_sd_pct": a["gain_sd_pct"], "pixel_sd_all": a["pixel_sd_all"], **a["spatial"], "pixel_sd_by_bin": a["pixel_sd_by_bin"],
                      "chan_mean_sd": a["chan_mean_sd"]},
            "free": gain_free(frames)}


def pool(rows: list[dict]) -> dict:
    """Scalars weighted by frames (the audit's way), the brightness table by pixels."""
    W = np.array([r["free"]["frames"] for r in rows], float)
    P = {"frames": int(W.sum())}
    P["gain_sd_pct"] = float(np.average([r["audit"]["gain_sd_pct"] for r in rows], weights=W))
    P["audit_pixel_sd"] = float(np.sqrt(np.average([r["audit"]["pixel_sd_all"] ** 2 for r in rows], weights=W)))
    for k in ("h1", "v1", "h2", "v2", "h4", "v4", "h8", "v8", "h1_block_border", "h1_block_inner"):
        P[f"audit_{k}"] = float(np.average([r["audit"][k] for r in rows], weights=W))
    f = [r["free"] for r in rows]
    P["pixel_sd"] = float(np.sqrt(np.average([x["pixel_sd"] ** 2 for x in f], weights=W)))
    for nm in "BGR":
        P[f"pixel_sd_{nm}"] = float(np.sqrt(np.average([x["pixel_sd_ch"][nm] ** 2 for x in f], weights=W)))
    for k in [f"h{d}" for d in LAGS] + [f"v{d}" for d in LAGS] + ["h1_border", "h1_inner", "ch_BG", "ch_BR", "ch_GR"]:
        P[k] = float(np.average([x[k] for x in f], weights=W))
    for k in ("mean4_sd", "mean8_sd", "mean16_sd"):
        P[k] = float(np.sqrt(np.average([x[k] ** 2 for x in f], weights=W)))
    for key in ("bins", "bins_flat", "bins_tex"):
        T = {}
        for nm in "BGR":
            T[nm] = {}
            for lo in BINS:
                s = [x[key][nm][str(lo)] for x in f if str(lo) in x[key][nm]]
                if s:
                    T[nm][str(lo)] = [float(np.sqrt(sum(v for v, _ in s) / sum(c for _, c in s))), int(sum(c for _, c in s))]
        P[key] = T
    return P


def measure() -> int:
    rows = []
    for s in stretches():
        r = row(load(s))
        r["name"] = s["name"]
        rows.append(r)
        print(s["name"], round(r["free"]["pixel_sd"], 3), round(r["free"]["h1"], 3), round(r["free"]["h8"], 3), flush=True)
    P = pool(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "real.json").write_text(json.dumps({"rows": rows, "pooled": P}, indent=1))
    print(json.dumps({k: v for k, v in P.items() if not k.startswith("bins")}, indent=1))
    for key in ("bins", "bins_flat", "bins_tex"):
        print(key)
        for lo in BINS:
            print(f"  {lo:3d}-{lo + 31:3d}", "  ".join(f"{nm} {P[key][nm].get(str(lo), [float('nan'), 0])[0]:5.2f} ({P[key][nm].get(str(lo), [0, 0])[1] // 1000:5d}k)" for nm in "BGR"))
    return 0


# ---------------------------------------------------------------- the correlation shape

def kernel_corr(sig: float, d: int) -> float:
    """How alike two values d px apart are in white noise blurred by OpenCV's Gaussian kernel of this sigma (exact for
    the discrete kernel ``camnoise`` uses)."""
    k = cv2.getGaussianKernel(cnz.ksize(sig), sig).ravel().astype(np.float64)
    if d >= len(k):
        return 0.0
    return float((k[:-d] * k[d:]).sum() / (k * k).sum()) if d else 1.0


def unpack(p, k: int):
    """p = [w_1 .. w_(k-1), sx_1, sy_1, .., sx_k, sy_k] -> (weights, sigmas); the last weight is 1 minus the others."""
    w = list(p[:k - 1]); w.append(1 - sum(w))
    return w, [(p[k - 1 + 2 * i], p[k + 2 * i]) for i in range(k)]


def model_corr(p, d: int, axis: str, k: int) -> float:
    w, sg = unpack(p, k)
    return sum(wi * kernel_corr(sx if axis == "h" else sy, d) for wi, (sx, sy) in zip(w, sg))


def nelder_mead(f, x0, step=0.2, iters=3000, tol=1e-10):
    """A plain Nelder-Mead (no scipy in the venv)."""
    n = len(x0)
    pts = [np.array(x0, float)] + [np.array(x0, float) + step * np.eye(n)[i] * max(abs(x0[i]), 1) for i in range(n)]
    vals = [f(p) for p in pts]
    for _ in range(iters):
        o = np.argsort(vals); pts = [pts[i] for i in o]; vals = [vals[i] for i in o]
        if abs(vals[-1] - vals[0]) < tol:
            break
        c = np.mean(pts[:-1], axis=0)
        xr = c + (c - pts[-1]); fr = f(xr)
        if fr < vals[0]:
            xe = c + 2 * (c - pts[-1]); fe = f(xe)
            pts[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            pts[-1], vals[-1] = xr, fr
        else:
            xc = c + 0.5 * (pts[-1] - c); fc = f(xc)
            if fc < vals[-1]:
                pts[-1], vals[-1] = xc, fc
            else:
                pts = [pts[0]] + [pts[0] + 0.5 * (p - pts[0]) for p in pts[1:]]
                vals = [vals[0]] + [f(p) for p in pts[1:]]
    i = int(np.argmin(vals))
    return pts[i], vals[i]


def fit() -> int:
    """Sums of k Gaussian-blurred white noises (k = 1, 2, 3), fitted to the pooled real correlations at every lag 1..16
    px, horizontally and vertically. The model takes the fewest parts that reproduce every lag within 0.05."""
    P = json.loads((OUT / "real.json").read_text())["pooled"]
    want = {(ax, d): P[f"{ax}{d}"] for ax in "hv" for d in LAGS}
    res = {}
    for k in (1, 2, 3):
        def cost(p, k=k):
            w, sg = unpack(p, k)
            if min(w) <= 0 or any(not (0.3 < x < 40) for xy in sg for x in xy):
                return 1e9
            return sum((model_corr(p, d, a, k) - v) ** 2 for (a, d), v in want.items())
        best = None
        starts = {1: [[[], [(1.5, 1.5)]], [[], [(3, 3)]]],
                  2: [[[w], [(a, a), (b, b)]] for w in (0.4, 0.6) for a in (0.7, 1.0) for b in (3.0, 6.0)],
                  3: [[[w1, w2], [(a, a), (b, b), (c, c)]] for w1 in (0.3, 0.5) for w2 in (0.3,) for a in (0.7, 1.0) for b in (3.0,) for c in (10.0, 20.0)]}[k]
        for ws, sg in starts:
            x0 = list(ws) + [v for xy in sg for v in xy]
            r = nelder_mead(cost, x0, iters=6000)
            if best is None or r[1] < best[1]:
                best = r
        p = [float(x) for x in best[0]]
        w, sg = unpack(p, k)
        err = {f"{a}{d}": round(model_corr(p, d, a, k) - want[(a, d)], 3) for (a, d) in want}
        res[str(k)] = {"weights": w, "sigmas": sg, "rss": float(best[1]), "max_abs_err": max(abs(v) for v in err.values()),
                       "fit_vs_real": {f"{a}{d}": [round(model_corr(p, d, a, k), 3), round(want[(a, d)], 3)] for (a, d) in want}}
        print(k, "parts:", json.dumps({kk: vv for kk, vv in res[str(k)].items() if kk != "fit_vs_real"}), flush=True)
    chosen = next(k for k in ("1", "2", "3") if res[k]["max_abs_err"] <= 0.05) if any(res[k]["max_abs_err"] <= 0.05 for k in res) else "3"
    res["chosen"] = chosen
    (OUT / "fit.json").write_text(json.dumps(res, indent=1))
    print("chosen:", chosen)
    print(json.dumps(res[chosen]["fit_vs_real"]))
    return 0


# ---------------------------------------------------------------- the check

def validate() -> int:
    real = json.loads((OUT / "real.json").read_text())
    rows = {"old": [], "cal": []}
    for s in stretches():
        fr = load(s)
        mid = len(fr) // 2
        photo = fr[mid]
        tag = f"{s['name']}:{mid}"
        for kind in rows:
            fn = cnz.noisy_bgr_old if kind == "old" else cnz.noisy_bgr_cal
            r = row([fn(photo, k, tag) for k in range(1, len(fr) + 1)])
            r["name"] = s["name"]
            rows[kind].append(r)
        print(s["name"], flush=True)
    P = {"real": real["pooled"], "old": pool(rows["old"]), "cal": pool(rows["cal"])}
    names = [s["name"] for s in stretches()]
    scenes = {}
    for s in stretches():
        ph = load(s)[(s["i1"] - s["i0"]) // 2]
        scenes[s["name"]] = (cnz.scene(ph), round(cnz.fine_sd(ph), 3))
    REG = {}
    for reg in ("bright", "dim"):
        idx = [i for i, n in enumerate(names) if ("campus" in n) == (reg == "bright")]
        REG[reg] = {src: pool([(real["rows"] if src == "real" else rows[src])[i] for i in idx]) for src in ("real", "old", "cal")}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "validate.json").write_text(json.dumps({"pooled": P, "by_scene": REG, "scenes": scenes, "rows": rows}, indent=1))
    keys = [("gain_sd_pct", "per-frame gain sd, % (audit's estimate)"), ("audit_pixel_sd", "pixel sd, frame means removed (audit's residual)"),
            ("pixel_sd", "pixel sd, per-frame gain removed (supplement's residual)"),
            ("pixel_sd_B", "  B"), ("pixel_sd_G", "  G"), ("pixel_sd_R", "  R")] + \
           [(f"h{d}", f"alike {d} px, horizontal") for d in LAGS] + [(f"v{d}", f"alike {d} px, vertical") for d in LAGS] + \
           [("h1_inner", "alike 1 px inside an 8 px block"), ("h1_border", "alike 1 px across a block border"),
            ("ch_BG", "channels alike, B-G"), ("ch_BR", "B-R"), ("ch_GR", "G-R"),
            ("mean4_sd", "sd of a 4 x 4 square's mean"), ("mean8_sd", "sd of an 8 x 8 square's mean"), ("mean16_sd", "sd of a 16 x 16 square's mean")]
    L = ["# Step 2: the calibrated model against the real camera (the audit's 9 still stretches, 154 frames)", "",
         "Each stretch's middle frame re-shot as many times as the stretch has frames, by the old model (gain uniform 0.97..1.03, "
         "sigma 2, independent pixels) and by the calibrated one (`barrels.camnoise`), measured exactly as the real frames. "
         "Pooled over stretches, weighted by frames.", "",
         "| quantity | real | old model | calibrated |", "|---|---:|---:|---:|"]
    for k, nm in keys:
        L.append(f"| {nm} | {P['real'][k]:.3f} | {P['old'][k]:.3f} | {P['cal'][k]:.3f} |")
    few = [("gain_sd_pct", "gain sd %"), ("pixel_sd", "pixel sd"), ("pixel_sd_B", "B"), ("pixel_sd_G", "G"), ("pixel_sd_R", "R"),
           ("h1", "alike 1 px h"), ("h4", "4 px h"), ("h8", "8 px h"), ("v1", "1 px v"), ("v4", "4 px v"), ("v8", "8 px v"),
           ("mean8_sd", "8 x 8 mean sd"), ("mean16_sd", "16 x 16 mean sd")]
    L += ["", "## By kind of scene (bright: the 7 campus stretches, 141 frames; dim: black and wood desk, 13 frames)", "",
          "| quantity | bright real | bright old | bright cal | dim real | dim old | dim cal |", "|---|" + "---:|" * 6]
    for k, nm in few:
        L.append(f"| {nm} | " + " | ".join(f"{REG[r][s][k]:.3f}" for r in ("bright", "dim") for s in ("real", "old", "cal")) + " |")
    L += ["", "## Per stretch (the scene the model reads from the photo; pixel sd, supplement's residual; sd of a 16 x 16 mean)", "",
          "| stretch | frames | fine_sd -> scene | pixel sd real / old / cal | 16 x 16 mean sd real / old / cal | gain sd % real / old / cal |", "|---|---:|---|---|---|---|"]
    for i, n in enumerate(names):
        rr, oo, cc = real["rows"][i], rows["old"][i], rows["cal"][i]
        L.append(f"| {n} | {rr['free']['frames']} | {scenes[n][1]} -> {scenes[n][0]} | {rr['free']['pixel_sd']:.2f} / {oo['free']['pixel_sd']:.2f} / {cc['free']['pixel_sd']:.2f} | "
                 f"{rr['free']['mean16_sd']:.2f} / {oo['free']['mean16_sd']:.2f} / {cc['free']['mean16_sd']:.2f} | "
                 f"{rr['audit']['gain_sd_pct']:.2f} / {oo['audit']['gain_sd_pct']:.2f} / {cc['audit']['gain_sd_pct']:.2f} |")
    L += ["", "## Pixel sd by brightness and channel, every stretch pooled by pixels (supplement's residual; levels; pixels in thousands)", "",
          "| level | real B | old B | cal B | real G | old G | cal G | real R | old R | cal R |", "|---|" + "---:|" * 9]
    for lo in BINS:
        cells = []
        for nm in "BGR":
            for src in ("real", "old", "cal"):
                v = P[src]["bins"][nm].get(str(lo))
                cells.append(f"{v[0]:.2f}" + (f" ({v[1] // 1000}k)" if src == "real" else "") if v else "")
        L.append(f"| {lo}-{lo + 31} | " + " | ".join(cells) + " |")
    L += ["", "## Real pixel sd by brightness, flat pixels against textured ones (gradient of the mean frame under / over "
          f"{GRAD_FLAT} levels a px)", "", "| level | B flat | B textured | G flat | G textured | R flat | R textured |", "|---|" + "---:|" * 6]
    for lo in BINS:
        cells = []
        for nm in "BGR":
            for key in ("bins_flat", "bins_tex"):
                v = P["real"][key][nm].get(str(lo))
                cells.append(f"{v[0]:.2f} ({v[1] // 1000}k)" if v else "")
        L.append(f"| {lo}-{lo + 31} | " + " | ".join(cells) + " |")
    (OUT / "validate.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


MIN_PX = 50_000


def tables() -> int:
    """The noise size per scene kind (PREREG.md, the model): bright scenes = the campus stretches (7, 141 frames),
    dim scenes = the black and wood desk lamp stretches (2, 13 frames).

    - bright: per channel and 32-level bin, the variance pooled over the stretches by pixels (as the audit pooled its
      table); a bin with under 50k pixels in that channel takes the three channels pooled in that bin; a bin with under
      50k pixels in the three channels together takes the nearest bin that has them;
    - dim: per channel one number over all levels (13 frames do not carry a table; the dim stretches' bins show no
      steady trend with level), the variance pooled by pixels.
    """
    rows = json.loads((OUT / "real.json").read_text())["rows"]
    out = {}
    for reg, sel in (("bright", lambda n: "campus" in n), ("dim", lambda n: "campus" not in n)):
        F = [r["free"] for r in rows if sel(r["name"])]
        sums = {nm: {lo: [0.0, 0] for lo in BINS} for nm in "BGR"}
        for f in F:
            for nm in "BGR":
                for lo in BINS:
                    v = f["bins"][nm].get(str(lo))
                    if v:
                        sums[nm][lo][0] += v[0]; sums[nm][lo][1] += v[1]
        if reg == "dim":
            out[reg] = {nm: round(float(np.sqrt(sum(s[0] for s in sums[nm].values()) / sum(s[1] for s in sums[nm].values()))), 2) for nm in "BGR"}
        else:
            allc = {lo: [sum(sums[nm][lo][0] for nm in "BGR"), sum(sums[nm][lo][1] for nm in "BGR")] for lo in BINS}
            ok = [lo for lo in BINS if allc[lo][1] >= MIN_PX]
            tab = {}
            for nm in "BGR":
                row = []
                for lo in BINS:
                    if sums[nm][lo][1] >= MIN_PX:
                        v, n = sums[nm][lo]
                    else:
                        src = lo if lo in ok else min(ok, key=lambda x: abs(x - lo))
                        v, n = allc[src] if src == lo else (sums[nm][src] if sums[nm][src][1] >= MIN_PX else allc[src])
                    row.append(round(float(np.sqrt(v / n)), 2))
                tab[nm] = row
            out[reg] = tab
        out[reg + "_frames"] = int(sum(f["frames"] for f in F))
    s = json.loads((OUT / "structure.json").read_text())["summary"]
    out["fine_sd_bright_recordings"] = [s[k]["res_sd"][0] for k in s if k.startswith("rec 2026-11-07_campus")]
    out["fine_sd_dim_recordings"] = [s[k]["res_sd"][0] for k in s if k.startswith("rec 2026-11-16")]
    out["split"] = round(float(np.sqrt(np.median(out["fine_sd_bright_recordings"]) * np.median(out["fine_sd_dim_recordings"]))), 2)
    (OUT / "tables.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "measure"
    sys.exit({"measure": measure, "fit": fit, "tables": tables, "validate": validate}[cmd]())
