# M1a: wider colors only far from the table's own colors, the judged step (clean train photos; stage 1 only)

Made by `experiments/2026-12-20_m1a_table_far/heldout.py` from the clean boxes `check.py --clean` stored. Plan: `PREREG.md`, committed before any of these runs.
Two counts: **the judge's** (all 261 train frames, found of 219, brightness 1 averaged in) and **in scope** (231 frames, brightness 1 out: what the entry rule reads).
Gained and lost are barrels per frame, in scope. Held-out = T fitted without the frame's place (T 2 on the glass table, 6 on the wood desk, 4 elsewhere).

| version | role | found, the judge's | found, in scope | against its base, in scope | gained / lost | boxes off a barrel | clean-empty | cluttered-empty | entry rule |
|---|---|---|---|---|---|---|---|---|---|
| **No-correction** | base | 187.00 | 192.50 | | | 3.80 | 0 | 0.00 | |
| `No-correction+table-far-colors-in-patches (held-out)` | reference (stopped by stop 1), held-out | 186.31 (-0.69) | 191.58 | -0.92 | 4 / 9 | 3.80 -> 3.55 | 0 | 0.00 -> 0.00 | fail: found -0.92 (needs +0.5); gained 4 is under three times lost 9 |
| `No-correction+table-far-colors-in-patches` | the same, in-sample (T 4 everywhere) | 186.53 (-0.47) | 191.92 | -0.58 | 4 / 7 | 3.80 -> 3.38 | 0 | 0.00 -> 0.00 | fail: found -0.58 (needs +0.5); gained 4 is under three times lost 7 |
| `No-correction+wider-colors-in-patches` | reference: the same patches, no table test | 186.86 (-0.14) | 192.42 | -0.08 | 9 / 9 | 3.80 -> 3.58 | 0 | 0.00 -> 0.00 | fail: found -0.08 (needs +0.5); gained 9 is under three times lost 9 |
| `No-correction+table-far-colors` | reference: the stopped per-pixel rule | 182.66 (-4.34) | 187.72 | -4.78 | 9 / 22 | 3.80 -> 14.08 | 0 | 0.00 -> 2.80 | fail: found -4.78 (needs +0.5); gained 9 is under three times lost 22; boxes off a barrel 3.8 -> 14.08 (limit +0.5); cluttered-empty boxes 0.0 -> 2.8 |
| **With-correction** | base | 192.61 | 198.50 | | | 2.83 | 0 | 0.45 | |
| `With-correction+table-far-colors-in-patches (held-out)` | candidate, HELD-OUT (what counts) | 192.61 (+0.00) | 198.50 | +0.00 | 2 / 2 | 2.83 -> 2.83 | 0 | 0.45 -> 0.45 | fail: found +0.00 (needs +0.5); gained 2 is under three times lost 2 |
| `With-correction+table-far-colors-in-patches` | the same, in-sample (T 4 everywhere) | 192.61 (+0.00) | 198.50 | +0.00 | 3 / 3 | 2.83 -> 2.83 | 0 | 0.45 -> 0.45 | fail: found +0.00 (needs +0.5); gained 3 is under three times lost 3 |
| `With-correction+wider-colors-in-patches` | reference: the same patches, no table test | 191.61 (-1.00) | 197.50 | -1.00 | 1 / 2 | 2.83 -> 2.83 | 0 | 0.45 -> 0.45 | fail: found -1.00 (needs +0.5); gained 1 is under three times lost 2 |
| `With-correction+table-far-colors` | reference: the stopped per-pixel rule | 189.53 (-3.08) | 195.03 | -3.47 | 15 / 16 | 2.83 -> 29.85 | 0 | 0.45 -> 5.22 | fail: found -3.47 (needs +0.5); gained 15 is under three times lost 16; boxes off a barrel 2.83 -> 29.85 (limit +0.5); cluttered-empty boxes 0.45 -> 5.22 |

## Against Current (the default base `today`)

| version | judge's verdict | found, the judge's | found, in scope | gained / lost (in scope) | boxes off a barrel (in scope) | clean-empty |
|---|---|---|---|---|---|---|
| **Current** | | 168.08 | 172.47 | | 3.35 | 0 |
| `No-correction` | PASS | 187.00 (+18.92) | 192.50 | 49 / 1 | 3.35 -> 3.80 | 0 |
| `No-correction+table-far-colors-in-patches` | PASS | 186.53 (+18.45) | 191.92 | 49 / 4 | 3.35 -> 3.38 | 0 |
| `With-correction` | PASS | 192.61 (+24.53) | 198.50 | 68 / 5 | 3.35 -> 2.83 | 0 |
| `With-correction+table-far-colors-in-patches` | PASS | 192.61 (+24.53) | 198.50 | 66 / 3 | 3.35 -> 2.83 | 0 |

## Each version against its base, frame by frame

### `No-correction+table-far-colors-in-patches (held-out)` against No-correction

Role: reference (stopped by stop 1), held-out. Judge's verdict on the counts (standard margins): NO CLEAR DIFFERENCE.

- gained (4): 4A8B_lampcool6_wood_clutter_01 #2 orange; 4A8B_lampmid3_ottoman_clutter_01 #3 orange; 4A8B_window_black_occl_02 #1 blue; 4A8B_window_black_occl_03 #2 orange
- lost (9): 4A8B_lampcool3_wood_occl_02 #1 orange (found -> missed); 4A8B_lampcool3_wood_occl_02 #2 blue (found -> missed); 4A8B_lampcool3_wood_occl_04 #1 orange (found -> missed); 4A8B_lampcool6_wood_core_01 #4 blue (found -> off); 4A8B_lampmid6_ottoman_edge_01 #1 blue (found -> off); 4A8B_lampwarm3_wood_close_01 #1 blue (found -> missed); 4A8B_lampwarm6_ottoman_core_01 #2 orange (found -> off); 4A8B_window_black_held_01 #1 orange (found -> missed); 4A8B_window_black_occl_04 #1 orange (found -> missed)
- frames whose boxes off a barrel changed (3): 4A8B_lampcool3_wood_occl_02 0 -> 1; 4A8B_lampcool6_wood_occl_02 1 -> 0; 4A8B_lampwarm6_ottoman_core_01 1 -> 0
- by place, found (placements, in scope): home_wooddesk 16.50 -> 15.83; home_ottoman 10.75 -> 10.50

| warm-lamp set | barrels found per frame, base -> version | of | boxes off a barrel, base -> version |
|---|---|---|---|
| lampwarm6_wood | 15 -> 15 | 21 | 2 -> 2 |
| lampwarm3_wood | 15 -> 14 | 21 | 0 -> 0 |
| lampwarm6_ottoman | 13 -> 12 | 15 | 1 -> 0 |
| lampwarm6_glass | 15 -> 15 | 15 | 1 -> 1 |
| lampwarm6_bathtile | 14 -> 14 | 15 | 0 -> 0 |
| **the five warm sets** | 72 -> 70 | 87 | 4 -> 3 |

### `No-correction+table-far-colors-in-patches` against No-correction

Role: the same, in-sample (T 4 everywhere). Judge's verdict on the counts (standard margins): NO CLEAR DIFFERENCE.

- gained (4): 4A8B_lampcool6_wood_clutter_01 #2 orange; 4A8B_lampmid3_ottoman_clutter_01 #3 orange; 4A8B_window_black_occl_02 #1 blue; 4A8B_window_black_occl_03 #2 orange
- lost (7): 4A8B_lampcool3_wood_occl_04 #1 orange (found -> missed); 4A8B_lampcool6_wood_core_01 #4 blue (found -> off); 4A8B_lampmid6_ottoman_edge_01 #1 blue (found -> off); 4A8B_lampwarm3_wood_close_01 #1 blue (found -> missed); 4A8B_lampwarm6_ottoman_core_01 #2 orange (found -> off); 4A8B_window_black_held_01 #1 orange (found -> missed); 4A8B_window_black_occl_04 #1 orange (found -> missed)
- frames whose boxes off a barrel changed (2): 4A8B_lampcool6_wood_occl_02 1 -> 0; 4A8B_lampwarm6_ottoman_core_01 1 -> 0
- by place, found (placements, in scope): home_wooddesk 16.50 -> 16.17; home_ottoman 10.75 -> 10.50

| warm-lamp set | barrels found per frame, base -> version | of | boxes off a barrel, base -> version |
|---|---|---|---|
| lampwarm6_wood | 15 -> 15 | 21 | 2 -> 2 |
| lampwarm3_wood | 15 -> 14 | 21 | 0 -> 0 |
| lampwarm6_ottoman | 13 -> 12 | 15 | 1 -> 0 |
| lampwarm6_glass | 15 -> 15 | 15 | 1 -> 1 |
| lampwarm6_bathtile | 14 -> 14 | 15 | 0 -> 0 |
| **the five warm sets** | 72 -> 70 | 87 | 4 -> 3 |

### `No-correction+wider-colors-in-patches` against No-correction

Role: reference: the same patches, no table test. Judge's verdict on the counts (standard margins): NO CLEAR DIFFERENCE.

- gained (9): 4A8B_lampcool3_wood_held_01 #1 blue; 4A8B_lampcool6_wood_clutter_01 #2 orange; 4A8B_lampcool6_wood_held_01 #1 blue; 4A8B_lampmid3_ottoman_clutter_01 #3 orange; 4A8B_lampmid3_wood_held_01 #1 blue; 4A8B_lampmid6_wood_held_01 #1 blue; 4A8B_lampwarm6_wood_close_01 #1 blue; 4A8B_window_black_occl_02 #1 blue; 4A8B_window_black_occl_03 #2 orange
- lost (9): 4A8B_lampcool3_wood_occl_02 #1 orange (found -> missed); 4A8B_lampcool3_wood_occl_02 #2 blue (found -> missed); 4A8B_lampcool3_wood_occl_04 #1 orange (found -> missed); 4A8B_lampcool6_wood_core_01 #4 blue (found -> off); 4A8B_lampmid6_ottoman_edge_01 #1 blue (found -> off); 4A8B_lampwarm3_wood_close_01 #1 blue (found -> missed); 4A8B_lampwarm6_ottoman_core_01 #2 orange (found -> off); 4A8B_window_black_held_01 #1 orange (found -> missed); 4A8B_window_black_occl_04 #1 orange (found -> missed)
- frames whose boxes off a barrel changed (5): 4A8B_lampcool3_wood_occl_02 0 -> 1; 4A8B_lampcool6_wood_occl_02 1 -> 0; 4A8B_lampmid3_glass_touch_01 0 -> 1; 4A8B_lampwarm6_ottoman_core_01 1 -> 0; 4A8B_lampwarm6_wood_close_01 1 -> 0
- by place, found (placements, in scope): home_wooddesk 16.50 -> 16.67; home_ottoman 10.75 -> 10.50

| warm-lamp set | barrels found per frame, base -> version | of | boxes off a barrel, base -> version |
|---|---|---|---|
| lampwarm6_wood | 15 -> 16 | 21 | 2 -> 1 |
| lampwarm3_wood | 15 -> 14 | 21 | 0 -> 0 |
| lampwarm6_ottoman | 13 -> 12 | 15 | 1 -> 0 |
| lampwarm6_glass | 15 -> 15 | 15 | 1 -> 1 |
| lampwarm6_bathtile | 14 -> 14 | 15 | 0 -> 0 |
| **the five warm sets** | 72 -> 71 | 87 | 4 -> 2 |

### `No-correction+table-far-colors` against No-correction

Role: reference: the stopped per-pixel rule. Judge's verdict on the counts (standard margins): FAIL.

- gained (9): 4A8B_lampcool6_wood_occl_01 #1 blue; 4A8B_lampmid3_ottoman_clutter_01 #3 orange; 4A8B_lampwarm6_ottoman_touch_01 #1 blue; 4A8B_lampwarm6_wood_occl_04 #1 orange; 4A8B_window_black_cluster_01 #1 blue; 4A8B_window_black_cluster_01 #2 orange; 4A8B_window_black_clutter_02 #4 orange; 4A8B_window_black_occl_02 #1 blue; 4A8B_window_black_occl_03 #2 orange
- lost (22): 4A8B_campus_light_occl_02 #1 blue (found -> off); 4A8B_lampcool3_wood_core_01 #1 orange (found -> off); 4A8B_lampcool3_wood_occl_04 #1 orange (found -> off); 4A8B_lampmid3_glass_edge_01 #1 blue (found -> off); 4A8B_lampmid3_wood_clutter_01 #1 orange (found -> off); 4A8B_lampmid3_wood_core_01 #1 orange (found -> off); 4A8B_lampmid3_wood_occl_02 #2 blue (found -> off); 4A8B_lampmid3_wood_touch_02 #1 orange (found -> off); 4A8B_lampmid6_bathtile_clutter_01 #4 orange (found -> off); 4A8B_lampmid6_wood_clutter_01 #1 orange (found -> off); 4A8B_lampmid6_wood_occl_02 #2 blue (found -> off); 4A8B_lampwarm3_wood_close_01 #1 blue (found -> missed); 4A8B_lampwarm6_ottoman_core_01 #1 blue (found -> off); 4A8B_lampwarm6_ottoman_edge_01 #1 blue (found -> off); 4A8B_lampwarm6_wood_occl_02 #1 orange (found -> off); 4A8B_overheaddim_palewood_clutter_01 #1 blue (found -> missed); 4A8B_window_abpwhite_occlx_09 #1 blue (found -> missed); 4A8B_window_black_close_02 #1 orange (found -> missed); 4A8B_window_black_held_01 #1 orange (found -> off); 4A8B_window_light_cluster_01 #1 orange (found -> missed); 4A8B_window_light_occl_01 #2 blue (found -> missed); 4A8B_window_light_occl_02 #2 orange (found -> missed)
- frames whose boxes off a barrel changed (31): 4A8B_lampcool3_wood_occl_01 0 -> 1; 4A8B_lampcool3_wood_touch_02 0 -> 1; 4A8B_lampcool6_glass_occl_02 0 -> 1; 4A8B_lampcool6_glass_touch_01 0 -> 1; 4A8B_lampcool6_wood_cluster_01 1 -> 0; 4A8B_lampcool6_wood_occl_02 1 -> 0; 4A8B_lampmid3_bathtile_core_01 1 -> 2; 4A8B_lampmid3_bathtile_touch_01 0 -> 1; 4A8B_lampmid3_glass_edge_01 0 -> 1; 4A8B_lampmid3_glass_neg_02 (empty, cluttered) 0 -> 2; 4A8B_lampmid3_glass_occl_02 1 -> 0; 4A8B_lampmid6_bathtile_touch_01 1 -> 0; 4A8B_lampmid6_glass_neg_02 (empty, cluttered) 0 -> 1; 4A8B_lampmid6_glass_occl_02 1 -> 0; 4A8B_lampmid6_ottoman_clutter_01 0 -> 1; 4A8B_lampmid6_wood_core_01 0 -> 1; 4A8B_lampmid6_wood_occl_01 0 -> 1; 4A8B_lampmid6_wood_touch_02 0 -> 2; 4A8B_lampwarm6_bathtile_clutter_01 0 -> 1; 4A8B_lampwarm6_bathtile_core_01 0 -> 1; 4A8B_lampwarm6_bathtile_edge_01 0 -> 1; 4A8B_lampwarm6_bathtile_touch_01 0 -> 1; 4A8B_lampwarm6_glass_neg_02 (empty, cluttered) 0 -> 1; 4A8B_lampwarm6_glass_occl_02 0 -> 1; 4A8B_lampwarm6_ottoman_core_01 1 -> 0; 4A8B_lampwarm6_wood_clutter_01 0 -> 1; 4A8B_overheaddim_palewood_clutter_01 0 -> 1; 4A8B_window_abpwhite_occlx_15 (empty, cluttered) 0 -> 2; 4A8B_window_light_cluster_01 0 -> 2; 4A8B_window_light_core_02 0 -> 1; 4A8B_window_light_occl_02 0 -> 1
- by place, found (placements, in scope): campus_study 35.00 -> 34.00; home_wooddesk 16.50 -> 15.17; home_bathtile 14.25 -> 14.00; home_glass 15.00 -> 14.80; uc_palewood 13.00 -> 12.00; abp_white 27.00 -> 26.00; home_black 18.00 -> 21.00; home_white 28.00 -> 25.00

| warm-lamp set | barrels found per frame, base -> version | of | boxes off a barrel, base -> version |
|---|---|---|---|
| lampwarm6_wood | 15 -> 15 | 21 | 2 -> 3 |
| lampwarm3_wood | 15 -> 14 | 21 | 0 -> 0 |
| lampwarm6_ottoman | 13 -> 12 | 15 | 1 -> 0 |
| lampwarm6_glass | 15 -> 15 | 15 | 1 -> 3 |
| lampwarm6_bathtile | 14 -> 14 | 15 | 0 -> 4 |
| **the five warm sets** | 72 -> 70 | 87 | 4 -> 10 |

### `With-correction+table-far-colors-in-patches (held-out)` against With-correction

Role: candidate, HELD-OUT (what counts). Judge's verdict on the counts (standard margins): NO CLEAR DIFFERENCE.

- gained (2): 4A8B_lampmid3_wood_occl_02 #1 orange; 4A8B_window_abpwhite_occlx_06 #1 orange
- lost (2): 4A8B_lampcool3_wood_core_01 #1 orange (found -> off); 4A8B_window_black_occl_04 #1 orange (found -> missed)
- frames whose boxes off a barrel changed (0): none
- by place, found (placements, in scope): abp_white 27.00 -> 28.00; home_black 22.00 -> 21.00

| warm-lamp set | barrels found per frame, base -> version | of | boxes off a barrel, base -> version |
|---|---|---|---|
| lampwarm6_wood | 17 -> 17 | 21 | 2 -> 2 |
| lampwarm3_wood | 16 -> 16 | 21 | 0 -> 0 |
| lampwarm6_ottoman | 13 -> 13 | 15 | 0 -> 0 |
| lampwarm6_glass | 15 -> 15 | 15 | 1 -> 1 |
| lampwarm6_bathtile | 14 -> 14 | 15 | 1 -> 1 |
| **the five warm sets** | 75 -> 75 | 87 | 4 -> 4 |

### `With-correction+table-far-colors-in-patches` against With-correction

Role: the same, in-sample (T 4 everywhere). Judge's verdict on the counts (standard margins): NO CLEAR DIFFERENCE.

- gained (3): 4A8B_lampcool3_wood_core_01 #4 blue; 4A8B_lampmid3_wood_occl_02 #1 orange; 4A8B_window_abpwhite_occlx_06 #1 orange
- lost (3): 4A8B_lampcool3_wood_core_01 #1 orange (found -> off); 4A8B_lampmid3_wood_core_01 #1 orange (found -> off); 4A8B_window_black_occl_04 #1 orange (found -> missed)
- frames whose boxes off a barrel changed (0): none
- by place, found (placements, in scope): abp_white 27.00 -> 28.00; home_black 22.00 -> 21.00

| warm-lamp set | barrels found per frame, base -> version | of | boxes off a barrel, base -> version |
|---|---|---|---|
| lampwarm6_wood | 17 -> 17 | 21 | 2 -> 2 |
| lampwarm3_wood | 16 -> 16 | 21 | 0 -> 0 |
| lampwarm6_ottoman | 13 -> 13 | 15 | 0 -> 0 |
| lampwarm6_glass | 15 -> 15 | 15 | 1 -> 1 |
| lampwarm6_bathtile | 14 -> 14 | 15 | 1 -> 1 |
| **the five warm sets** | 75 -> 75 | 87 | 4 -> 4 |

### `With-correction+wider-colors-in-patches` against With-correction

Role: reference: the same patches, no table test. Judge's verdict on the counts (standard margins): NO CLEAR DIFFERENCE.

- gained (1): 4A8B_window_abpwhite_occlx_06 #1 orange
- lost (2): 4A8B_window_abpwhite_occlx_17 #1 blue (found -> missed); 4A8B_window_black_occl_04 #1 orange (found -> missed)
- frames whose boxes off a barrel changed (0): none
- by place, found (placements, in scope): home_black 22.00 -> 21.00

| warm-lamp set | barrels found per frame, base -> version | of | boxes off a barrel, base -> version |
|---|---|---|---|
| lampwarm6_wood | 17 -> 17 | 21 | 2 -> 2 |
| lampwarm3_wood | 16 -> 16 | 21 | 0 -> 0 |
| lampwarm6_ottoman | 13 -> 13 | 15 | 0 -> 0 |
| lampwarm6_glass | 15 -> 15 | 15 | 1 -> 1 |
| lampwarm6_bathtile | 14 -> 14 | 15 | 1 -> 1 |
| **the five warm sets** | 75 -> 75 | 87 | 4 -> 4 |

### `With-correction+table-far-colors` against With-correction

Role: reference: the stopped per-pixel rule. Judge's verdict on the counts (standard margins): FAIL.

- gained (15): 4A8B_lampcool3_wood_core_01 #4 blue; 4A8B_lampcool3_wood_occl_04 #1 orange; 4A8B_lampmid3_bathtile_clutter_01 #1 blue; 4A8B_lampmid3_bathtile_occl_02 #1 orange; 4A8B_lampmid3_ottoman_clutter_01 #3 orange; 4A8B_lampmid3_ottoman_core_01 #1 blue; 4A8B_lampmid3_wood_occl_01 #1 blue; 4A8B_lampmid3_wood_occl_02 #1 orange; 4A8B_lampwarm3_wood_cluster_01 #2 orange; 4A8B_lampwarm3_wood_occl_01 #1 blue; 4A8B_lampwarm6_ottoman_clutter_01 #2 blue; 4A8B_lampwarm6_ottoman_touch_01 #1 blue; 4A8B_lampwarm6_wood_cluster_01 #4 orange; 4A8B_overheaddim_palewood_edge_01 #1 blue; 4A8B_window_abpwhite_occlx_06 #1 orange
- lost (16): 4A8B_both_abpgray_edge_01 #1 orange (found -> off); 4A8B_campus_light_occl_02 #1 blue (found -> off); 4A8B_lampcool6_glass_edge_01 #1 blue (found -> off); 4A8B_lampcool6_ottoman_edge_01 #1 blue (found -> off); 4A8B_lampmid3_glass_edge_01 #1 blue (found -> off); 4A8B_lampmid3_wood_core_01 #1 orange (found -> off); 4A8B_lampmid6_bathtile_occl_02 #1 orange (found -> missed); 4A8B_lampmid6_ottoman_clutter_01 #2 blue (found -> missed); 4A8B_lampmid6_wood_occl_01 #1 blue (found -> missed); 4A8B_lampwarm6_glass_edge_01 #1 blue (found -> off); 4A8B_lampwarm6_ottoman_core_01 #1 blue (found -> off); 4A8B_window_abpwhite_occlx_09 #1 blue (found -> missed); 4A8B_window_glass_edge_01 #1 blue (found -> missed); 4A8B_window_light_cluster_01 #1 orange (found -> missed); 4A8B_window_light_occl_01 #2 blue (found -> missed); 4A8B_window_light_occl_02 #2 orange (found -> missed)
- frames whose boxes off a barrel changed (39): 4A8B_both_abpgray_close_01 0 -> 2; 4A8B_both_abpgray_clutter_01 0 -> 3; 4A8B_both_abpgray_core_01 0 -> 2; 4A8B_both_abpgray_occl_02 0 -> 1; 4A8B_campus_light_top_01 0 -> 2; 4A8B_lampcool6_glass_close_01 0 -> 4; 4A8B_lampcool6_glass_clutter_01 1 -> 3; 4A8B_lampcool6_glass_edge_01 0 -> 1; 4A8B_lampcool6_wood_clutter_01 0 -> 3; 4A8B_lampcool6_wood_neg_02 (empty, cluttered) 0 -> 1; 4A8B_lampcool6_wood_touch_02 0 -> 1; 4A8B_lampmid3_bathtile_clutter_01 0 -> 2; 4A8B_lampmid3_bathtile_edge_01 0 -> 2; 4A8B_lampmid3_bathtile_neg_02 (empty, cluttered) 0 -> 2; 4A8B_lampmid3_bathtile_occl_02 0 -> 3; 4A8B_lampmid3_glass_close_01 0 -> 1; 4A8B_lampmid3_glass_neg_02 (empty, cluttered) 0 -> 1; 4A8B_lampmid3_glass_occl_02 0 -> 1; 4A8B_lampmid3_ottoman_clutter_01 1 -> 0; 4A8B_lampmid6_bathtile_clutter_01 0 -> 1; 4A8B_lampmid6_bathtile_neg_02 (empty, cluttered) 0 -> 1; 4A8B_lampmid6_glass_neg_02 (empty, cluttered) 0 -> 1; 4A8B_lampmid6_ottoman_clutter_01 1 -> 1; 4A8B_lampmid6_wood_occl_01 0 -> 2; 4A8B_lampwarm3_wood_occl_02 0 -> 1; 4A8B_lampwarm6_bathtile_close_01 0 -> 2; 4A8B_lampwarm6_bathtile_neg_02 (empty, cluttered) 0 -> 1; 4A8B_lampwarm6_bathtile_occl_02 0 -> 1; 4A8B_lampwarm6_bathtile_touch_01 1 -> 0; 4A8B_lampwarm6_glass_neg_02 (empty, cluttered) 0 -> 1; 4A8B_lampwarm6_glass_occl_02 0 -> 1; 4A8B_lampwarm6_wood_clutter_01 1 -> 0; 4A8B_overheaddim_palewood_clutter_01 0 -> 1; 4A8B_overheaddim_palewood_edge_01 0 -> 1; 4A8B_overheaddim_palewood_touch_01 0 -> 1; 4A8B_window_abpwhite_occlx_15 (empty, cluttered) 0 -> 2; 4A8B_window_glass_occlx_16 (empty, cluttered) 0 -> 1; 4A8B_window_light_cluster_01 0 -> 3; 4A8B_window_light_occl_02 0 -> 1
- by place, found (placements, in scope): abp_gray 15.00 -> 14.00; campus_study 35.00 -> 34.00; home_wooddesk 18.00 -> 18.83; home_bathtile 14.25 -> 14.50; home_glass 15.00 -> 14.20; home_ottoman 11.25 -> 11.50; uc_palewood 13.00 -> 14.00; home_white 28.00 -> 25.00

| warm-lamp set | barrels found per frame, base -> version | of | boxes off a barrel, base -> version |
|---|---|---|---|
| lampwarm6_wood | 17 -> 18 | 21 | 2 -> 1 |
| lampwarm3_wood | 16 -> 18 | 21 | 0 -> 1 |
| lampwarm6_ottoman | 13 -> 14 | 15 | 0 -> 0 |
| lampwarm6_glass | 15 -> 14 | 15 | 1 -> 3 |
| lampwarm6_bathtile | 14 -> 14 | 15 | 1 -> 4 |
| **the five warm sets** | 75 -> 78 | 87 | 4 -> 9 |

