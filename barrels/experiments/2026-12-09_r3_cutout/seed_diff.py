"""Every frame and noise seed where a version differs from its base in found or in boxes off a barrel, with the boxes.
``python seed_diff.py R3k_R1 [MORE ...]`` (base = the part of the name after the first _). Measuring only."""
import json
import sys
from pathlib import Path

from barrels import counting as ct, judge as jg
from barrels.detect_types import Barrel

R = Path(__file__).resolve().parents[2] / "results" / "versions"
for cand in sys.argv[1:]:
    base = cand.split("_", 1)[1]
    A = json.loads((R / base / "boxes_seeds.json").read_text())
    B = json.loads((R / cand / "boxes_seeds.json").read_text())
    stems = list(A["1"])
    t = jg.load_truth(stems)
    for sd in A:
        for s in stems:
            f = lambda X: ct.classify_frame(s, [Barrel(color=c, bbox=tuple(b), confidence=1.0) for c, b, _ in X[sd][s]], t.gts[s], t.clean[s])
            a, b = f(A), f(B)
            if a.extra != b.extra or a.n_gt("found") != b.n_gt("found"):
                print(f"{cand} seed {sd} {s[5:]}: found {a.n_gt('found')} -> {b.n_gt('found')}, off a barrel {a.extra} -> {b.extra}")
                if a.extra != b.extra:
                    print(f"    truth {[(g.color, g.bbox) for g in t.gts[s]]}\n    {base} {A[sd][s]}\n    {cand} {B[sd][s]}")
