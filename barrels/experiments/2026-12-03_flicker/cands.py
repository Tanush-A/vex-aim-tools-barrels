"""Every stage-11 candidate on the clean train frames (and 3 noise seeds): its color, strength, orange part, the
other reasons, and whether its stripe point is on a true barrel of its color. For: where do true barrels sit against
strength_min and orange_min, and what would a lower number let in. Measuring only."""
from __future__ import annotations

import json
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ftrace as tr  # noqa: E402
import run as R  # noqa: E402

from barrels import contrast as cn, judge  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "results" / "2026-12-03_flicker"


def work(stem):
    f0 = judge.load_frame(stem)
    t_ = judge.load_truth([stem])
    gts = t_.gts[stem]
    out = []
    for s in (0, 1, 2, 3):
        f = f0 if s == 0 else R.noisy(f0, s, stem)
        t = tr.trace(f)
        for c in t["cands"]:
            i = c.info
            on = [g for g in gts if cn._inside(g.bbox, c.x, c.row)]
            out.append({"stem": stem, "seed": s, "color": c.color, "strength": round(c.strength, 3), "x": c.x, "row": c.row,
                        "reasons": list(i.get("reasons", [])), "painted": int(i.get("painted", 0)),
                        "orange_part": None if i.get("orange_part") is None else round(float(i["orange_part"]), 3),
                        "on_true": any(g.color == c.color for g in on), "on_other": any(g.color != c.color for g in on),
                        "clean": t_.clean[stem], "n_gt": len(gts)})
    return out


if __name__ == "__main__":
    stems = sorted(judge.train_frames()["ordinary"])
    with Pool(9) as p:
        rows = [r for rs in p.map(work, stems) for r in rs]
    (OUT / "cands.json").write_text(json.dumps(rows))
    print(len(rows))
