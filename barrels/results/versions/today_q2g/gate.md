# gate, today_q2g (pipeline.detect_frame replaced in-process)

NEVER-REGRESS CHECK
this run : 2026-11-09_hs_candidate/config.json; DetConfig defaults; git feb3e53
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
  BATHROOM  found 13.5 -> 11.5 of 15 placements (-2.0) [per frame 54 -> 46 of 60]; boxes not on their barrel 0.5 -> 0.2 (-0.2); margins 1.0 / 1.0: WORSE  [protected]
      barrel  4A8B_lampwarm6_bathtile_clutter_01 #2: found -> missed
      barrel  4A8B_lampwarm6_bathtile_clutter_01 #3: found -> missed
      barrel  4A8B_lampwarm6_bathtile_clutter_01 #4: found -> missed
      barrel  4A8B_lampwarm6_bathtile_core_01 #1: found -> missed
      barrel  4A8B_lampwarm6_bathtile_core_01 #2: found -> missed
      barrel  4A8B_lampwarm6_bathtile_core_01 #3: found -> missed
      barrel  4A8B_lampwarm6_bathtile_core_01 #4: found -> missed
      barrel  4A8B_lampwarm6_bathtile_edge_01 #2: found -> missed
      boxes   4A8B_lampwarm6_bathtile_core_01: wrong color 1 -> 0
  OTTOMAN  found 8.0 -> 8.0 of 15 placements [per frame 32 -> 32 of 60]; boxes not on their barrel 0.2 -> 0.2; margins 1.0 / 1.0: same  [protected]
  ABPGRAY  found 15.0 -> 15.0 of 16 placements [per frame 15 -> 15 of 16]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 3.0: same  [protected]
  BLACK  found 5.0 -> 7.0 of 26 placements (+2.0) [per frame 5 -> 7 of 26]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: better  [protected]
      barrel  4A8B_window_black_clutter_02 #1: missed -> found
      barrel  4A8B_window_black_far_01 #4: missed -> found
  WOODDESK  found 8.8 -> 7.2 of 21 placements (-1.6) [per frame 79 -> 65 of 189]; boxes not on their barrel 0.7 -> 0.6 (-0.1); margins 1.0 / 1.0: WORSE  [protected]
      barrel  4A8B_lampmid3_wood_cluster_01 #3: found -> missed
      barrel  4A8B_lampmid3_wood_touch_02 #1: off -> found
      barrel  4A8B_lampmid3_wood_touch_02 #2: found -> missed
      barrel  4A8B_lampmid6_wood_clutter_01 #1: found -> missed
      barrel  4A8B_lampwarm3_wood_cluster_01 #3: found -> missed
      barrel  4A8B_lampwarm3_wood_clutter_01 #1: found -> missed
      barrel  4A8B_lampwarm3_wood_touch_02 #2: off -> missed
      barrel  4A8B_lampwarm6_wood_cluster_01 #1: found -> missed
      barrel  4A8B_lampwarm6_wood_cluster_01 #3: found -> missed
      barrel  4A8B_lampwarm6_wood_clutter_01 #1: found -> missed
      barrel  4A8B_lampwarm6_wood_clutter_01 #4: found -> missed
      barrel  4A8B_lampwarm6_wood_core_01 #2: found -> missed
      barrel  4A8B_lampwarm6_wood_core_01 #4: found -> missed
      barrel  4A8B_lampwarm6_wood_occl_02 #1: off -> missed
      barrel  4A8B_lampwarm6_wood_occl_02 #2: found -> missed
      barrel  4A8B_lampwarm6_wood_occl_04 #1: off -> missed
      barrel  4A8B_lampwarm6_wood_occl_04 #2: found -> missed
      barrel  4A8B_lampwarm6_wood_touch_02 #1: found -> missed
      barrel  4A8B_lampwarm6_wood_touch_02 #2: found -> missed
      boxes   4A8B_lampwarm6_wood_cluster_01: wrong color 1 -> 0

EMPTY FRAMES (every set)
  clean empty frames with a new box: none
  boxes on empty frames with clutter, once per arrangement: 0.0 -> 1.0 (margin 3.6)
      4A8B_window_glass_occlx_16: 0 -> 1 box(es)

OTHER SETS, for information only (they cannot fail the check)
  DAVE_office_speckle  found 23.0 -> 24.0 of 34 placements (+1.0) [per frame 23 -> 24 of 34]; boxes not on their barrel 11.0 -> 11.0: better  [information only]
      barrel  DAVE_office_speckle_snap_03 #2: missed -> found

RESULT: FAIL. 2 protected set(s) worse by more than the margin (BATHROOM, WOODDESK). This change must not become the default as it is.
