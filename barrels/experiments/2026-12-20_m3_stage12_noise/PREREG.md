# PREREG: M3, stage 12 in noise units; M5 (second half), stage 12's boxes on the cluttered glass frame (2026-12-20)

Written after step 1 (measuring only, no detector changed) and before the what-if scan and any judged run. Branch
`wip/exp-m3-stage12-noise` from `wip/versions` (b5d1dbbc). Train frames only; no test frame, and
`results/2026-12-20_test_look/` is not used for anything; no new data, no learned part; brightness 1 out of every
number (the gated frames, as the flicker gate); Dave's two frames for looking only. Defaults untouched.

## Step 1, what was measured (no judged claim)

**How.** `measure.py` replays exactly the flicker run of `check.py` (each gated train frame as the photo + 10 re-shots,
the still camera remembering the frames before) with the measuring hook and an empty rule. It reproduces the stored
runs (stray counts equal on 231 of 231 frames for both bases under the camera-matched noise: 43 and 45 stray boxes
that come and go). Every pixel stage 12 paints is kept with its readings (`noise12.measure`) and with what it ends as.

Stage 12 has two tests for a pixel. The LIMIT test: its color is nearer the barrel's color (the reference read from a
barrel found in this frame) than a fixed distance, half the distance d between the frame's two references. The
BACKGROUND test: it is nearer the barrel's color than any background color (the median color of each grid cell of the
frame, and of the table). Each test gets a reading in noise units. The noise of the pixel is the camera noise model's
(`barrels.camnoise`: per channel, by the pixel's level and the kind of scene, half of it common to the channels),
carried through stage 12's color formulas (`selfcheck.py`: within 3 % of a simulation, rougher under level 40).

- units inside the limit = (limit - distance) / the noise of the distance. 0 = on the limit.
- units clear of the background = (distance to the nearest background color - distance to the barrel's color) / the
  noise of that difference. 0 = as near the background as the barrel.

**No-correction, camera-matched noise** (`results/2026-12-20_m3_stage12_noise/measure_cal_flicker/No-correction.md`;
pixels still painted after the version's own clump-size rule, all 11 runs; 10th / 50th / 90th percentile):

| pixels | count | distance / limit | units inside the limit | units clear of the background | brightness |
|---|---:|---|---|---|---|
| on a barrel only stage 12 finds, black table | 105 278 | 0.27 / 0.47 / 0.69 | 4.3 / 13.9 / 25.5 | 1.6 / 9.5 / 38.5 | 204 / 235 / 245 |
| on a barrel only stage 12 finds, ottoman | 31 004 | 0.27 / 0.53 / 0.87 | 0.6 / 2.1 / 6.7 | 0.9 / 5.1 / 19.8 | 46 / 84 / 169 |
| in a stray stage 12 box, bathroom tile | 8 689 | 0.37 / 0.50 / 0.69 | 2.2 / 7.2 / 11.2 | 0.2 / 1.2 / 3.3 | 39 / 88 / 110 |
| in a stray stage 12 box, glass | 1 046 | 0.46 / 0.69 / 0.91 | 0.7 / 2.8 / 7.1 | 0.4 / 1.8 / 6.4 | 42 / 65 / 100 |
| nothing (no box, no barrel) | 882 635 | 0.36 / 0.56 / 0.82 | 1.0 / 4.7 / 14.7 | 0.1 / 0.6 / 3.0 | 40 / 116 / 197 |

1. **The limit in noise units does not tell the barrels from the specks.** The bathroom strays sit a median of 7
   noise units INSIDE the limit; the ottoman's barrels, which are dark, sit a median of 2 units inside. A rule on the
   limit takes the ottoman's barrels before it takes the cabinet's paint. The chance that a black-table barrel pixel
   reads better than a bathroom stray pixel: 0.56 on the fixed distance, 0.79 in units inside the limit (0.66 for all
   barrels only stage 12 finds against all its strays; 0.5 = tells nothing).
2. **The cabinet's paint is not single pixels the noise carries over the limit.** `steady.py`: under the bathroom
   stray boxes 48 % of one run's paint is on pixels painted in 9 or more of the 11 runs. It is a line 1 to 3 pixels
   thick along the cabinet's base, where dark cabinet and wood floor mix, plus loose specks. The box comes and goes
   with a small change in the amount: a median of 66 painted pixels in its place in the runs with the box, 36 in the
   runs without.
3. **The background test is where that paint is marginal.** The bathroom strays are a median of 1.2 noise units clear
   of the nearest background color; the black table's barrels 9.5, the ottoman's 5.1. The chance that a black-table
   barrel pixel reads better than a bathroom stray pixel: 0.90 (0.87 for all against all). Asking for 2 units keeps
   87 % of the black table's barrel paint and 76 % of the other barrels' paint, 30 % of the bathroom strays' paint,
   45 % of the other strays' and 18 % of the paint that ends as nothing.
4. The kind of scene is read from the picture stage 12 reads. It is the clean photo's kind in 1771 of 2017 runs; in
   246 a re-shot bright photo reads dim (never the other way). The rule then counts the larger noise: stricter.
5. By step (`strays.py`): of the 43 stray boxes that come and go, stage 12 draws 19 (4 bright / 15 dim; bathroom 15,
   glass 4), stage 11 11, stages 1-10 11, the body proposer 2.

**With-correction, camera-matched noise** (`measure_cal_flicker/With-correction.md`; it has no clump-size rule, so
these are all the pixels stage 12 paints):

| pixels | count | distance / limit | units inside the limit | units clear of the background | brightness |
|---|---:|---|---|---|---|
| on a barrel only stage 12 finds, black table | 96 131 | 0.23 / 0.44 / 0.66 | 5.2 / 13.3 / 24.7 | 1.2 / 5.7 / 35.1 | 209 / 237 / 246 |
| on a barrel only stage 12 finds, ottoman | 18 380 | 0.20 / 0.38 / 0.61 | 1.1 / 3.3 / 8.8 | 0.2 / 1.4 / 10.8 | 30 / 58 / 81 |
| on a barrel only stage 12 finds, wood desk | 8 066 | 0.28 / 0.41 / 0.66 | 2.2 / 6.2 / 15.4 | 0.2 / 1.8 / 7.0 | 65 / 198 / 227 |
| in a stray stage 12 box, bathroom tile | 8 415 | 0.43 / 0.53 / 0.71 | 1.9 / 6.9 / 10.1 | 0.2 / 1.1 / 2.9 | 71 / 86 / 98 |
| in a stray stage 12 box, glass | 5 561 | 0.41 / 0.65 / 0.86 | 1.1 / 4.5 / 12.3 | 0.5 / 2.2 / 6.6 | 43 / 71 / 212 |
| in a stray stage 12 box, wood desk | 911 | 0.31 / 0.44 / 0.52 | 4.3 / 6.1 / 11.7 | 0.1 / 0.7 / 2.1 | 70 / 79 / 113 |
| nothing (no box, no barrel) | 3 290 643 | 0.36 / 0.56 / 0.80 | 1.3 / 4.1 / 10.4 | 0.2 / 1.2 / 4.1 | 34 / 58 / 155 |

6. With-correction shows the same at the black table and the bathroom: the chance that a black-table barrel pixel
   reads better than a bathroom stray pixel is 0.71 on the fixed distance, 0.83 in units inside the limit, 0.88 in
   units clear of the background. Under its bathroom strays 42 % of one run's paint is on pixels painted in 9 or more
   runs (41 painted pixels in the place with the box, 29 without). Of its 45 stray boxes that come and go stage 12
   draws 21 (6 bright / 15 dim; bathroom 12, glass 6, wood desk 3), stages 1-10 14, stage 11 8, the body proposer 2.
7. **But With-correction's dark barrels are as marginal against the background as the strays.** The ottoman's
   barrels only stage 12 finds sit a median of 1.4 units clear of the background, the wood desk's 1.8; the bathroom
   strays 1.1. Asking for 2 units keeps 82 % of the black table's barrel paint and only 41 % of the other barrels'
   (23 % of the bathroom strays', 48 % of the other strays'). For all barrels against all strays the chance is 0.77
   (No-correction 0.87). So on With-correction the rule is expected to cost barrels at the ottoman and the wood desk.
   The scan counts them and the stop bar below decides.

**The glass frame** (`glass.py`, `window_glass_occlx_16`, noise copy 4; one frame, looking only). The frame is empty
and cluttered: a blue lid with an orange sheet across it and a blue marker on top, keys, a jar with a blue and red
label. On the clean photo no version draws a box and stage 12 does not run. On copy 4:

- With-correction reads the median of three copies. Stage 11 draws ONE blue box, on the left end of the lid and the
  sheet. That box feeds stage 12: 470 orange and 512 blue pixels, all painted by stage 11 inside its own box. The blue
  it learns is pale (log B/G 0.34): d is 1.11. Stage 12 then paints 2.6 % of the frame blue, just under its flood
  limit of 3 %, and adds four boxes: the rest of the lid, the keys, the jar label twice.
- Without the still camera (the newest copy alone; N10S1 the same) the fixed colors draw one blue box on the lid
  itself (535 blue pixels of the fixed colors). The blue stage 12 learns is the saturated one (log B/G 1.60), d is
  2.15, it paints 0.5 % of the frame blue and adds nothing; the lid already has its box.
- So the still camera does not make stage 12 worse by itself. It changes WHICH box stage 12 learns from: the median
  of three removes the fixed colors' speckle that made the box on the lid, a stage 11 box beside it takes its place,
  and stage 11's own paint is a far weaker blue than the fixed colors'. With the sticky pixels but no median the
  lid's box is back and stage 12 adds one orange box on the jar.
- These are barrel-colored things (blue with an orange band). No rule on the noise can call them not barrels; the
  question for this item is only whether stage 12 still multiplies one stray box into five.

## Hypothesis

A pixel that passes the background test by less than its own camera noise is painted in one frame and not in the
next, and it is paint on a background surface. Asking for k noise units there removes most of the paint under stage
12's stray boxes and little of the paint on the barrels only stage 12 finds (measured: finding 3). The same is NOT
expected of the limit test (finding 1), which is what the item first named; it is scanned beside it, not judged.

## The rule and its numbers

Spec key `"s12_noise": {"background": 2.0}` (`noise12.py`, through `Stage12.filter_paint`; off by default).

- Stage 12 paints a pixel only when it is nearer the barrel's color than every background color by 2 times its own
  camera noise.
- The noise: `camnoise`'s tables as calibrated on the still recordings of 2026-12-09 (bright scene by the channel's
  level, 1.1 to 4.9 levels; dim scene R 3.74, G 3.59, B 6.06; 0.513 of the variance common to the channels); the kind
  of scene read from the picture by `camnoise.scene`. Nothing is fitted here.
- k = 2: the project's two noise units (the sticky color step keeps a pixel until it is 2 units outside). A pixel
  that sits exactly between the barrel's color and a background color is then painted in about 2 frames of 100, not
  50. Not fitted. The noise is one camera frame's; the bases read the median of three frames (about 0.67 of it), so
  the rule is a little stricter than 2 says.
- The FORM of the rule (the background test, not the limit, not both) was chosen from the pixel tables above, on
  train frames. That is a choice made on data, said here and in the report.
- With `s12_solid` (No-correction has it): one `Stage12` does both. The noise rule takes its pixels away first; the
  clump-size rule then measures the clumps of the paint that is left. Stage 12's flood test runs before both, on the
  full paint. With `s12_persist` it is not composed (a spec with both stops with an error).

Versions: `No-correction+stage12-in-noise-units`, `With-correction+stage12-in-noise-units` (`experiments/versions/specs/`).

## The what-if scan and the stop conditions

`whatif.py` runs stage 12 alone again from the stored masks and boxes with each rule of `candidates.json` (committed
with this file): the rule; the same at 1, 1.5, 3 and 4 units; both tests at 1 and 2; the limit alone at 2 and 4;
"within 12 units of the barrel's color"; and a control with no noise model (a fixed distance of 0.8 x the limit). On
the flicker replay (both bases, camera-matched noise) and on the judge's six noise copies of the black table's frames
and the empty frames. What runs after stage 12 (the body proposer) is not run again.

A base goes on to a judged run only when the rule (`background 2`) there:

- **keeps the barrels:** at least 95 % of the distinct barrels only stage 12 finds are still found by a stage 12 box
  in some run of the flicker replay; and found at the black table, summed over the clean photo and the six noise
  copies, is at least 95 % of the base's, with the clean photo not lower;
- **and removes what it is for:** stage 12's stray boxes that come and go fall by at least a third (the task's bar,
  in the gate's unit); or, for With-correction, on noise copy 4 stage 12 draws no box on `window_glass_occlx_16`.

If `background 2` fails this on a base and another `background k` of the list meets it, that k is a FITTED pick. It is
judged only if `lopo.py` picks the same k with each place left out in turn, in every fold but at most one; the report
says it is fitted. If no listed rule meets it on either base: stop, and the tables are the result.

Also stop a version at the clean stage if it finds more than 0.5 placements fewer than its base, loses a black-table
barrel, or puts a box on a clean empty frame.

## Runs (one heavy command at a time, `--jobs 3`, through the slot wrapper)

```
whatif.py <base> --noise cal --mode flicker|judge --rules candidates.json      # both bases
lopo.py <base> --noise cal
check.py "<new>" --base "<base>" --clean --out results/2026-12-20_m3_stage12_noise/clean_vs_base
2026-12-13_c2/seed_empty.py 4 cal Current <bases> <new versions>                # the cheap look
check.py "No-correction+stage12-in-noise-units" --noise cal --out results/2026-12-20_m3_stage12_noise/versions_cal      # full check 1
check.py "With-correction+stage12-in-noise-units" --noise cal --out results/2026-12-20_m3_stage12_noise/versions_cal    # full check 2
measure.py <new versions> --noise cal --mode flicker ; strays.py               # the census: strays by step
compare.py > results/2026-12-20_m3_stage12_noise/compare.md
```

At most three full checks. The third is a spare: the judge's noise (`--noise old`) for a version that passes under
the camera-matched noise, No-correction's first; not used if neither passes.

## Pass rule (each new version against its base; the coordinator's entry rule for a noise piece, made exact)

1. **Clean photos** (`check.py --clean` against the base): found falls by at most 0.5 placements, with brightness 1
   left out and with it in; the black table is not lower; no box on a clean empty frame; boxes on cluttered empty
   frames do not rise.
2. **Camera-matched noise, the failure it targets is gone or smaller:**
   - No-correction: stray boxes that come and go under 43, and stage 12's own under 19.
   - With-correction: boxes on cluttered empty frames on noise copy 4 under 5.51 ("gone" = copy 4 is no longer a
     FAIL); stray boxes that come and go not over 45.
3. **No failing noise copy that the base does not also fail** (both bases fail copy 4 and only copy 4).
4. The count gate PASS. The flicker clause not FAIL.
5. **The black table stays:** on the six noise copies its mean is at most 1.0 barrel under the base's (No-correction
   22 18 20 19 20 23, mean 20.3; With-correction 23 20 20 22 24 23, mean 22.0) and no copy is more than 2 under.
6. No box on a clean empty frame in any run.

Reported for each version, gating nothing more: found on the clean photos (every train frame, and with brightness 1
out), the black table on the clean photo and each copy, the copies' verdicts, the count gate, the flicker clause, the
stray boxes that come and go split bright / dim and by the step that drew them, the boxes on cluttered empty frames
per copy.

## Decided alone (noted for the report)

- "Noise units" is applied to stage 12's background test, after measuring showed the limit test is not where the
  stray paint is marginal. The limit in noise units, which the item named, is measured and scanned, not judged.
- The stop bar is read in the gate's unit (distinct stray boxes that come and go), not in pixels of paint.
- For With-correction the target is the failing noise copy (the glass frame), so its bar may be met by that alone.
- The noise is one frame's, the kind of scene is read from the picture stage 12 reads, the reference's own noise is
  not counted, and the usable-pixel tests (brightness at least 25, under 250) get no margin.
- `stage12.py` gets two lines that export what the hook needs (`self.paint_info`, `info["_bgs"]`); nothing reads
  them by default. `arms.py` gets the key and its loader.
