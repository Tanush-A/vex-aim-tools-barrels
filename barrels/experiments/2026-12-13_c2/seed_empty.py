"""C2 / N2, diagnosis only: the boxes each version puts on the empty train frames on one noise seed, with the step that
made each. Replays check.py's own seed. usage: seed_empty.py SEED NOISE NAME..."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "versions"))
import cv2
cv2.setNumThreads(2)
import versions as V
from barrels import conditions as cnd, flicker as fk, judge as jg

seed, noise, names = int(sys.argv[1]), sys.argv[2], sys.argv[3:]
stems = jg.train_frames()[cnd.ORDINARY]; truth = jg.load_truth(stems)
empty = [s for s in stems if not truth.gts[s]]
D = {n: V.make(n) for n in names}
print(f"{len(empty)} empty frames ({sum(truth.clean[s] for s in empty)} clean), seed {seed}, noise {noise}")
tot = {n: 0 for n in names}
for stem in empty:
    f0 = jg.load_frame(stem); f = fk.reshot(f0, seed, stem, noise); row = {}
    for n, d in D.items():
        if getattr(d, "still", None):
            row[n] = list(d.still([fk.reshot(f0, 1000 * j + seed, stem, noise) for j in range(d.k - 1, 0, -1)] + [f]))
        else:
            row[n] = list(d(f))
        tot[n] += len(row[n])
    if any(row.values()):
        print(f"  {stem.replace('4A8B_', '')} ({'clean' if truth.clean[stem] else 'cluttered'}):",
              {n: [(int(p.color), p.source, tuple(int(v) for v in p.bbox)) for p in out] for n, out in row.items() if out})
print("boxes on empty frames, raw count:", tot)
