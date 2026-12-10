"""frameavg (R2, experiment, off by default): the mean, the buffer, the guard."""
import numpy as np

from barrels import frameavg as fa


def _frame(v, shape=(480, 640, 3)):
    return np.full(shape, v, np.uint8)


def test_first_frame_is_returned_unchanged():
    A = fa.FrameAverager(fa.AvgConfig(k=4))
    f = np.random.default_rng(0).integers(0, 256, (480, 640, 3), dtype=np.uint8)
    assert A.push(f) is f


def test_mean_of_last_k_rounded():
    A = fa.FrameAverager(fa.AvgConfig(k=3, guard=False))
    for v in (10, 11, 13, 20):
        out = A.push(_frame(v))
    assert A.n == 3
    assert out.dtype == np.uint8 and np.all(out == 15)          # (11 + 13 + 20) / 3 = 14.67 -> 15


def test_mean_matches_numpy_on_noise():
    rng = np.random.default_rng(1)
    fs = [rng.integers(0, 256, (480, 640, 3), dtype=np.uint8) for _ in range(6)]
    A = fa.FrameAverager(fa.AvgConfig(k=4, guard=False))
    for f in fs:
        out = A.push(f)
    want = np.rint(np.mean(np.stack(fs[-4:]).astype(np.float64), 0)).astype(np.uint8)
    assert np.abs(out.astype(int) - want.astype(int)).max() <= 1   # float32 sum vs float64 at exact .5 ties
    assert (out == want).mean() > 0.999


def test_guard_resets_on_brightness_jump():
    A = fa.FrameAverager(fa.AvgConfig(k=4, l_mean=2.0))
    A.push(_frame(100)); A.push(_frame(101))
    out = A.push(_frame(110))
    assert A.resets == 1 and A.n == 1 and np.all(out == 110)


def test_guard_resets_on_local_change():
    A = fa.FrameAverager(fa.AvgConfig(k=4, l_mean=50.0, l_reg=5.0))
    A.push(_frame(100))
    f = _frame(100)
    f[0:80, 0:80] = 200                                          # one region changes by 100 levels
    A.push(f)
    assert A.resets == 1 and A.n == 1


def test_logratio_mode_mean_channel():
    A = fa.FrameAverager(fa.AvgConfig(k=2, guard=False, mode="logratio"))
    f1, f2 = _frame(50), _frame(50)
    f2[..., 2] = 70                                              # R up in the second frame
    A.push(f1)
    out = A.push(f2)
    want = 0.5 * (np.log(58 / 58) + np.log(78 / 58))
    assert out.shape == (480, 640) and np.allclose(out, want, atol=1e-5)
