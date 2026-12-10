#!/usr/bin/env python3
"""Step 1a: which recordings are truly still (camera AND scene)? Measured, not read from the folder names.

Per recording (data/recordings/*/*), frame by frame:
- the camera's shift against the frame before (phase correlation on the gray picture, sub-pixel) and its running sum;
- the share of pixels that changed against the frame before (gray, smoothed 5 x 5, a change over 8 levels);
- exact repeats of the frame before (the stream handing out one frame twice).
Then the longest run of frames in which the camera stays within 0.25 px of the run's first frame and under 0.2 % of
the pixels changed from one frame to the next; and, inside that run, the largest change against its first frame.

    python experiments/2026-12-09_r2_mask/still.py
Writes results/2026-12-09_r2_mask/still.json and prints one table. Measuring only.
"""
from __future__ import annotations

import json
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
RECS = ROOT / "data" / "recordings"
OUT = ROOT / "results" / "2026-12-09_r2_mask"
SHIFT_MAX, CHANGE_MAX, LEVELS = 0.25, 0.002, 8.0


def load(seq) -> np.ndarray:
    return np.stack([cv2.imread(str(p)) for p in sorted(Path(seq).glob("frame_*.png"))])


def smooth_gray(frames: np.ndarray) -> np.ndarray:
    return np.stack([cv2.blur(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32), (5, 5)) for f in frames])


def measure(seq) -> dict:
    fr = load(seq)
    g = smooth_gray(fr)
    n = len(fr)
    win = cv2.createHanningWindow((g.shape[2], g.shape[1]), cv2.CV_32F)
    step = np.zeros((n, 2))
    changed = np.zeros(n)
    repeat = np.zeros(n, bool)
    for t in range(1, n):
        (dx, dy), _ = cv2.phaseCorrelate(g[t - 1].copy(), g[t].copy(), win)   # copies: OpenCV multiplies its inputs by the window in place
        step[t] = dx, dy
        changed[t] = float((np.abs(g[t] - g[t - 1]) > LEVELS).mean())
        repeat[t] = bool((fr[t] == fr[t - 1]).all())
    pos = step.cumsum(0)
    best = (0, 0)
    for a in range(n):
        b = a
        while b + 1 < n and changed[b + 1] <= CHANGE_MAX and np.abs(pos[b + 1] - pos[a]).max() <= SHIFT_MAX:
            b += 1
        if b - a > best[1] - best[0]:
            best = (a, b)
    a, b = best
    vs_first = [float((np.abs(g[t] - g[a]) > LEVELS).mean()) for t in range(a, b + 1)]
    (dx, dy), _ = cv2.phaseCorrelate(g[a].copy(), g[b].copy(), win)
    return {"seq": f"{Path(seq).parent.name}/{Path(seq).name}", "frames": n, "repeats": int(repeat.sum()),
            "step_px_median": float(np.median(np.abs(step[1:]).max(1))), "step_px_max": float(np.abs(step[1:]).max()),
            "drift_px_max": float(np.abs(pos).max()), "changed_median": float(np.median(changed[1:])), "changed_max": float(changed[1:].max()),
            "still_run": [int(a), int(b)], "still_len": int(b - a + 1), "run_changed_vs_first_max": max(vs_first),
            "run_shift_first_to_last": [float(dx), float(dy)]}


def main() -> int:
    rows = [measure(s) for s in sorted(RECS.glob("*/*")) if s.is_dir()]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "still.json").write_text(json.dumps(rows, indent=1))
    print("| recording | frames | repeats | camera step px, median / max | drift px, max | pixels changed, median / max | longest still run | change in the run against its first frame |")
    print("|---|---|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['seq']} | {r['frames']} | {r['repeats']} | {r['step_px_median']:.3f} / {r['step_px_max']:.2f} | {r['drift_px_max']:.2f} | "
              f"{100 * r['changed_median']:.2f} % / {100 * r['changed_max']:.1f} % | frames {r['still_run'][0]} to {r['still_run'][1]} ({r['still_len']}) | {100 * r['run_changed_vs_first_max']:.2f} % |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
