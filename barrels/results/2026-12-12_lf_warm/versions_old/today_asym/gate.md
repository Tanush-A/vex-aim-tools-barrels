# gate, today_asym (pipeline.detect_frame replaced in-process; the flicker clause from this version's flicker run; photo noise old)

NEVER-REGRESS CHECK
this run : 2026-11-09_hs_candidate/config.json; DetConfig defaults; git e79ec6f6
baseline : saved 2026-12-01 from git 30ae402 (2026-11-09_hs_candidate/config.json; DetConfig defaults)
Protected sets: HOME, CAMPUS, GLASS, PALEWOOD, ABPWHITE, BATHROOM, OTTOMAN, ABPGRAY, BLACK, WOODDESK. A protected set fails when its found (strict rule, each placement once) is lower than the baseline's by
more than its margin, or its boxes that are not on their barrel are higher by more than its margin. A new box on a clean empty
frame fails in any set. Every barrel and box that changed is listed below, whether or not anything fails.
Margins (found / boxes): margins.json, made 2026-12-01 at git 30ae402.

PROTECTED SETS, baseline -> this run
  HOME  found 28.0 -> 28.0 of 29 placements [per frame 28 -> 28 of 29]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  CAMPUS  found 35.0 -> 35.0 of 35 placements [per frame 35 -> 35 of 35]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  GLASS  found 14.8 -> 14.8 of 15 placements [per frame 74 -> 74 of 75]; boxes not on their barrel 0.6 -> 1.6 (+1.0); margins 1.0 / 2.0: lower, within the margin  [protected]
      boxes   4A8B_window_glass_occlx_16: nothing 0 -> 1
  PALEWOOD  found 13.0 -> 13.0 of 15 placements [per frame 13 -> 13 of 15]; boxes not on their barrel 1.0 -> 1.0; margins 1.0 / 2.0: same  [protected]
  ABPWHITE  found 27.0 -> 27.0 of 32 placements [per frame 27 -> 27 of 32]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  BATHROOM  found 13.5 -> 13.8 of 15 placements (+0.2) [per frame 54 -> 55 of 60]; boxes not on their barrel 0.5 -> 0.5; margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_lampmid6_bathtile_edge_01 #1: missed -> found
  OTTOMAN  found 8.0 -> 8.5 of 15 placements (+0.5) [per frame 32 -> 34 of 60]; boxes not on their barrel 0.2 -> 0.2; margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_lampcool6_ottoman_occl_02 #1: missed -> found
      barrel  4A8B_lampwarm6_ottoman_touch_01 #2: missed -> found
  ABPGRAY  found 15.0 -> 15.0 of 16 placements [per frame 15 -> 15 of 16]; boxes not on their barrel 0.0 -> 1.0 (+1.0); margins 1.0 / 3.0: lower, within the margin  [protected]
      boxes   4A8B_both_abpgray_neg_02: nothing 0 -> 1
  BLACK  found 5.0 -> 5.0 of 26 placements [per frame 5 -> 5 of 26]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  WOODDESK  found 8.8 -> 9.4 of 21 placements (+0.7) [per frame 79 -> 85 of 189]; boxes not on their barrel 0.7 -> 0.7; margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_lampcool3_wood_clutter_01 #3: missed -> found
      barrel  4A8B_lampmid3_wood_clutter_01 #2: missed -> found
      barrel  4A8B_lampmid3_wood_clutter_01 #3: missed -> found
      barrel  4A8B_lampmid3_wood_clutter_01 #4: missed -> found
      barrel  4A8B_lampmid3_wood_core_01 #4: missed -> found
      barrel  4A8B_lampmid6_wood_core_01 #1: missed -> off
      barrel  4A8B_lampwarm3_wood_clutter_01 #3: missed -> found

EMPTY FRAMES (every set)
  clean empty frames with a new box: none
  boxes on empty frames with clutter, once per arrangement: 0.0 -> 2.0 (margin 3.6)
      4A8B_both_abpgray_neg_02: 0 -> 1 box(es)
      4A8B_window_glass_occlx_16: 0 -> 1 box(es)

OTHER SETS, for information only (they cannot fail the check)
  DAVE_office_speckle  found 23.0 -> 23.0 of 34 placements [per frame 23 -> 23 of 34]; boxes not on their barrel 11.0 -> 13.0 (+2.0): WORSE  [information only]
      boxes   DAVE_office_speckle_snap_02: nothing 0 -> 1
      boxes   DAVE_office_speckle_snap_06: nothing 0 -> 1

FLICKER ON STILL FRAMES: from this version's own flicker run, at the end of this file.

RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, ABPGRAY, boxes on empty frames with clutter; read the lists above.

FLICKER ON STILL FRAMES, baseline -> this run
this run : version today_asym; git e79ec6f6; 261 frames x 11 runs; 2315 s
baseline : saved 2026-12-09 from git 7266170 (2026-11-09_hs_candidate/config.json; DetConfig defaults)
Each train frame is played as 11 frames: the photo, then the photo re-shot with camera-like noise (seeds 1..10). The scene
never changes, so every difference between the runs is flicker. raw = the detector's own boxes in all runs; shown = what the live
tracker (3 of the last 4 frames) shows from run 4 on. A measure fails when it is worse than the baseline by more than its margin.
Margins: flicker_margins.json, made 2026-12-09 at git 07c61a3. Decides on 231 frames; not gated: lampcool1_wood, lampmid1_wood, lampwarm1_wood (30 frames, counted only in the
"every train frame" line below).

  raw   barrels found in every run (steady)                                                   331 -> 340 (+9); margin 6: better
  raw   barrels that flicker (found in some runs, not all), of those ever found               15.3 % -> 14.8 % (-0.6)  [60 of 391 -> 59 of 399]; margin 2.59 points: better
  raw   barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs  26.8 % -> 27.2 % (+0.4)  [107 of 399 -> 111 of 408]; margin 2.25 points: worse, within the margin
  raw   boxes on no barrel that come and go                                                   22 -> 27 (+5); margin 6: worse, within the margin
  shown barrels whose shown box goes on or off, of those ever shown                           2.8 % -> 2.3 % (-0.6)  [11 of 390 -> 9 of 398]; margin 2.25 points: better
  shown barrels whose shown box jumps over 10 %, of those shown twice in a row                11.6 % -> 11.6 %  [45 of 388 -> 46 of 396]; margin 0.26 points: worse, within the margin

  for information (cannot fail), the same frames:
      found per run (per frame, strict): mean 367.9 -> 376.0, worst run 362 -> 371; boxes not on their barrel per run, mean 16.7 -> 19.4
      of the flickering barrels, those whose box itself comes and goes (the others keep a box that passes the strict rule in some runs only): 34 -> 34
      shown: on/off changes 17 -> 14, jumps 89 -> 90; stray boxes ever shown 14 -> 16; boxes on clean empty frames, all runs together 0 -> 0
      every train frame, the not-gated conditions included: steady 331 -> 340; flickering 60 of 391 -> 59 of 399; stray boxes that come and go 22 -> 27
      by place, flickering of ever found: abp_gray 1 of 15 -> 1 of 15; campus_study 1 of 35 -> 1 of 35; home_wooddesk 30 of 93 -> 28 of 97; home_bathtile 5 of 54 -> 5 of 55; home_glass 2 of 74 -> 2 of 74; home_ottoman 8 of 37 -> 9 of 40; uc_palewood 1 of 13 -> 1 of 13; abp_white 1 of 28 -> 1 of 28; home_black 10 of 14 -> 10 of 14; home_white 1 of 28 -> 1 of 28
  barrels found in every run in the baseline and not in this run: 0 (the other way: 9)
  FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: edge moves, stray boxes that come and go, shown jumps.
