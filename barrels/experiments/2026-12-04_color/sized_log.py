"""The barrel-sized color widening, patch by patch (colorx.sized with its log), on the corrected train frames: how
many extension pixels are accepted / refused, on a barrel (half of the patch's box inside a true box) or not, and why.
Lists the refused patches on a barrel. ``python sized_log.py ARM`` (an arm with "sized"). Measuring only."""
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import arms as A
from barrels import judge as jg, pipeline as pl
ARM = sys.argv[1]


def work(stem):
    spec = A.ARMS[ARM]
    f = jg.load_frame(stem); gts = jg.load_truth([stem]).gts[stem]
    fc = pl.Frame.from_image(A.stack.corr.exposure_then_half_gray(np.asarray(f.bgr))) if spec.get("stack") else f
    log = []
    kw = {k: v for k, v in spec["sized"].items() if k != "win"}
    A.colorx.sized(fc, A.model_for(spec.get("color", {})), A.model_for(spec["sized"]["win"]), A.CAM, log=log, **kw)
    out = []
    for e in log:
        x0, y0, x1, y1 = e["box"]
        a = max(1, (x1 - x0) * (y1 - y0))
        on = any((min(x1, g.bbox[2]) - max(x0, g.bbox[0])) * (min(y1, g.bbox[3]) - max(y0, g.bbox[1])) >= 0.5 * a
                 for g in gts if min(x1, g.bbox[2]) > max(x0, g.bbox[0]) and min(y1, g.bbox[3]) > max(y0, g.bbox[1]))
        out.append((stem, on, e))
    return out


if __name__ == "__main__":
    stems = sorted(jg.train_frames()["ordinary"])
    with Pool(9) as p:
        rows = [r for rs in p.map(work, stems) for r in rs]
    px, n = Counter(), Counter()
    for stem, on, e in rows:
        px[(e["why"], on)] += e["ext"]; n[(e["why"], on)] += 1
    print(f"{ARM}: extension pixels (patches) by outcome, on a barrel / not")
    for why in ("ok", "size", "fill", "weak"):
        print(f"  {why:5s} on a barrel {px[(why, True)]:8d} ({n[(why, True)]:4d})   not {px[(why, False)]:9d} ({n[(why, False)]:5d})")
    print("refused on a barrel, 150 extension pixels or more:")
    for stem, on, e in sorted(rows, key=lambda r: -r[2]["ext"]):
        if on and e["why"] != "ok" and e["ext"] >= 150:
            x0, y0, x1, y1 = e["box"]
            print(f"  {stem[5:]:34s} c{e['cls']} {e['why']:5s} ext {e['ext']:6d} box {e['box']} w/W {(x1 - x0) / e['W']:.2f} h/W {(y1 - y0) / e['W']:.2f} fill {e['fill']}")
    print("accepted not on a barrel, 300 extension pixels or more:")
    for stem, on, e in sorted(rows, key=lambda r: -r[2]["ext"]):
        if not on and e["why"] == "ok" and e["ext"] >= 300:
            x0, y0, x1, y1 = e["box"]
            print(f"  {stem[5:]:34s} c{e['cls']} ext {e['ext']:6d} box {e['box']} w/W {(x1 - x0) / e['W']:.2f} h/W {(y1 - y0) / e['W']:.2f} fill {e['fill']}")
