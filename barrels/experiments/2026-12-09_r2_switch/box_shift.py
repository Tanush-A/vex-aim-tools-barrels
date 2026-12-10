#!/usr/bin/env python3
"""Do the robust measures shrink boxes? For each pair (base, candidate) of versions judged by ``check.py``: on the clean
train frames, every candidate box matched to a base box (same color, IoU over 0.5), the change of each edge in pixels
(positive = the box grew on that side) and the change of width and height as a share of the base box. Reads only
``results/versions/<name>/boxes.json``.

    python box_shift.py today:today_rb25 R1:R1_rb25 R1:R1_rc25
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from barrels.detector import box_iou  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r2_switch"


def boxes(name: str) -> dict:
    """A version's clean-frame boxes: ``check.py`` saves them for the candidates; a base's are written by ``--save NAME``."""
    return json.loads((ROOT / "results" / "versions" / name / "boxes.json").read_text())


def save(name: str) -> None:
    """Run a version on the clean ordinary train frames and save its boxes as ``check.py`` does."""
    sys.path.insert(0, str(ROOT / "experiments" / "versions"))
    import versions as V
    from barrels import conditions as cnd, judge as jg
    d = V.make(name)
    out = {s: [(b.color, list(b.bbox), b.source) for b in d(jg.load_frame(s))] for s in jg.train_frames()[cnd.ORDINARY]}
    p = ROOT / "results" / "versions" / name
    p.mkdir(parents=True, exist_ok=True)
    (p / "boxes.json").write_text(json.dumps(out))


def main() -> int:
    if sys.argv[1] == "--save":
        save(sys.argv[2])
        return 0
    L = ["# Do the robust measures shrink boxes? (clean train frames, matched boxes)", "",
         "| base -> candidate | boxes matched | unchanged | left edge (+ = grew) mean px | top | right | bottom | width, median change | width: share narrower by over 5 % | wider by over 5 % |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for pair in sys.argv[1:]:
        a, b = pair.split(":")
        A, B = boxes(a), boxes(b)
        d, wr = [], []
        for stem, ba in A.items():
            for c, bb, _ in ba:
                cand = [x for x in B.get(stem, []) if x[0] == c and box_iou(tuple(x[1]), tuple(bb)) > 0.5]
                if not cand:
                    continue
                x = max(cand, key=lambda x: box_iou(tuple(x[1]), tuple(bb)))[1]
                d.append([bb[0] - x[0], bb[1] - x[1], x[2] - bb[2], x[3] - bb[3]])
                wr.append((x[2] - x[0]) / (bb[2] - bb[0]) - 1)
        d, wr = np.array(d, float), np.array(wr)
        L.append(f"| {a} -> {b} | {len(d)} | {np.mean(np.abs(d).sum(1) == 0) * 100:.0f} % | {d[:, 0].mean():+.2f} | {d[:, 1].mean():+.2f} | {d[:, 2].mean():+.2f} | {d[:, 3].mean():+.2f} | "
                 f"{100 * np.median(wr):+.1f} % | {100 * np.mean(wr < -0.05):.1f} % | {100 * np.mean(wr > 0.05):.1f} % |")
    text = "\n".join(L) + "\n"
    (OUT / "box_shift.md").write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
