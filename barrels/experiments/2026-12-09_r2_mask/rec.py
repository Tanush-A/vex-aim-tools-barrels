#!/usr/bin/env python3
"""Fix (a) on REAL frames: versions played over the recordings, through the live tracker.

Two sets: the truly still stretches found by ``still.py`` (at least 12 frames), and the six full recordings (four of
them move: the camera pans, a barrel comes and goes, a hand passes). Per version and stretch, the same counts as the
flicker yardstick (``experiments/2026-12-03_flicker/metric.py``, ``rec_task``):

- raw gaps: a box at frame t-1 and t+1, none on it at t;  one-frame boxes: a box at t only;
- big moves: a box moving over 15 % of its height between two frames;
- shown on/off and shown jumps (the 3-of-4 tracker).

    python experiments/2026-12-09_r2_mask/rec.py today today_med3 today_avg3 R1 R1_med3 ... [--jobs 4]
Writes results/2026-12-09_r2_mask/rec.json and rec.md. Measuring only.
"""
from __future__ import annotations

import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "2026-12-03_flicker"))
sys.path.insert(0, str(HERE.parent / "versions"))
import metric as M  # noqa: E402
import versions as V  # noqa: E402

from barrels import io, pipeline as pl  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r2_mask"
RECS = ROOT / "data" / "recordings"
KEYS = ("gaps", "blips", "moves", "shown_onoff", "shown_jumps", "raw_boxes", "shown_boxes")
WORDS = {"gaps": "raw gaps", "blips": "one-frame boxes", "moves": "big moves", "shown_onoff": "shown on/off", "shown_jumps": "shown jumps",
         "raw_boxes": "raw boxes", "shown_boxes": "shown boxes"}


def stats(raw, shown) -> dict:
    """The counts of ``metric.rec_task``, on any list of frames."""
    on = M._on
    gaps = blips = moves = 0
    for i in range(1, len(raw) - 1):
        for a in raw[i - 1]:
            if any(on(c, a) for c in raw[i + 1]):
                hit = [b for b in raw[i] if on(b, a)]
                if not hit:
                    gaps += 1
                elif max(abs(hit[0].bbox[k] - a.bbox[k]) for k in range(4)) > 0.15 * (a.bbox[3] - a.bbox[1]):
                    moves += 1
        for b in raw[i]:
            if not any(on(x, b) for x in raw[i - 1] + raw[i + 1]):
                blips += 1
    s_on = s_jump = 0
    for p, q in zip(shown, shown[1:]):
        s_on += sum(1 for b in q if not any(on(a, b) for a in p)) + sum(1 for a in p if not any(on(b, a) for b in q))
        for b in q:
            m = [a for a in p if on(a, b)]
            if m and max(abs(m[0].bbox[k] - b.bbox[k]) for k in range(4)) > 0.1 * (b.bbox[3] - b.bbox[1]):
                s_jump += 1
    return {"gaps": gaps, "blips": blips, "moves": moves, "shown_onoff": s_on, "shown_jumps": s_jump,
            "raw_boxes": sum(len(r) for r in raw), "shown_boxes": sum(len(s) for s in shown)}


def task(args):
    name, seq, a, b, tag = args
    detect = V.make(name)
    files = sorted((RECS / seq).glob("frame_*.png"))[a:(b + 1) if b is not None else None]
    frames = [pl.Frame.from_image(io.load_image(f)) for f in files]
    raw, shown = M.play(detect, frames)
    return name, tag, {"seq": seq, "frames": len(frames)} | stats(raw, shown)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="*")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--table", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "rec.json"
    res = json.loads(path.read_text()) if path.exists() else {}
    if not a.table:
        still = [r for r in json.loads((OUT / "still.json").read_text())]
        tasks = []
        for n in a.names:
            for r in still:
                if r["still_len"] >= 12:
                    tasks.append((n, r["seq"], r["still_run"][0], r["still_run"][1], f"still: {r['seq']} frames {r['still_run'][0]} to {r['still_run'][1]}"))
                tasks.append((n, r["seq"], 0, None, f"full: {r['seq']}"))
        with Pool(a.jobs) as pool:
            for n, tag, out in pool.imap_unordered(task, tasks):
                res.setdefault(n, {})[tag] = out
        path.write_text(json.dumps(res, indent=1))
    names = a.names or sorted(res)
    tags = sorted({t for n in names for t in res.get(n, {})}, key=lambda t: (not t.startswith("still"), t))
    L = ["# Versions on the real recordings (raw boxes and the 3-of-4 tracker)", ""]
    for kind, title in (("still", "The truly still stretches, summed"), ("full", "The six full recordings, summed (four of them move)")):
        L += [f"## {title}", "", "| version | frames | " + " | ".join(WORDS[k] for k in KEYS) + " |", "|---|---|" + "---|" * len(KEYS)]
        for n in names:
            rows = [v for t, v in res.get(n, {}).items() if t.startswith(kind)]
            if rows:
                L.append(f"| {n} | {sum(r['frames'] for r in rows)} | " + " | ".join(str(sum(r[k] for r in rows)) for k in KEYS) + " |")
        L.append("")
    L += ["## Per stretch", "", "| stretch | version | frames | " + " | ".join(WORDS[k] for k in KEYS) + " |", "|---|---|---|" + "---|" * len(KEYS)]
    for t in tags:
        for n in names:
            if t in res.get(n, {}):
                r = res[n][t]
                L.append(f"| {t} | {n} | {r['frames']} | " + " | ".join(str(r[k]) for k in KEYS) + " |")
    (OUT / "rec.md").write_text("\n".join(L))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
