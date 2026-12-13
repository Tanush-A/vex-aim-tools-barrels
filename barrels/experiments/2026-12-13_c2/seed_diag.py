"""C2, diagnosis only: which barrels of one place does a version lose on one noise seed that today finds?
Replays check.py's own seed (same re-shot photo, same still-camera copies). usage: seed_diag.py SEED PLACE NOISE NAME..."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "versions"))
import cv2
cv2.setNumThreads(2)
import versions as V
from barrels import conditions as cnd, counting as ct, flicker as fk, judge as jg

seed, place, noise, names = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4:]
stems = [s for s in jg.train_frames()[cnd.ORDINARY] if cnd.info(ct.condition_of(s)).place == place]
truth = jg.load_truth(stems)
D = {n: V.make(n) for n in ["today"] + names}
print(f"{place}: {len(stems)} frames, seed {seed}, noise {noise}")
for stem in stems:
    f0 = jg.load_frame(stem); f = fk.reshot(f0, seed, stem, noise); row = {}
    for n, d in D.items():
        if getattr(d, "still", None):
            out = list(d.still([fk.reshot(f0, 1000 * j + seed, stem, noise) for j in range(d.k - 1, 0, -1)] + [f]))
            one = list(d.still([f]))                                   # the same newest copy alone: is the still camera the cause?
        else:
            out = list(d(f)); one = out
        row[n] = (ct.classify_frame(stem, out, truth.gts[stem], truth.clean[stem]), out, ct.classify_frame(stem, one, truth.gts[stem], truth.clean[stem]))
    base = row["today"][0].gt
    for n in names:
        fc, out, fc1 = row[n]
        for i, (a, b) in enumerate(zip(base, fc.gt)):
            if a != b:
                g = truth.gts[stem][i]
                print(f"  {stem.replace('4A8B_', '')} barrel #{i} ({g.color}, box {tuple(int(v) for v in g.bbox)}): today {a} -> {n} {b}; {n} on the newest copy alone: {fc1.gt[i]}")
                print(f"      {n} boxes: {[(int(p.color), tuple(int(v) for v in p.bbox), p.source) for p in out]}")
                print(f"      today boxes: {[(int(p.color), tuple(int(v) for v in p.bbox), p.source) for p in row['today'][1]]}")
