# ENTRY: M3, stage 12 in noise units; M5 (second half), stage 12's boxes on the cluttered glass frame (2026-12-20)

Branch `wip/exp-m3-stage12-noise` (from `wip/versions` b5d1dbbc). Plan: `PREREG.md`, committed (6838a58f) after the
measuring step and before the what-if scan and any judged run. Train frames only; no test frame, and
`results/2026-12-20_test_look/` not used; no new data, nothing learned; brightness 1 out of every number; Dave's two
frames not used. Default path untouched. Not merged anywhere.

## Short answer

**Do noise units tell the black-table barrels from the cabinet specks? Not on the test the item named, and not well
enough on the other one.** Stage 12 tests a pixel twice: its color is nearer the barrel's color than a fixed limit,
and nearer the barrel's color than any background color.

- On the limit, in noise units, the cabinet's paint is not marginal at all: a median of 7 noise units inside. The dark
  barrels only stage 12 finds (the ottoman) sit 2 to 3 units inside. A rule on the limit removes no stray box on
  No-correction (19 to 21 or 19) and takes dark barrels first.
- On the background test the cabinet's paint IS marginal (a median of 1.2 units clear, the black table's barrels 5.7
  to 9.5). A rule there removes stray boxes, but it also removes barrels: asking for 2 units keeps 16 of the 20
  barrels only stage 12 finds on No-correction and 23 of 35 on With-correction. The gentlest setting scanned (1 unit)
  keeps 18 of 20 and 31 of 35. The bar was 95 %.

**Are the glass-frame boxes gone? No.** On noise copy 4 With-correction with the rule draws four blue boxes on
`window_glass_occlx_16` instead of five; three of the four stage 12 boxes stay. The cause is not noise: one stray
stage 11 box on a blue lid with an orange sheet teaches stage 12 a pale blue, and the things it then boxes are
barrel-colored (section 2).

**Does the rule pass? It was not judged.** The pre-registered stop bar was hit on both bases in the what-if scan, so
no full check was run (0 of the 3 allowed) and no clean stage either. By the plan the measuring tables and the scan
are the result. Nothing was changed after the scan.

| version | noise | found, clean: every frame / brightness 1 out | black table: clean / six copies | noise copies PASS | count gate | flicker clause | strays that come and go (bright / dim) | of them stage 12's | cluttered-empty boxes, copy 4 |
|---|---|---|---|---|---|---|---|---|---|
| Current | cal | 168.08 / 172.5 | 5 / 7 8 7 4 7 9 | | | | 36 (12 / 24) | 0 | 0.45 |
| No-correction (stored, 2026-12-13) | cal | 187.0 / 192.5 | 18 / 22 18 20 19 20 23 | 5 of 6 (copy 4) | PASS | PASS | 43 (10 / 33) | 19 (4 / 15) | 1.0 |
| No-correction+stage12-in-noise-units | cal | not judged | what-if: 17 / 21 16 18 17 19 21 | not judged | not judged | not judged | what-if: 37 (10 / 27) | what-if: 13 (4 / 9) | look: 1 raw box, as the base |
| With-correction (stored, 2026-12-13) | cal | 192.61 / 198.5 | 22 / 23 20 20 22 24 23 | 5 of 6 (copy 4) | PASS | PASS | 45 (15 / 30) | 21 (6 / 15) | 5.51 |
| With-correction+stage12-in-noise-units | cal | not judged | what-if: 20 / 21 15 16 20 21 21 | not judged | not judged | not judged | what-if: 33 (13 / 20) | what-if: 6 (2 / 4) | look: 7 raw boxes on empty frames, base 8 |

"What-if" = stage 12 alone run again with the rule from the stored masks (section 3); not a judged number. The
what-if with no rule gives back the stored black-table counts of both bases on every copy, to the barrel.

## 1. Measuring (no detector changed; `measure.py`, `tables.py`, `steady.py`, `strays.py`)

`measure.py` replays the flicker run of `check.py` with the measuring hook and an empty rule. It reproduces the stored
runs exactly (stray counts equal on 231 of 231 frames for both bases under the camera-matched noise: 43 and 45). Every
pixel stage 12 paints is kept with its readings and with what it ends as.

Stage 12 has two tests for a pixel, and each gets a reading in noise units (`noise12.py`; the noise is the camera
model's, per channel, by the pixel's level and the kind of scene, carried through stage 12's color formulas):

- the limit test, "nearer the barrel's color than half of d": units inside the limit;
- the background test, "nearer the barrel's color than any background color": units clear of the background.

Camera-matched noise, 10th / 50th / 90th percentile (`results/2026-12-20_m3_stage12_noise/measure_cal_flicker/`):

| pixels | base | count | distance / limit | units inside the limit | units clear of the background | brightness |
|---|---|---:|---|---|---|---|
| on a barrel only stage 12 finds, black table | No-correction | 105 278 | 0.27 / 0.47 / 0.69 | 4.3 / 13.9 / 25.5 | 1.6 / 9.5 / 38.5 | 204 / 235 / 245 |
| | With-correction | 96 131 | 0.23 / 0.44 / 0.66 | 5.2 / 13.3 / 24.7 | 1.2 / 5.7 / 35.1 | 209 / 237 / 246 |
| on a barrel only stage 12 finds, ottoman | No-correction | 31 004 | 0.27 / 0.53 / 0.87 | 0.6 / 2.1 / 6.7 | 0.9 / 5.1 / 19.8 | 46 / 84 / 169 |
| | With-correction | 18 380 | 0.20 / 0.38 / 0.61 | 1.1 / 3.3 / 8.8 | 0.2 / 1.4 / 10.8 | 30 / 58 / 81 |
| on a barrel only stage 12 finds, wood desk | With-correction | 8 066 | 0.28 / 0.41 / 0.66 | 2.2 / 6.2 / 15.4 | 0.2 / 1.8 / 7.0 | 65 / 198 / 227 |
| in a stray stage 12 box, bathroom tile | No-correction | 8 689 | 0.37 / 0.50 / 0.69 | 2.2 / 7.2 / 11.2 | 0.2 / 1.2 / 3.3 | 39 / 88 / 110 |
| | With-correction | 8 415 | 0.43 / 0.53 / 0.71 | 1.9 / 6.9 / 10.1 | 0.2 / 1.1 / 2.9 | 71 / 86 / 98 |
| in a stray stage 12 box, glass | No-correction | 1 046 | 0.46 / 0.69 / 0.91 | 0.7 / 2.8 / 7.1 | 0.4 / 1.8 / 6.4 | 42 / 65 / 100 |
| | With-correction | 5 561 | 0.41 / 0.65 / 0.86 | 1.1 / 4.5 / 12.3 | 0.5 / 2.2 / 6.6 | 43 / 71 / 212 |
| nothing (no box, no barrel) | No-correction | 882 635 | 0.36 / 0.56 / 0.82 | 1.0 / 4.7 / 14.7 | 0.1 / 0.6 / 3.0 | 40 / 116 / 197 |
| | With-correction | 3 290 643 | 0.36 / 0.56 / 0.80 | 1.3 / 4.1 / 10.4 | 0.2 / 1.2 / 4.1 | 34 / 58 / 155 |

The chance that a black-table barrel pixel reads better than a bathroom stray pixel (0.5 = the axis tells nothing):

| axis | No-correction | With-correction | all barrels only stage 12 finds against all its strays (No / With) |
|---|---:|---:|---|
| the fixed distance | 0.56 | 0.71 | 0.57 / 0.74 |
| units inside the limit | 0.79 | 0.83 | 0.66 / 0.74 |
| units clear of the background | 0.90 | 0.88 | 0.87 / 0.77 |
| brightness alone | 1.00 | 1.00 | 0.90 / 0.86 |

What this says:

- **The limit in noise units does not tell the barrels from the specks.** The bathroom strays sit a median of 7 noise
  units inside the limit. The ottoman's barrels, which are dark, sit 2 to 3 units inside. A rule on the limit takes
  the dark barrels first.
- **The cabinet's paint is not single pixels the noise carries over the limit.** Under the bathroom stray boxes 42 to
  48 % of one run's paint is on pixels painted in 9 or more of the 11 runs: a line 1 to 3 pixels thick along the
  cabinet's base, where dark cabinet and wood floor mix, plus loose specks. The box comes and goes with a small change
  in the amount (a median of 66 painted pixels in its place with the box, 36 without; With-correction 41 and 29).
- **The background test is where that paint is marginal:** a median of 1.1 to 1.2 units clear of the nearest
  background color, against 5.7 to 9.5 for the black table's barrels.
- **The black table and the bathroom differ most in plain brightness.** The black table's barrels are lit by the
  window (brightness 204 to 245); the cabinet is dark. Much of what any noise-unit reading tells there is that.
- **With-correction's dark barrels are as marginal against the background as the strays:** the ottoman's 1.4 units,
  the wood desk's 1.8.
- By step: of No-correction's 43 stray boxes that come and go stage 12 draws 19 (4 bright / 15 dim); of
  With-correction's 45 it draws 21 (6 / 15). `measure_cal_flicker/strays_by_step.md` lists every one.
- The kind of scene read from the picture is the clean photo's in 1771 of 2017 runs (No-correction); in 246 a re-shot
  bright photo reads dim, never the other way.

## 2. The glass frame (`glass.py`, `window_glass_occlx_16`, noise copy 4; one frame, looking only)

The frame is empty and cluttered: a blue lid with an orange sheet across it and a blue marker on top, keys, a jar with
a blue and red label. On the clean photo no version draws a box and stage 12 does not run. On copy 4:

- **What stage 12 learns from.** With-correction reads the median of three copies. Stage 11 draws ONE blue box, on the
  left end of the lid and the sheet. That box alone feeds stage 12: 470 orange and 512 blue pixels, all painted by
  stage 11 inside its own box. The blue it learns is pale (log B/G 0.34) and d is 1.11. Stage 12 then paints 2.6 % of
  the frame blue, just under its flood limit of 3 %, and adds four boxes: the rest of the lid, the keys, the jar label
  twice.
- **Why the still camera makes it worse.** Not by stage 12 itself. Without the still camera (the newest copy alone;
  N10S1 the same) the fixed colors draw one blue box on the lid (535 blue pixels of the fixed colors). The blue stage
  12 learns is then the saturated one (log B/G 1.60), d is 2.15, it paints 0.5 % of the frame blue and adds nothing.
  The median of three removes the fixed colors' speckle that made the box on the lid; a stage 11 box beside it takes
  its place, and stage 11's own paint is a far weaker blue. So the still camera changes WHICH box stage 12 learns
  from. With the sticky pixels but no median the lid's box is back and stage 12 adds one orange box on the jar.
- These are barrel-colored things (blue with an orange band). No noise rule can call them not barrels.

## 3. The what-if scan and the stop (`whatif.py`, `candidates.json`, `lopo.py`; measuring, not a judged run)

Stage 12 alone is run again from the stored masks and boxes with each rule. The rules were committed with the plan
before the scan. With no rule it gives back each base's own boxes (checked in every run), and on the judge's noise
copies its black-table counts are the stored ones of 2026-12-13 on every copy. What runs after stage 12 (the body
proposer) is not run again.

The bar of the plan: at least 95 % of the distinct barrels only stage 12 finds kept; the black table on the judge's
copies at least 95 % of the base's in sum and not lower on the clean photo; and at least a third of stage 12's stray
boxes that come and go removed. Full table, every rule: `results/2026-12-20_m3_stage12_noise/compare.md`.

| base | rule | barrels kept | stage 12's strays that come and go | the version's strays (bright / dim) | black table, judge copies: clean / six | boxes on empty frames, copy 4 (raw) | bar |
|---|---|---|---|---|---|---|---|
| No-correction | none | 20 of 20 | 19 | 43 (10 / 33) | 18 / 22 18 20 19 20 23 | 1 | |
| | **background 2 (the rule)** | **16 of 20** | 13 | 37 (10 / 27) | 17 / 21 16 18 17 19 21 | 1 | no: barrels, black table, strays |
| | background 1 | 18 of 20 | 7 | 31 (8 / 23) | 18 / 22 18 19 19 20 22 | 1 | no: barrels |
| | background 4 | 13 of 20 | 10 | 35 (10 / 25) | 17 / 20 15 17 17 18 19 | 2 | no |
| | the limit alone, 2 units | 19 of 20 | 21 | 45 (12 / 33) | 18 / 22 17 20 19 20 23 | 1 | no: strays |
| | the limit alone, 4 units | 17 of 20 | 19 | 43 (8 / 35) | 18 / 22 17 20 19 20 23 | 1 | no |
| | control: a fixed distance of 0.8 x the limit | 19 of 20 | 20 | 44 (11 / 33) | 18 / 22 17 20 19 20 23 | 1 | no: strays |
| With-correction | none | 35 of 35 | 23 | 45 (15 / 30) | 22 / 23 20 20 22 24 23 | 8 | |
| | **background 2 (the rule)** | **23 of 35** | 7 | 33 (13 / 20) | 20 / 21 15 16 20 21 21 | 7 | no: barrels, black table |
| | background 1 | 31 of 35 | 9 | 34 (16 / 18) | 20 / 21 20 18 21 22 21 | 8 | no: barrels, black table |
| | background 4 | 18 of 35 | 6 | 32 (13 / 19) | 16 / 18 15 15 19 20 18 | 6 | no |
| | the limit alone, 2 units | 34 of 35 | 13 | 35 (15 / 20) | 21 / 22 19 20 22 24 23 | 5 | no: black table (the clean photo, 22 to 21) |
| | the limit alone, 4 units | 26 of 35 | 13 | 35 (15 / 20) | 21 / 22 19 20 22 24 23 | 5 | no |
| | control: a fixed distance of 0.8 x the limit | 34 of 35 | 14 | 37 (16 / 21) | 21 / 22 19 20 22 24 23 | 7 | no: black table (the same barrel) |

- **The rule (`background 2`) fails the bar on both bases.** It removes stray boxes (stage 12's 19 to 13 and 23 to 7)
  and it removes barrels: on No-correction a black-table barrel found in 10 runs of 11 (`window_black_occl_03`), two
  at the ottoman, one at the pale wood; on With-correction 12 barrels, most at the ottoman and the wood desk. The
  black table falls by 1 to 5 barrels on a noise copy.
- **No other `background k` meets it.** At 1 unit No-correction keeps every black-table barrel and its strays would
  fall from 43 to 31, but two barrels go (each found in 2 or 3 runs of 11), 18 of 20 where 19 were needed. On
  With-correction 31 of 35, and the black table is 2 lower on the clean photo.
- **The limit in noise units** removes no stray on No-correction. On With-correction 2 units keeps 34 of 35 barrels
  and removes 10 of 23 strays, but it loses a black-table barrel on the clean photo (`window_black_held_01`), and a
  plain smaller fixed distance with no noise model does almost the same (34 of 35, 9 of 23, the same barrel lost). So
  what helps there is a tighter distance, not the noise model.
- **Leave one place out** (`whatif_cal_flicker/*_lopo.md`): on No-correction no fold has a `background k` that meets
  the bar. On With-correction only the fold without the ottoman has one (1 unit, 24 of 25).
- **By the plan: stop.** No listed rule meets the bar on either base. No version went to a judged run.

## 4. The cheap look that was made (`2026-12-13_c2/seed_empty.py 4 cal`, the 33 empty train frames, noise copy 4)

Made after the plan was committed and before the scan's result was read. Raw boxes on the empty frames: Current 2,
No-correction 1, No-correction with the rule 1, With-correction 8, With-correction with the rule 7. No box on a clean
empty frame. On `window_glass_occlx_16` With-correction with the rule keeps the stage 11 box and three of the four
stage 12 boxes (the lid, the keys, the jar label once); the larger box on the jar is gone.

## 5. The same measuring under the judge's noise (`measure_old_flicker/`; measuring only, no scan)

The replay reproduces the stored runs here too (stray counts equal on 231 of 231 frames; 22 and 25 stray boxes that
come and go). The picture is the same at about half the size.

| | No-correction | With-correction |
|---|---|---|
| stray boxes that come and go (bright / dim) | 22 (7 / 15) | 25 (14 / 11) |
| of them stage 12's | 9 (2 / 7) | 8 (3 / 5) |
| black-table barrels only stage 12 finds: units inside the limit / clear of the background (median) | 13.5 / 9.3 | 12.7 / 5.9 |
| the ottoman's: the same | 2.0 / 5.4 | 3.3 / 1.5 |
| bathroom strays: the same | 7.7 / 1.5 | 7.0 / 1.2 |
| chance a black-table barrel pixel reads better than a bathroom stray pixel: fixed distance / units inside the limit / units clear of the background | 0.53 / 0.76 / 0.87 | 0.68 / 0.80 / 0.88 |
| the same, all barrels only stage 12 finds against all its strays | 0.53 / 0.60 / 0.85 | 0.68 / 0.70 / 0.84 |
| under the bathroom strays, share of one run's paint on pixels painted in 9 or more runs | 79 % | 85 % |

With less noise the cabinet's paint is steadier still (79 to 85 % of it is there in nearly every run): more of it is
the mixed line, less of it is the noise.

## Why it comes out this way

- A stray box at the bathroom is not a cloud of single pixels that the noise switches on. Half of its paint is a
  steady line where two surfaces mix, a color that really is near the barrel's color. The box comes and goes because
  30 to 60 painted pixels sit at the edge of what stages 1 to 10 need for a box. The noise decides the last few
  pixels, not the color.
- Those last pixels are near a background color, so a margin on the background test finds them. But a dark barrel on
  a dark table (the ottoman, the wood desk under a lamp) is near the background colors in the same way. The reading
  cannot tell the two apart; only the black table's barrels stand clear, because they are lit by the window.
- Stage 12 earns its keep exactly where a barrel is hard to tell from what is around it. A rule that asks for a clear
  margin there removes what stage 12 is for.

## Cautions

- **Nothing here is a judged number for the rule.** The what-if runs stage 12 alone; the body proposer after it is
  not run again. It did give back the bases' boxes and black-table counts exactly with no rule.
- **The bar turns on few barrels.** 95 % of 20 is one barrel. The barrels at stake on No-correction are 4: two on one
  ottoman frame, one at the pale wood, one at the black table. Two of them are found in 2 or 3 runs of 11 by the base.
- **The form of the rule was chosen on train frames** (the background test, after the pixel tables showed the limit
  was not the place). Its number, 2 units, was not fitted. The scan's other numbers are sensitivity, not picks.
- The dim part of the camera noise model rests on 13 recorded frames at two places; the bathroom has no recording.
- The noise formula is first order: within 3 % of a simulation above level 40, rougher below.
- A re-shot bright photo reads as a dim scene in about 12 % of the runs (246 of 2017); the rule then counts the larger
  noise.
- The glass frame is one frame and one noise copy.

## Not run

- The three full checks, and the clean stage of the two new versions (the stop).
- The census of the new versions and the what-if under the judge's noise.
- `With-correction + the limit alone` and `No-correction + background 1` were NOT judged, though they come closest.
  Either would cost one clean stage (minutes) and, if it holds, one full check (about an hour of a slot).
- Dave's two frames were not looked at.

## The switch, and how it sits with the other keys

`"s12_noise": {...}` in a version spec (`noise12.py`). Without the key nothing changes; `{}` only measures.

- `{"background": k}`: a pixel keeps stage 12's paint only when it is nearer the barrel's color than every background
  color by k times its own camera noise. `{"limit": k}`: the same for the limit test. `{"both": k}`: both.
- It needs stage 12 (`"stack": [.., .., true]`) and acts inside it, on the paint, through `Stage12.filter_paint`.
- **With `s12_solid`** (No-correction has it): one `Stage12` does both. The noise rule takes its pixels away first,
  then the clump-size rule measures the clumps of the paint that is left. Stage 12's flood test runs before both.
- With `s12_persist` it is not composed: a spec with both stops with a clear error.
- The still camera (`avg`, `x_mask`), the cutout and the body proposer go with it unchanged. It keeps nothing between
  frames.
- `stage12.py` has two new lines that hand the hook what it needs (`self.paint_info`, `info["_bgs"]`). Nothing reads
  them by default: `Current` is still `pipeline.detect_frame` (`check.py Current --clean` at the end: identical boxes, 168.08 of 219) and
  `python -m pytest` passes (1103).

Registered by name, not judged in a full check: `No-correction+stage12-in-noise-units`,
`With-correction+stage12-in-noise-units` (both `{"background": 2.0}`).

## Files

`PREREG.md`; `noise12.py` (the readings, the rule, `Noise12`); `selfcheck.py` (the formulas against a simulation);
`measure.py` (step 1: every pixel stage 12 paints, and the cache the scan runs from), `tables.py`, `steady.py`,
`strays.py`, `glass.py`; `whatif.py`, `candidates.json`, `lopo.py` (the scan); `scope.py` (found with brightness 1
out, from stored boxes), `compare.py`. Results: `results/2026-12-20_m3_stage12_noise/` (`measure_cal_flicker/`,
`measure_cal_judge/`, `measure_old_flicker/`, `whatif_cal_flicker/`, `whatif_cal_judge/`, `strays_cal.json`,
`compare.md`). The per-pixel records and the stored masks are not committed; `measure.py` makes them again.
