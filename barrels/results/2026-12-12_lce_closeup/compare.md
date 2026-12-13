# L-e and L-c: every version of this experiment, both noise models

Made by `experiments/2026-12-12_lce_closeup/compare.py` from the check results. Found is of 219 placements on the clean photos
(change against today; barrels gained / lost). Seeds: six noise seeds against today. Stray boxes and the flickering share:
flicker on still frames, brightness 1 left out. Close-up barrels: of the labelled close-ups in scope (35 on 35 frames, 15 placements).
The rows of today's bases (R1, C1s, N10S1) are the stored results.

**Stage 1 only for every version of this experiment.** "not run" = the six noise seeds, the count gate and the flicker clause were
not run, and nothing was run under the camera-matched noise (`cal`). The reason is compute, not a result: the coordinator's staged
protocol of 2026-12-13 (PREREG.md, Amendments 1 and 3). The full check goes to two combined finalists across the block.

| version | noise | found, clean | seeds vs today | count gate | flicker clause | stray boxes that come and go | flickering share | boxes off a barrel, clean | boxes on clean empty | boxes on cluttered empty | close-up barrels found |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | old | 177.67 (+9.59; 23 / 1), PASS | 5 PASS, 0 FAIL (+5.07 to +10.59) | PASS | FAIL (stray boxes that come and go) | 38 | 11.1 % | 3.72 (seeds 4.94 to 7.82) | 0 | 0.0 | 25 of 35 |
| C1s | old | 184.81 (+16.73; 41 / 1), PASS | 6 PASS, 0 FAIL (+11.56 to +15.93) | PASS | PASS | 26 | 6.5 % | 3.72 (seeds 5.98 to 9.41) | 0 | 0.0 | 25 of 35 |
| N10S1 | old | 189.17 (+21.09; 57 / 6), PASS | 6 PASS, 0 FAIL (+9.14 to +20.07) | PASS | FAIL (stray boxes that come and go) | 32 | 13.9 % | 2.72 (seeds 4.0 to 7.41) | 0 | 0.45 | 32 of 35 |
| N10S1_C | old | 190.86 (+22.78; 66 / 6), PASS | not run | not run | not run | not run | not run | 2.72 | 0 | 0.45 | 32 of 35 |
| N10S1_Cs | old | 190.86 (+22.78; 66 / 6), PASS | not run | not run | not run | not run | not run | 2.72 | 0 | 0.45 | 32 of 35 |
| C1s_Y | old | 184.81 (+16.73; 41 / 1), PASS | not run | not run | not run | not run | not run | 3.72 | 0 | 0.0 | 25 of 35 |
| C1s_T | old | 184.81 (+16.73; 41 / 1), PASS | not run | not run | not run | not run | not run | 3.72 | 0 | 0.0 | 25 of 35 |
| C1s_YT | old | 184.81 (+16.73; 41 / 1), PASS | not run | not run | not run | not run | not run | 3.72 | 0 | 0.0 | 25 of 35 |
| C1s_P | old | 186.33 (+18.26; 52 / 5), PASS | not run | not run | not run | not run | not run | 3.41 | 0 | 0.0 | 29 of 35 |
| C1s_O | old | 185.56 (+17.48; 44 / 1), PASS | not run | not run | not run | not run | not run | 3.72 | 0 | 0.0 | 28 of 35 |
| N10S1_O | old | 189.92 (+21.84; 59 / 5), PASS | not run | not run | not run | not run | not run | 2.72 | 0 | 0.45 | 35 of 35 |
| C1s_YTO | old | 185.67 (+17.59; 45 / 1), PASS | not run | not run | not run | not run | not run | 3.61 | 0 | 0.0 | 29 of 35 |
| N10S1_Cs_O | old | 191.61 (+23.53; 68 / 5), PASS | not run | not run | not run | not run | not run | 2.72 | 0 | 0.45 | 35 of 35 |
| R1 | cal | 177.67 (+9.59; 23 / 1), PASS | 6 PASS, 0 FAIL (+6.22 to +10.54) | PASS | FAIL (stray boxes that come and go) | 79 | 21.7 % | 3.72 (seeds 6.52 to 12.65) | 0 | 0.0 | 25 of 35 |
| C1s | cal | 184.81 (+16.73; 41 / 1), PASS | 4 PASS, 2 FAIL (+14.91 to +22.07) | PASS | FAIL (stray boxes that come and go) | 54 | 12.6 % | 3.72 (seeds 9.58 to 12.76) | 0 | 0.0 | 25 of 35 |
| N10S1 | cal | 189.17 (+21.09; 57 / 6), PASS | 6 PASS, 0 FAIL (+13.74 to +24.18) | PASS | FAIL (stray boxes that come and go) | 75 | 23.2 % | 2.72 (seeds 5.2 to 8.32) | 0 | 0.45 | 32 of 35 |

## Against the base

| version | base | noise | clean | seeds |
|---|---|---|---|---|
| N10S1_C | N10S1 | old | NO CLEAR DIFFERENCE +1.69 (9 / 0); boxes off a barrel 2.72 -> 2.72 | not run |
| N10S1_Cs | N10S1 | old | NO CLEAR DIFFERENCE +1.69 (9 / 0); boxes off a barrel 2.72 -> 2.72 | not run |
| C1s_Y | C1s | old | NO CLEAR DIFFERENCE +0.00 (0 / 0); boxes off a barrel 3.72 -> 3.72 | not run |
| C1s_T | C1s | old | NO CLEAR DIFFERENCE +0.00 (0 / 0); boxes off a barrel 3.72 -> 3.72 | not run |
| C1s_YT | C1s | old | NO CLEAR DIFFERENCE +0.00 (0 / 0); boxes off a barrel 3.72 -> 3.72 | not run |
| C1s_P | C1s | old | NO CLEAR DIFFERENCE +1.53 (13 / 6); boxes off a barrel 3.72 -> 3.41 | not run |
| C1s_O | C1s | old | NO CLEAR DIFFERENCE +0.75 (3 / 0); boxes off a barrel 3.72 -> 3.72 | not run |
| N10S1_O | N10S1 | old | NO CLEAR DIFFERENCE +0.75 (3 / 0); boxes off a barrel 2.72 -> 2.72 | not run |
| C1s_YTO | C1s | old | NO CLEAR DIFFERENCE +0.86 (4 / 0); boxes off a barrel 3.72 -> 3.61 | not run |
| N10S1_Cs_O | N10S1_Cs | old | NO CLEAR DIFFERENCE +0.75 (3 / 0); boxes off a barrel 2.72 -> 2.72 | not run |

## Which barrels (clean photos, in scope, per barrel and frame; found = the strict rule)

- `N10S1_C` against `N10S1`: 9 gained, 0 lost. Gained: lampcool3_wood_clutter_01, lampcool6_ottoman_occl_02, lampmid3_wood_clutter_01, lampmid6_ottoman_occl_02, lampmid6_ottoman_touch_01, lampwarm3_wood_clutter_01, lampwarm6_ottoman_occl_02, lampwarm6_ottoman_touch_01.
- `N10S1_Cs` against `N10S1`: 9 gained, 0 lost. Gained: lampcool3_wood_clutter_01, lampcool6_ottoman_occl_02, lampmid3_wood_clutter_01, lampmid6_ottoman_occl_02, lampmid6_ottoman_touch_01, lampwarm3_wood_clutter_01, lampwarm6_ottoman_occl_02, lampwarm6_ottoman_touch_01.
- `C1s_Y` against `C1s`: 0 gained, 0 lost.
- `C1s_T` against `C1s`: 0 gained, 0 lost.
- `C1s_YT` against `C1s`: 0 gained, 0 lost.
- `C1s_P` against `C1s`: 13 gained, 6 lost. Lost: lampcool3_wood_occl_04, lampcool6_wood_core_01, lampmid3_ottoman_close_01, lampmid6_ottoman_edge_01, lampmid6_wood_occl_04, window_black_held_01.
- `C1s_O` against `C1s`: 3 gained, 0 lost. Gained: lampcool6_ottoman_close_01, lampmid6_ottoman_close_01, lampwarm6_ottoman_close_01.
- `N10S1_O` against `N10S1`: 3 gained, 0 lost. Gained: lampmid3_ottoman_close_01, lampmid6_ottoman_close_01, lampwarm6_ottoman_close_01.
- `C1s_YTO` against `C1s`: 4 gained, 0 lost. Gained: lampcool6_ottoman_close_01, lampmid6_ottoman_close_01, lampwarm6_ottoman_close_01, lampwarm6_wood_close_01.
- `N10S1_Cs_O` against `N10S1_Cs`: 3 gained, 0 lost. Gained: lampmid3_ottoman_close_01, lampmid6_ottoman_close_01, lampwarm6_ottoman_close_01.

### Do the two leads find the same barrels? (against R1, the package both are built on)

- C1s gains 18 barrels over R1; N10S1 gains 35.
- Gained by both: 9. Only by C1s: 9. Only by N10S1: 26.
- Found by C1s and not by N10S1: 16. Found by N10S1 and not by C1s: 26.
- `N10S1_C` finds 421 barrels: of the 16 only C1s finds it has 9, of the 26 only N10S1 finds it has 26; 0 that neither lead finds; it misses 0 that both find.
- `N10S1_Cs` finds 421 barrels: of the 16 only C1s finds it has 9, of the 26 only N10S1 finds it has 26; 0 that neither lead finds; it misses 0 that both find.
- `C1s_Y` finds 402 barrels: of the 16 only C1s finds it has 16, of the 26 only N10S1 finds it has 0; 0 that neither lead finds; it misses 0 that both find.
- `C1s_T` finds 402 barrels: of the 16 only C1s finds it has 16, of the 26 only N10S1 finds it has 0; 0 that neither lead finds; it misses 0 that both find.
- `C1s_YT` finds 402 barrels: of the 16 only C1s finds it has 16, of the 26 only N10S1 finds it has 0; 0 that neither lead finds; it misses 0 that both find.
- `C1s_P` finds 409 barrels: of the 16 only C1s finds it has 13, of the 26 only N10S1 finds it has 11; 2 that neither lead finds; it misses 3 that both find.
- `C1s_O` finds 405 barrels: of the 16 only C1s finds it has 16, of the 26 only N10S1 finds it has 1; 2 that neither lead finds; it misses 0 that both find.
- `N10S1_O` finds 415 barrels: of the 16 only C1s finds it has 1, of the 26 only N10S1 finds it has 26; 2 that neither lead finds; it misses 0 that both find.
- `C1s_YTO` finds 406 barrels: of the 16 only C1s finds it has 16, of the 26 only N10S1 finds it has 2; 2 that neither lead finds; it misses 0 that both find.
- `N10S1_Cs_O` finds 424 barrels: of the 16 only C1s finds it has 10, of the 26 only N10S1 finds it has 26; 2 that neither lead finds; it misses 0 that both find.

### Every frame where `C1s_O` and `C1s` differ (the one-sided rule; clean photos, every train frame)

| frame | place | kind | boxes added | boxes removed | barrels found |
|---|---|---|---|---|---|
| lampcool6_ottoman_close_01 | home_ottoman | barrels | orange [224, 234, 474, 480] `contrast`: found | none | 0 -> 1 of 1 |
| lampmid6_ottoman_close_01 | home_ottoman | barrels | orange [193, 233, 510, 480] `contrast`: found | none | 0 -> 1 of 1 |
| lampwarm6_ottoman_close_01 | home_ottoman | barrels | orange [194, 232, 511, 480] `contrast`: found | none | 0 -> 1 of 1 |

### Every frame where `N10S1_O` and `N10S1` differ (the one-sided rule; clean photos, every train frame)

| frame | place | kind | boxes added | boxes removed | barrels found |
|---|---|---|---|---|---|
| lampmid3_ottoman_close_01 | home_ottoman | barrels | orange [210, 232, 527, 480] `contrast`: found | none | 0 -> 1 of 1 |
| lampmid6_ottoman_close_01 | home_ottoman | barrels | orange [193, 233, 510, 480] `contrast`: found | none | 0 -> 1 of 1 |
| lampwarm6_ottoman_close_01 | home_ottoman | barrels | orange [194, 233, 511, 480] `contrast`: found | none | 0 -> 1 of 1 |

### Every frame where `C1s_YTO` and `C1s` differ (the one-sided rule; clean photos, every train frame)

| frame | place | kind | boxes added | boxes removed | barrels found |
|---|---|---|---|---|---|
| lampcool6_ottoman_close_01 | home_ottoman | barrels | orange [224, 234, 474, 480] `contrast`: found | none | 0 -> 1 of 1 |
| lampmid6_ottoman_close_01 | home_ottoman | barrels | orange [193, 233, 510, 480] `contrast`: found | none | 0 -> 1 of 1 |
| lampwarm6_ottoman_close_01 | home_ottoman | barrels | orange [194, 232, 511, 480] `contrast`: found | none | 0 -> 1 of 1 |
| lampwarm6_ottoman_core_01 | home_ottoman | barrels | orange [155, 162, 282, 303] `contrast`: found | orange [155, 164, 277, 299] `stage12`: found | 4 -> 4 of 4 |
| lampwarm6_wood_close_01 | home_wooddesk | barrels | blue [83, 250, 339, 480] `contrast`: found | orange [102, 265, 512, 480] `det1`: wrong_color | 0 -> 1 of 1 |

### Every frame where `N10S1_Cs_O` and `N10S1_Cs` differ (the one-sided rule; clean photos, every train frame)

| frame | place | kind | boxes added | boxes removed | barrels found |
|---|---|---|---|---|---|
| lampmid3_ottoman_close_01 | home_ottoman | barrels | orange [210, 232, 527, 480] `contrast`: found | none | 0 -> 1 of 1 |
| lampmid6_ottoman_close_01 | home_ottoman | barrels | orange [193, 233, 510, 480] `contrast`: found | none | 0 -> 1 of 1 |
| lampwarm6_ottoman_close_01 | home_ottoman | barrels | orange [194, 233, 511, 480] `contrast`: found | none | 0 -> 1 of 1 |
