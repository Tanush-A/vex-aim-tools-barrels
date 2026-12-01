"""Old _hmean (copied from barrels at 8650b52) against the new one: bit-identical on every map respond makes on every
non-test train frame, and on random inputs."""
import sys; sys.path.insert(0, sys.argv[1])
import numpy as np
from barrels import contrast as cn, judge as jg, geometry as geo
assert cn.__file__.startswith(sys.argv[1])
def old(a, half):
    h, w = a.shape
    cs = np.zeros((h, w + 1), np.float64); np.cumsum(a, axis=1, out=cs[:, 1:])
    x = np.arange(w)[None, :]
    hi = np.clip(x + half[:, None] + 1, 0, w); lo = np.clip(x - half[:, None], 0, w)
    return (np.take_along_axis(cs, hi, 1) - np.take_along_axis(cs, lo, 1)) / (2 * half[:, None] + 1)
fr = jg.train_frames(); stems = fr["ordinary"] + fr["extreme"] + fr["excluded"]; jg.require_train(stems)
cfg = cn.ContrastConfig(); rb = cn.row_bands(geo.AIM_4A8B6118_BOXFIT, 480, cfg); n = bad = 0
for st in stems:
    rgb = jg.load_frame(st).rgb
    chan, good = cn.channel(rgb, cfg.offset), cn.usable(rgb, cfg)
    S, U, L, valid = cn.band_means(chan, good, rb, cfg); score = cn.sandwich(S, U, L, valid)
    for sgn in (1.0, -1.0):
        s = np.maximum(sgn * score, 0.0)
        for a in ((s > cfg.margin).astype(np.float64), s):
            n += 1; bad += not np.array_equal(old(a, rb.half), cn._hmean(a, rb.half))
rng = np.random.default_rng(0)
for _ in range(300):
    h, w = rng.integers(1, 60), rng.integers(1, 90)
    a = rng.random((h, w)) * (rng.random((h, 1)) < 0.6); half = rng.integers(0, 120, h)
    n += 1; bad += not np.array_equal(old(a, half), cn._hmean(a, half))
print(f"{len(stems)} frames: {n} maps compared, {bad} differ ->", "BIT-IDENTICAL" if bad == 0 else "DIFFERENT")
