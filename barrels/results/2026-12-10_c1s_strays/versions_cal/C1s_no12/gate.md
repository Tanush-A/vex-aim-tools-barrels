# gate, C1s_no12 (pipeline.detect_frame replaced in-process; the flicker clause from this version's flicker run; photo noise cal)

NEVER-REGRESS CHECK
this run : 2026-11-09_hs_candidate/config.json; DetConfig defaults; git 956181a
baseline : saved 2026-12-01 from git 30ae402 (2026-11-09_hs_candidate/config.json; DetConfig defaults)
Protected sets: HOME, CAMPUS, GLASS, PALEWOOD, ABPWHITE, BATHROOM, OTTOMAN, ABPGRAY, BLACK, WOODDESK. A protected set fails when its found (strict rule, each placement once) is lower than the baseline's by
more than its margin, or its boxes that are not on their barrel are higher by more than its margin. A new box on a clean empty
frame fails in any set. Every barrel and box that changed is listed below, whether or not anything fails.
Margins (found / boxes): margins.json, made 2026-12-09 at git fddb412.

PROTECTED SETS, baseline -> this run
  HOME  found 28.0 -> 28.0 of 29 placements [per frame 28 -> 28 of 29]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 2.0: same  [protected]
  CAMPUS  found 35.0 -> 35.0 of 35 placements [per frame 35 -> 35 of 35]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  GLASS  found 14.8 -> 15.0 of 15 placements (+0.2) [per frame 74 -> 75 of 75]; boxes not on their barrel 0.6 -> 0.6; margins 1.0 / 1.6: better  [protected]
      barrel  4A8B_window_glass_occl_02 #1: off -> found
  PALEWOOD  found 13.0 -> 13.0 of 15 placements [per frame 13 -> 13 of 15]; boxes not on their barrel 1.0 -> 1.0; margins 1.0 / 4.0: same  [protected]
  ABPWHITE  found 27.0 -> 27.0 of 32 placements [per frame 27 -> 27 of 32]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  BATHROOM  found 13.5 -> 14.2 of 15 placements (+0.8) [per frame 54 -> 57 of 60]; boxes not on their barrel 0.5 -> 0.2 (-0.2); margins 1.0 / 1.5: better  [protected]
      barrel  4A8B_lampmid3_bathtile_edge_01 #1: missed -> found
      barrel  4A8B_lampmid6_bathtile_edge_01 #1: missed -> found
      barrel  4A8B_lampwarm6_bathtile_edge_01 #1: missed -> found
      boxes   4A8B_lampwarm6_bathtile_core_01: wrong color 1 -> 0
  OTTOMAN  found 8.0 -> 9.8 of 15 placements (+1.8) [per frame 32 -> 39 of 60]; boxes not on their barrel 0.2 -> 0.2; margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_lampcool6_ottoman_occl_02 #1: missed -> found
      barrel  4A8B_lampcool6_ottoman_touch_01 #1: missed -> found
      barrel  4A8B_lampmid6_ottoman_edge_01 #1: off -> found
      barrel  4A8B_lampmid6_ottoman_occl_02 #1: missed -> found
      barrel  4A8B_lampmid6_ottoman_touch_01 #1: missed -> found
      barrel  4A8B_lampwarm6_ottoman_occl_02 #1: missed -> found
      barrel  4A8B_lampwarm6_ottoman_touch_01 #2: missed -> found
  ABPGRAY  found 15.0 -> 15.0 of 16 placements [per frame 15 -> 15 of 16]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 3.0: same  [protected]
      barrel  4A8B_both_abpgray_clutter_01 #2: off -> found
      barrel  4A8B_both_abpgray_edge_01 #2: found -> off
  BLACK  found 5.0 -> 12.0 of 26 placements (+7.0) [per frame 5 -> 12 of 26]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_window_black_close_02 #1: missed -> found
      barrel  4A8B_window_black_close_02 #2: missed -> found
      barrel  4A8B_window_black_cluster_01 #3: missed -> found
      barrel  4A8B_window_black_cluster_01 #4: missed -> found
      barrel  4A8B_window_black_far_01 #3: off -> found
      barrel  4A8B_window_black_held_01 #1: missed -> found
      barrel  4A8B_window_black_held_01 #2: missed -> found
  WOODDESK  found 8.8 -> 10.4 of 21 placements (+1.7) [per frame 79 -> 94 of 189]; boxes not on their barrel 0.7 -> 0.7; margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_lampcool3_wood_clutter_01 #3: missed -> found
      barrel  4A8B_lampcool3_wood_core_01 #1: missed -> found
      barrel  4A8B_lampcool6_wood_touch_02 #1: missed -> found
      barrel  4A8B_lampcool6_wood_touch_02 #2: off -> found
      barrel  4A8B_lampmid3_wood_clutter_01 #3: missed -> found
      barrel  4A8B_lampmid3_wood_clutter_01 #4: missed -> found
      barrel  4A8B_lampmid3_wood_core_01 #1: missed -> found
      barrel  4A8B_lampmid3_wood_core_01 #4: missed -> found
      barrel  4A8B_lampmid3_wood_touch_02 #1: off -> found
      barrel  4A8B_lampmid6_wood_touch_02 #1: off -> found
      barrel  4A8B_lampwarm3_wood_clutter_01 #3: missed -> found
      barrel  4A8B_lampwarm3_wood_clutter_01 #4: missed -> found
      barrel  4A8B_lampwarm3_wood_core_01 #1: missed -> off
      barrel  4A8B_lampwarm3_wood_occl_04 #1: missed -> off
      barrel  4A8B_lampwarm3_wood_touch_02 #2: off -> found
      barrel  4A8B_lampwarm6_wood_cluster_01 #4: off -> found
      barrel  4A8B_lampwarm6_wood_occl_02 #1: off -> found

EMPTY FRAMES (every set)
  clean empty frames with a new box: none
  boxes on empty frames with clutter, once per arrangement: 0.0 -> 0.0 (margin 3.6)

OTHER SETS, for information only (they cannot fail the check)
  unchanged: 1 set(s) (DAVE_office_speckle)

FLICKER ON STILL FRAMES: from this version's own flicker run, at the end of this file.

RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows)

FLICKER ON STILL FRAMES, baseline -> this run
this run : version C1s_no12; git 956181a; 261 frames x 11 runs; 162 s
baseline : saved 2026-12-09 from git fddb412 (2026-11-09_hs_candidate/config.json; DetConfig defaults)
Each train frame is played as 11 frames: the photo, then the photo re-shot with camera-like noise (seeds 1..10). The scene
never changes, so every difference between the runs is flicker. raw = the detector's own boxes in all runs; shown = what the live
tracker (3 of the last 4 frames) shows from run 4 on. A measure fails when it is worse than the baseline by more than its margin.
Margins: flicker_margins.json, made 2026-12-09 at git fddb412. Decides on 231 frames; not gated: lampcool1_wood, lampmid1_wood, lampwarm1_wood (30 frames, counted only in the
"every train frame" line below).

  raw   barrels found in every run (steady)                                                   297 -> 362 (+65); margin 6: better
  raw   barrels that flicker (found in some runs, not all), of those ever found               26.8 % -> 12.6 % (-14.3)  [109 of 406 -> 52 of 414]; margin 1.14 points: better
  raw   barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs  43.3 % -> 17.1 % (-26.3)  [175 of 404 -> 72 of 422]; margin 1.60 points: better
  raw   boxes on no barrel that come and go                                                   36 -> 25 (-11); margin 11: better
  shown barrels whose shown box goes on or off, of those ever shown                           8.1 % -> 5.5 % (-2.6)  [32 of 397 -> 23 of 421]; margin 0.85 points: better
  shown barrels whose shown box jumps over 10 %, of those shown twice in a row                15.6 % -> 8.2 % (-7.4)  [61 of 391 -> 34 of 417]; margin 2.23 points: better

  for information (cannot fail), the same frames:
      found per run (per frame, strict): mean 363.1 -> 393.2, worst run 353 -> 388; boxes not on their barrel per run, mean 17.6 -> 19.5
      of the flickering barrels, those whose box itself comes and goes (the others keep a box that passes the strict rule in some runs only): 77 -> 38
      shown: on/off changes 56 -> 29, jumps 118 -> 49; stray boxes ever shown 13 -> 14; boxes on clean empty frames, all runs together 0 -> 0
      every train frame, the not-gated conditions included: steady 297 -> 362; flickering 109 of 406 -> 52 of 414; stray boxes that come and go 36 -> 25
      by place, flickering of ever found: abp_gray 4 of 16 -> 2 of 16; campus_study 1 of 35 -> 0 of 35; home_wooddesk 49 of 100 -> 17 of 102; home_bathtile 10 of 55 -> 2 of 57; home_glass 6 of 74 -> 2 of 75; home_ottoman 22 of 42 -> 11 of 41; uc_palewood 3 of 14 -> 1 of 13; abp_white 1 of 28 -> 1 of 28; home_black 11 of 14 -> 15 of 19; home_white 2 of 28 -> 1 of 28
  barrels found in every run in the baseline and not in this run: 5 (the other way: 70)
      barrel  4A8B_both_abpgray_core_01 #2: found in 11 -> 7 of 11 runs
      barrel  4A8B_both_abpgray_edge_01 #2: found in 11 -> 5 of 11 runs
      barrel  4A8B_lampcool6_ottoman_edge_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid3_glass_edge_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid6_ottoman_core_01 #3: found in 11 -> 10 of 11 runs
  FLICKER: PASS. No measure is worse than the baseline by more than its margin.
