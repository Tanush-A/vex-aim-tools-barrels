"""The never-regress gate (``tools/report.py --gate``) on a contrast-gaps setting. ``report.py`` takes no callable,
so ``pipeline.detect_frame`` is replaced in this process by ``gaps.detect`` at that setting (the gate's home re-fits
are passed through as the color model). Nothing else changes.

    python barrels/experiments/2026-12-02_contrast_gaps_rejudge/gate.py off       # all additions off: must equal today
    python barrels/experiments/2026-12-02_contrast_gaps_rejudge/gate.py best      # the in-sample ALL pick (rejudge.py's rows.json)
    python barrels/experiments/2026-12-02_contrast_gaps_rejudge/gate.py e0.6|h-|s-|b-|o-    # any key
"""
from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BARRELS = HERE.parents[1]
os.environ["GAPS_OUT"] = str(BARRELS / "results" / "2026-12-02_contrast_gaps_rejudge")
sys.path.insert(0, str(BARRELS / "src"))
sys.path.insert(0, str(BARRELS / "experiments" / "2026-11-27_contrast_gaps"))
import gaps as gp  # noqa: E402
import run as orig  # noqa: E402

from barrels import pipeline as pl  # noqa: E402

KEYS = {"e": "edge", "h": "half", "s": "split", "b": "beside", "o": "other"}


def setting(word: str) -> gp.Gaps:
    if word == "off":
        return gp.Gaps()
    if word == "best":
        return orig.best_setting()
    kw = {KEYS[p[0]]: float(p[1:]) for p in word.split("|") if p[1:] != "-"}
    return gp.Gaps(**kw)


def main() -> int:
    g = setting(sys.argv[1] if len(sys.argv) > 1 else "best")
    print(f"gate on: {g.describe()}  [{g.key}]", flush=True)

    def detect_frame(frame, model=None, cam=None, det_cfg=None, *, contrast=True, mask=None, log=None):
        assert contrast and mask is None, "the gate runs the full default"
        assert cam is None or cam == gp.CAM, cam
        assert det_cfg is None or det_cfg == gp.DCFG, det_cfg
        return gp.detect(frame, g, mdl=model)

    pl.detect_frame = detect_frame
    spec = importlib.util.spec_from_file_location("report_tool", BARRELS / "tools" / "report.py")
    rt = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rt)
    return rt.main(["--gate"])


if __name__ == "__main__":
    raise SystemExit(main())
