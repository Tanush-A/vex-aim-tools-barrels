#!/usr/bin/env python3
"""R2: today's found on the clean train frames (must stay 168.08 of 219), and today_avg4 / today_lr4 on the same
clean frames (each its own scene, so they must be identical). Measuring only.   python clean_found.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402


def main() -> int:
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    runs = {}
    for n in ("today", "today_avg4", "today_lr4"):
        d = V.make(n)
        r = jg.Run(n)
        for s in stems:
            if hasattr(d, "reset"):
                d.reset()
            preds = list(d(jg.load_frame(s)))
            r.boxes[s] = preds
            r.counts[s] = ct.classify_frame(s, preds, truth.gts[s], truth.clean[s])
        runs[n] = r
    for n in ("today", "today_avg4", "today_lr4"):
        j = jg.compare(runs["today"], runs[n], frames, truth)
        b, c = j.total
        same = all([x.bbox for x in runs[n].boxes[s]] == [x.bbox for x in runs["today"].boxes[s]] for s in stems)
        print(f"{n}: found {c.found_w:.2f} (today {b.found_w:.2f}); boxes off a barrel {c.extra_w:.2f}; clean-empty {c.clean_empty}; "
              f"boxes identical to today on all {len(stems)} frames: {same}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
