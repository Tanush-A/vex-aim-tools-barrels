"""Frames where an arm differs from another (saved boxes of quick.py): barrels lost / gained, wrong boxes added /
removed. ``python diff.py ARM [REF=base]``. Measuring only."""
import json, sys
from pathlib import Path
from barrels import counting as ct, judge as jg
from barrels.detect_types import Barrel
R = Path(__file__).resolve().parents[2] / "results" / "2026-12-04_color"
arm, ref = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "base")
A, B = (json.loads((R / f"boxes_{n}.json").read_text()) for n in (arm, ref))
t = jg.load_truth(list(A))
def fc(bx, s): return ct.classify_frame(s, [Barrel(color=c, bbox=tuple(b), confidence=1.0) for c, b, _ in bx[s]], t.gts[s], t.clean[s])
for s in sorted(A):
    a, b = fc(A, s), fc(B, s)
    df, dx = a.n_gt("found") - b.n_gt("found"), a.extra - b.extra
    if df or dx:
        print(f"{s:45s} found {df:+d}  wrong {dx:+d}   {[x[2] for x in A[s]]}")
