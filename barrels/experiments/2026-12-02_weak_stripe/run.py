"""The weak stripe (PREREG.md, branch wip/exp-weak-stripe): arms A, B, C against today, each with ``judge.judge``.

Candidate: today's pipeline with ``ContrastConfig.weak_min`` / ``weak_edge`` set as the arm says. Baseline: the same code
with the defaults (``weak_min = strength_min``: no weak candidate), which is today's answer exactly. Nothing is fitted
(the numbers were fixed in PREREG.md), so the judge runs once on every train frame.

    python barrels/experiments/2026-12-02_weak_stripe/run.py A      # or B, C, or gate:A (the never-regress check)
"""
from __future__ import annotations

import dataclasses
import datetime as dt
import sys
from pathlib import Path

from barrels import contrast as cn, detector as det, geometry as geo, judge, pipeline as pl

OUT = Path(__file__).resolve().parents[2] / "results" / "2026-12-02_weak_stripe"
ARMS = {
    "today": {},
    "A": {"weak_min": 0.75},
    "B": {"weak_min": 0.75, "weak_edge": 0.25},
    "C": {"weak_min": 0.9},
    # round 2 (PREREG.md addendum): arm B plus one or both checks
    "B1": {"weak_min": 0.75, "weak_edge": 0.25, "weak_fill": 0.5},
    "B2": {"weak_min": 0.75, "weak_edge": 0.25, "weak_side": 0.15},
    "B12": {"weak_min": 0.75, "weak_edge": 0.25, "weak_fill": 0.5, "weak_side": 0.15},
}


def make(arm: str):
    cfg = dataclasses.replace(cn.ContrastConfig(), **ARMS[arm])
    model, cam, dcfg = pl.default_model(), geo.AIM_4A8B6118_BOXFIT, det.DetConfig()

    def detect_frame(stem, frame):
        mask = pl.segment(frame, model)[0]
        return cn.add_boxes(frame.rgb, mask, det.detect(mask, dcfg, cam), cam, dcfg, cfg)
    detect_frame.describe = f"arm {arm}: ContrastConfig {ARMS[arm] or 'defaults'}"
    return detect_frame


def gate(arm: str) -> int:
    """``report.py --gate`` on the arm: the default pipeline's stage 11 run with the arm's ContrastConfig."""
    from barrels import gate as gt, report as rp, worldmap_bridge as wb
    cfg = dataclasses.replace(cn.ContrastConfig(), **ARMS[arm])
    orig = cn.add_boxes

    def patched(rgb, mask, boxes, cam=geo.AIM_4A8B6118_BOXFIT, det_cfg=None, cfg_=None, log=None):
        return orig(rgb, mask, boxes, cam, det_cfg, cfg, log)
    cn.add_boxes = patched
    try:
        arm_ = rp.Arm("candidate", wb.DEFAULT_MODEL)
        rep = rp.make_report(arm_, arm_)
        now = gt.snapshot(rep, made=dt.date.today().isoformat())
        res = gt.compare(gt.load_baseline(), now, gt.load_protected(), gt.load_margins())
    finally:
        cn.add_boxes = orig
    text = gt.format_gate(res, title=f"NEVER-REGRESS CHECK, arm {arm}")
    print(text)
    (OUT / f"gate_{arm}.txt").write_text(text + "\n")
    return 0 if res.passed else 1


def main(argv: list[str]) -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    arm = argv[0] if argv else "A"
    if arm.startswith("gate:"):
        return gate(arm[5:])
    j = judge.judge(make(arm), make("today"), name=f"arm_{arm}", base_name="today", out_dir=OUT / f"arm_{arm}")
    print(judge.format_judgement(j))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
