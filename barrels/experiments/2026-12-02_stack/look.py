#!/usr/bin/env python3
"""Pictures of every barrel the pick gains or loses, and every frame where its boxes not on a barrel changed. Train only.

    python barrels/experiments/2026-12-02_stack/look.py S4

Each tile: two crops side by side (today | the arm) around the hand box (green); boxes yellow = orange barrel,
cyan = blue barrel; boxes not on their barrel magenta. Writes results/2026-12-02_stack/look_<arm>/sheet_NN.png (not
committed) and look_<arm>.md (one line per tile, with the source stage of the arm's box).
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stack  # noqa: E402

from barrels import judge as jg  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

RES = stack.BARRELS / "results" / "2026-12-02_stack"
BOX = {ORANGE: (0, 255, 255), BLUE: (255, 255, 0)}
S = 220


def crop(img, bb):
    x0, y0, x1, y1 = bb
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    half = max(60, int(1.0 * max(x1 - x0, y1 - y0)))
    a0, b0 = int(cx - half), int(cy - half)
    out = np.zeros((2 * half, 2 * half, 3), np.uint8)
    xa, ya, xb, yb = max(0, a0), max(0, b0), min(img.shape[1], a0 + 2 * half), min(img.shape[0], b0 + 2 * half)
    out[ya - b0:yb - b0, xa - a0:xb - a0] = img[ya:yb, xa:xb]
    return cv2.resize(out, (S, S), interpolation=cv2.INTER_AREA)


def draw(img, preds, gt=None, extra=()):
    img = img.copy()
    if gt is not None:
        cv2.rectangle(img, (gt[0], gt[1]), (gt[2] - 1, gt[3] - 1), (0, 255, 0), 1)
    for p in preds:
        x0, y0, x1, y1 = p.bbox
        e = tuple(int(v) for v in p.bbox) in extra
        cv2.rectangle(img, (x0, y0), (x1 - 1, y1 - 1), (255, 0, 255) if e else BOX[p.color], 2)
    return img


def label(img, t):
    cv2.rectangle(img, (0, 0), (img.shape[1], 13), (0, 0, 0), -1)
    cv2.putText(img, t, (2, 10), cv2.FONT_HERSHEY_SIMPLEX, 0.34, (255, 255, 255), 1, cv2.LINE_AA)
    return img


def main() -> None:
    arm = sys.argv[1]
    jd = RES / f"judge_{arm}"
    rows = [r for r in csv.DictReader((jd / "changes.csv").open()) if r["kind"] in ("gained", "lost")]
    boxch = json.loads((jd / "judge.json").read_text())["box_changes"]
    det = stack.detector(arm)
    base = jg.fixed_detector()
    tiles, lines = [], []
    items = [("barrel", r) for r in rows] + [("box", b) for b in boxch]
    for kind, r in items:
        s = r["stem"]
        f = jg.load_frame(s)
        pb, pc = base(s, f), det(s, f)
        bgr = np.asarray(f.bgr)
        if kind == "barrel":
            gt = tuple(int(v) for v in r["bbox"].split())
            near = [p for p in pc if p.bbox[0] < gt[2] and p.bbox[2] > gt[0] and p.bbox[1] < gt[3] and p.bbox[3] > gt[1]]
            src = ",".join(sorted({p.source for p in near})) or "-"
            t = f"{r['kind']} {r['color']} {s[5:]}"
            lines.append(f"| {len(lines) + 1} | {r['kind']} | {s} | {r['color']} | {r['before']} → {r['after']} | {src} |")
            extra = ()
        else:
            ex = [tuple(b) for _, b in r["boxes_after"]]
            if not ex:
                continue
            gt = ex[0]
            extra = set(ex)
            src = ",".join(sorted({p.source for p in pc if tuple(int(v) for v in p.bbox) in extra})) or "-"
            t = f"box {s[5:]} {r['before']}->{r['after']}"
            lines.append(f"| {len(lines) + 1} | box not on a barrel | {s} | {', '.join(c for c, _ in r['boxes_after'])} | "
                         f"{sum(r['before'].values())} → {sum(r['after'].values())} | {src} |")
        tiles.append(np.hstack([label(crop(draw(bgr, pb, gt if kind == 'barrel' else None), gt), f"{len(lines)} today"),
                                label(crop(draw(bgr, pc, gt if kind == 'barrel' else None, extra), gt), t)]))
    out = RES / f"look_{arm}"
    out.mkdir(exist_ok=True)
    per = 12
    for i in range(0, len(tiles), per):
        chunk = tiles[i:i + per]
        while len(chunk) % 3:
            chunk.append(np.zeros_like(tiles[0]))
        grid = np.vstack([np.hstack(chunk[k:k + 3]) for k in range(0, len(chunk), 3)])
        cv2.imwrite(str(out / f"sheet_{i // per + 1:02d}.png"), grid)
    (RES / f"look_{arm}.md").write_text(f"# Every change of {arm} against today (train)\n\n| # | what | frame | color | change | source of the arm's box |\n|---|---|---|---|---|---|\n"
                                        + "\n".join(lines) + "\n")
    print(len(tiles), "tiles")


if __name__ == "__main__":
    main()
