#!/usr/bin/env python3
"""Step 1c: pick the numbers of the calibrated noise model (``realnoise.py``) on the still recordings.

For a still stretch, take one real frame as "the photo", make 10 copies with the model, and measure them exactly as
``noise.py`` measures the real frames: noise on flat pixels (per channel), noise at edges, how alike neighbours 1, 2
and 4 px away are, the 8 x 8 block ratio (brightness and R-G). The pick is the grid point with the smallest summed
squared relative error. Two calibrations: ``day`` on the campus stretch (43 frames) and ``lamp`` on the four still
frames of the wood-desk recording (a warm lamp; thin evidence, said so in ENTRY.md).

    python experiments/2026-12-09_r2_mask/calib.py
Writes results/2026-12-09_r2_mask/noise_model.json and calib.md. No train frame is read.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import noise as NZ  # noqa: E402
import realnoise as RN  # noqa: E402

OUT = NZ.OUT
COPIES = 10
SETS = {"day": ("2026-11-07_campus/r1_static", None), "lamp": ("2026-11-16_wood/rec_2026-11-16_121306", None)}


def targets(s: dict) -> dict:
    return {"flat B": s["std_flat"]["B"], "flat G": s["std_flat"]["G"], "flat R": s["std_flat"]["R"],
            "edge": float(np.mean([v for v in s["std_edge"].values() if v is not None])),
            "alike 1 px": s["space_corr"]["channel mean"]["1"], "alike 2 px": s["space_corr"]["channel mean"]["2"],
            "alike 4 px": s["space_corr"]["channel mean"]["4"], "block, brightness": s["block8_ratio"]["luma"], "block, R-G": s["block8_ratio"]["R-G"]}


def main() -> int:
    still = {r["seq"]: r for r in json.loads((OUT / "still.json").read_text())}
    real_all = json.loads((OUT / "noise.json").read_text())
    models, lines = {}, []
    for kind, (seq, _) in SETS.items():
        a, b = still[seq]["still_run"]
        frames = NZ.load(NZ.RECS / seq, a, b)
        photo = frames[len(frames) // 2]
        want = targets(real_all[seq]["real"])
        grid = []
        sig = (1.0, 1.5, 2.0, 3.0, 4.0, 6.0) if kind == "day" else (2.0, 3.0, 4.0, 6.0)
        ratio = (1.0,) if kind == "day" else (1.0, 2.0, 3.0, 4.0)
        for s, q, rb in itertools.product(sig, (40, 50, 60, 70, 80, 90), ratio):
            p = {"sigma": [s * rb, s, s], "quality": q}
            rng = np.random.default_rng(1)
            stack = np.stack([RN.degrade(photo, rng, p) for _ in range(COPIES)])
            got = targets(NZ.stats(stack))
            cost = float(sum(((got[k] - want[k]) / want[k]) ** 2 for k in want))
            grid.append((cost, p, got))
            print(kind, p, round(cost, 3), flush=True)
        grid.sort(key=lambda g: g[0])
        cost, p, got = grid[0]
        models[kind] = p
        lines += [f"## `{kind}`: {seq}, frames {a} to {b}", "", f"Pick: noise before packing (B, G, R) {p['sigma']}, JPEG quality {p['quality']} (error {cost:.3f}).", "",
                  "| | real camera | the calibrated model | the judge's synthetic noise |", "|---|---|---|---|"]
        syn = targets(real_all[seq]["synthetic"])
        lines += [f"| {k} | {want[k]:.2f} | {got[k]:.2f} | {syn[k]:.2f} |" for k in want]
        lines += ["", "Next best: " + "; ".join(f"{g[1]['sigma']} q{g[1]['quality']} ({g[0]:.3f})" for g in grid[1:5]), ""]
    (OUT / "noise_model.json").write_text(json.dumps({"gain": RN.GAIN, "models": models}, indent=1))
    (OUT / "calib.md").write_text("\n".join(lines))
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
