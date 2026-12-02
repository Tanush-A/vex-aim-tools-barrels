#!/usr/bin/env python3
"""Round 2, part 2 (PREREG addendum): ``tools/report.py --vendor --places`` and ``report.py --places`` (Dave's
office frames are in its tables, indicative), for today or for a correction arm (``pipeline.detect_frame`` replaced
in-process, as ``gate_check.py``). Train frames only (report.py's default).

    python barrels/experiments/2026-12-02_imgcorr/vendor_check.py today
    python barrels/experiments/2026-12-02_imgcorr/vendor_check.py D_exposure_halfgray W

Writes results/2026-12-02_imgcorr/vendor_<arm>.txt and places_<arm>.txt.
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


def main() -> None:
    tag = "today"
    if sys.argv[1] != "today":
        name, mode = sys.argv[1], sys.argv[2]
        pl.detect_frame = corr.patched_detect_frame(name, mode)
        tag = f"{name}_{mode}"
    spec = importlib.util.spec_from_file_location("report_tool", corr.BARRELS / "tools" / "report.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for kind, argv in (("vendor", ["--vendor", "--places"]), ("places", ["--places", "--base-model", "default"])):
        buf = sio.StringIO()
        with contextlib.redirect_stdout(buf):
            mod.main(argv)
        out = corr.BARRELS / "results" / "2026-12-02_imgcorr" / f"{kind}_{tag}.txt"
        out.write_text(f"# report.py {' '.join(argv)}; candidate = {tag} (pipeline.detect_frame patched in-process)\n\n{buf.getvalue()}")
        print("wrote", out)


if __name__ == "__main__":
    main()
