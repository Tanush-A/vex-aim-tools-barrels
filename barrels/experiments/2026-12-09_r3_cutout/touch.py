"""The touching frames, one by one, for judged versions (results/versions/<name>/boxes.json): found of the barrels
(boxes off in brackets) and boxes on no barrel, per frame; brightness 1 left out. Then every frame of ANY scene where two
versions of a pair differ. ``python touch.py today R3_today R1 R3_R1 N10S1 R3_N10S1`` (pairs: base, candidate, ...).
Measuring only."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import by_scene as B  # noqa: E402


def main():
    arms = sys.argv[1:]
    BX, stems, t = B.load(arms)
    fc = {a: {s: B.classify(BX, a, s, t) for s in stems} for a in arms}
    cell = lambda a, s: f"{fc[a][s].n_gt('found')}{' (' + str(fc[a][s].n_gt('off')) + ' off)' if fc[a][s].n_gt('off') else ''}{' +' + str(fc[a][s].extra) + ' wrong' if fc[a][s].extra else ''}"
    print("## the touching frames (found of the barrels; brightness 1 left out)\n")
    print("| frame | barrels | " + " | ".join(arms) + " |")
    print("|---|---|" + "---|" * len(arms))
    tot = {a: [0, 0, 0] for a in arms}
    for s in stems:
        if B.scene_of(s) != "touch":
            continue
        print(f"| {s[5:]} | {len(t.gts[s])} | " + " | ".join(cell(a, s) for a in arms) + " |")
        for a in arms:
            tot[a][0] += fc[a][s].n_gt("found"); tot[a][1] += len(t.gts[s]); tot[a][2] += fc[a][s].extra
    print("| **all touching frames** | " + str(tot[arms[0]][1]) + " | " + " | ".join(f"**{tot[a][0]}**, {tot[a][2]} wrong" for a in arms) + " |")
    for base, cand in zip(arms[0::2], arms[1::2]):
        print(f"\n## every frame where {cand} differs from {base} in found or in wrong boxes\n")
        print(f"| frame | barrels | {base} | {cand} |")
        print("|---|---|---|---|")
        for s in stems:
            a, b = fc[base][s], fc[cand][s]
            if a.n_gt("found") != b.n_gt("found") or a.extra != b.extra:
                print(f"| {s[5:]} | {len(t.gts[s])} | {cell(base, s)} | {cell(cand, s)} |")


if __name__ == "__main__":
    main()
