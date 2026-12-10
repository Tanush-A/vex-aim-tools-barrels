# The flicker clause, version N10S1

```
FLICKER ON STILL FRAMES, baseline -> this run
this run : version N10S1; git 1847ab4; 261 frames x 11 runs; 1007 s
baseline : saved 2026-12-09 from git 7266170 (2026-11-09_hs_candidate/config.json; DetConfig defaults)
Each train frame is played as 11 frames: the photo, then the photo re-shot with camera-like noise (seeds 1..10). The scene
never changes, so every difference between the runs is flicker. raw = the detector's own boxes in all runs; shown = what the live
tracker (3 of the last 4 frames) shows from run 4 on. A measure fails when it is worse than the baseline by more than its margin.
Margins: flicker_margins.json, made 2026-12-09 at git 07c61a3. Decides on 231 frames; not gated: lampcool1_wood, lampmid1_wood, lampwarm1_wood (30 frames, counted only in the
"every train frame" line below).

  raw   barrels found in every run (steady)                                                   331 -> 373 (+42); margin 6: better
  raw   barrels that flicker (found in some runs, not all), of those ever found               15.3 % -> 13.9 % (-1.5)  [60 of 391 -> 60 of 433]; margin 2.59 points: better
  raw   barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs  26.8 % -> 23.1 % (-3.8)  [107 of 399 -> 101 of 438]; margin 2.25 points: better
  raw   boxes on no barrel that come and go                                                   22 -> 32 (+10); margin 6: WORSE
  shown barrels whose shown box goes on or off, of those ever shown                           2.8 % -> 4.2 % (+1.3)  [11 of 390 -> 18 of 432]; margin 2.25 points: worse, within the margin
  shown barrels whose shown box jumps over 10 %, of those shown twice in a row                11.6 % -> 7.5 % (-4.1)  [45 of 388 -> 32 of 425]; margin 0.26 points: better

  for information (cannot fail), the same frames:
      found per run (per frame, strict): mean 367.9 -> 411.1, worst run 362 -> 401; boxes not on their barrel per run, mean 16.7 -> 17.5
      of the flickering barrels, those whose box itself comes and goes (the others keep a box that passes the strict rule in some runs only): 34 -> 38
      shown: on/off changes 17 -> 31, jumps 89 -> 56; stray boxes ever shown 14 -> 15; boxes on clean empty frames, all runs together 0 -> 0
      every train frame, the not-gated conditions included: steady 331 -> 374; flickering 60 of 391 -> 67 of 441; stray boxes that come and go 22 -> 32
      by place, flickering of ever found: abp_gray 1 of 15 -> 1 of 15; campus_study 1 of 35 -> 0 of 35; home_wooddesk 30 of 93 -> 25 of 113; home_bathtile 5 of 54 -> 3 of 59; home_glass 2 of 74 -> 1 of 75; home_ottoman 8 of 37 -> 14 of 43; uc_palewood 1 of 13 -> 1 of 14; abp_white 1 of 28 -> 1 of 28; home_black 10 of 14 -> 14 of 23; home_white 1 of 28 -> 0 of 28
  barrels found in every run in the baseline and not in this run: 18 (the other way: 60)
      barrel  4A8B_both_abpgray_core_01 #2: found in 11 -> 7 of 11 runs
      barrel  4A8B_both_abpgray_edge_01 #2: found in 11 -> 0 of 11 runs
      barrel  4A8B_lampcool3_wood_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampcool3_wood_core_01 #4: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampcool6_glass_edge_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid3_bathtile_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid3_bathtile_clutter_01 #4: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid3_ottoman_close_01 #1: found in 11 -> 0 of 11 runs
      barrel  4A8B_lampmid6_ottoman_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid6_ottoman_touch_01 #2: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampwarm3_wood_cluster_01 #1: found in 11 -> 8 of 11 runs
      barrel  4A8B_lampwarm3_wood_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampwarm6_ottoman_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampwarm6_wood_cluster_01 #1: found in 11 -> 9 of 11 runs
      barrel  4A8B_lampwarm6_wood_cluster_01 #2: found in 11 -> 9 of 11 runs
      barrel  4A8B_lampwarm6_wood_cluster_01 #3: found in 11 -> 9 of 11 runs
      barrel  4A8B_lampwarm6_wood_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_window_black_clutter_02 #3: found in 11 -> 10 of 11 runs
  FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).
```
