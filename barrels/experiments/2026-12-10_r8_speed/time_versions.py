"""R8, measuring only: time per frame of each named version on the non-test train frames, one process, OpenCV's
default threads (as the laptop runs it live), plus a profile of one version by function. Changes nothing.
usage: time_versions.py OUT_DIR NAME... [--profile NAME]"""
import cProfile, json, pstats, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "versions"))
import numpy as np
import versions as V
from barrels import judge as jg

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
args = sys.argv[2:]; prof = None
if "--profile" in args:
    i = args.index("--profile"); prof = args[i + 1]; args = args[:i] + args[i + 2:]
fr = jg.train_frames(); stems = fr["ordinary"] + fr["extreme"] + fr["excluded"]; jg.require_train(stems)
frames = [jg.load_frame(s) for s in stems]
res = {}
for n in args:
    d = V.make(n); d(frames[0])                       # warm-up: imports, caches
    if hasattr(d, "reset"): d.reset()
    t = []
    for f in frames:
        if hasattr(d, "reset"):                       # a version that remembers frames: a still scene, its
            d.reset(); d(f); d(f)                     # window filled with this photo, the third call timed
        t0 = time.perf_counter(); d(f); t.append(time.perf_counter() - t0)
    t = np.array(t) * 1000
    res[n] = {"frames": len(t), "mean_ms": round(float(t.mean()), 1), "median_ms": round(float(np.median(t)), 1),
              "p90_ms": round(float(np.percentile(t, 90)), 1), "max_ms": round(float(t.max()), 1)}
    print(n, res[n], flush=True)
(out / "times.json").write_text(json.dumps(res, indent=1))
if prof:
    d = V.make(prof); d(frames[0])
    if hasattr(d, "reset"): d.reset()
    pr = cProfile.Profile()
    for f in frames[:80]:
        if hasattr(d, "reset"): d.reset(); d(f); d(f)
        pr.enable(); d(f); pr.disable()
    with open(out / f"profile_{prof}.txt", "w") as fh:
        pstats.Stats(pr, stream=fh).sort_stats("cumulative").print_stats(45)
