#!/usr/bin/env python3
"""R2 burst audit, supplement (added AFTER the first audit run, not pre-registered; measuring only).

1. The pre-registered residual removes each frame's channel means (an offset). The simulator's noise has a whole-frame
   GAIN, which leaves a smooth, spatially correlated residual after an offset is removed (that is why the simulator
   shows a neighbour correlation of 0.15-0.2 instead of 0). Here each frame is fitted per channel as a * mean frame + b
   and the residual after that fit is measured again, real and simulated, with the same statistics.
2. The camera's own frame rate from ``frame_count`` and the time stamps.

    python audit_supp.py      -> results/2026-12-09_r2_average/audit/supp.json and supp.md
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import audit as AU  # noqa: E402

from barrels import io  # noqa: E402


def gain_free(frames):
    F = np.stack([f[AU.ROW0:].astype(np.float32) for f in frames])
    M = F.mean(0)
    R = np.empty_like(F)
    for t in range(len(F)):
        for c in range(3):
            x, y = M[..., c].ravel(), F[t, ..., c].ravel()
            a, b = np.polyfit(x, y, 1)
            R[t, ..., c] = F[t, ..., c] - (a * M[..., c] + b)
    R -= R.mean(0)
    valid = ~(np.abs(R) > AU.MOTION).any(axis=(0, 3))
    S = R.std(0, ddof=1)
    n = len(F)
    out = {"pixel_sd": round(float(np.sqrt(np.mean(S[valid] ** 2))), 3)}
    for d in (1, 2, 4, 8):
        vh = valid[:, :-d] & valid[:, d:]
        out[f"h{d}"] = round(AU.corr(R[:, :, :-d][:, vh], R[:, :, d:][:, vh]), 3)
    vv = valid[:-1] & valid[1:]
    out["v1"] = round(AU.corr(R[:, :-1][:, vv], R[:, 1:][:, vv]), 3)
    out["temporal_corrected"] = round(AU.corr(R[:-1][:, valid], R[1:][:, valid]) + 1 / (n - 1), 3)
    ng = n // 4
    if ng >= 2:
        G = R[: ng * 4].reshape(ng, 4, *R.shape[1:]).mean(1)
        out["avg4_ratio"] = round(float(np.sqrt(np.mean(G.std(0, ddof=1)[valid] ** 2)) / np.sqrt(np.mean(S[valid] ** 2))), 3)
    return out


def main() -> int:
    aud = json.loads((AU.OUT / "audit.json").read_text())
    rows, rates = [], []
    for c in aud["clips"]:
        meta = json.loads((AU.RECS / c["clip"] / "frames.json").read_text())["frames"]
        dt = meta[-1]["t"] - meta[0]["t"]
        rates.append({"clip": c["clip"], "recorded_per_s": round((len(meta) - 1) / dt, 2),
                      "camera_per_s": round((meta[-1]["frame_count"] - meta[0]["frame_count"]) / dt, 2)})
    for s in aud["stretches"]:
        files = sorted((AU.RECS / s["clip"]).glob("frame_*.png"))[s["i0"]:s["i1"]]
        fr = [io.load_image(f) for f in files]
        mid = len(fr) // 2
        sim = [AU.noisy_bgr(fr[mid], k, f"{s['stretch']}:{mid}", *AU.SIM["full"]) for k in range(1, len(fr) + 1)]
        rows.append({"stretch": s["stretch"], "n": len(fr), "real": gain_free(fr), "sim": gain_free(sim)})
    W = [r["n"] for r in rows]
    pool = {k: {t: round(float(np.average([r[t][k] for r in rows if r[t].get(k) is not None],
                                           weights=[r["n"] for r in rows if r[t].get(k) is not None])), 3) for t in ("real", "sim")}
            for k in ("pixel_sd", "h1", "v1", "h2", "h4", "h8", "temporal_corrected", "avg4_ratio")}
    (AU.OUT / "supp.json").write_text(json.dumps({"rates": rates, "rows": rows, "pooled": pool}, indent=1))
    L = ["# Burst audit supplement (not pre-registered): residual after a per-frame gain and offset fit", "",
         "| stretch | n | real: pixel sd / h1 / v1 / h2 / h4 / h8 / temporal (corr.) / 4-mean ratio | sim: same |", "|---|---|---|---|"]
    f = lambda r: " / ".join(str(r.get(k)) for k in ("pixel_sd", "h1", "v1", "h2", "h4", "h8", "temporal_corrected", "avg4_ratio"))
    for r in rows:
        L.append(f"| {r['stretch']} | {r['n']} | {f(r['real'])} | {f(r['sim'])} |")
    L.append(f"| **pooled (weighted by frames)** | {sum(W)} | {f({k: v['real'] for k, v in pool.items()})} | {f({k: v['sim'] for k, v in pool.items()})} |")
    L += ["", "Frame rates (recorded and the camera's own, from frame_count):", ""] + [f"- {r['clip']}: recorded {r['recorded_per_s']}/s, camera {r['camera_per_s']}/s" for r in rates]
    md = "\n".join(L)
    (AU.OUT / "supp.md").write_text(md)
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
