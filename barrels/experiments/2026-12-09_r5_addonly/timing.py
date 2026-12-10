#!/usr/bin/env python3
"""ms per frame of versions, relative to ``today`` in the same run (PREREG.md, part 4). The disk memo is OFF here.

    python timing.py today R1 R1K R1A [--step 3]          # every 3rd train frame, one process, versions interleaved
    python timing.py --profile R1A [--step 6]             # where the time goes (cProfile, cumulative per function)

Other agents share the laptop, so the multiple of ``today`` is the number to read, not the ms. Each version gets a
fresh ``Frame`` of the same picture (a Frame keeps its own HSV conversion). The order of the versions rotates from
frame to frame. Writes results/2026-12-09_r5_addonly/timing.json / timing.md (or profile_<name>.md).
"""
from __future__ import annotations

import argparse
import cProfile
import json
import os
import pstats
import sys
import time
from pathlib import Path

import numpy as np

os.environ.pop("R5_MEMO", None)
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-09_r5_addonly"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "versions"))
import addonly as ao  # noqa: E402
import versions as V  # noqa: E402

from barrels import conditions as cnd, judge as jg, pipeline as pl  # noqa: E402

DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
WATCH = [("stack.py", "run"), ("pipeline.py", "detect_frame"), ("corr.py", "exposure_then_half_gray"), ("pipeline.py", "from_image"), ("pipeline.py", "segment"),
         ("colorx.py", "sized"), ("detector.py", "detect"), ("contrast.py", "contrast_mask"), ("contrast.py", "respond"), ("contrast.py", "find"),
         ("contrast.py", "features"), ("contrast.py", "measure"), ("contrast.py", "paint"), ("gaps.py", "edge_response"), ("stage12.py", "run"),
         ("stage12.py", "paint_feat"), ("stage12.py", "guard"), ("addonly.py", "light"), ("addonly.py", "merge")]


def stat(v) -> dict:
    v = np.array(v) * 1000
    return {"mean_ms": round(float(v.mean()), 1), "median_ms": round(float(np.median(v)), 1), "p90_ms": round(float(np.percentile(v, 90)), 1)}


def run(names: list[str], stems: list[str]) -> dict:
    D = {n: V.make(n) for n in names}
    f = jg.load_frame(stems[0])
    for d in D.values():
        d(pl.Frame.from_image(f.bgr))                                      # warm up (models read once)
    t: dict = {n: [] for n in names}
    extra: dict = {"light": [], "correct": [], "gain": []}
    for i, s in enumerate(stems):
        bgr = jg.load_frame(s).bgr
        order = names[i % len(names):] + names[:i % len(names)]
        for n in order:
            fr = pl.Frame.from_image(bgr)
            t0 = time.perf_counter(); D[n](fr); t[n].append(time.perf_counter() - t0)
        t0 = time.perf_counter(); m = ao.light(bgr); extra["light"].append(time.perf_counter() - t0)
        t0 = time.perf_counter(); ao.corr.exposure_then_half_gray(np.asarray(bgr)); extra["correct"].append(time.perf_counter() - t0)
        extra["gain"].append(m["gain"])
    scope = [i for i, s in enumerate(stems) if not any(d in s for d in DIM1)]
    out = {"_frames": len(stems), "_frames_in_scope": len(scope), "versions": {}}
    for n in names:
        out["versions"][n] = stat(t[n]) | {"in_scope_mean_ms": round(float(np.mean([t[n][i] for i in scope]) * 1000), 1)}
    base = out["versions"].get("today", {}).get("mean_ms")
    for n in names:
        if base:
            out["versions"][n]["x_today"] = round(out["versions"][n]["mean_ms"] / base, 2)
            out["versions"][n]["x_today_in_scope"] = round(out["versions"][n]["in_scope_mean_ms"] / out["versions"]["today"]["in_scope_mean_ms"], 2)
    out["light_numbers"] = stat(extra["light"])
    out["the_correction_itself"] = stat(extra["correct"])
    return out


def profile(name: str, stems: list[str]) -> list[str]:
    d = V.make(name)
    frames = [pl.Frame.from_image(jg.load_frame(s).bgr) for s in stems]
    d(pl.Frame.from_image(frames[0].bgr))
    pr = cProfile.Profile()
    pr.enable()
    for f in frames:
        d(f)
    pr.disable()
    st = pstats.Stats(pr)
    total = max(ct for (fn, _, _), (_, _, _, ct, _) in st.stats.items())
    got = {}
    for (fn, _line, func), (_cc, nc, _tt, ct, _callers) in st.stats.items():
        key = (Path(fn).name, func)
        if key in WATCH:
            got[key] = (got.get(key, (0, 0))[0] + ct, got.get(key, (0, 0))[1] + nc)
    L = [f"# Where the time goes: {name} ({len(stems)} frames, cProfile; cumulative time per function, share of the whole)", "",
         "A function's time includes what it calls (``stack.run`` is one whole pass; ``contrast_mask`` holds ``respond``, ``find``, ``measure``, ``paint``).",
         "The profiler slows plain-Python loops more than numpy calls: read the shares, not the ms.", "",
         "| function | calls per frame | ms per frame | share |", "|---|---|---|---|"]
    for key in WATCH:
        if key in got:
            ct, nc = got[key]
            L.append(f"| {key[0][:-3]}.{key[1]} | {nc / len(stems):.1f} | {1000 * ct / len(stems):.1f} | {100 * ct / total:.0f} % |")
    L.append(f"| whole version | 1 | {1000 * total / len(stems):.1f} | 100 % |")
    return L


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="*")
    ap.add_argument("--step", type=int, default=3)
    ap.add_argument("--profile", default=None)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    stems = sorted(jg.train_frames()[cnd.ORDINARY])[::a.step]
    OUT.mkdir(parents=True, exist_ok=True)
    if a.profile:
        L = profile(a.profile, stems)
        (OUT / f"profile_{a.profile}.md").write_text("\n".join(L) + "\n")
        print("\n".join(L))
        return 0
    out = run(a.names, stems)
    (OUT / f"timing{a.tag}.json").write_text(json.dumps(out, indent=1) + "\n")
    L = [f"# ms per frame ({out['_frames']} train frames, every {a.step}th; one process; the laptop is shared, read the multiple of today)", "",
         "| version | mean ms | median | p90 | x today | mean ms, brightness 1 left out | x today |", "|---|---|---|---|---|---|---|"]
    for n, v in out["versions"].items():
        L.append(f"| {n} | {v['mean_ms']} | {v['median_ms']} | {v['p90_ms']} | {v.get('x_today', '')} | {v['in_scope_mean_ms']} | {v.get('x_today_in_scope', '')} |")
    L += ["", f"The light numbers (gain, cast): {out['light_numbers']['mean_ms']} ms. The correction itself (a new picture): {out['the_correction_itself']['mean_ms']} ms.", ""]
    (OUT / f"timing{a.tag}.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
