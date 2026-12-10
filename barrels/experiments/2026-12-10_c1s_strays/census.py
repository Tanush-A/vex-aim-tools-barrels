#!/usr/bin/env python3
"""Step 1 (measuring only, no detector changed): every stray box that comes and goes in a version's flicker run, with
where it came from. Replays exactly what ``check.py``'s flicker step replays (``flicker.frame_record``: the photo, then
10 re-shots in order; a version that keeps frames is reset at every photo), but keeps the boxes, not only the counts.

    python census.py today C1s [--noise cal] [--jobs 4]

Writes results/2026-12-10_c1s_strays/census_<noise>/<name>.json: per gated train frame, per distinct stray box (the
grouping of ``flicker.stray_runs``): color, the first box seen, every box of it per run, the source of each
(``Barrel.source``: det1/det2/det3 = stages 1-10 on the color step's mask, contrast = stage 11, contrast_edge = the
frame-edge rule, stage12, body = the body-against-table proposer). Checks that its stray counts equal the stored run's.
"""
from __future__ import annotations

import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import versions as V  # noqa: E402

from barrels import counting as ct, flicker as fk, judge as jg  # noqa: E402

OUT = ROOT / "results" / "2026-12-10_c1s_strays"
_W: dict = {}


def _init(name, noise):
    import cv2
    cv2.setNumThreads(1)
    _W.update(d=V.make(name), noise=noise)


def strays_with_boxes(per_run: list[list]) -> list[dict]:
    """``flicker.stray_runs`` with the boxes kept: same grouping (same color, ``is_on`` the first box seen)."""
    groups: list[dict] = []
    for r, boxes in enumerate(per_run):
        for b in boxes:
            for g in groups:
                if g["first"].color == b.color and ct.is_on(g["first"], b):
                    g["runs"].add(r)
                    g["boxes"].append((r, list(b.bbox), b.source))
                    break
            else:
                groups.append({"first": b, "runs": {r}, "boxes": [(r, list(b.bbox), b.source)]})
    return [{"color": g["first"].color, "first": list(g["first"].bbox), "runs": sorted(g["runs"]), "boxes": g["boxes"]} for g in groups]


def one(stem: str) -> dict:
    d = _W["d"]
    if getattr(d, "reset", None):
        d.reset()
    f0 = jg.load_frame(stem)
    frames = [f0] + [fk.reshot(f0, s, stem, _W["noise"]) for s in fk.SEEDS]
    gts, clean = ct.load_gts([stem])
    raw = [list(d(f)) for f in frames]
    if getattr(d, "reset", None):
        d.reset()
    counts = [ct.classify_frame(stem, r, gts[stem], clean[stem]) for r in raw]
    per_run = [[b for b, s in zip(r, c.boxes) if s == ct.NOTHING] for r, c in zip(raw, counts)]
    return {"stem": stem, "n": len(frames), "strays": strays_with_boxes(per_run), "check": fk.stray_runs(per_run)}


def stored_path(name: str, noise: str, stored: str | None) -> Path:
    if name == "today":
        return ROOT / "results" / "2026-12-09_noise_calib" / "baseline_cal" / "flicker.json" if noise == "cal" else fk.FLICKER_PATH
    d = Path(stored) if stored else ROOT / "results" / "2026-12-09_noise_calib" / f"versions_{noise}"
    return d / name / "flicker.json"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--stored", default=None, help="folder with <name>/flicker.json to check against (default: the noise-calib runs)")
    a = ap.parse_args()
    stems = [s for s in fk.gate_stems() if fk.is_gated(s)]
    out = OUT / f"census_{a.noise}"
    out.mkdir(parents=True, exist_ok=True)
    for name in a.names:
        with Pool(a.jobs, initializer=_init, initargs=(name, a.noise)) as pool:
            recs = {r["stem"]: r for r in pool.imap_unordered(one, stems, chunksize=2)}
        recs = {s: recs[s] for s in stems}
        sp = stored_path(name, a.noise, a.stored)
        same = None
        if sp.exists():
            js = json.loads(sp.read_text())
            fr = js["snapshot"]["frames"] if "snapshot" in js else js["frames"]
            st = {r["stem"]: sorted(r["strays"]) for r in fr}
            diff = [s for s in stems if sorted(recs[s]["check"]) != st.get(s)]
            same = not diff
            print(f"{name}: stray counts equal the stored run on {len(stems) - len(diff)} of {len(stems)} frames; differ: {diff[:10]}")
        blink = sum(1 for r in recs.values() for g in r["strays"] if len(g["runs"]) < r["n"])
        print(f"{name}: stray boxes that come and go (gated) {blink}")
        (out / f"{name}.json").write_text(json.dumps({"name": name, "noise": a.noise, "same_as_stored": same, "frames": recs}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
