#!/usr/bin/env python3
"""Step 1, a second look (reads what ``measure.py`` kept; no detector run): is the paint under stage 12's stray boxes
made by the noise? If the noise carried pixels across the limit, a pixel would be painted in a few of the 11 runs and
not in the others. So, for every place a stage 12 box is drawn in some run (the union of that box over the runs), each
pixel stage 12 paints there is followed over the 11 runs of the flicker replay.

    python steady.py No-correction --noise cal --cache DIR [--look STEM OUT.png]

Per group of boxes: the pixels painted in at least one run, in how many of the 11 runs each is painted (the share
painted in 9 or more = steady paint, in 3 or fewer = paint that comes and goes); and, for the boxes that come and go,
the paint in their place in the runs WITH the box against the runs WITHOUT it.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

from barrels import counting as ct  # noqa: E402

BLACK, BATH = "home_black", "home_bathtile"


class _B:
    def __init__(self, color, bb):
        self.color, self.bbox = color, tuple(bb)


def objects(rec: dict) -> list[dict]:
    """The distinct stage 12 boxes of a frame over its runs: barrels (by label index) and stray boxes (grouped as
    ``flicker.stray_runs`` does). Each: kind, color, the runs it is in, the union of its boxes."""
    out: dict = {}
    strays: list = []
    for i, r in enumerate(rec["runs"]):
        for e in r.get("s12", []):
            if e["gi"] is not None:
                o = out.setdefault(("A", e["gi"]), {"kind": "A", "color": e["color"], "runs": set(), "boxes": []})
            elif e["state"] == "N":
                b = _B(e["color"], e["bbox"])
                for o in strays:
                    if o["first"].color == b.color and ct.is_on(o["first"], b):
                        break
                else:
                    o = {"kind": "B", "color": e["color"], "runs": set(), "boxes": [], "first": b}
                    strays.append(o)
            else:
                continue
            o["runs"].add(i)
            o["boxes"].append(e["bbox"])
    return list(out.values()) + strays


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--cache", required=True)
    ap.add_argument("--look", nargs=2, default=None, metavar=("STEM", "PNG"))
    a = ap.parse_args()
    cdir = Path(a.cache) / f"{a.name}_{a.noise}_flicker"
    frames = json.loads((cdir / "_runs.json").read_text())["frames"]
    if a.look:
        return look(cdir, frames, *a.look)
    G: dict = {}
    for stem, rec in frames.items():
        objs = objects(rec)
        if not objs or not (cdir / f"{stem}.npz").exists():
            continue
        z = np.load(cdir / f"{stem}.npz")
        n = rec["n"]
        cnt = {c: np.zeros((n, 480, 640), bool) for c in (1, 2)}
        fin = z["final"]
        for c in (1, 2):
            s = fin & (z["color"] == c)
            cnt[c][z["run"][s], z["y"][s], z["x"][s]] = True
        place = ct.place_of(stem)
        for o in objs:
            m = np.zeros((480, 640), bool)
            for x0, y0, x1, y1 in o["boxes"]:
                m[max(0, y0):y1, max(0, x0):x1] = True
            sub = cnt[1][:, m] | cnt[2][:, m]              # runs x pixels of the place
            per_px = sub.sum(0)
            per_px = per_px[per_px > 0]
            per_run = sub.sum(1)
            if o["kind"] == "A":
                key = "barrels only stage 12 finds, black table" if place == BLACK else "barrels only stage 12 finds, other places"
            else:
                key = "stray stage 12 boxes, bathroom tile" if place == BATH else "stray stage 12 boxes, other places"
            g = G.setdefault(key, {"n": 0, "blink": 0, "px": [], "with": [], "without": [], "area": []})
            g["n"] += 1
            g["px"].append(per_px)
            g["area"].append(int(m.sum()))
            if len(o["runs"]) < n:
                g["blink"] += 1
                on = np.zeros(n, bool)
                on[list(o["runs"])] = True
                g["with"].append(float(per_run[on].mean()))
                g["without"].append(float(per_run[~on].mean()))
    q = lambda v: " / ".join(f"{x:.0f}" for x in np.percentile(v, (10, 50, 90))) if len(v) else "-"     # noqa: E731
    L = [f"# Is the paint under stage 12's boxes steady over the 11 runs? {a.name}, noise {a.noise}", "",
         "Per place a stage 12 box is drawn in some run. Pixels = painted there in at least one run.", "",
         "| boxes | distinct | that come and go | pixels painted in 9 to 11 runs | in 4 to 8 | in 1 to 3 | of the paint of one run, the share from pixels painted in 9 to 11 runs | "
         "paint in the place, runs with the box (10 / 50 / 90 %) | the same place, runs without the box |", "|---|---:|---:|---:|---:|---:|---:|---|---|"]
    for key in sorted(G):
        g = G[key]
        px = np.concatenate(g["px"]) if g["px"] else np.zeros(0)
        tot = max(1, len(px))
        L.append(f"| {key} | {g['n']} | {g['blink']} | {100 * (px >= 9).sum() / tot:.0f} % | {100 * ((px >= 4) & (px <= 8)).sum() / tot:.0f} % | {100 * (px <= 3).sum() / tot:.0f} % | "
                 f"{100 * px[px >= 9].sum() / max(1, px.sum()):.0f} % | {q(g['with'])} | {q(g['without'])} |")
    print("\n".join(L))
    return 0


def look(cdir: Path, frames: dict, stem: str, png: str) -> int:
    """A picture: the photo (top) and, under it, in how many of the 11 runs each pixel is painted by stage 12 (dark =
    1 run, white = 11), with every stage 12 box of every run outlined (green = on a barrel, red = a stray box)."""
    import cv2
    from barrels import io
    stem = stem if stem.startswith("4A8B_") else "4A8B_" + stem
    rec = frames[stem]
    z = np.load(cdir / f"{stem}.npz")
    img = io.load_image(io.find_image(stem)).copy()
    cnt = np.zeros((rec["n"], 480, 640), bool)
    s = z["final"]
    cnt[z["run"][s], z["y"][s], z["x"][s]] = True
    heat = (cnt.sum(0) * (255 // rec["n"])).astype(np.uint8)
    heat = cv2.cvtColor(heat, cv2.COLOR_GRAY2BGR)
    for r in rec["runs"]:
        for e in r.get("s12", []):
            x0, y0, x1, y1 = e["bbox"]
            for im in (img, heat):
                cv2.rectangle(im, (x0, y0), (x1, y1), (0, 255, 0) if e["gi"] is not None else (0, 0, 255), 1)
    ys = [e["bbox"][1] for r in rec["runs"] for e in r.get("s12", [])] or [50]
    ye = [e["bbox"][3] for r in rec["runs"] for e in r.get("s12", [])] or [480]
    a, b = max(0, min(ys) - 30), min(480, max(ye) + 30)
    out = np.vstack([img[a:b], heat[a:b]])
    cv2.imwrite(png, cv2.resize(out, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST))
    print(png, "rows", a, b)
    return 0


if __name__ == "__main__":
    sys.exit(main())
