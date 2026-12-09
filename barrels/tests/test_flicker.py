"""Flicker on still frames (src/barrels/flicker.py): the measure on hand-made box sequences, the stored run, the
margins, the clause against a baseline, its place in the gate's text, and the command. The eval numbers mean
something only if this is right; how much a detector flickers is judged by the numbers, not here."""
import copy
import json
import pickle

import numpy as np
import pytest

from barrels import flicker as fk, gate as gt, io, pipeline as pl, tracker
from barrels.detect_types import Barrel
from test_vendor import load_tool

O, B = io.ORANGE, io.BLUE
STEM = "4A8B_campus_light_core_01"
N = 11                                                  # the photo and ten re-shots
G = Barrel(color=O, bbox=(100, 200, 180, 300))          # a true barrel: 80 wide, 100 tall


def box(color=O, x0=100, y0=200, x1=180, y1=300):
    return Barrel(color=color, bbox=(x0, y0, x1, y1))


HIT = box()                                 # exactly the true box: a strict hit
LOW = box(y0=220, y1=320)                   # on the barrel, bottom edge 20 px low: fails the strict rule (tolerance 10 px)
STRAY = box(B, 400, 100, 440, 150)          # on no barrel


def rec(raw, shown=None, gts=(G,), clean=True):
    """The record of one frame from its boxes per run; ``shown`` defaults to the raw boxes (as if all were shown)."""
    raw = [list(r) for r in raw]
    return fk.frame_flicker(STEM, raw, raw if shown is None else [list(s) for s in shown], list(gts), clean)


# ---------------------------------------------------------------- the photo re-shot, the replay

def test_noisy_is_set_by_seed_and_frame_name_and_leaves_the_photo_alone():
    bgr = np.full((40, 60, 3), 120, np.uint8)
    bgr[:, :30] = (10, 200, 250)
    f = pl.Frame.from_image(bgr.copy())
    f.bgr.setflags(write=False)
    a, again, other_seed, other_frame = fk.noisy(f, 1, STEM), fk.noisy(f, 1, STEM), fk.noisy(f, 2, STEM), fk.noisy(f, 1, STEM[:-1] + "2")
    assert np.array_equal(a.bgr, again.bgr) and not np.array_equal(a.bgr, other_seed.bgr) and not np.array_equal(a.bgr, other_frame.bgr)
    assert a.bgr.dtype == np.uint8 and a.bgr.shape == bgr.shape and np.array_equal(f.bgr, bgr)       # a new frame; the photo is untouched
    diff = a.bgr.astype(int) - bgr
    assert 1.0 < diff.std() < 6.0 and np.abs(diff).max() <= fk.GAIN * 255 + 6 * fk.SIGMA + 1      # a small gain and sigma-2 noise
    assert np.array_equal(a.rgb, a.bgr[..., ::-1])                                               # a full pipeline.Frame


def test_replay_feeds_the_tracker_in_order_and_gives_hints_only_when_asked():
    seen = []

    def detect(frame, hints="not given"):
        seen.append(hints)
        return [HIT]
    raw, shown = fk.replay(detect, range(5))
    assert raw == [[HIT]] * 5 and [len(s) for s in shown] == [0, 0, 1, 1, 1]            # shown after 3 of the last 4
    assert shown[2][0].bbox == HIT.bbox and seen == ["not given"] * 5
    seen.clear()
    fk.replay(detect, range(5), hints=True)                                             # a live setup: the boxes shown on the frame before
    assert seen == [(), (), (), (HIT.bbox,), (HIT.bbox,)]
    assert [len(s) for s in fk.replay(detect, range(3), track=tracker.TrackConfig(window=1, min_hits=1))[1]] == [1, 1, 1]


def test_a_steady_barrel_through_the_real_tracker_and_one_with_a_gap():
    raw, shown = fk.replay(lambda f: [HIT], range(N))
    r = fk.frame_flicker(STEM, raw, shown, [G])
    assert (r["found"], r["on"], r["shown"], r["changes"], r["pairs"], r["jumps"]) == ([N], [N], [8], [0], [7], [0])
    raw, shown = fk.replay(lambda k: [] if k in (5, 6) else [HIT], range(N))             # missed twice in a row
    r = fk.frame_flicker(STEM, raw, shown, [G])
    assert r["found"] == [9] and r["shown"] == [5] and r["changes"] == [2]              # shown, hidden for three runs, shown again


# ---------------------------------------------------------------- raw: one frame's runs against its labels

def test_steady_flickering_and_never_found():
    steady, some, never = rec([[HIT]] * N), rec([[HIT]] * 7 + [[]] * 4), rec([[]] * N)
    assert (steady["found"], some["found"], never["found"]) == ([11], [7], [0]) and some["on"] == [7]
    assert steady["found_runs"] == [1] * N and some["found_runs"] == [1] * 7 + [0] * 4
    s = fk.summarize([steady, some, never])
    assert (s["barrels"], s["ever_found"], s["steady"], s["flickering"]) == (3, 2, 1, 1) and s["share"] == 0.5
    assert s["flips"] == 4 and s["box_comes_and_goes"] == 1 and s["found_mean"] == pytest.approx((2 * 7 + 4) / N) and s["found_min"] == 1
    assert fk.summarize([never])["share"] == 0.0                    # nothing ever found: nothing to divide by, no flicker


def test_a_box_that_is_always_there_and_passes_the_strict_rule_only_sometimes_flickers_but_does_not_come_and_go():
    r = rec([[HIT]] * 6 + [[LOW]] * 5)
    assert r["found"] == [6] and r["on"] == [N] and r["edge"] == [0.2]              # top and bottom move 20 px of 100
    s = fk.summarize([r])
    assert s["flickering"] == 1 and s["box_comes_and_goes"] == 0 and (s["edge_moves"], s["boxes_compared"]) == (1, 1)


def test_edge_moves_are_measured_against_the_true_height_over_the_runs_with_a_box_on_the_barrel():
    small, big = rec([[HIT]] * 6 + [[box(x1=185)]] * 5), rec([[HIT]] * 6 + [[box(x0=88)]] * 5)
    assert small["edge"] == [0.05] and big["edge"] == [0.12] and big["found"] == [N]         # a steady barrel can still have a moving edge
    assert fk.summarize([small])["edge_moves"] == 0 and fk.summarize([big])["edge_share"] == 1.0
    once = rec([[LOW]] + [[]] * 10)                                 # a box in one run only: nothing to compare it with
    assert once["on"] == [1] and once["edge"] == [0.0] and fk.summarize([once])["boxes_compared"] == 0
    never_strict = rec([[LOW]] * 6 + [[box(y0=235, y1=335)]] * 5)   # never a strict hit, yet its box jumps: still counted
    assert never_strict["found"] == [0] and fk.summarize([never_strict])["edge_moves"] == 1


def test_the_box_on_a_barrel_is_the_one_of_its_color_that_overlaps_most():
    assert fk.box_on([STRAY, LOW, HIT], G) == HIT.bbox and fk.box_on([box(B)], G) is None and fk.box_on([], G) is None
    assert fk.edge_step((0, 0, 10, 10), (2, 0, 10, 4)) == 6


def test_stray_boxes_are_followed_over_the_runs_and_counted_when_they_come_and_go():
    assert rec([[HIT, STRAY]] * 3 + [[HIT]] * 8)["strays"] == [3]
    moved = box(B, 405, 100, 445, 150)                              # the same stray box, 5 px to the right
    assert rec([[STRAY]] * 3 + [[moved]] * 2 + [[]] * 6)["strays"] == [5]
    assert rec([[STRAY, moved]] + [[]] * 10)["strays"] == [1]       # two boxes of one stray in one run: one run
    r = rec([[STRAY, box(O, 400, 100, 440, 150)]] * 2 + [[STRAY, box(B, 10, 10, 50, 60)]] * 9)       # another color, another place: others
    assert sorted(r["strays"]) == [2, 9, 11]
    s = fk.summarize([r])
    assert (s["strays"], s["strays_blinking"]) == (3, 2)            # the one in every run does not come and go
    assert rec([[HIT, box(B)]] * 4 + [[HIT]] * 7)["strays"] == []   # a wrong-color box on a barrel is not a box on no barrel
    assert rec([[HIT]] * N)["strays"] == [] and rec([[HIT, STRAY]] * 2 + [[HIT]] * 9)["extra_runs"] == [1, 1] + [0] * 9


def test_boxes_on_a_clean_empty_frame_are_strays_and_are_counted_on_their_own():
    r = rec([[STRAY]] * 2 + [[]] * 9, gts=())
    assert r["found"] == [] and r["strays"] == [2] and fk.summarize([r])["clean_empty"] == 2
    assert fk.summarize([rec([[STRAY]] * 2 + [[]] * 9, gts=(), clean=False)])["clean_empty"] == 0


# ---------------------------------------------------------------- shown: what the tracker shows from run 4 on

def test_shown_on_off_and_jumps_are_read_after_the_warm_up():
    H, M, m = [HIT], [box(y0=215, y1=315)], [box(y0=205, y1=305)]          # M: 15 px away, m: 5 px away (of 100)
    steady = rec([H] * N, shown=[[]] * 3 + [H] * 8)
    assert (steady["shown"], steady["changes"], steady["pairs"], steady["jumps"]) == ([8], [0], [7], [0])
    blink = rec([H] * N, shown=[H] * 3 + [H, H, [], H, H, H, [], []])
    assert (blink["shown"], blink["changes"], blink["pairs"]) == ([5], [3], [3])
    jump = rec([H] * N, shown=[H] * 3 + [H, H, M, M, H, m, H, H])
    assert (jump["shown"], jump["changes"], jump["pairs"], jump["jumps"]) == ([8], [0], [7], [2])
    warm_up_only = rec([H] * N, shown=[H] * 3 + [[]] * 8)
    assert warm_up_only["shown"] == [0]
    s = fk.summarize([steady, blink, jump, warm_up_only])
    assert (s["shown_barrels"], s["shown_unsteady"], s["shown_changes"]) == (3, 1, 3) and s["shown_onoff_share"] == pytest.approx(1 / 3)
    assert (s["shown_twice"], s["shown_jumpy"], s["shown_jumps"]) == (3, 1, 2) and s["shown_jump_share"] == pytest.approx(1 / 3)
    stray = rec([H] * N, shown=[[]] * 3 + [[HIT[0], STRAY]] * 2 + [H] * 6) if False else rec([H] * N, shown=[[]] * 3 + [[HIT, STRAY]] * 2 + [H] * 6)
    assert stray["shown_strays"] == [2] and fk.summarize([stray])["shown_strays_blinking"] == 1


def test_a_frame_needs_the_same_runs_raw_and_shown_and_enough_of_them():
    with pytest.raises(ValueError, match="need the same number"):
        fk.frame_flicker(STEM, [[HIT]] * N, [[HIT]] * 10, [G])
    with pytest.raises(ValueError, match="at least 5"):
        fk.frame_flicker(STEM, [[HIT]] * 4, [[HIT]] * 4, [G])
    with pytest.raises(ValueError, match="different numbers of runs"):
        fk.summarize([rec([[HIT]] * N), rec([[HIT]] * 6)])
    assert fk.summarize([])["steady"] == 0 and fk.summarize([])["share"] == 0.0


# ---------------------------------------------------------------- the stored run, the margins

def one(i, found=N, on=None, edge=0.0, shown=8, changes=0, jumps=0, strays=(), cond="campus_light", barrels=1):
    """A frame record written by hand: ``barrels`` true barrels, all with these numbers."""
    on = found if on is None else on
    k = barrels
    return {"stem": f"4A8B_{cond}_core_{i:02d}", "runs": N, "clean": True, "found": [found] * k, "on": [on] * k, "edge": [edge] * k,
            "shown": [shown] * k, "changes": [changes] * k, "jumps": [jumps] * k, "pairs": [max(0, shown - 1)] * k, "strays": list(strays),
            "shown_strays": [], "found_runs": [k] * found + [0] * (N - found), "extra_runs": [0] * N}


# 20 frames of one barrel: 8 steady, 2 flickering (shown on and off), 10 never found
BASE = [one(i) for i in range(8)] + [one(i, found=6, shown=5, changes=2) for i in (8, 9)] + [one(i, found=0, shown=0) for i in range(10, 20)]


def snap(records, **kw):
    return fk.snapshot(copy.deepcopy(records), made="2026-12-09", git="abc1234", arm="today", **kw)


def with_(changes: dict, records=BASE):
    """BASE with some frames replaced: {frame number: the arguments of ``one``}."""
    return [one(i, **changes[i]) if i in changes else copy.deepcopy(r) for i, r in enumerate(records)]


def check(records, margins=None, **kw):
    res = fk.compare(snap(BASE), snap(records, **kw), margins)
    return res, fk.format_flicker(res)


def row(res, key):
    return next(r for r in res.rows if r.measure.key == key)


def test_the_numbers_of_the_base_set():
    s = fk.summarize(BASE)
    assert (s["frames"], s["barrels"], s["ever_found"], s["steady"], s["flickering"], s["share"]) == (20, 20, 10, 8, 2, 0.2)
    assert (s["shown_barrels"], s["shown_unsteady"], s["shown_onoff_share"], s["shown_twice"]) == (10, 2, 0.2, 10)
    assert [m.key for m in fk.MEASURES] == ["steady", "share", "edge_share", "strays_blinking", "shown_onoff_share", "shown_jump_share"]
    assert fk.floor(fk.MEASURES[0], s) == 1.0 and fk.floor(fk.MEASURES[1], s) == 0.1         # one barrel; one barrel of the 10 ever found


def test_snapshot_and_the_file_round_trip(tmp_path):
    s = snap(list(reversed(BASE)), seconds=83.44)
    assert (s["version"], s["runs"], s["seeds"], s["noise"], s["hints"], s["seconds"]) == (1, 11, list(range(1, 11)), {"gain": 0.03, "sigma": 2.0}, False, 83.4)
    assert s["tracker"]["min_hits"] == 3 and s["tracker"]["window"] == 4 and [r["stem"] for r in s["frames"]] == sorted(r["stem"] for r in BASE)
    path = fk.save_baseline(s, tmp_path / "baseline" / "flicker.json")
    assert fk.load_baseline(path) == s
    lines = path.read_text().splitlines()
    assert sum(1 for x in lines if x.startswith('  {"stem"')) == 20           # one frame per line: a change is a one-line diff
    with pytest.raises(ValueError, match="version"):
        fk.validate({"version": 0, "frames": []})
    with pytest.raises(ValueError, match="lacks"):
        fk.validate(s | {"frames": [{"stem": "x", "runs": 11}]})
    with pytest.raises(ValueError, match="differ in length"):
        fk.validate(s | {"frames": [one(0) | {"edge": []}]})
    with pytest.raises(ValueError, match="the file says"):
        fk.validate(s | {"runs": 5})


def test_margins_file_and_the_floor(tmp_path):
    none = fk.load_margins(tmp_path / "flicker_margins.json")
    base = fk.summarize(BASE)
    assert "no flicker margins file" in none.source and none.not_gated == fk.NOT_GATED
    assert [none.of(m, base) for m in fk.MEASURES] == [1.0, 0.1, 0.1, 1.0, 0.1, 0.1]         # one barrel everywhere
    path = tmp_path / "flicker_margins.json"
    path.write_text(json.dumps({"version": 1, "made": "2026-12-09", "git": "abc1234", "not_gated": ["lampwarm1_wood"],
                                "margins": {"steady": 4, "share": 0.25, "edge_share": 0.01}}))
    m = fk.load_margins(path)
    assert m.not_gated == ("lampwarm1_wood",) and "made 2026-12-09 at git abc1234" in m.source
    assert m.of(fk.MEASURES[0], base) == 4.0 and m.of(fk.MEASURES[1], base) == 0.25
    assert m.of(fk.MEASURES[2], base) == 0.1 and m.of(fk.MEASURES[3], base) == 1.0           # never below one barrel; a missing one is the floor
    path.write_text(json.dumps({"version": 1, "margins": {"no_such_measure": 1}}))
    with pytest.raises(ValueError, match="do not exist"):
        fk.load_margins(path)
    path.write_text(json.dumps({"version": 2}))
    with pytest.raises(ValueError, match="version 1"):
        fk.load_margins(path)


# ---------------------------------------------------------------- the clause

def test_a_run_equal_to_the_baseline_passes_with_every_number_the_same():
    res, text = check(BASE)
    assert res.passed and res.lower == [] and all(r.status == fk.SAME for r in res.rows) and res.reason == ""
    assert text.splitlines()[-1].startswith("  FLICKER: PASS") and "20.0 % -> 20.0 %  [2 of 10 -> 2 of 10]; margin 10.00 points: same" in text
    assert "8 -> 8; margin 1: same" in text and "Decides on 20 frames" in text and res.lost_steady == [] and res.clause().passed is True


def test_finding_more_barrels_is_not_punished():
    res, _ = check(with_({i: {} for i in range(10, 15)}))                      # five more barrels, all steady
    assert res.passed and res.lower == [] and row(res, "steady").status == fk.BETTER and row(res, "share").status == fk.BETTER
    assert row(res, "share").now_counts == (2, 15) and res.gained_steady == 5
    res, _ = check(with_({10: {}, 11: {}, 12: {}, 13: {}, 14: {"found": 6, "shown": 5, "changes": 2}}))    # five more, one of them shaky
    assert res.passed and row(res, "share").now == 0.2 and row(res, "share").status == fk.SAME         # 3 of 15: the same share


def test_one_barrel_worse_is_inside_the_margin_and_named_two_are_worse():
    res, text = check(with_({0: {"found": 6}}))
    assert res.passed and row(res, "steady").status == fk.WITHIN and row(res, "share").status == fk.WITHIN
    assert res.lower == ["flicker: steady barrels", "flicker: flickering share"] and res.clause().within == ["steady barrels", "flickering share"]
    assert res.lost_steady == ["4A8B_campus_light_core_00 #1: found in 11 -> 6 of 11 runs"] and "barrel  4A8B_campus_light_core_00 #1" in text
    assert "Worse inside the margin: steady barrels, flickering share." in text.splitlines()[-1]
    res, text = check(with_({0: {"found": 6}, 1: {"found": 3}}))
    assert not res.passed and [r.measure.key for r in res.worse] == ["steady", "share"]
    assert "8 -> 6 (-2); margin 1: WORSE" in text and "20.0 % -> 40.0 % (+20.0)  [2 of 10 -> 4 of 10]; margin 10.00 points: WORSE" in text
    assert text.splitlines()[-1] == "  FLICKER: FAIL. Flicker on still frames worse by more than its margin (steady barrels, flickering share)."
    assert res.clause().passed is False and "steady barrels, flickering share" in res.clause().why
    wide = fk.Margins({"steady": 3, "share": 0.25})                             # measured margins wider than one barrel
    assert check(with_({0: {"found": 6}, 1: {"found": 3}}), wide)[0].passed


def test_a_detector_cannot_pass_by_losing_its_shaky_barrels():
    gone = {"found": 0, "shown": 0}
    res, _ = check(with_({8: gone, 9: gone, 0: gone, 1: gone}))                  # no flicker left, and two steady barrels lost with it
    assert row(res, "share").now == 0.0 and row(res, "share").status == fk.BETTER
    assert not res.passed and [r.measure.key for r in res.worse] == ["steady"]


def test_newly_found_barrels_that_are_all_shaky_raise_the_share():
    """Known and written down (EVAL.md): the share is over the barrels this run ever found, so four new barrels that
    all flicker fail the clause although no old barrel got worse. The list of barrels that were steady stays empty."""
    shaky = {"found": 5}
    res, _ = check(with_({10: shaky, 11: shaky, 12: shaky, 13: shaky}))
    assert row(res, "steady").status == fk.SAME and row(res, "share").now_counts == (6, 14) and not res.passed and res.lost_steady == []


def test_stray_boxes_edges_and_the_shown_measures_each_fail_on_their_own():
    res, _ = check(with_({0: {"strays": (3,)}}))
    assert res.passed and row(res, "strays_blinking").status == fk.WITHIN
    res, _ = check(with_({0: {"strays": (3,)}, 1: {"strays": (2, 5)}, 2: {"strays": (N,)}}))     # the one in every run does not count
    assert [r.measure.key for r in res.worse] == ["strays_blinking"] and row(res, "strays_blinking").now == 3
    res, _ = check(with_({0: {"edge": 0.3}, 1: {"edge": 0.3}}))
    assert [r.measure.key for r in res.worse] == ["edge_share"] and row(res, "edge_share").now_counts == (2, 10)
    res, _ = check(with_({0: {"shown": 6, "changes": 1}, 1: {"shown": 6, "changes": 1}}))
    assert [r.measure.key for r in res.worse] == ["shown_onoff_share"] and row(res, "shown_onoff_share").now_counts == (4, 10)
    res, _ = check(with_({0: {"jumps": 1}, 1: {"jumps": 3}}))
    assert [r.measure.key for r in res.worse] == ["shown_jump_share"] and "shown jumps" in res.reason


def test_the_not_gated_conditions_are_shown_and_do_not_decide():
    dim = [one(30, found=0, shown=0, cond="lampwarm1_wood")]
    base, cand = snap(BASE + dim), snap(BASE + [one(30, found=5, shown=4, changes=1, strays=(1, 2, 3), cond="lampwarm1_wood")])
    res = fk.compare(base, cand)
    assert res.passed and all(r.status == fk.SAME for r in res.rows) and res.gated[1]["frames"] == 20 and res.everything[1]["frames"] == 21
    assert (res.everything[0]["flickering"], res.everything[1]["flickering"], res.everything[1]["strays_blinking"]) == (2, 3, 3)
    text = fk.format_flicker(res)
    assert "not gated: lampcool1_wood, lampmid1_wood, lampwarm1_wood (1 frames" in text and "flickering 2 of 10 -> 3 of 11" in text
    everything = fk.compare(base, cand, fk.Margins(not_gated=()))                   # with nothing left out it would count
    assert not everything.passed and row(everything, "strays_blinking").status == fk.WORSE and row(everything, "share").status == fk.WITHIN
    assert fk.is_gated("4A8B_lampwarm3_wood_core_01") and not fk.is_gated("4A8B_lampcool1_wood_core_01")
    assert len(fk.gated(BASE + dim)) == 20


def test_runs_that_are_not_the_same_measurement_cannot_be_compared_and_fail():
    for records, kw, why in ((BASE[:-1], {}, "20 frames -> 19 frames"), (with_({0: {"barrels": 2}}), {}, "the labels of 1 frame(s) changed"),
                             (BASE, {"seeds": range(11, 21)}, "seeds")):
        res, text = check(records, **kw)
        assert not res.passed and why in res.why and res.lower == ["flicker cannot be compared"] and "CANNOT BE COMPARED" in text
        assert "cannot be compared with the baseline" in res.reason and text.splitlines()[-1].startswith("  FLICKER: FAIL")


def test_a_live_setup_is_compared_with_the_still_baseline_and_noted():
    res, text = check(BASE, track=tracker.TrackConfig(hold=3), hints=True)
    assert res.passed and len(res.notes) == 2 and "a live setup against the stored still run" in text


def test_by_place_and_the_information_lines():
    res, text = check(with_({0: {"found": 6}}))
    assert list(res.places) == ["campus_study"] and "by place, flickering of ever found: campus_study 2 of 10 -> 3 of 10" in text
    assert "found per run (per frame, strict): mean 9.1 -> 8.6" in text and "saved 2026-12-09 from git abc1234 (today)" in text


# ---------------------------------------------------------------- inside the gate's text

def test_the_gate_text_with_the_flicker_clause():
    import test_gate as tg
    counts = gt.compare(tg.snap(tg.BASE), tg.snap(tg.BASE), tg.PROTECTED)
    plain = gt.format_gate(counts)
    assert "FLICKER" not in plain and "licker" not in plain.splitlines()[-1] and gt.all_passed(counts)      # without a clause: as before
    ok, bad, skip = fk.compare(snap(BASE), snap(BASE)).clause(), check(with_({0: {"found": 6}, 1: {"found": 3}}))[0].clause(), fk.skipped()
    text = gt.format_gate(counts, flicker=ok)
    assert text.startswith(plain[:plain.rindex("\n\nRESULT")]) and "FLICKER ON STILL FRAMES, baseline -> this run" in text and gt.all_passed(counts, ok)
    assert text.splitlines()[-1] == plain.splitlines()[-1] + " Flicker on still frames is not worse than the baseline by more than its margins."
    text = gt.format_gate(counts, flicker=bad)
    assert not gt.all_passed(counts, bad) and text.splitlines()[-1] == ("RESULT: FAIL. flicker on still frames worse by more than its margin (steady barrels, "
                                                                         "flickering share). This change must not become the default as it is.")
    text = gt.format_gate(counts, flicker=skip)
    assert gt.all_passed(counts, skip) and "FLICKER ON STILL FRAMES: NOT CHECKED (--no-flicker)" in text
    assert text.splitlines()[-1].startswith("RESULT: PASS") and "NOT checked (--no-flicker): this is not the full check" in text.splitlines()[-1]
    within = check(with_({0: {"found": 6}}))[0].clause()
    assert "Flicker worse inside its margin: steady barrels, flickering share." in gt.format_gate(counts, flicker=within).splitlines()[-1]
    worse = gt.compare(tg.snap(tg.BASE), tg.snap(tg.changed(f"{tg.H}_cluster_01", gt="MMMM")), tg.PROTECTED)     # the counts fail, flicker passes
    assert not gt.all_passed(worse, ok) and gt.format_gate(worse, flicker=ok).splitlines()[-1].startswith("RESULT: FAIL. 1 protected set(s) worse")
    both = gt.format_gate(worse, flicker=bad).splitlines()[-1]
    assert "1 protected set(s) worse by more than the margin (HOME); flicker on still frames worse" in both


# ---------------------------------------------------------------- the command

def test_command_gate_and_save_baseline_with_the_flicker_clause(tmp_path, monkeypatch, capsys):
    import test_gate as tg
    tool = load_tool("report")
    path, fpath = tmp_path / "baseline.json", tmp_path / "flicker.json"
    current = {"records": BASE}
    calls = []

    def fake_measure(make_detect, stems, seeds, jobs, track, hints):
        calls.append((make_detect, list(stems), jobs))
        return {r["stem"]: copy.deepcopy(r) for r in current["records"]}
    monkeypatch.setattr(tool.rp, "make_report", lambda cand, base, **kw: tg.make_rep())
    monkeypatch.setattr(tool.fk, "measure", fake_measure)
    monkeypatch.setattr(tool.fk, "gate_stems", lambda: [r["stem"] for r in BASE])
    args = ["--baseline", str(path)]
    last = lambda: capsys.readouterr().out.rstrip().splitlines()[-1]  # noqa: E731

    assert tool.main(["--save-baseline"] + args) == 0 and path.exists() and fpath.exists()
    out = capsys.readouterr().out
    assert "baseline saved" in out and "flicker baseline saved" in out and "20 frames x 11 runs" in out
    assert isinstance(calls[-1][0], fk.ArmDetect) and calls[-1][1] == [r["stem"] for r in BASE] and calls[-1][2] == 4
    assert fk.load_baseline(fpath)["arm"] == gt.load_baseline(path)["arm"] or fk.load_baseline(fpath)["arm"]

    assert tool.main(["--gate", "--jobs", "2", "--cand-det", "min_width_px=20"] + args) == 0 and calls[-1][2] == 2
    assert calls[-1][0].arm.det_overrides == {"min_width_px": 20.0}                 # the flicker replay runs the candidate arm
    out = capsys.readouterr().out
    assert "FLICKER: PASS" in out and out.rstrip().splitlines()[-1].startswith("RESULT: PASS") and "Flicker on still frames is not worse" in out

    current["records"] = with_({0: {"found": 6}})                                   # one barrel worse: inside the margin
    assert tool.main(["--gate"] + args) == 0 and "Flicker worse inside its margin" in last()
    before = fpath.read_text()                                                      # ... the check passes, the reference does not slide
    assert tool.main(["--save-baseline"] + args) == 1 and fpath.read_text() == before
    assert "NOT SAVED" in capsys.readouterr().out

    current["records"] = with_({0: {"found": 6}, 1: {"found": 3}})                  # two: worse by more than the margin
    assert tool.main(["--gate"] + args) == 1
    assert last() == ("RESULT: FAIL. flicker on still frames worse by more than its margin (steady barrels, flickering share). "
                      "This change must not become the default as it is.")
    n = len(calls)
    assert tool.main(["--gate", "--no-flicker"] + args) == 0 and len(calls) == n    # a quick run: nothing is replayed, and it says so
    out = capsys.readouterr().out
    assert "FLICKER ON STILL FRAMES: NOT CHECKED (--no-flicker)" in out and "this is not the full check" in out.rstrip().splitlines()[-1]
    assert tool.main(["--save-baseline"] + args) == 1 and fpath.read_text() == before
    assert tool.main(["--save-baseline", "--no-flicker"] + args) == 0 and fpath.read_text() == before
    assert "the flicker baseline was NOT saved (--no-flicker)" in capsys.readouterr().out
    assert tool.main(["--save-baseline", "--force"] + args) == 0 and fpath.read_text() != before
    capsys.readouterr()

    monkeypatch.setattr(tool.fk, "detect_frame_replaced", lambda: True)             # an experiment swapped pipeline.detect_frame in this process
    assert tool.main(["--gate"] + args) == 0 and calls[-1][2] == 1                  # the replay stays in this process
    assert "worker processes would not see that" in capsys.readouterr().err

    fpath.unlink()
    assert tool.main(["--gate"] + args) == 2 and "no stored flicker baseline" in capsys.readouterr().out
    assert tool.main(["--gate", "--no-flicker"] + args) == 0
    fpath.write_text(json.dumps({"version": 0}))
    capsys.readouterr()
    assert tool.main(["--gate"] + args) == 2 and "cannot be used" in capsys.readouterr().out
    assert tool.main(["--save-baseline"] + args) == 0 and fk.load_baseline(fpath)["version"] == 1


# ---------------------------------------------------------------- on real frames

def test_measure_on_a_real_train_frame_refuses_a_test_frame_and_an_arm_runs_detect_frame():
    from barrels import judge as jg, report as rp, splits
    stems = fk.gate_stems()
    if not stems or io.find_image(stems[0]) is None:
        pytest.skip("no train frames here")
    s = stems[0]
    out = fk.measure(lambda: (lambda frame: []), [s], seeds=(1, 2, 3, 4), jobs=1)   # a detector that finds nothing
    assert list(out) == [s] and out[s]["runs"] == 5 and set(out[s]["found"]) <= {0} and out[s]["strays"] == []
    test = splits.load_splits()["test"][0]
    with pytest.raises(rp.TestFrameError):
        fk.measure(lambda: (lambda frame: []), [test], jobs=1)
    assert test not in stems and not any(x.startswith("DAVE") for x in stems)
    arm = rp.default_arms()[0]
    detect = pickle.loads(pickle.dumps(fk.ArmDetect(arm)))()                         # as a worker process builds it
    frame = jg.load_frame(s)
    assert detect(frame) == pl.detect_frame(frame) and not fk.detect_frame_replaced()
