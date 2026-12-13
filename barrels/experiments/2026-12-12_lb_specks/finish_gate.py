#!/usr/bin/env python3
"""The last step of ``check.py`` for ONE version whose judge and flicker run are already stored (the compute triage
of 2026-12-13: the running check was stopped after this version's flicker run, before the gate). Calls ``check.py``'s
own ``gate()`` with the stored flicker run, so the count gate (``report.py --gate --no-flicker`` with the version in
place of ``pipeline.detect_frame``; one process, clean photos) and the flicker clause (``flicker.compare`` against
today's stored run with the stored margins) are exactly the standard check's, and writes the same ``gate.md`` and
``summary_vs_today.md``.

    python finish_gate.py C1s_shape cal results/2026-12-12_lb_specks/versions_cal
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import check as CK  # noqa: E402

from barrels import flicker as fk  # noqa: E402


def main() -> int:
    name, noise, out = sys.argv[1], sys.argv[2], Path(sys.argv[3]).resolve()
    CK.NOISE, CK.OUT = noise, out
    d = out / name
    js = json.loads((d / "flicker.json").read_text())
    G = CK.gate(name, js["snapshot"])
    J = json.loads((d / "judge_vs_today.json").read_text())
    F = {"today": CK.flick_row(fk.load_baseline(CK._paths()["flicker"])["frames"]), name: js["summary"]}
    text = CK.summary(name, "today", J, G, F)
    (d / "summary_vs_today.md").write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
