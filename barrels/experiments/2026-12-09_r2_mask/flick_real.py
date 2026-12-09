#!/usr/bin/env python3
"""The flicker yardstick again, under the CALIBRATED camera noise (``realnoise.py``) instead of the judge's.

Same replay and same counts as ``check.py``'s flicker part (11 runs a frame through the version and the live tracker),
but every one of the 11 runs is a re-shot copy made by the calibrated model (gain 0.6 %, noise before JPEG packing,
then packed and unpacked: blotches of 8 px, stronger at edges, more blue noise under the lamp). The judge's noise and
every pass-rule number stay as they are; this is a second opinion on flicker only.

    python experiments/2026-12-09_r2_mask/flick_real.py today today_med3 ... [--jobs 4]
Writes results/2026-12-09_r2_mask/flick_real.json and flick_real.md.
"""
from __future__ import annotations

import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "2026-12-03_flicker"))
sys.path.insert(0, str(HERE.parent / "versions"))
import check as CK  # noqa: E402  (sets metric.A = versions)
import metric as M  # noqa: E402
import realnoise as RN  # noqa: E402

from barrels import conditions as cnd, judge as jg  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r2_mask"
_LOAD = jg.load_frame


def task(args):
    M.noisy = RN.noisy                                             # runs 1..10: the calibrated model
    jg.load_frame = lambda stem, *a, **k: RN.noisy(_LOAD(stem), 0, stem)   # run 0 too: every run is a re-shot copy
    try:
        return M.noise_task(args)
    finally:
        jg.load_frame = _LOAD


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="*")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / ("flick_real_smoke.json" if a.limit else "flick_real.json")
    res = json.loads(path.read_text()) if path.exists() else {}
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    got = {n: [] for n in a.names}
    if a.names:
        with Pool(a.jobs) as pool:
            for n, _kind, out in pool.imap_unordered(task, [(n, s) for n in a.names for s in stems], chunksize=2):
                got[n].append(out)
        for n in a.names:
            res[n] = CK.flick_row(got[n])
            (OUT / f"flick_real_rows_{n}.json").write_text(json.dumps(got[n], default=float))
        path.write_text(json.dumps(res, indent=1))
    L = ["# Flicker on still frames under the calibrated camera noise (11 re-shot copies a frame)", ""]
    for sc, title in (("in_scope", "Brightness 1 left out"), ("all", "Every train frame")):
        L += [f"## {title}", "", "| version | " + " | ".join(t for _, t in CK.FL) + " |", "|" + "---|" * (len(CK.FL) + 1)]
        L += [f"| {n} | " + " | ".join(str(res[n][sc][k]) for k, _ in CK.FL) + " |" for n in res]
        L.append("")
    if not a.limit:
        (OUT / "flick_real.md").write_text("\n".join(L))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
