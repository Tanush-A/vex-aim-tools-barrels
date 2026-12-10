"""Found / barrels and wrong boxes by scene kind (the scene tag of the frame name: touch, occl, close, ...) for judged
versions (results/versions/<name>/boxes.json), per frame, brightness 1 left out. ``by_scene.py`` of 2026-12-04 for the
versions folder. ``python by_scene.py today R3_today R1 R3_R1 N10S1 R3_N10S1``. Measuring only."""
import json
import sys
from collections import defaultdict
from pathlib import Path

from barrels import counting as ct, judge as jg
from barrels.detect_types import Barrel

R = Path(__file__).resolve().parents[2] / "results" / "versions"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")


def scene_of(stem: str) -> str:
    s = stem.split("_")[3]
    return "occl" if s.startswith("occl") else s


def load(names):
    BX = {a: json.loads((R / a / "boxes.json").read_text()) for a in names}
    stems = [s for s in sorted(BX[names[0]]) if not any(d in s for d in DIM1)]
    return BX, stems, jg.load_truth(stems)


def classify(BX, a, s, t):
    return ct.classify_frame(s, [Barrel(color=c, bbox=tuple(b), confidence=1.0) for c, b, _ in BX[a][s]], t.gts[s], t.clean[s])


def main():
    arms = sys.argv[1:]
    BX, stems, t = load(arms)
    agg = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0]))
    for s in stems:
        for a in arms:
            fc = classify(BX, a, s, t)
            for key in (scene_of(s), "ALL"):
                k = agg[key][a]
                k[0] += fc.n_gt("found"); k[1] += len(fc.gt); k[2] += fc.extra; k[3] += fc.n_gt("off")
    print("found / barrels (box off) wrong boxes, per frame, brightness 1 left out")
    print("| scene | frames | " + " | ".join(arms) + " |")
    print("|---|---|" + "---|" * len(arms))
    for scene in sorted(agg, key=lambda k: -agg[k][arms[0]][1]):
        nfr = len(stems) if scene == "ALL" else sum(1 for s in stems if scene_of(s) == scene)
        print(f"| {scene} | {nfr} | " + " | ".join(f"{agg[scene][a][0]}/{agg[scene][a][1]} ({agg[scene][a][3]}) {agg[scene][a][2]}" for a in arms) + " |")


if __name__ == "__main__":
    main()
