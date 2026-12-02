"""Fix 1 of experiments/2026-12-02_miss_causes/PROPOSALS.md: the dark stripe of an orange barrel (branch
wip/exp-dark-stripe). Candidate: today's pipeline with ``ContrastConfig.dark_ratio = 0.6`` (the number written before
running). Baseline: the same code with ``dark_ratio = 0`` (no dark-stripe candidate), which is today's answer exactly.
Nothing is fitted, so the judge runs once on every train frame (leave one place out has nothing to hold out: the
one new number was fixed in advance). Also ``report.py --gate`` style never-regress, below.

    python barrels/experiments/2026-12-02_dark_stripe/run.py
"""
from __future__ import annotations

import dataclasses
import sys
from pathlib import Path

from barrels import contrast as cn, detector as det, geometry as geo, judge, pipeline as pl

OUT = Path(__file__).resolve().parents[2] / "results" / "2026-12-02_dark_stripe"


def make(dark_ratio: float, describe: str):
    cfg = dataclasses.replace(cn.ContrastConfig(), dark_ratio=dark_ratio)
    model, cam, dcfg = pl.default_model(), geo.AIM_4A8B6118_BOXFIT, det.DetConfig()

    def detect_frame(stem, frame):
        mask = pl.segment(frame, model)[0]
        return cn.add_boxes(frame.rgb, mask, det.detect(mask, dcfg, cam), cam, dcfg, cfg)
    detect_frame.describe = describe
    return detect_frame


def main() -> int:
    cand = make(0.6, "dark stripe: ContrastConfig.dark_ratio = 0.6")
    base = make(0.0, "today (dark_ratio = 0)")
    j = judge.judge(cand, base, name="dark_stripe", base_name="today", out_dir=OUT)
    print(judge.format_judgement(j))
    return 0


if __name__ == "__main__":
    sys.exit(main())
