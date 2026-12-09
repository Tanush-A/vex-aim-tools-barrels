# gate, N10S1_H0 (no verifier)

exit code 1; frames with boxes verified by the place's LOPO template: 0, by the all-places template: 0; boxes 490, removed 0

NEVER-REGRESS CHECK
this run : 2026-11-09_hs_candidate/config.json; DetConfig defaults; git b60eed1
baseline : saved 2026-12-01 from git 30ae402 (2026-11-09_hs_candidate/config.json; DetConfig defaults)
Protected sets: HOME, CAMPUS, GLASS, PALEWOOD, ABPWHITE, BATHROOM, OTTOMAN, ABPGRAY, BLACK, WOODDESK. A protected set fails when its found (strict rule, each placement once) is lower than the baseline's by
more than its margin, or its boxes that are not on their barrel are higher by more than its margin. A new box on a clean empty
frame fails in any set. Every barrel and box that changed is listed below, whether or not anything fails.
Margins (found / boxes): margins.json, made 2026-12-01 at git 30ae402.

PROTECTED SETS, baseline -> this run
  HOME  found 28.0 -> 28.0 of 29 placements [per frame 28 -> 28 of 29]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  CAMPUS  found 35.0 -> 35.0 of 35 placements [per frame 35 -> 35 of 35]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  GLASS  found 14.8 -> 15.0 of 15 placements (+0.2) [per frame 74 -> 75 of 75]; boxes not on their barrel 0.6 -> 2.8 (+2.2); margins 1.0 / 2.0: WORSE  [protected]
      barrel  4A8B_window_glass_occl_02 #1: off -> found
      boxes   4A8B_lampcool6_glass_clutter_01: nothing 0 -> 1
      boxes   4A8B_lampcool6_glass_neg_02: nothing 0 -> 1
      boxes   4A8B_lampmid3_glass_occl_02: nothing 1 -> 0
      boxes   4A8B_lampmid6_glass_neg_02: nothing 0 -> 1
      boxes   4A8B_lampmid6_glass_occl_02: nothing 0 -> 1
      boxes   4A8B_lampwarm6_glass_neg_02: nothing 0 -> 1
      boxes   4A8B_lampwarm6_glass_occl_02: nothing 0 -> 1
      boxes   4A8B_window_glass_clutter_01: nothing 0 -> 1
      boxes   4A8B_window_glass_occlx_16: nothing 0 -> 1
  PALEWOOD  found 13.0 -> 13.0 of 15 placements [per frame 13 -> 13 of 15]; boxes not on their barrel 1.0 -> 0.0 (-1.0); margins 1.0 / 2.0: better  [protected]
      boxes   4A8B_overheaddim_palewood_core_01: nothing 1 -> 0
  ABPWHITE  found 27.0 -> 27.0 of 32 placements [per frame 27 -> 27 of 32]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: same  [protected]
  BATHROOM  found 13.5 -> 14.8 of 15 placements (+1.2) [per frame 54 -> 59 of 60]; boxes not on their barrel 0.5 -> 1.0 (+0.5); margins 1.0 / 1.0: lower, within the margin  [protected]
      barrel  4A8B_lampmid3_bathtile_clutter_01 #1: found -> off
      barrel  4A8B_lampmid3_bathtile_edge_01 #1: missed -> found
      barrel  4A8B_lampmid3_bathtile_occl_02 #1: missed -> found
      barrel  4A8B_lampmid6_bathtile_edge_01 #1: missed -> found
      barrel  4A8B_lampmid6_bathtile_occl_02 #1: missed -> found
      barrel  4A8B_lampwarm6_bathtile_edge_01 #1: missed -> found
      barrel  4A8B_lampwarm6_bathtile_occl_02 #1: missed -> found
      boxes   4A8B_lampcool6_bathtile_neg_02: nothing 0 -> 1
      boxes   4A8B_lampcool6_bathtile_occl_02: nothing 0 -> 1
      boxes   4A8B_lampmid3_bathtile_core_01: second 1 -> 0
      boxes   4A8B_lampmid6_bathtile_occl_02: nothing 0 -> 1
      boxes   4A8B_lampwarm6_bathtile_core_01: wrong color 1 -> 0
      boxes   4A8B_lampwarm6_bathtile_touch_01: nothing 0 -> 1
  OTTOMAN  found 8.0 -> 10.2 of 15 placements (+2.2) [per frame 32 -> 41 of 60]; boxes not on their barrel 0.2 -> 0.5 (+0.2); margins 1.0 / 1.0: lower, within the margin  [protected]
      barrel  4A8B_lampcool6_ottoman_close_01 #1: missed -> found
      barrel  4A8B_lampcool6_ottoman_touch_01 #1: missed -> found
      barrel  4A8B_lampmid3_ottoman_close_01 #1: found -> missed
      barrel  4A8B_lampmid3_ottoman_clutter_01 #1: off -> found
      barrel  4A8B_lampmid3_ottoman_clutter_01 #3: missed -> off
      barrel  4A8B_lampmid6_ottoman_clutter_01 #2: missed -> found
      barrel  4A8B_lampmid6_ottoman_edge_01 #1: off -> found
      barrel  4A8B_lampmid6_ottoman_occl_02 #1: missed -> found
      barrel  4A8B_lampwarm6_ottoman_core_01 #2: missed -> found
      barrel  4A8B_lampwarm6_ottoman_occl_02 #1: missed -> found
      barrel  4A8B_lampwarm6_ottoman_touch_01 #1: missed -> found
      barrel  4A8B_lampwarm6_ottoman_touch_01 #2: missed -> found
      boxes   4A8B_lampmid3_ottoman_clutter_01: second 0 -> 1
      boxes   4A8B_lampmid6_ottoman_clutter_01: second 0 -> 1
      boxes   4A8B_lampwarm6_ottoman_core_01: nothing 1 -> 0
  ABPGRAY  found 15.0 -> 15.0 of 16 placements [per frame 15 -> 15 of 16]; boxes not on their barrel 0.0 -> 1.0 (+1.0); margins 1.0 / 3.0: lower, within the margin  [protected]
      barrel  4A8B_both_abpgray_clutter_01 #2: off -> found
      barrel  4A8B_both_abpgray_edge_01 #2: found -> off
      boxes   4A8B_both_abpgray_neg_02: nothing 0 -> 1
  BLACK  found 5.0 -> 21.0 of 26 placements (+16.0) [per frame 5 -> 21 of 26]; boxes not on their barrel 0.0 -> 0.0; margins 1.0 / 1.0: better  [protected]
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
      barrel  4A8B_window_black_touch_02 #2: missed -> found
  WOODDESK  found 8.8 -> 11.9 of 21 placements (+3.1) [per frame 79 -> 107 of 189]; boxes not on their barrel 0.7 -> 0.2 (-0.4); margins 1.0 / 1.0: better  [protected]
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
      barrel  4A8B_lampmid3_wood_core_01 #1: missed -> found
      barrel  4A8B_lampmid3_wood_core_01 #4: missed -> found
      barrel  4A8B_lampmid3_wood_held_01 #1: missed -> found
      barrel  4A8B_lampmid3_wood_occl_02 #1: found -> missed
      barrel  4A8B_lampmid3_wood_touch_02 #1: off -> found
      barrel  4A8B_lampmid6_wood_core_01 #1: missed -> off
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
  boxes on empty frames with clutter, once per arrangement: 0.0 -> 2.8 (margin 3.6)
      4A8B_both_abpgray_neg_02: 0 -> 1 box(es)
      4A8B_lampcool6_bathtile_neg_02: 0 -> 1 box(es)
      4A8B_lampcool6_glass_neg_02: 0 -> 1 box(es)
      4A8B_lampmid6_glass_neg_02: 0 -> 1 box(es)
      4A8B_lampwarm6_glass_neg_02: 0 -> 1 box(es)
      4A8B_window_glass_occlx_16: 0 -> 1 box(es)

OTHER SETS, for information only (they cannot fail the check)
  DAVE_office_speckle  found 23.0 -> 25.0 of 34 placements (+2.0) [per frame 23 -> 25 of 34]; boxes not on their barrel 11.0 -> 12.0 (+1.0): lower, within the margin  [information only]
      barrel  DAVE_office_speckle_snap_00 #2: off -> found
      barrel  DAVE_office_speckle_snap_04 #2: off -> found
      barrel  DAVE_office_speckle_snap_05 #2: found -> off
      barrel  DAVE_office_speckle_snap_08 #2: missed -> found
      barrel  DAVE_office_speckle_snap_11 #2: missed -> found
      barrel  DAVE_office_speckle_snap_11 #3: found -> off
      boxes   DAVE_office_speckle_snap_03: nothing 1 -> 0
      boxes   DAVE_office_speckle_snap_04: nothing 1 -> 0
      boxes   DAVE_office_speckle_snap_05: wrong color 0 -> 1, nothing 0 -> 1
      boxes   DAVE_office_speckle_snap_06: nothing 0 -> 1

RESULT: FAIL. 1 protected set(s) worse by more than the margin (GLASS). This change must not become the default as it is.
