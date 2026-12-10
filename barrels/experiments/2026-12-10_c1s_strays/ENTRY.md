# ENTRY: C1s's stray boxes in dim scenes, and stage 12 through the still camera (2026-12-10)

Branch `wip/exp-c1s-strays` (from `wip/versions` eca57c5). Plan: `PREREG.md`, committed (956181a) after the measuring
step and before any judged run. Train frames only; no test frame, no new data, nothing learned, nothing fitted;
brightness 1 out of every gated number; Dave's frames not used. Default path untouched: `today` still finds 168.08 of
219 and is identical to `pipeline.detect_frame` (check.py's own check); `python -m pytest` 1073 passed. Not merged
anywhere.

## Short answer

**The extra strays are stage 12's.** Under the calibrated noise, 31 of C1s's 54 blinking stray boxes are made by
stage 12 ("colors from this frame"), and today has none of them (today has no stage 12). Without them C1s would have
about 23, below today's 36. Stage 12 paints the dark brown wood cabinet at the bathroom tile's horizon (and the dark
doorway at the wood desk) in specks, a different set in every noisy run; stages 1 to 10 close the specks into
barrel-sized orange boxes. Stage 12 decides pixel by pixel and knows nothing of camera noise.

**Neither fix passes the whole pre-registered rule. Both fix the flicker clause, both cost barrels at the black table
under noise.** The closer one is `C1s_bx`: a box stage 12 adds must have been there in the 2 frames before (the still
camera's own window of 3; no new number). It passes the flicker clause under both noises (calibrated strays 54 -> 37,
limit 47; stage 12's share 31 -> 14), the count gate, and is C1s exactly on the clean photos (184.81 of 219, the same
boxes on every frame). But against C1s on the noise seeds it FAILS clause 2: 1 seed of 6 under the old noise, 4 of 6
under the calibrated noise, every time on found at the black table (C1s 17 to 22 there under the calibrated seeds,
C1s_bx 16 to 20; on the clean photo both 17). The per-pixel fix `C1s_px` fails more: the old noise's flicker clause
(shown on/off 5.4 % against a 5.07 % limit) and clause 2 (4 old, 4 calibrated seeds).

**Why the trade:** the black table is where stage 12 earns its keep (12 -> 17 of 26 on the clean photo), and in a
noisy picture it finds even more there (up to 22). Those extra finds come and go with the noise just as the strays do,
so a rule that asks stage 12's boxes to persist removes both. No still-camera rule on stage 12's boxes separates the
bathroom cabinet's specks from the black table's noise-luck barrels: both are stage 12 boxes that are there in some
noisy pictures and not others. By the plan this is one round; nothing was changed after the results. The choice goes
to Tanush (below).

| | noise | clean found | seeds PASS of 6 (vs today) | count gate | flicker clause | blinking strays (bright / dim) | of them stage 12 | shown strays blinking | steady | flickering |
|---|---|---|---|---|---|---|---|---|---|---|
| today | old | 168.08 | | | | 22 (10 / 12) | 0 | | 331 | 15.3 % |
| C1s | old | 184.81 | 6 | PASS | PASS | 26 (6 / 20) | 13 | 10 | 390 | 6.5 % |
| **C1s_bx** | old | 184.81 | 6 | PASS | **PASS** | 21 (5 / 16) | | 7 | 389 | 6.7 % |
| C1s_px | old | 184.81 | 6 | PASS | FAIL (shown on/off) | 22 (5 / 17) | | 8 | 384 | 7.9 % |
| C1s_no12 (reference) | old | 179.44 | 6 | PASS | PASS | 14 (6 / 8) | 0 | 4 | 381 | 7.1 % |
| today | cal | 168.08 | | | | 36 (12 / 24) | 0 | | 297 | 26.8 % |
| C1s | cal | 184.81 | 4 | PASS | FAIL (strays) | 54 (12 / 42) | 31 | 20 | 369 | 12.6 % |
| **C1s_bx** | cal | 184.81 | 5 | PASS | **PASS** | 37 (9 / 28) | 14 | 11 | 369 | 12.1 % |
| C1s_px | cal | 184.81 | 5 | PASS | PASS | 44 (10 / 34) | 21 | 19 | 364 | 13.3 % |
| C1s_no12 (reference) | cal | 179.44 | 5 | PASS | PASS | 25 (7 / 18) | 0 | 10 | 362 | 12.6 % |

Margins: strays old +6 (limit 28), calibrated +11 (limit 47). Against today, the one seed FAIL of each fix under the
calibrated noise is seed 4 (found at home_white down by more than 1), which C1s and C1s_no12 share: it is not stage
12's. **Against C1s** (clause 2), seeds FAIL: C1s_bx 1 old / 4 calibrated, C1s_px 4 / 4, all on found at the black
table.

## 1. Where the strays come from (measuring only; `census.py`, `tables.py`, `look.py`)

`census.py` replays exactly the flicker run of `check.py` and keeps each stray box with the step that made it. It
reproduces the stored runs exactly (stray counts equal on 231 of 231 frames for today and C1s, under both noises).

C1s under the calibrated noise, blinking strays by step (`results/2026-12-10_c1s_strays/census_cal/C1s.md`):

| step | bright | dim | also a stray of today there |
|---|---:|---:|---:|
| stage 12 (alone or with another step) | 6 | 25 | 1 |
| stage 11 (contrast) | 1 | 9 (one with the body proposer) | 8 |
| stages 1-10 | 5 | 6 | 9 |
| body proposer | 0 | 2 | 0 |
| all | 12 | 42 | |

- By place (dim): bathroom tile 27 (20 of them stage 12), wood desk 6, gray table 4, pale wood 4, ottoman 1. Bright:
  the glass table 12, half of them one cluttered frame (`window_glass_occlx_16`, stage 12 boxes around the jar and the
  tin in runs 8 to 10).
- Under the old noise the picture is the same at half the size: 13 of C1s's 26 are stage 12's (12 of them dim).
- **What they sit on** (`results/2026-12-10_c1s_strays/look/*.jpg`, not committed: `look.py C1s STEM ... --run 5`
  makes them; left the photo with every run's stray box, right
  stage 12's paint in cream on run 5): at the bathroom tile, the dark brown wood cabinet base along the horizon (rows
  98 to 130), painted in specks; at the wood desk, the dark doorway and closet at the horizon. The large orange boxes
  at the pale wood table (stages 1 to 10, close-up rule) are wood grain under dim overhead light; today has them too.
  Shadows and tile grout are not involved.
- On the clean photos stage 12 finds 7 barrels (of C1s's 402 found boxes, per frame) and draws 4 boxes on no barrel.

## 2. The fixes (`persist.py`; specs `C1s_bx`, `C1s_px`, `C1s_no12`)

Both act through the still camera and use its window (k = 3, C1s's median of 3). One still photo is read unchanged
(until k frames have come in, the frames there are so far are used), so the clean judge and the gate's counts are C1s's.

- `C1s_bx` (per box): a box stage 12 adds is kept only when, in each of the 2 frames before, some box of its color was
  proposed on it (by any step before stage 12, or by stage 12 itself before this rule).
- `C1s_px` (per pixel): stage 12's paint counts only where stage 12 painted the same color in each of the last 3 frames.
- `C1s_no12`: reference only, C1s without stage 12.

Code touched: `stage12.Stage12.filter_paint` (a hook, identity by default), `stack.run(..., s12_make=None)`,
`arms.make` (spec key `s12_persist`), `versions.make`'s `reset` (also empties `s12_mem`). Nothing that runs by
default calls any of them.

## 3. The pre-registered clauses, `C1s_bx`

| clause | old noise | calibrated noise |
|---|---|---|
| 1. clean boxes identical to C1s | yes, every frame | yes, every frame |
| 2. seeds vs today: FAILs no more than C1s | 0 (C1s 0) | 1 (C1s 2) |
| 2. seeds vs C1s: no FAIL | **FAIL**: 1 FAIL (seed 3, black table 18 -> 16), 5 NO CLEAR DIFFERENCE; found -1.0 to -2.0 | **FAIL**: 4 FAIL (seeds 1, 3, 5, 6, black table 21 -> 18, 19 -> 16, 19 -> 17, 22 -> 20), 2 NO CLEAR DIFFERENCE; found -0.5 to -4.0 |
| 3. count gate | PASS | PASS |
| 4. flicker clause | PASS (shown on/off 4.9 %, limit 5.07 %) | PASS (strays 37, limit 47) |
| 5. no box on a clean empty frame | 0 in every run | 0 in every run |
| 6. steady within 6 of C1s; flickering share within its margin of C1s | 389 vs 390; 6.7 % vs 6.5 % | 369 vs 369; 12.1 % vs 12.6 % |

**Verdict: C1s_bx fails clause 2 under both noises (the others hold); not a candidate by the plan.**

`C1s_px`: clauses 1, 3, 5, 6 hold (steady 384 vs 390 old, 364 vs 369 calibrated); clause 4 fails under the old noise
(shown on/off 23 of 426 barrels, 5.4 %, limit 5.07 %); clause 2 fails (against C1s 4 seeds FAIL under each noise, all
at the black table, with small losses at the wood desk and the ottoman). Not a candidate.

Black table, found of 26 on the clean photo and on the six seeds:

| | old: clean / seeds | calibrated: clean / seeds |
|---|---|---|
| C1s | 17 / 17 15 18 17 17 18 | 17 / 21 17 19 18 19 22 |
| C1s_bx | 17 / 16 14 16 16 16 17 | 17 / 18 16 16 18 17 20 |
| C1s_px | 17 / 16 13 15 15 16 16 | 17 / 17 16 16 17 16 19 |
| C1s_no12 | 12 / 13 11 12 11 12 14 | 12 / 14 12 13 14 12 15 |

## For Tanush (choices; none is made here)

1. Keep C1s and the calibrated flicker FAIL as it stands (the stray count is the open "count or share" question).
2. Take C1s_bx: the same barrels on every clean photo, the flicker clause passes under both noises, about 1 to 2 black
   table barrels fewer per noisy picture than C1s (barrels C1s finds only in some noisy pictures). This needs a change
   of rule: clause 2 written as "no seed FAIL against C1s" says no.
3. A noise-aware stage 12 (paint only where a pixel is nearer the barrel color than its own noise allows, like the R2
   margins): the one design that could tell the cabinet's specks from a barrel in one frame. A new experiment.
4. A still lamp recording at the bathroom tile and the black table (the open request): it would show whether the
   cabinet strays and the black table's noise finds happen on the real camera at all.

## Cautions

- **The shown on/off number is close under the old noise for every stage-12 rule:** C1s 18, C1s_bx 21, C1s_px 23 of
  about 426 shown barrels, limit about 21.6. A barrel stage 12 finds only under noise is now shown a frame or two
  later. C1s_bx passes by about half a barrel.
- C1s_bx still has 14 stage-12 strays under the calibrated noise; a stray that stage 12 draws in 3 runs in a row
  passes the rule. It works by making them rarer, not by telling them from barrels.
- Under the noise seeds C1s_bx finds fewer than C1s (the clean run is the same): old noise 1.0 to 2.0 fewer per seed,
  calibrated 0.5 to 4.0 fewer (weighted placements). These are barrels stage 12 finds in a noisy picture but not in
  all three pictures of the window.
- The calibrated noise's dim part still rests on 13 recorded frames at two places; the bathroom tile has no recording.
  A still lamp recording there would test this directly (the open request in STATUS).
- Nothing here tells stage 12's dark-surface paint from a barrel's in a single frame. A noise-aware stage 12 (a
  distance in noise units, like the R2 margins) would be the next design if a single frame must be clean; not done.
- The census numbers for stage 12's share under the old noise come from C1s only; the fixes' old-noise strays are
  from the flicker run (not split by step).

## Files

`PREREG.md`; `census.py` (step 1, strays with their step), `tables.py`, `look.py`, `sources.py` (found by step,
offline persistence estimate), `persist.py` (the fixes), `compare.py` (the table above). Results:
`results/2026-12-10_c1s_strays/` (`census_cal/`, `census_old/`, `look/`, `versions_old/`, `versions_cal/`,
`vs_C1s_old/`, `vs_C1s_cal/`, `compare.md`).
