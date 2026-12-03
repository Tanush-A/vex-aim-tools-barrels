#!/usr/bin/env python3
"""The never-regress gate for an arm of arms.py: ``tools/report.py --gate`` with ``pipeline.detect_frame`` replaced
in-process (as experiments/2026-12-02_stack/gate_check.py).

    python barrels/experiments/2026-12-03_flicker/gate_check.py F1a
Writes results/2026-12-03_flicker/gate_<arm>.md. Nothing in the repo is changed."""
from __future__ import annotations

import contextlib
import importlib.util
import io as sio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import arms as A  # noqa: E402

from barrels import pipeline as pl  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    arm = sys.argv[1]
    d = A.make(arm)
    pl.detect_frame = lambda frame, *a, **k: d(frame)
    spec = importlib.util.spec_from_file_location("report_tool", ROOT / "tools" / "report.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    buf = sio.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = mod.main(["--gate"])
    out = ROOT / "results" / "2026-12-03_flicker" / f"gate_{arm}.md"
    out.write_text(f"# gate, {arm} (pipeline.detect_frame patched in-process)\n\n{buf.getvalue()}")
    print([l for l in buf.getvalue().splitlines() if l.startswith("RESULT")], rc)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
