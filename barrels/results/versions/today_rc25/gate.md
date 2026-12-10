# gate, today_rc25 (pipeline.detect_frame replaced in-process)

NEVER-REGRESS CHECK
this run : 2026-11-09_hs_candidate/config.json; DetConfig defaults; git 99d849e
baseline : saved 2026-12-01 from git 30ae402 (2026-11-09_hs_candidate/config.json; DetConfig defaults)
Protected sets: HOME, CAMPUS, GLASS, PALEWOOD, ABPWHITE, BATHROOM, OTTOMAN, ABPGRAY, BLACK, WOODDESK. A protected set fails when its found (strict rule, each placement once) is lower than the baseline's by
more than its margin, or its boxes that are not on their barrel are higher by more than its margin. A new box on a clean empty
frame fails in any set. Every barrel and box that changed is listed below, whether or not anything fails.
Margins (found / boxes): margins.json, made 2026-12-01 at git 30ae402.

PROTECTED SETS, baseline -> this run
  HOME  found 28.0 -> 28.0 of 29 placements [per frame 28 -> 28 of 29]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
      barrel  4A8B_window_light_cluster_01 #3: missed -> off
  CAMPUS  found 35.0 -> 35.0 of 35 placements [per frame 35 -> 35 of 35]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  GLASS  found 14.8 -> 14.8 of 15 placements [per frame 74 -> 74 of 75]; boxes not on their barrel 0.6 -> 0.6; margins 1.0 / 2.0: same  [protected]
  PALEWOOD  found 13.0 -> 13.0 of 15 placements [per frame 13 -> 13 of 15]; boxes not on their barrel 1.0 -> 1.0; margins 1.0 / 2.0: same  [protected]
  ABPWHITE  found 27.0 -> 27.0 of 32 placements [per frame 27 -> 27 of 32]; boxes not on their barrel 0.0 -> 1.0 (+1.0); margins 1.0 / 1.0: lower, within the margin  [protected]
      boxes   4A8B_window_abpwhite_occlx_17: wrong color 0 -> 1
  BATHROOM  found 13.5 -> 13.5 of 15 placements [per frame 54 -> 54 of 60]; boxes not on their barrel 0.5 -> 0.5; margins 1.0 / 1.0: same  [protected]
  OTTOMAN  found 8.0 -> 8.2 of 15 placements (+0.2) [per frame 32 -> 33 of 60]; boxes not on their barrel 0.2 -> 0.2; margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_lampmid6_ottoman_touch_01 #1: missed -> found
  ABPGRAY  found 15.0 -> 15.0 of 16 placements [per frame 15 -> 15 of 16]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 3.0: same  [protected]
  BLACK  found 5.0 -> 4.0 of 26 placements (-1.0) [per frame 5 -> 4 of 26]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: lower, within the margin  [protected]
      barrel  4A8B_window_black_occl_04 #2: found -> missed
  WOODDESK  found 8.8 -> 8.8 of 21 placements [per frame 79 -> 79 of 189]; boxes not on their barrel 0.7 -> 0.6 (-0.1); margins 1.0 / 1.0: better  [protected]
      boxes   4A8B_lampmid6_wood_cluster_01: nothing 1 -> 0

EMPTY FRAMES (every set)
  clean empty frames with a new box: none
  boxes on empty frames with clutter, once per arrangement: 0.0 -> 0.0 (margin 3.6)

OTHER SETS, for information only (they cannot fail the check)
  DAVE_office_speckle  found 23.0 -> 21.0 of 34 placements (-2.0) [per frame 23 -> 21 of 34]; boxes not on their barrel 11.0 -> 11.0: WORSE  [information only]
      barrel  DAVE_office_speckle_snap_05 #2: found -> off
      barrel  DAVE_office_speckle_snap_11 #3: found -> off

RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. Lower inside the margin: ABPWHITE, BLACK; read the lists above.
