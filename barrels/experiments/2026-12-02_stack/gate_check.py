#!/usr/bin/env python3
"""The never-regress gate for a stack arm: ``tools/report.py --gate`` with ``pipeline.detect_frame`` replaced in-process.

    python barrels/experiments/2026-12-02_stack/gate_check.py S1

Writes results/2026-12-02_stack/gate_<arm>.md. Nothing in the repo is changed.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io as sio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stack  # noqa: E402

from barrels import pipeline as pl  # noqa: E402


def main() -> int:
    arm = sys.argv[1]
    pl.detect_frame = stack.patched_detect_frame(arm)
    spec = importlib.util.spec_from_file_location("report_tool", stack.BARRELS / "tools" / "report.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    buf = sio.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = mod.main(["--gate"])
    out = stack.BARRELS / "results" / "2026-12-02_stack" / f"gate_{arm}.md"
    out.write_text(f"# gate, {arm} (pipeline.detect_frame patched in-process)\n\n{buf.getvalue()}")
    print([l for l in buf.getvalue().splitlines() if l.startswith("RESULT")])
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
