"""Shown jumps on the recordings, split into motion and flicker. A shown box "jumps" when an edge moves more than 10 % of
its height from one frame to the next (experiments/2026-12-03_flicker/metric.py). In a pan every box jumps, and that is
not flicker. Here a jump counts as flicker when the box comes back: on the frame after, it is nearer to where it was
before the jump than to where it jumped to. Also: frames, and the median move of a shown box per frame (how much the
picture itself moves). Measuring only.    python rec_jumps.py base N10S1 ..."""
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-03_flicker"))
import arms as A
import metric as M
from barrels import io, pipeline as pl


def dist(a, b):
    return max(abs(a.bbox[k] - b.bbox[k]) for k in range(4)) / (a.bbox[3] - a.bbox[1])


def task(args):
    arm, seq = args
    frames = [pl.Frame.from_image(io.load_image(f)) for f in sorted(Path(seq).glob("frame_*.png"))]
    _, shown = M.play(A.make(arm), frames)
    jumps = back = 0
    moves = []
    for i in range(1, len(shown)):
        for q in shown[i]:
            p = next((a for a in shown[i - 1] if M._on(a, q)), None)
            if p is None:
                continue
            moves.append(dist(p, q))
            if dist(p, q) > 0.1:
                jumps += 1
                r = next((c for c in shown[i + 1] if M._on(c, q)), None) if i + 1 < len(shown) else None
                if r is not None and dist(p, r) < 0.5 * dist(p, q):
                    back += 1
    return arm, Path(seq).name[-12:], len(frames), jumps, back, float(np.median(moves)) if moves else 0.0


if __name__ == "__main__":
    arms = sys.argv[1:]
    seqs = [str(p) for p in sorted(M.RECS.glob("*/*")) if p.is_dir()]
    with Pool(4) as pool:
        res = pool.map(task, [(a, s) for a in arms for s in seqs])
    for a in arms:
        rs = [r for r in res if r[0] == a]
        print(f"{a:10s} jumps {sum(r[3] for r in rs):3d}, of which the box comes back (flicker) {sum(r[4] for r in rs):3d} | per recording (frames, jumps, back, median move / H): "
              f"{[(r[1], r[2], r[3], r[4], round(r[5], 3)) for r in rs]}")
