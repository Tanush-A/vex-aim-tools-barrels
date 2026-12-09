"""R5 (2026-12-09), add-only passes (experiments/2026-12-09_r5_addonly/addonly.py): the merge keeps every base box
unchanged and adds only boxes on no kept box; the light numbers; the disk memo changes no box; nothing changes for a
version without ``"addonly"``. Experiment code: the detector's own numbers are judged by the eval, not here."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

EXP = Path(__file__).resolve().parents[1] / "experiments"
sys.path.insert(0, str(EXP / "versions"))
sys.path.insert(0, str(EXP / "2026-12-09_r5_addonly"))
import addonly as ao  # noqa: E402
import versions as V  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg, pipeline as pl  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402


def _b(x0, y0, x1, y1, color=ORANGE, source="det"):
    return Barrel(color=color, bbox=(x0, y0, x1, y1), source=source)


def test_merge_keeps_every_box_and_adds_only_free_ones():
    kept = [_b(100, 100, 150, 160), _b(300, 100, 350, 160, BLUE)]
    more = [_b(104, 102, 156, 166),              # on the first kept box: not added
            _b(310, 120, 330, 140, ORANGE),      # inside the second kept box, other color: not added (color is not looked at)
            _b(500, 100, 550, 160, BLUE),        # free: added
            _b(140, 100, 190, 160)]              # overlaps the first by a fifth: free, added
    out = ao.merge(kept, more, "corr")
    assert all(any(o is k for o in out) for k in kept)               # the same objects, untouched
    new = [o for o in out if not any(o is k for k in kept)]
    assert [n.bbox for n in new] == [(140, 100, 190, 160), (500, 100, 550, 160)]
    assert all(n.source == "add:corr:det" for n in new)
    assert [o.bbox[0] for o in out] == sorted(o.bbox[0] for o in out)
    assert ao.merge(kept, [], "corr") == kept and ao.merge([], more[2:3], "t")[0].bbox == more[2].bbox


def test_split_builds_each_pass_from_the_base():
    spec = {"stack": [None, True, True], "det": {"edge_mix": 0.25},
            "addonly": {"passes": [{"tag": "corr", "set": {"stack": ["K", True, True]}, "when": {"gain_min": 1.5}}, {"set": {"sized": {"win": {}}}}]}}
    base, passes = ao.split(spec)
    assert base == {"stack": [None, True, True], "det": {"edge_mix": 0.25}}
    assert passes[0] == {"tag": "corr", "spec": {"stack": ["K", True, True], "det": {"edge_mix": 0.25}}, "when": {"gain_min": 1.5}}
    assert passes[1]["tag"] == "p2" and passes[1]["spec"]["stack"] == [None, True, True] and passes[1]["when"] is None


def test_light_numbers_and_when():
    bright = np.full((480, 640, 3), 210, np.uint8)
    dark = np.full((480, 640, 3), 50, np.uint8)
    warm = np.zeros((480, 640, 3), np.uint8)
    warm[..., 2], warm[..., 1], warm[..., 0] = 200, 150, 100             # BGR: red 200, green 150, blue 100
    assert ao.light(bright)["gain"] == 1.0 and ao.light(bright)["cast"] == pytest.approx(1.0)
    assert ao.light(dark)["gain"] == pytest.approx(4.0)                   # 200 / 50, the cap
    assert ao.light(np.full((480, 640, 3), 100, np.uint8))["gain"] == pytest.approx(2.0)
    lw = ao.light(warm)
    assert lw["gain"] == 1.0 and lw["warm"] == pytest.approx(np.log(2.0)) and lw["cast"] == pytest.approx(2.0 ** 0.5)
    assert ao.passes_when(None, dark) and ao.passes_when({"gain_min": 1.5}, dark) and not ao.passes_when({"gain_min": 1.5}, bright)
    assert not ao.passes_when({"gain_min": 1.5, "gain_max": 3.0}, dark) and ao.passes_when({"cast_min": 1.2}, warm)
    with pytest.raises(ValueError):
        ao.passes_when({"gain": 2}, dark)


def test_second_shot_is_the_same_every_time_and_changes_little():
    rng = np.random.default_rng(0)
    img = rng.integers(0, 256, (480, 640, 3), dtype=np.uint8)
    a, b = ao.second_shot(img), ao.second_shot(img.copy())
    assert a.dtype == np.uint8 and a.shape == img.shape and np.array_equal(a, b) and not np.array_equal(a, img)
    mid = (img > 20) & (img < 230)                                          # away from clipping: gain within 3 %, noise sigma 2
    assert np.abs(a.astype(int) - img.astype(int))[mid].mean() < 6
    _, passes = ao.split({"addonly": {"passes": [{"picture": "second_shot"}]}})
    assert passes[0]["picture"] == "second_shot" and passes[0]["spec"] == {}
    with pytest.raises(ValueError):
        ao.split({"addonly": {"passes": [{"picture": "nope"}]}})


def _stems():
    frames = jg.train_frames()[cnd.ORDINARY]
    return [next(s for s in sorted(frames) if c in s) for c in ("lampwarm6_wood", "window_black", "window_light", "lampmid3_ottoman")]


@pytest.mark.parametrize("base,added", [("today", "todayA"), ("R1", "R1A"), ("today", "todayAW"), ("R1", "R1AP_b"), ("today", "todayA0"), ("today", "todayAgw")])
def test_every_base_box_is_kept_unchanged(base, added, monkeypatch):
    monkeypatch.delenv("R5_MEMO", raising=False)
    dx, da = V.make(base), V.make(added)
    for stem in _stems():
        f = jg.load_frame(stem)
        bx, out = dx(f), da(f)
        assert all(b in out for b in bx), stem                             # every field equal: nothing moved or recolored
        rest = [o for o in out if o not in bx]
        assert all(o.source.startswith("add:") for o in rest), stem
        assert not any(ct.is_on(o, b) for o in rest for b in bx), stem      # an added box is on no kept box


def test_sharing_the_photo_only_work_changes_no_box(monkeypatch):
    monkeypatch.delenv("R5_MEMO", raising=False)
    from barrels import contrast as cn
    plain, shared = V.make("R1A"), V.make("R1As")
    before = cn.respond
    for stem in _stems():
        f = jg.load_frame(stem)
        assert shared(f) == plain(f), stem
    assert cn.respond is before                                            # the patch is taken off again after every frame


def test_a_version_without_addonly_is_untouched_and_the_memo_changes_no_box(monkeypatch, tmp_path):
    monkeypatch.delenv("R5_MEMO", raising=False)
    stem = _stems()[0]
    f = jg.load_frame(stem)
    assert V._arms()._r5({}) is None and V._arms()._r5({"stack": ["K", True, True]}) is None
    assert V.make("today")(f) == pl.detect_frame(f)
    plain = V.make("todayA")(f)
    monkeypatch.setenv("R5_MEMO", str(tmp_path))
    d = V.make("todayA")
    first, second = d(f), d(f)                                             # computed and stored, then read back
    assert first == plain and second == plain
    assert len(list(tmp_path.glob("*/*.pkl"))) == 2                        # the base pass and the add pass, one picture each
    assert V.make("today")(f) == pl.detect_frame(f)                        # read from the base pass's store
