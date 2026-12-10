# gate, today_HP (pipeline.detect_frame replaced in-process; the flicker clause from this version's flicker run; photo noise cal)

NEVER-REGRESS CHECK
this run : 2026-11-09_hs_candidate/config.json; DetConfig defaults; git 7c76c8d
baseline : saved 2026-12-01 from git 30ae402 (2026-11-09_hs_candidate/config.json; DetConfig defaults)
Protected sets: HOME, CAMPUS, GLASS, PALEWOOD, ABPWHITE, BATHROOM, OTTOMAN, ABPGRAY, BLACK, WOODDESK. A protected set fails when its found (strict rule, each placement once) is lower than the baseline's by
more than its margin, or its boxes that are not on their barrel are higher by more than its margin. A new box on a clean empty
frame fails in any set. Every barrel and box that changed is listed below, whether or not anything fails.
Margins (found / boxes): margins.json, made 2026-12-09 at git fddb412.

PROTECTED SETS, baseline -> this run
  HOME  found 28.0 -> 28.0 of 29 placements [per frame 28 -> 28 of 29]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 2.0: same  [protected]
  CAMPUS  found 35.0 -> 35.0 of 35 placements [per frame 35 -> 35 of 35]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  GLASS  found 14.8 -> 14.8 of 15 placements [per frame 74 -> 74 of 75]; boxes not on their barrel 0.6 -> 1.4 (+0.8); margins 1.0 / 1.6: lower, within the margin  [protected]
      boxes   4A8B_lampmid6_glass_neg_02: nothing 0 -> 1
      boxes   4A8B_lampmid6_glass_occl_02: nothing 0 -> 1
      boxes   4A8B_lampwarm6_glass_neg_02: nothing 0 -> 1
      boxes   4A8B_lampwarm6_glass_occl_02: nothing 0 -> 1
  PALEWOOD  found 13.0 -> 13.0 of 15 placements [per frame 13 -> 13 of 15]; boxes not on their barrel 1.0 -> 1.0; margins 1.0 / 4.0: same  [protected]
  ABPWHITE  found 27.0 -> 27.0 of 32 placements [per frame 27 -> 27 of 32]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  BATHROOM  found 13.5 -> 14.8 of 15 placements (+1.2) [per frame 54 -> 59 of 60]; boxes not on their barrel 0.5 -> 0.5; margins 1.0 / 1.5: better  [protected]
      barrel  4A8B_lampmid3_bathtile_edge_01 #1: missed -> found
      barrel  4A8B_lampmid3_bathtile_occl_02 #1: missed -> found
      barrel  4A8B_lampmid6_bathtile_edge_01 #1: missed -> found
      barrel  4A8B_lampmid6_bathtile_occl_02 #1: missed -> off
      barrel  4A8B_lampwarm6_bathtile_edge_01 #1: missed -> found
      barrel  4A8B_lampwarm6_bathtile_occl_02 #1: missed -> found
  OTTOMAN  found 8.0 -> 9.5 of 15 placements (+1.5) [per frame 32 -> 38 of 60]; boxes not on their barrel 0.2 -> 0.2; margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_lampmid3_ottoman_clutter_01 #3: missed -> found
      barrel  4A8B_lampmid6_ottoman_clutter_01 #2: missed -> found
      barrel  4A8B_lampmid6_ottoman_occl_02 #1: missed -> found
      barrel  4A8B_lampwarm6_ottoman_occl_02 #1: missed -> found
      barrel  4A8B_lampwarm6_ottoman_touch_01 #1: missed -> found
      barrel  4A8B_lampwarm6_ottoman_touch_01 #2: missed -> found
  ABPGRAY  found 15.0 -> 15.0 of 16 placements [per frame 15 -> 15 of 16]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 3.0: same  [protected]
  BLACK  found 5.0 -> 7.0 of 26 placements (+2.0) [per frame 5 -> 7 of 26]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_window_black_cluster_01 #3: missed -> found
      barrel  4A8B_window_black_held_01 #1: missed -> found
  WOODDESK  found 8.8 -> 9.1 of 21 placements (+0.3) [per frame 79 -> 82 of 189]; boxes not on their barrel 0.7 -> 0.7; margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_lampcool3_wood_core_01 #1: missed -> found
      barrel  4A8B_lampmid3_wood_core_01 #1: missed -> found
      barrel  4A8B_lampmid6_wood_core_01 #1: missed -> off
      barrel  4A8B_lampwarm3_wood_core_01 #1: missed -> found

EMPTY FRAMES (every set)
  clean empty frames with a new box: none
  boxes on empty frames with clutter, once per arrangement: 0.0 -> 0.4 (margin 3.6)
      4A8B_lampmid6_glass_neg_02: 0 -> 1 box(es)
      4A8B_lampwarm6_glass_neg_02: 0 -> 1 box(es)

OTHER SETS, for information only (they cannot fail the check)
  unchanged: 1 set(s) (DAVE_office_speckle)

FLICKER ON STILL FRAMES: from this version's own flicker run, at the end of this file.

RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, boxes on empty frames with clutter; read the lists above.

FLICKER ON STILL FRAMES, baseline -> this run
this run : version today_HP; git 7c76c8d; 261 frames x 11 runs; 138 s
baseline : saved 2026-12-09 from git fddb412 (2026-11-09_hs_candidate/config.json; DetConfig defaults)
Each train frame is played as 11 frames: the photo, then the photo re-shot with camera-like noise (seeds 1..10). The scene
never changes, so every difference between the runs is flicker. raw = the detector's own boxes in all runs; shown = what the live
tracker (3 of the last 4 frames) shows from run 4 on. A measure fails when it is worse than the baseline by more than its margin.
Margins: flicker_margins.json, made 2026-12-09 at git fddb412. Decides on 231 frames; not gated: lampcool1_wood, lampmid1_wood, lampwarm1_wood (30 frames, counted only in the
"every train frame" line below).

  raw   barrels found in every run (steady)                                                   297 -> 308 (+11); margin 6: better
  raw   barrels that flicker (found in some runs, not all), of those ever found               26.8 % -> 26.5 % (-0.4)  [109 of 406 -> 111 of 419]; margin 1.14 points: better
  raw   barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs  43.3 % -> 45.8 % (+2.4)  [175 of 404 -> 194 of 424]; margin 1.60 points: WORSE
  raw   boxes on no barrel that come and go                                                   36 -> 50 (+14); margin 11: WORSE
  shown barrels whose shown box goes on or off, of those ever shown                           8.1 % -> 8.4 % (+0.4)  [32 of 397 -> 35 of 415]; margin 0.85 points: worse, within the margin
  shown barrels whose shown box jumps over 10 %, of those shown twice in a row                15.6 % -> 17.4 % (+1.8)  [61 of 391 -> 71 of 409]; margin 2.23 points: worse, within the margin

  for information (cannot fail), the same frames:
      found per run (per frame, strict): mean 363.1 -> 377.8, worst run 353 -> 367; boxes not on their barrel per run, mean 17.6 -> 20.9
      of the flickering barrels, those whose box itself comes and goes (the others keep a box that passes the strict rule in some runs only): 77 -> 77
      shown: on/off changes 56 -> 60, jumps 118 -> 132; stray boxes ever shown 13 -> 16; boxes on clean empty frames, all runs together 0 -> 0
      every train frame, the not-gated conditions included: steady 297 -> 308; flickering 109 of 406 -> 111 of 419; stray boxes that come and go 36 -> 53
      by place, flickering of ever found: abp_gray 4 of 16 -> 4 of 16; campus_study 1 of 35 -> 1 of 35; home_wooddesk 49 of 100 -> 52 of 103; home_bathtile 10 of 55 -> 11 of 60; home_glass 6 of 74 -> 6 of 74; home_ottoman 22 of 42 -> 17 of 44; uc_palewood 3 of 14 -> 4 of 15; abp_white 1 of 28 -> 1 of 28; home_black 11 of 14 -> 13 of 16; home_white 2 of 28 -> 2 of 28
  barrels found in every run in the baseline and not in this run: 0 (the other way: 11)
  FLICKER: FAIL. Flicker on still frames worse by more than its margin (edge moves, stray boxes that come and go).
