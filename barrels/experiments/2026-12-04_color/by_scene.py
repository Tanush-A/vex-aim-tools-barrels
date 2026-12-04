"""Found / barrels and wrong boxes by scene kind (the scene tag of the frame name: touch, occl, close, ...) for saved
arms (quick.py), per frame, the three dimmest wood sets left out. ``python by_scene.py base S3F NEW``. Measuring only."""
import json, sys
from collections import defaultdict
from pathlib import Path
from barrels import counting as ct, judge as jg
from barrels.detect_types import Barrel
R = Path(__file__).resolve().parents[2] / "results" / "2026-12-04_color"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
arms = sys.argv[1:]
BX = {a: json.loads((R / f"boxes_{a}.json").read_text()) for a in arms}
stems = [s for s in sorted(BX[arms[0]]) if not any(d in s for d in DIM1)]
t = jg.load_truth(stems)
agg = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0]))
for s in stems:
    scene = s.split("_")[3]
    scene = "occl" if scene.startswith("occl") else scene
    for a in arms:
        fc = ct.classify_frame(s, [Barrel(color=c, bbox=tuple(b), confidence=1.0) for c, b, _ in BX[a][s]], t.gts[s], t.clean[s])
        k = agg[scene][a]
        k[0] += fc.n_gt("found"); k[1] += len(fc.gt); k[2] += fc.extra; k[3] += fc.n_gt("off")
print(f"{'scene':10s} {'frames':>6s} " + " ".join(f"{a + ' found/n (off) wrong':>30s}" for a in arms))
for scene in sorted(agg, key=lambda k: -agg[k][arms[0]][1]):
    nfr = sum(1 for s in stems if (s.split('_')[3].startswith('occl') and scene == 'occl') or s.split('_')[3] == scene)
    print(f"{scene:10s} {nfr:6d} " + " ".join(f"{f'{agg[scene][a][0]}/{agg[scene][a][1]} ({agg[scene][a][3]}) {agg[scene][a][2]}':>30s}" for a in arms))
