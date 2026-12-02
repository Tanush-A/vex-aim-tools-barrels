#!/usr/bin/env python3
"""The never-regress gate for one correction arm (plan: PREREG.md, "How it is judged").

    python barrels/experiments/2026-12-02_imgcorr/gate_check.py A2_gray_world_half W

Replaces ``pipeline.detect_frame`` IN THIS PROCESS ONLY by the corrected one (``corr.patched_detect_frame``) and runs
``tools/report.py --gate``: the stored baseline, protected sets and margins unchanged; HOME with its
leave-one-scene-out model as always. Nothing in the repo is changed. Writes results/2026-12-02_imgcorr/gate_<arm>.txt.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io as sio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corr  # noqa: E402

from barrels import pipeline as pl  # noqa: E402


def main() -> int:
    name, mode = sys.argv[1], sys.argv[2]
    pl.detect_frame = corr.patched_detect_frame(name, mode)
    spec = importlib.util.spec_from_file_location("report_tool", corr.BARRELS / "tools" / "report.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    buf = sio.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = mod.main(["--gate"])
    text = buf.getvalue()
    out = corr.BARRELS / "results" / "2026-12-02_imgcorr" / f"gate_{name}_{mode}.txt"
    out.write_text(f"# gate, {name} mode {mode} (pipeline.detect_frame patched in-process)\n\n{text}")
    print(text)
    print("written to", out)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
