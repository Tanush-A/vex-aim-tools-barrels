# L-f: the asymmetric sandwich, judged (one round; plan: `experiments/2026-12-12_lf_warm/PREREG.md`)

Made by `experiments/2026-12-12_lf_warm/compare.py` from the files `check.py` wrote. `_asym` = upper side 1.15, lower side 0.95 (the all-places pick). Leave one place out = the same at nine places, the fold version `_asymW` (1.3, 0.8) at the wood desk. Found is in placements (of 219, the standard judge: every train frame); the margins are +5.70 / -4.75 found and +6.17 boxes off a barrel. "Per frame" numbers leave brightness 1 out.

**Only the old-noise run against today was done** (PREREG.md, "Amendment, 2026-12-13": the rest was cancelled as compute triage). "not run" below = the camera-matched noise, the seeds against the own base, and the wood desk fold (so no leave-one-place-out composition). The clean comparison with a base is read from the base's stored run.

## The one table

| version | noise | found: base -> version | verdict against its base | leave one place out | gained / lost (barrels per frame) | warm-lamp sets, found per frame | seeds against today | seeds against its base | count gate | flicker clause: base -> version | boxes off a barrel: base -> version |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `today_asym` | old | 168.08 -> 169.49 (+1.41) | NO CLEAR DIFFERENCE | not run | 9 / 0 | 62 -> 64 of 87 | 0 PASS, 6 no clear, 0 FAIL (+1.06 to +1.31) | 0 PASS, 6 no clear, 0 FAIL (+1.06 to +1.31) | PASS | PASS (it is the baseline) -> PASS | 3.02 -> 5.02 |
| `today_asym` | cal | not run | | | | | | | | | |
| `C1s_asym` | old | 184.81 -> 184.92 (+0.11) | not run | not run | 1 / 0 | 71 -> 71 of 87 | 6 PASS, 0 no clear, 0 FAIL (+11.67 to +16.04) | not run | PASS | PASS -> FAIL (stray boxes that come and go) | 3.72 -> 5.72 |
| `C1s_asym` | cal | not run | | | | | | | | | |
| `N10S1_asym` | old | 189.17 -> 190.11 (+0.94) | not run | not run | 6 / 0 | 71 -> 73 of 87 | 4 PASS, 0 no clear, 2 FAIL (+9.87 to +20.68) | not run | PASS | ? (stored before the flicker gate) -> FAIL (stray boxes that come and go) | 2.72 -> 4.72 |
| `N10S1_asym` | cal | not run | | | | | | | | | |

## The warm-lamp sets, each on its own (clean photos; barrels found per frame, strict rule): base -> `_asym`

| set | barrels | `today` | `C1s` | `N10S1` |
|---|---|---|---|---|
| lampwarm6_wood | 21 | 13 -> 13 | 15 -> 15 | 17 -> 17 |
| lampwarm3_wood | 21 | 12 -> 13 | 15 -> 15 | 15 -> 16 |
| lampwarm6_ottoman | 15 | 9 -> 10 | 12 -> 12 | 10 -> 11 |
| lampwarm6_glass | 15 | 15 -> 15 | 15 -> 15 | 15 -> 15 |
| lampwarm6_bathtile | 15 | 13 -> 13 | 14 -> 14 | 14 -> 14 |
| all mid-lamp sets | 132 | 95 -> 100 | 106 -> 107 | 106 -> 108 |
| all cool-lamp sets | 87 | 68 -> 70 | 75 -> 75 | 81 -> 83 |
| window and overhead light | 168 | 137 -> 137 | 150 -> 150 | 154 -> 154 |

## The empty frames (clean photos, brightness 1 out)

7 clean empty frames, 23 cluttered empty frames.

| version | boxes on clean empty frames: base -> version | boxes on cluttered empty frames: base -> version | which |
|---|---|---|---|
| `today_asym` | 0 -> 0 | 0 -> 2 | both_abpgray_neg_02 (blue: pill blister pack); window_glass_occlx_16 (blue: dark tin with a yellow thing on it) |
| `C1s_asym` | 0 -> 0 | 0 -> 2 | both_abpgray_neg_02 (blue: pill blister pack); window_glass_occlx_16 (blue: dark tin with a yellow thing on it) |
| `N10S1_asym` | 0 -> 0 | 2 -> 4 | both_abpgray_neg_02 (blue: pill blister pack); window_glass_occlx_16 (blue: dark tin with a yellow thing on it) |

## Every box the pass added on clean photos, and what it is on

State by the counting rule: found (strict), off (on its barrel, fails the strict rule), second (a second box on a barrel), wrong color, nothing (on no barrel).

### `today_asym`: 12 boxes added (9 found, 2 nothing, 1 off); barrels newly found 9; barrels found by `today` and not by `today_asym`: 0

| frame | set | color | box | state | what it is on |
|---|---|---|---|---|---|
| both_abpgray_neg_02 | both_abpgray | blue | (441, 101, 478, 143) | nothing | pill blister pack |
| lampcool3_wood_clutter_01 | lampcool3_wood | blue | (373, 104, 416, 146) | found |  |
| lampcool6_ottoman_occl_02 | lampcool6_ottoman | orange | (214, 128, 275, 190) | found |  |
| lampmid3_wood_clutter_01 | lampmid3_wood | orange | (232, 115, 284, 167) | found |  |
| lampmid3_wood_clutter_01 | lampmid3_wood | blue | (373, 104, 416, 144) | found |  |
| lampmid3_wood_clutter_01 | lampmid3_wood | blue | (527, 126, 592, 184) | found |  |
| lampmid3_wood_core_01 | lampmid3_wood | blue | (329, 104, 372, 145) | found |  |
| lampmid6_bathtile_edge_01 | lampmid6_bathtile | blue | (0, 127, 31, 195) | found |  |
| lampmid6_wood_core_01 | lampmid6_wood | orange | (0, 170, 103, 289) | off |  |
| lampwarm3_wood_clutter_01 | lampwarm3_wood | blue | (372, 104, 415, 145) | found |  |
| lampwarm6_ottoman_touch_01 | lampwarm6_ottoman | blue | (269, 128, 330, 196) | found |  |
| window_glass_occlx_16 | window_glass | blue | (343, 104, 375, 140) | nothing | dark tin with a yellow thing on it |

### `C1s_asym`: 11 boxes added (8 found, 2 nothing, 1 off); barrels newly found 1; barrels found by `C1s` and not by `C1s_asym`: 0

| frame | set | color | box | state | what it is on |
|---|---|---|---|---|---|
| both_abpgray_neg_02 | both_abpgray | blue | (441, 102, 478, 139) | nothing | pill blister pack |
| lampcool3_wood_clutter_01 | lampcool3_wood | blue | (376, 105, 416, 146) | found |  |
| lampcool6_ottoman_occl_02 | lampcool6_ottoman | orange | (214, 127, 275, 190) | found |  |
| lampmid3_wood_clutter_01 | lampmid3_wood | orange | (232, 115, 284, 167) | found |  |
| lampmid3_wood_clutter_01 | lampmid3_wood | blue | (373, 105, 416, 145) | found |  |
| lampmid3_wood_clutter_01 | lampmid3_wood | blue | (527, 125, 592, 184) | found |  |
| lampmid3_wood_core_01 | lampmid3_wood | blue | (329, 105, 372, 145) | found |  |
| lampmid6_wood_core_01 | lampmid6_wood | orange | (0, 169, 104, 289) | off |  |
| lampwarm3_wood_clutter_01 | lampwarm3_wood | blue | (372, 105, 415, 146) | found |  |
| lampwarm6_ottoman_touch_01 | lampwarm6_ottoman | blue | (269, 128, 330, 196) | found |  |
| window_glass_occlx_16 | window_glass | blue | (343, 104, 375, 140) | nothing | dark tin with a yellow thing on it |

### `N10S1_asym`: 9 boxes added (6 found, 2 nothing, 1 off); barrels newly found 6; barrels found by `N10S1` and not by `N10S1_asym`: 0

| frame | set | color | box | state | what it is on |
|---|---|---|---|---|---|
| both_abpgray_neg_02 | both_abpgray | blue | (441, 102, 478, 139) | nothing | pill blister pack |
| lampcool3_wood_clutter_01 | lampcool3_wood | blue | (376, 105, 416, 146) | found |  |
| lampcool6_ottoman_occl_02 | lampcool6_ottoman | orange | (214, 127, 275, 190) | found |  |
| lampmid3_wood_clutter_01 | lampmid3_wood | blue | (373, 105, 416, 145) | found |  |
| lampmid3_wood_clutter_01 | lampmid3_wood | blue | (527, 125, 592, 184) | found |  |
| lampmid6_wood_core_01 | lampmid6_wood | orange | (0, 169, 104, 289) | off |  |
| lampwarm3_wood_clutter_01 | lampwarm3_wood | blue | (375, 107, 412, 146) | found |  |
| lampwarm6_ottoman_touch_01 | lampwarm6_ottoman | blue | (266, 128, 330, 196) | found |  |
| window_glass_occlx_16 | window_glass | blue | (343, 102, 372, 138) | nothing | dark tin with a yellow thing on it |

## By place, clean photos (found, placements): base -> `_asym`; the wood desk fold in brackets

| place | `today` | `C1s` | `N10S1` |
|---|---|---|---|
| home_white | 28.0 -> 28.0 | 28.0 -> 28.0 | 28.0 -> 28.0 |
| campus_study | 35.0 -> 35.0 | 35.0 -> 35.0 | 35.0 -> 35.0 |
| abp_gray | 15.0 -> 15.0 | 15.0 -> 15.0 | 15.0 -> 15.0 |
| home_wooddesk | 8.78 -> 9.44 | 10.56 -> 10.67 | 11.67 -> 12.11 |
| home_bathtile | 13.5 -> 13.75 | 14.25 -> 14.25 | 14.25 -> 14.25 |
| home_glass | 14.8 -> 14.8 | 15.0 -> 15.0 | 15.0 -> 15.0 |
| home_ottoman | 8.0 -> 8.5 | 10.0 -> 10.0 | 9.25 -> 9.75 |
| uc_palewood | 13.0 -> 13.0 | 13.0 -> 13.0 | 13.0 -> 13.0 |
| abp_white | 27.0 -> 27.0 | 27.0 -> 27.0 | 27.0 -> 27.0 |
| home_black | 5.0 -> 5.0 | 17.0 -> 17.0 | 21.0 -> 21.0 |

## Leave one place out, per run (found of the composition minus the base's found on the same photos)

| version | noise | clean | seed 1 | seed 2 | seed 3 | seed 4 | seed 5 | seed 6 |
|---|---|---|---|---|---|---|---|---|
| `today_asym` | old | not run | | | | | | |
| `today_asym` | cal | not run | | | | | | |
| `C1s_asym` | old | not run | | | | | | |
| `C1s_asym` | cal | not run | | | | | | |
| `N10S1_asym` | old | not run | | | | | | |
| `N10S1_asym` | cal | not run | | | | | | |

## Flicker on still frames (brightness 1 out): base -> `_asym`

| version | noise | steady barrels | flickering share | stray boxes that come and go | shown box goes on or off | shown box jumps | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|
| `today_asym` | old | 331 -> 340 | 0.1535 -> 0.1479 | 22 -> 27 | 11 -> 9 | 45 -> 46 | 0 -> 0 |
| `C1s_asym` | old | 390 -> 391 | 0.0647 -> 0.0646 | 26 -> 30 | 18 -> 18 | 27 -> 26 | 0 -> 0 |
| `N10S1_asym` | old | ? -> 379 | 0.1386 -> 0.1327 | ? -> 38 | ? -> 15 | ? -> 35 | 0 -> 0 |
