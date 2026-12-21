# gate, With-correction+gentler-still-camera (pipeline.detect_frame replaced in-process; the flicker clause from this version's flicker run; photo noise cal)

NEVER-REGRESS CHECK
this run : 2026-11-09_hs_candidate/config.json; DetConfig defaults; git 7839cfe9
baseline : saved 2026-12-01 from git 30ae402 (2026-11-09_hs_candidate/config.json; DetConfig defaults)
Protected sets: HOME, CAMPUS, GLASS, PALEWOOD, ABPWHITE, BATHROOM, OTTOMAN, ABPGRAY, BLACK, WOODDESK. A protected set fails when its found (strict rule, each placement once) is lower than the baseline's by
more than its margin, or its boxes that are not on their barrel are higher by more than its margin. A new box on a clean empty
frame fails in any set. Every barrel and box that changed is listed below, whether or not anything fails.
Margins (found / boxes): margins.json, made 2026-12-09 at git fddb412.

PROTECTED SETS, baseline -> this run
  HOME  found 28.0 -> 28.0 of 29 placements [per frame 28 -> 28 of 29]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 2.0: same  [protected]
  CAMPUS  found 35.0 -> 35.0 of 35 placements [per frame 35 -> 35 of 35]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  GLASS  found 14.8 -> 15.0 of 15 placements (+0.2) [per frame 74 -> 75 of 75]; boxes not on their barrel 0.6 -> 1.0 (+0.4); margins 1.0 / 1.6: lower, within the margin  [protected]
      barrel  4A8B_window_glass_occl_02 #1: off -> found
      boxes   4A8B_lampcool6_glass_clutter_01: nothing 0 -> 1
      boxes   4A8B_lampcool6_glass_neg_02: nothing 0 -> 1
      boxes   4A8B_lampmid3_glass_occl_02: nothing 1 -> 0
      boxes   4A8B_window_glass_clutter_01: nothing 0 -> 1
  PALEWOOD  found 13.0 -> 13.0 of 15 placements [per frame 13 -> 13 of 15]; boxes not on their barrel 1.0 -> 0.0 (-1.0); margins 1.0 / 4.0: better  [protected]
      boxes   4A8B_overheaddim_palewood_core_01: nothing 1 -> 0
  ABPWHITE  found 27.0 -> 27.0 of 32 placements [per frame 27 -> 27 of 32]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  BATHROOM  found 13.5 -> 14.2 of 15 placements (+0.8) [per frame 54 -> 57 of 60]; boxes not on their barrel 0.5 -> 1.0 (+0.5); margins 1.0 / 1.5: lower, within the margin  [protected]
      barrel  4A8B_lampmid3_bathtile_clutter_01 #1: found -> off
      barrel  4A8B_lampmid3_bathtile_edge_01 #1: missed -> found
      barrel  4A8B_lampmid6_bathtile_edge_01 #1: missed -> found
      barrel  4A8B_lampmid6_bathtile_occl_02 #1: missed -> found
      barrel  4A8B_lampwarm6_bathtile_edge_01 #1: missed -> found
      boxes   4A8B_lampcool6_bathtile_neg_02: nothing 0 -> 1
      boxes   4A8B_lampcool6_bathtile_occl_02: nothing 0 -> 1
      boxes   4A8B_lampmid3_bathtile_core_01: second 1 -> 0
      boxes   4A8B_lampmid6_bathtile_occl_02: nothing 0 -> 1
      boxes   4A8B_lampwarm6_bathtile_core_01: wrong color 1 -> 0
      boxes   4A8B_lampwarm6_bathtile_touch_01: nothing 0 -> 1
  OTTOMAN  found 8.0 -> 11.2 of 15 placements (+3.2) [per frame 32 -> 45 of 60]; boxes not on their barrel 0.2 -> 0.5 (+0.2); margins 1.0 / 1.0: lower, within the margin  [protected]
      barrel  4A8B_lampcool6_ottoman_close_01 #1: missed -> found
      barrel  4A8B_lampcool6_ottoman_occl_02 #1: missed -> found
      barrel  4A8B_lampcool6_ottoman_touch_01 #1: missed -> found
      barrel  4A8B_lampmid3_ottoman_clutter_01 #1: off -> found
      barrel  4A8B_lampmid3_ottoman_clutter_01 #3: missed -> off
      barrel  4A8B_lampmid6_ottoman_close_01 #1: missed -> found
      barrel  4A8B_lampmid6_ottoman_clutter_01 #2: missed -> found
      barrel  4A8B_lampmid6_ottoman_edge_01 #1: off -> found
      barrel  4A8B_lampmid6_ottoman_occl_02 #1: missed -> found
      barrel  4A8B_lampmid6_ottoman_touch_01 #1: missed -> found
      barrel  4A8B_lampwarm6_ottoman_close_01 #1: missed -> found
      barrel  4A8B_lampwarm6_ottoman_core_01 #2: missed -> found
      barrel  4A8B_lampwarm6_ottoman_occl_02 #1: missed -> found
      barrel  4A8B_lampwarm6_ottoman_touch_01 #2: missed -> found
      boxes   4A8B_lampmid3_ottoman_clutter_01: second 0 -> 1
      boxes   4A8B_lampmid6_ottoman_clutter_01: second 0 -> 1
      boxes   4A8B_lampwarm6_ottoman_core_01: nothing 1 -> 0
  ABPGRAY  found 15.0 -> 15.0 of 16 placements [per frame 15 -> 15 of 16]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 3.0: same  [protected]
      barrel  4A8B_both_abpgray_clutter_01 #2: off -> found
      barrel  4A8B_both_abpgray_edge_01 #2: found -> off
  BLACK  found 5.0 -> 22.0 of 26 placements (+17.0) [per frame 5 -> 22 of 26]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_window_black_close_02 #1: missed -> found
      barrel  4A8B_window_black_close_02 #2: missed -> found
      barrel  4A8B_window_black_cluster_01 #1: missed -> found
      barrel  4A8B_window_black_cluster_01 #2: missed -> found
      barrel  4A8B_window_black_cluster_01 #3: missed -> found
      barrel  4A8B_window_black_cluster_01 #4: missed -> found
      barrel  4A8B_window_black_clutter_02 #1: missed -> found
      barrel  4A8B_window_black_clutter_02 #4: off -> found
      barrel  4A8B_window_black_far_01 #1: missed -> found
      barrel  4A8B_window_black_far_01 #2: missed -> found
      barrel  4A8B_window_black_far_01 #3: off -> found
      barrel  4A8B_window_black_far_01 #4: missed -> found
      barrel  4A8B_window_black_held_01 #2: missed -> found
      barrel  4A8B_window_black_occl_02 #1: missed -> found
      barrel  4A8B_window_black_occl_02 #2: missed -> off
      barrel  4A8B_window_black_occl_03 #1: missed -> off
      barrel  4A8B_window_black_occl_03 #2: missed -> found
      barrel  4A8B_window_black_occl_04 #1: missed -> found
      barrel  4A8B_window_black_touch_02 #2: missed -> found
  WOODDESK  found 8.8 -> 12.1 of 21 placements (+3.3) [per frame 79 -> 109 of 189]; boxes not on their barrel 0.7 -> 0.2 (-0.4); margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_lampcool1_wood_close_01 #1: missed -> found
      barrel  4A8B_lampcool3_wood_clutter_01 #3: missed -> found
      barrel  4A8B_lampcool3_wood_core_01 #1: missed -> found
      barrel  4A8B_lampcool3_wood_core_01 #4: found -> off
      barrel  4A8B_lampcool3_wood_held_01 #1: missed -> found
      barrel  4A8B_lampcool3_wood_occl_01 #1: missed -> found
      barrel  4A8B_lampcool3_wood_occl_02 #1: missed -> found
      barrel  4A8B_lampcool3_wood_occl_04 #1: found -> missed
      barrel  4A8B_lampcool3_wood_occl_04 #2: missed -> found
      barrel  4A8B_lampcool6_wood_cluster_01 #3: missed -> found
      barrel  4A8B_lampcool6_wood_clutter_01 #2: missed -> found
      barrel  4A8B_lampcool6_wood_held_01 #1: missed -> found
      barrel  4A8B_lampcool6_wood_occl_01 #1: missed -> found
      barrel  4A8B_lampcool6_wood_occl_02 #2: missed -> found
      barrel  4A8B_lampcool6_wood_occl_04 #1: off -> missed
      barrel  4A8B_lampcool6_wood_occl_04 #2: missed -> found
      barrel  4A8B_lampcool6_wood_touch_02 #1: missed -> found
      barrel  4A8B_lampcool6_wood_touch_02 #2: off -> found
      barrel  4A8B_lampmid3_wood_clutter_01 #2: missed -> found
      barrel  4A8B_lampmid3_wood_clutter_01 #3: missed -> found
      barrel  4A8B_lampmid3_wood_clutter_01 #4: missed -> found
      barrel  4A8B_lampmid3_wood_core_01 #1: missed -> found
      barrel  4A8B_lampmid3_wood_core_01 #4: missed -> found
      barrel  4A8B_lampmid3_wood_held_01 #1: missed -> found
      barrel  4A8B_lampmid3_wood_occl_02 #1: found -> missed
      barrel  4A8B_lampmid3_wood_touch_02 #1: off -> found
      barrel  4A8B_lampmid6_wood_held_01 #1: missed -> found
      barrel  4A8B_lampmid6_wood_occl_01 #1: missed -> found
      barrel  4A8B_lampmid6_wood_touch_02 #1: off -> found
      barrel  4A8B_lampwarm3_wood_clutter_01 #3: missed -> found
      barrel  4A8B_lampwarm3_wood_clutter_01 #4: missed -> found
      barrel  4A8B_lampwarm3_wood_core_01 #1: missed -> off
      barrel  4A8B_lampwarm3_wood_held_01 #1: missed -> found
      barrel  4A8B_lampwarm3_wood_touch_02 #2: off -> found
      barrel  4A8B_lampwarm6_wood_close_01 #1: missed -> found
      barrel  4A8B_lampwarm6_wood_cluster_01 #4: off -> missed
      barrel  4A8B_lampwarm6_wood_clutter_01 #2: missed -> found
      barrel  4A8B_lampwarm6_wood_held_01 #1: missed -> found
      barrel  4A8B_lampwarm6_wood_occl_02 #1: off -> found
      barrel  4A8B_lampwarm6_wood_occl_04 #1: off -> missed
      boxes   4A8B_lampcool6_wood_cluster_01: wrong color 1 -> 0
      boxes   4A8B_lampcool6_wood_occl_02: wrong color 1 -> 0
      boxes   4A8B_lampmid3_wood_close_01: wrong color 1 -> 0
      boxes   4A8B_lampmid6_wood_cluster_01: nothing 1 -> 0
      boxes   4A8B_lampwarm6_wood_close_01: wrong color 1 -> 0
      boxes   4A8B_lampwarm6_wood_cluster_01: wrong color 1 -> 0
      boxes   4A8B_lampwarm6_wood_clutter_01: nothing 0 -> 1
      boxes   4A8B_lampwarm6_wood_occl_01: wrong color 0 -> 1

EMPTY FRAMES (every set)
  clean empty frames with a new box: none
  boxes on empty frames with clutter, once per arrangement: 0.0 -> 0.5 (margin 3.6)
      4A8B_lampcool6_bathtile_neg_02: 0 -> 1 box(es)
      4A8B_lampcool6_glass_neg_02: 0 -> 1 box(es)

OTHER SETS, for information only (they cannot fail the check)
  DAVE_office_speckle  found 23.0 -> 26.0 of 34 placements (+3.0) [per frame 23 -> 26 of 34]; boxes not on their barrel 11.0 -> 12.0 (+1.0): lower, within the margin  [information only]
      barrel  DAVE_office_speckle_snap_00 #2: off -> found
      barrel  DAVE_office_speckle_snap_04 #2: off -> found
      barrel  DAVE_office_speckle_snap_05 #2: found -> off
      barrel  DAVE_office_speckle_snap_06 #2: missed -> found
      barrel  DAVE_office_speckle_snap_08 #2: missed -> found
      barrel  DAVE_office_speckle_snap_11 #2: missed -> found
      barrel  DAVE_office_speckle_snap_11 #3: found -> off
      boxes   DAVE_office_speckle_snap_03: nothing 1 -> 0
      boxes   DAVE_office_speckle_snap_04: nothing 1 -> 0
      boxes   DAVE_office_speckle_snap_05: wrong color 0 -> 1, nothing 0 -> 1
      boxes   DAVE_office_speckle_snap_06: nothing 0 -> 1

FLICKER ON STILL FRAMES: from this version's own flicker run, at the end of this file.

RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, OTTOMAN, boxes on empty frames with clutter; read the lists above.

FLICKER ON STILL FRAMES, baseline -> this run
this run : version With-correction+gentler-still-camera; git 7839cfe9; 261 frames x 11 runs; 1798 s
baseline : saved 2026-12-09 from git fddb412 (2026-11-09_hs_candidate/config.json; DetConfig defaults)
Each train frame is played as 11 frames: the photo, then the photo re-shot with camera-like noise (seeds 1..10). The scene
never changes, so every difference between the runs is flicker. raw = the detector's own boxes in all runs; shown = what the live
tracker (3 of the last 4 frames) shows from run 4 on. A measure fails when it is worse than the baseline by more than its margin.
Margins: flicker_margins.json, made 2026-12-09 at git fddb412. Decides on 231 frames; not gated: lampcool1_wood, lampmid1_wood, lampwarm1_wood (30 frames, counted only in the
"every train frame" line below).

  raw   barrels found in every run (steady)                                                   297 -> 383 (+86); margin 6: better
  raw   barrels that flicker (found in some runs, not all), of those ever found               26.8 % -> 13.3 % (-13.5)  [109 of 406 -> 59 of 442]; margin 1.14 points: better
  raw   barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs  43.3 % -> 23.5 % (-19.8)  [175 of 404 -> 104 of 443]; margin 1.60 points: better
  raw   boxes on no barrel that come and go                                                   36 -> 35 (-1); margin 11: better
  shown barrels whose shown box goes on or off, of those ever shown                           8.1 % -> 3.2 % (-4.9)  [32 of 397 -> 14 of 442]; margin 0.85 points: better
  shown barrels whose shown box jumps over 10 %, of those shown twice in a row                15.6 % -> 9.5 % (-6.1)  [61 of 391 -> 42 of 441]; margin 2.23 points: better

  for information (cannot fail), the same frames:
      found per run (per frame, strict): mean 363.1 -> 420.9, worst run 353 -> 417; boxes not on their barrel per run, mean 17.6 -> 18.0
      of the flickering barrels, those whose box itself comes and goes (the others keep a box that passes the strict rule in some runs only): 77 -> 36
      shown: on/off changes 56 -> 17, jumps 118 -> 64; stray boxes ever shown 13 -> 20; boxes on clean empty frames, all runs together 0 -> 0
      every train frame, the not-gated conditions included: steady 297 -> 384; flickering 109 of 406 -> 62 of 446; stray boxes that come and go 36 -> 36
      by place, flickering of ever found: abp_gray 4 of 16 -> 2 of 16; campus_study 1 of 35 -> 0 of 35; home_wooddesk 49 of 100 -> 24 of 114; home_bathtile 10 of 55 -> 3 of 59; home_glass 6 of 74 -> 2 of 75; home_ottoman 22 of 42 -> 13 of 49; uc_palewood 3 of 14 -> 0 of 13; abp_white 1 of 28 -> 1 of 28; home_black 11 of 14 -> 14 of 25; home_white 2 of 28 -> 0 of 28
  barrels found in every run in the baseline and not in this run: 16 (the other way: 102)
      barrel  4A8B_both_abpgray_core_01 #2: found in 11 -> 6 of 11 runs
      barrel  4A8B_both_abpgray_edge_01 #2: found in 11 -> 6 of 11 runs
      barrel  4A8B_lampcool3_wood_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampcool3_wood_core_01 #4: found in 11 -> 3 of 11 runs
      barrel  4A8B_lampcool3_wood_occl_02 #2: found in 11 -> 9 of 11 runs
      barrel  4A8B_lampcool6_wood_occl_02 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid3_bathtile_clutter_01 #1: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid3_bathtile_clutter_01 #4: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid3_glass_edge_01 #1: found in 11 -> 8 of 11 runs
      barrel  4A8B_lampmid3_wood_clutter_01 #1: found in 11 -> 9 of 11 runs
      barrel  4A8B_lampmid3_wood_occl_02 #2: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampmid6_ottoman_touch_01 #3: found in 11 -> 10 of 11 runs
      barrel  4A8B_lampwarm3_wood_clutter_01 #1: found in 11 -> 8 of 11 runs
      barrel  4A8B_lampwarm6_wood_cluster_01 #1: found in 11 -> 8 of 11 runs
      barrel  4A8B_lampwarm6_wood_cluster_01 #2: found in 11 -> 8 of 11 runs
      barrel  4A8B_lampwarm6_wood_core_01 #2: found in 11 -> 10 of 11 runs
  FLICKER: PASS. No measure is worse than the baseline by more than its margin.
