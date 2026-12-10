# The flicker clause, version S3F

```
FLICKER ON STILL FRAMES, baseline -> this run
this run : version S3F; git 1847ab4; 261 frames x 11 runs; 484 s
baseline : saved 2026-12-09 from git 7266170 (2026-11-09_hs_candidate/config.json; DetConfig defaults)
Each train frame is played as 11 frames: the photo, then the photo re-shot with camera-like noise (seeds 1..10). The scene
never changes, so every difference between the runs is flicker. raw = the detector's own boxes in all runs; shown = what the live
tracker (3 of the last 4 frames) shows from run 4 on. A measure fails when it is worse than the baseline by more than its margin.
Margins: flicker_margins.json, made 2026-12-09 at git 07c61a3. Decides on 231 frames; not gated: lampcool1_wood, lampmid1_wood, lampwarm1_wood (30 frames, counted only in the
"every train frame" line below).

  raw   barrels found in every run (steady)                                                   331 -> 362 (+31); margin 6: better
  raw   barrels that flicker (found in some runs, not all), of those ever found               15.3 % -> 14.8 % (-0.5)  [60 of 391 -> 63 of 425]; margin 2.59 points: better
  raw   barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs  26.8 % -> 28.0 % (+1.2)  [107 of 399 -> 120 of 429]; margin 2.25 points: worse, within the margin
  raw   boxes on no barrel that come and go                                                   22 -> 32 (+10); margin 6: WORSE
  shown barrels whose shown box goes on or off, of those ever shown                           2.8 % -> 2.6 % (-0.2)  [11 of 390 -> 11 of 420]; margin 2.25 points: better
  shown barrels whose shown box jumps over 10 %, of those shown twice in a row                11.6 % -> 10.8 % (-0.8)  [45 of 388 -> 45 of 418]; margin 0.26 points: better

  for information (cannot fail), the same frames:
      found per run (per frame, strict): mean 367.9 -> 404.4, worst run 362 -> 396; boxes not on their barrel per run, mean 16.7 -> 17.5
      of the flickering barrels, those whose box itself comes and goes (the others keep a box that passes the strict rule in some runs only): 34 -> 43
      shown: on/off changes 17 -> 20, jumps 89 -> 86; stray boxes ever shown 14 -> 16; boxes on clean empty frames, all runs together 0 -> 0
      every train frame, the not-gated conditions included: steady 331 -> 363; flickering 60 of 391 -> 71 of 434; stray boxes that come and go 22 -> 32
      by place, flickering of ever found: abp_gray 1 of 15 -> 1 of 15; campus_study 1 of 35 -> 0 of 35; home_wooddesk 30 of 93 -> 27 of 109; home_bathtile 5 of 54 -> 6 of 59; home_glass 2 of 74 -> 0 of 75; home_ottoman 8 of 37 -> 15 of 42; uc_palewood 1 of 13 -> 1 of 14; abp_white 1 of 28 -> 1 of 28; home_black 10 of 14 -> 12 of 20; home_white 1 of 28 -> 0 of 28
  barrels found in every run in the baseline and not in this run: 24 (the other way: 55)
      barrel  4A8B_both_abpgray_core_01 #2: found in 11 -> 7 of 11 runs
      barrel  4A8B_both_abpgray_edge_01 #2: found in 11 -> 0 of 11 runs
      barrel  4A8B_lampcool3_wood_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampcool3_wood_core_01 #4: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampcool3_wood_occl_02 #2: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampcool6_ottoman_edge_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid3_bathtile_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid3_bathtile_clutter_01 #4: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid3_bathtile_core_01 #3: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid3_ottoman_close_01 #1: found in 11 -> 9 of 11 runs
      barrel  4A8B_lampmid3_wood_occl_02 #2: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid6_ottoman_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid6_ottoman_touch_01 #2: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampwarm3_wood_cluster_01 #1: found in 11 -> 8 of 11 runs
      barrel  4A8B_lampwarm3_wood_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampwarm3_wood_occl_04 #2: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampwarm6_bathtile_core_01 #4: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampwarm6_ottoman_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampwarm6_wood_cluster_01 #1: found in 11 -> 9 of 11 runs
      barrel  4A8B_lampwarm6_wood_cluster_01 #2: found in 11 -> 9 of 11 runs
      barrel  4A8B_lampwarm6_wood_cluster_01 #3: found in 11 -> 9 of 11 runs
      barrel  4A8B_lampwarm6_wood_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_window_black_clutter_02 #3: found in 11 -> 10 of 11 runs
      barrel  4A8B_window_black_held_01 #3: found in 11 -> 10 of 11 runs
  FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).
```
