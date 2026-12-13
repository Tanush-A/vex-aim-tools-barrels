# L-f step 2: how asymmetric are real barrels (train frames, brightness 1 out; measuring only)

Made by `experiments/2026-12-12_lf_warm/tables.py` from `measure.json`. Per labelled barrel, stage 11's two differences at its stripe, each side on its own (the mean over stage 11's window of body above - stripe and of body below - stripe, signed for the barrel's color). The bar is stage 11's floor, 1.15.

- **both**: both sides at the bar (stage 11's own case). **lower weak / upper weak**: one side at the bar, the other under it but above 0 (the asymmetric pattern).
- **one side only**: one side at the bar, the other reads 0 (the other sign, or a band too dark or clipped to read). **neither**: no side at the bar. **cut**: the frame cuts one of the three bands, nothing is read (close-ups).

## Barrels by pattern, found or missed by `today`

| light | state | barrels | both | lower weak | upper weak | one side only | neither | cut |
|---|---|---|---|---|---|---|---|---|
| warm lamp | found or box off | 66 | 61 | 2 | 0 | 0 | 0 | 3 |
| warm lamp | missed | 21 | 3 | 4 | 1 | 0 | 10 | 3 |
| mid lamp | found or box off | 100 | 89 | 3 | 0 | 0 | 2 | 6 |
| mid lamp | missed | 32 | 5 | 6 | 0 | 0 | 19 | 2 |
| cool lamp | found or box off | 71 | 62 | 3 | 1 | 0 | 1 | 4 |
| cool lamp | missed | 16 | 8 | 3 | 0 | 0 | 3 | 2 |
| window, overhead | found or box off | 142 | 121 | 5 | 3 | 1 | 3 | 9 |
| window, overhead | missed | 26 | 4 | 2 | 7 | 0 | 13 | 0 |
| all | found or box off | 379 | 333 | 13 | 4 | 1 | 6 | 22 |
| all | missed | 95 | 20 | 15 | 8 | 0 | 45 | 7 |

## Barrels by pattern, found or missed by `C1s`

| light | state | barrels | both | lower weak | upper weak | one side only | neither | cut |
|---|---|---|---|---|---|---|---|---|
| warm lamp | found or box off | 74 | 62 | 4 | 1 | 0 | 4 | 3 |
| warm lamp | missed | 13 | 2 | 2 | 0 | 0 | 6 | 3 |
| mid lamp | found or box off | 108 | 92 | 6 | 0 | 0 | 4 | 6 |
| mid lamp | missed | 24 | 2 | 3 | 0 | 0 | 17 | 2 |
| cool lamp | found or box off | 77 | 65 | 5 | 1 | 0 | 2 | 4 |
| cool lamp | missed | 10 | 5 | 1 | 0 | 0 | 2 | 2 |
| window, overhead | found or box off | 153 | 124 | 5 | 8 | 1 | 6 | 9 |
| window, overhead | missed | 15 | 1 | 2 | 2 | 0 | 10 | 0 |
| all | found or box off | 412 | 343 | 20 | 10 | 1 | 16 | 22 |
| all | missed | 62 | 10 | 8 | 2 | 0 | 35 | 7 |

## Barrels by pattern, found or missed by `N10S1`

| light | state | barrels | both | lower weak | upper weak | one side only | neither | cut |
|---|---|---|---|---|---|---|---|---|
| warm lamp | found or box off | 72 | 62 | 1 | 0 | 0 | 3 | 6 |
| warm lamp | missed | 15 | 2 | 5 | 1 | 0 | 7 | 0 |
| mid lamp | found or box off | 109 | 91 | 5 | 0 | 0 | 5 | 8 |
| mid lamp | missed | 23 | 3 | 4 | 0 | 0 | 16 | 0 |
| cool lamp | found or box off | 83 | 69 | 4 | 0 | 0 | 4 | 6 |
| cool lamp | missed | 4 | 1 | 2 | 1 | 0 | 0 | 0 |
| window, overhead | found or box off | 158 | 124 | 5 | 9 | 1 | 10 | 9 |
| window, overhead | missed | 10 | 1 | 2 | 1 | 0 | 6 | 0 |
| all | found or box off | 422 | 346 | 15 | 9 | 1 | 22 | 29 |
| all | missed | 52 | 7 | 13 | 3 | 0 | 29 | 0 |

## The missed barrels with the asymmetric pattern (missed by at least one of the three)

| frame | barrel | flags | against above | against below | stage 11 strength | missed by |
|---|---|---|---|---|---|---|
| lampcool3_wood_clutter_01 | blue | plain | 1.69 | 1.15 | 1.15 | today, N10S1 |
| lampcool3_wood_occl_02 | orange | bottom_estimated, occluded | 1.47 | 0.28 | 0.00 | today |
| lampcool3_wood_occl_04 | orange | bottom_estimated, no_stripe, occluded | 1.85 | 0.31 | 0.65 | N10S1 |
| lampcool6_wood_occl_01 | blue | bottom_estimated, occluded | 1.38 | 0.37 | 0.00 | today, C1s |
| lampcool6_wood_occl_04 | orange | bottom_estimated, no_stripe, occluded | 0.08 | 2.43 | 0.93 | N10S1 |
| lampmid3_wood_clutter_01 | blue | plain | 1.38 | 0.96 | 0.98 | today, N10S1 |
| lampmid3_wood_clutter_01 | blue | plain | 1.19 | 1.04 | 1.04 | today, N10S1 |
| lampmid3_wood_core_01 | blue | plain | 1.45 | 1.12 | 1.12 | today |
| lampmid3_wood_occl_02 | orange | bottom_estimated, occluded | 1.26 | 0.27 | 0.00 | N10S1 |
| lampmid3_wood_occl_04 | orange | bottom_estimated, no_stripe, occluded | 1.51 | 0.17 | 0.00 | today, C1s, N10S1 |
| lampmid6_ottoman_clutter_01 | blue | occluded | 1.71 | 0.89 | 0.89 | today, C1s |
| lampmid6_wood_occl_01 | blue | bottom_estimated, occluded | 1.21 | 0.33 | 0.00 | today, C1s |
| lampwarm3_wood_clutter_01 | blue | plain | 1.28 | 1.07 | 1.08 | today, N10S1 |
| lampwarm3_wood_occl_02 | orange | bottom_estimated, occluded | 1.30 | 0.35 | 0.00 | today, C1s, N10S1 |
| lampwarm3_wood_occl_04 | orange | bottom_estimated, no_stripe, occluded | 0.22 | 1.32 | 0.61 | today, N10S1 |
| lampwarm6_ottoman_clutter_01 | blue | occluded | 1.31 | 0.72 | 0.00 | today, C1s, N10S1 |
| lampwarm6_ottoman_touch_01 | blue | plain | 1.19 | 1.04 | 1.04 | today, N10S1 |
| lampwarm6_wood_occl_04 | orange | bottom_estimated, no_stripe, occluded | 1.70 | 0.09 | 0.71 | N10S1 |
| window_abpwhite_occlx_03 | orange | occluded | 1.35 | 1.14 | 0.00 | today, C1s, N10S1 |
| window_abpwhite_occlx_19 | orange | bottom_estimated, occluded | 1.31 | 0.27 | 0.00 | today, C1s, N10S1 |
| window_black_close_02 | orange | truncated | 1.14 | 1.32 | 1.00 | today |
| window_black_cluster_01 | blue | plain | 1.10 | 1.62 | 1.10 | today, C1s |
| window_black_cluster_01 | orange | plain | 1.08 | 1.29 | 1.08 | today |
| window_black_cluster_01 | blue | plain | 1.13 | 1.51 | 1.11 | today |
| window_black_far_01 | blue | plain | 0.97 | 1.49 | 0.97 | today |
| window_black_held_01 | orange | truncated | 1.03 | 1.29 | 0.97 | today, N10S1 |
| window_black_occl_03 | blue | plain | 1.08 | 1.15 | 1.03 | today, C1s |

## The promise and the risk, per setting of the asymmetric sandwich

A candidate of the asymmetric sandwich: `contrast.find` on the score `1.15 x min(strong side / S, weak side / W)` (both sides of one sign), that is not stage 11's own point, not inside a stage 11 candidate's box and not inside a box the version already has. **Each cell: missed barrels that get such a candidate of their own color, for today / C1s / N10S1, then after the bar the candidates on NO barrel or of the wrong color (for today): on clean empty frames / on cluttered empty frames / on frames with barrels.** Rows: S (the strong side's bar). Columns: W (the weak side's).

### either side may be the weak one; candidates passing stage 11's two checks (reddish at all; the barrel ends where its row says)

| S \ W | 0.35 | 0.5 | 0.65 | 0.8 | 0.95 | 1.05 |
|---|---|---|---|---|---|---|
| 1.15 | 16 / 5 / 9 ▏ 1 / 11 / 33 | 16 / 4 / 9 ▏ 1 / 10 / 15 | 14 / 3 / 8 ▏ 0 / 7 / 9 | 14 / 3 / 8 ▏ 0 / 5 / 5 | 14 / 2 / 8 ▏ 0 / 2 / 4 | 8 / 2 / 4 ▏ 0 / 2 / 2 |
| 1.3 | 7 / 3 / 3 ▏ 1 / 9 / 15 | 9 / 3 / 4 ▏ 1 / 7 / 9 | 7 / 1 / 3 ▏ 1 / 6 / 6 | 6 / 1 / 3 ▏ 0 / 4 / 4 | 3 / 0 / 2 ▏ 0 / 2 / 3 | 3 / 0 / 2 ▏ 0 / 1 / 1 |
| 1.5 | 2 / 1 / 2 ▏ 1 / 6 / 6 | 2 / 1 / 2 ▏ 1 / 6 / 4 | 1 / 0 / 1 ▏ 1 / 5 / 1 | 1 / 0 / 1 ▏ 1 / 3 / 1 | 1 / 0 / 1 ▏ 0 / 1 / 0 | 1 / 0 / 1 ▏ 0 / 0 / 0 |
| 1.75 | 0 / 0 / 0 ▏ 1 / 6 / 2 | 0 / 0 / 0 ▏ 1 / 6 / 2 | 0 / 0 / 0 ▏ 1 / 5 / 1 | 0 / 0 / 0 ▏ 1 / 1 / 0 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 0 / 0 / 0 |
| 2.0 | 0 / 0 / 0 ▏ 1 / 3 / 0 | 0 / 0 / 0 ▏ 1 / 2 / 0 | 0 / 0 / 0 ▏ 1 / 2 / 0 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 0 / 0 / 0 | 0 / 0 / 0 ▏ 0 / 0 / 0 |

### the weak side must be the lower one; candidates passing stage 11's two checks (reddish at all; the barrel ends where its row says)

| S \ W | 0.35 | 0.5 | 0.65 | 0.8 | 0.95 | 1.05 |
|---|---|---|---|---|---|---|
| 1.15 | 11 / 2 / 8 ▏ 1 / 4 / 11 | 11 / 2 / 8 ▏ 1 / 4 / 6 | 11 / 2 / 8 ▏ 1 / 3 / 5 | 11 / 2 / 8 ▏ 0 / 2 / 4 | 10 / 2 / 7 ▏ 0 / 2 / 0 | 6 / 1 / 3 ▏ 0 / 1 / 0 |
| 1.3 | 4 / 0 / 3 ▏ 1 / 2 / 3 | 4 / 0 / 3 ▏ 1 / 2 / 2 | 4 / 0 / 3 ▏ 1 / 1 / 2 | 4 / 0 / 3 ▏ 0 / 0 / 0 | 2 / 0 / 1 ▏ 0 / 0 / 0 | 2 / 0 / 1 ▏ 0 / 0 / 0 |
| 1.5 | 1 / 0 / 1 ▏ 1 / 0 / 1 | 1 / 0 / 1 ▏ 1 / 0 / 1 | 1 / 0 / 1 ▏ 1 / 0 / 0 | 1 / 0 / 1 ▏ 1 / 0 / 0 | 1 / 0 / 1 ▏ 0 / 0 / 0 | 1 / 0 / 1 ▏ 0 / 0 / 0 |
| 1.75 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 0 / 0 / 0 |
| 2.0 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 0 / 0 / 0 | 0 / 0 / 0 ▏ 0 / 0 / 0 |

### either side may be the weak one; candidates before stage 11's two checks

| S \ W | 0.35 | 0.5 | 0.65 | 0.8 | 0.95 | 1.05 |
|---|---|---|---|---|---|---|
| 1.15 | 23 / 8 / 9 ▏ 1 / 20 / 49 | 23 / 7 / 9 ▏ 1 / 18 / 30 | 22 / 6 / 8 ▏ 1 / 16 / 20 | 21 / 6 / 8 ▏ 1 / 12 / 11 | 19 / 5 / 8 ▏ 1 / 7 / 6 | 10 / 3 / 4 ▏ 1 / 5 / 3 |
| 1.3 | 12 / 4 / 3 ▏ 1 / 13 / 28 | 13 / 4 / 4 ▏ 1 / 11 / 19 | 11 / 2 / 3 ▏ 1 / 11 / 15 | 10 / 2 / 3 ▏ 1 / 8 / 9 | 5 / 1 / 2 ▏ 1 / 5 / 3 | 5 / 1 / 2 ▏ 1 / 1 / 1 |
| 1.5 | 4 / 2 / 2 ▏ 1 / 7 / 15 | 4 / 2 / 2 ▏ 1 / 7 / 12 | 3 / 1 / 1 ▏ 1 / 6 / 7 | 3 / 1 / 1 ▏ 1 / 3 / 4 | 2 / 1 / 1 ▏ 1 / 1 / 0 | 1 / 0 / 1 ▏ 1 / 0 / 0 |
| 1.75 | 0 / 0 / 0 ▏ 1 / 6 / 10 | 0 / 0 / 0 ▏ 1 / 6 / 10 | 0 / 0 / 0 ▏ 1 / 5 / 6 | 0 / 0 / 0 ▏ 1 / 1 / 3 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 1 / 0 / 0 |
| 2.0 | 0 / 0 / 0 ▏ 1 / 3 / 7 | 0 / 0 / 0 ▏ 1 / 2 / 7 | 0 / 0 / 0 ▏ 1 / 2 / 4 | 0 / 0 / 0 ▏ 1 / 0 / 3 | 0 / 0 / 0 ▏ 0 / 0 / 0 | 0 / 0 / 0 ▏ 0 / 0 / 0 |

### the weak side must be the lower one; candidates before stage 11's two checks

| S \ W | 0.35 | 0.5 | 0.65 | 0.8 | 0.95 | 1.05 |
|---|---|---|---|---|---|---|
| 1.15 | 12 / 2 / 8 ▏ 1 / 10 / 26 | 12 / 2 / 8 ▏ 1 / 10 / 19 | 12 / 2 / 8 ▏ 1 / 9 / 14 | 11 / 2 / 8 ▏ 1 / 8 / 9 | 10 / 2 / 7 ▏ 1 / 5 / 0 | 6 / 1 / 3 ▏ 1 / 2 / 0 |
| 1.3 | 4 / 0 / 3 ▏ 1 / 6 / 14 | 4 / 0 / 3 ▏ 1 / 6 / 11 | 4 / 0 / 3 ▏ 1 / 5 / 8 | 4 / 0 / 3 ▏ 1 / 2 / 4 | 2 / 0 / 1 ▏ 1 / 1 / 0 | 2 / 0 / 1 ▏ 1 / 0 / 0 |
| 1.5 | 1 / 0 / 1 ▏ 1 / 4 / 11 | 1 / 0 / 1 ▏ 1 / 4 / 10 | 1 / 0 / 1 ▏ 1 / 2 / 6 | 1 / 0 / 1 ▏ 1 / 1 / 3 | 1 / 0 / 1 ▏ 1 / 0 / 0 | 1 / 0 / 1 ▏ 1 / 0 / 0 |
| 1.75 | 0 / 0 / 0 ▏ 1 / 0 / 8 | 0 / 0 / 0 ▏ 1 / 0 / 8 | 0 / 0 / 0 ▏ 1 / 0 / 5 | 0 / 0 / 0 ▏ 1 / 0 / 3 | 0 / 0 / 0 ▏ 1 / 0 / 0 | 0 / 0 / 0 ▏ 1 / 0 / 0 |
| 2.0 | 0 / 0 / 0 ▏ 1 / 0 / 7 | 0 / 0 / 0 ▏ 1 / 0 / 7 | 0 / 0 / 0 ▏ 1 / 0 / 4 | 0 / 0 / 0 ▏ 1 / 0 / 3 | 0 / 0 / 0 ▏ 0 / 0 / 0 | 0 / 0 / 0 ▏ 0 / 0 / 0 |

## Every place off a barrel at the loosest setting (1.15, 0.35, any), passing the two checks, for today

What stands there was named by looking at the crops (`look.py`).

| frame | kind | what | color | x, row | strength | upper - stripe | lower - stripe | the largest S and W that still admit it (either side) |
|---|---|---|---|---|---|---|---|---|
| both_abpgray_clutter_01 | barrel frame | pill blister pack | blue | 456, 149 | 1.38 | -1.23 | -1.52 | S 1.3, W 0.95 |
| both_abpgray_neg_02 | cluttered empty | pill blister pack | blue | 459, 124 | 1.37 | -1.10 | -1.35 | S 1.3, W 0.95 |
| both_abpgray_neg_02 | cluttered empty | pill blister pack | blue | 507, 121 | 1.18 | -1.04 | -1.28 | S 1.15, W 0.8 |
| both_abpgray_occl_02 | barrel frame | pill blister pack | blue | 530, 153 | 1.26 | -1.34 | -1.02 | S 1.15, W 0.8 |
| campus_light_held_01 | barrel frame | small tube with an orange base and a blue-white label | blue | 442, 138 | 1.41 | -1.70 | -0.90 | S 1.3, W 0.65 |
| campus_light_neg_05 | clean empty | small tube with an orange base and a blue-white label | blue | 441, 138 | 2.02 | -2.47 | -1.48 | S 2.0, W 0.8 |
| lampcool3_wood_occl_02 | barrel frame | a barrel, read in the other color (half hidden, or cut by the frame) | blue | 198, 129 | 1.45 | -0.51 | -1.65 | S 1.5, W 0.35 |
| lampcool6_bathtile_clutter_01 | barrel frame | the red jar with the teal label | orange | 526, 119 | 1.17 | +0.64 | +1.28 | S 1.15, W 0.5 |
| lampcool6_glass_neg_02 | cluttered empty | the red jar with the teal label | blue | 585, 129 | 2.04 | -0.81 | -2.09 | S 2.0, W 0.65 |
| lampcool6_ottoman_occl_02 | barrel frame | a barrel, read in the other color (half hidden, or cut by the frame) | blue | 246, 145 | 1.42 | -0.59 | -2.21 | S 1.5, W 0.5 |
| lampcool6_wood_clutter_01 | barrel frame | the orange-brown box with the barcode label, above the striped pouch | blue | 156, 122 | 1.12 | -0.67 | -1.19 | S 1.15, W 0.35 |
| lampcool6_wood_occl_01 | barrel frame | small bottle at the back of the wood desk | blue | 418, 129 | 1.12 | -1.58 | -0.56 | S 1.15, W 0.35 |
| lampcool6_wood_occl_01 | barrel frame | the orange-brown box with the barcode label, above the striped pouch | blue | 151, 120 | 1.15 | -1.16 | -1.08 | S 1.15, W 0.35 |
| lampmid3_bathtile_clutter_01 | barrel frame | the red jar with the teal label | orange | 521, 118 | 1.46 | +1.07 | +1.48 | S 1.5, W 0.5 |
| lampmid3_bathtile_clutter_01 | barrel frame | the red jar with the teal label | orange | 552, 119 | 1.19 | +1.00 | +1.20 | S 1.15, W 0.65 |
| lampmid3_bathtile_neg_02 | cluttered empty | the red jar with the teal label | blue | 556, 127 | 1.11 | -0.51 | -1.29 | S 1.15, W 0.35 |
| lampmid3_bathtile_occl_02 | barrel frame | the red jar with the teal label | orange | 526, 118 | 1.40 | +1.15 | +1.47 | S 1.3, W 0.8 |
| lampmid3_bathtile_occl_02 | barrel frame | the red jar with the teal label | blue | 553, 127 | 1.13 | -0.50 | -1.25 | S 1.15, W 0.35 |
| lampmid3_bathtile_touch_01 | barrel frame | the dark cabinet base above a barrel | orange | 310, 114 | 1.16 | +0.52 | +1.23 | S 1.15, W 0.35 |
| lampmid3_glass_neg_02 | cluttered empty | the red jar with the teal label | blue | 588, 129 | 1.82 | -0.81 | -2.07 | S 1.75, W 0.65 |
| lampmid3_wood_occl_01 | barrel frame | the dark pouch lying on the warm wood desk (wood above and below it) | orange | 161, 193 | 1.18 | +0.48 | +1.25 | S 1.15, W 0.35 |
| lampmid6_glass_neg_02 | cluttered empty | the red jar with the teal label | blue | 584, 130 | 1.97 | -0.84 | -2.11 | S 2.0, W 0.65 |
| lampmid6_glass_occl_02 | barrel frame | the red jar with the teal label | blue | 578, 129 | 1.70 | -0.70 | -1.82 | S 1.75, W 0.5 |
| lampmid6_wood_occl_01 | barrel frame | the dark pouch lying on the warm wood desk (wood above and below it) | orange | 149, 195 | 1.18 | +0.37 | +1.35 | S 1.15, W 0.35 |
| lampwarm3_wood_clutter_01 | barrel frame | the dark pouch lying on the warm wood desk (wood above and below it) | orange | 175, 192 | 1.25 | +0.65 | +1.35 | S 1.15, W 0.5 |
| lampwarm3_wood_neg_02 | cluttered empty | the dark pouch lying on the warm wood desk (wood above and below it) | orange | 125, 196 | 1.43 | +0.68 | +1.46 | S 1.15, W 0.5 |
| lampwarm3_wood_occl_01 | barrel frame | the dark pouch lying on the warm wood desk (wood above and below it) | orange | 178, 194 | 1.35 | +0.76 | +1.42 | S 1.3, W 0.65 |
| lampwarm3_wood_occl_01 | barrel frame | the dark pouch lying on the warm wood desk (wood above and below it) | orange | 120, 197 | 1.42 | +0.66 | +1.44 | S 1.15, W 0.35 |
| lampwarm3_wood_occl_02 | barrel frame | a barrel, read in the other color (half hidden, or cut by the frame) | blue | 204, 129 | 1.18 | -0.39 | -1.43 | S 1.15, W 0.35 |
| lampwarm6_glass_neg_02 | cluttered empty | the red jar with the teal label | blue | 581, 129 | 1.71 | -0.64 | -1.78 | S 1.75, W 0.5 |
| lampwarm6_glass_occl_02 | barrel frame | the red jar with the teal label | blue | 581, 130 | 1.83 | -0.55 | -1.82 | S 1.75, W 0.65 |
| lampwarm6_wood_cluster_01 | barrel frame | the far edge of the wood desk (dark gap, wood below) | orange | 340, 114 | 1.25 | +0.40 | +1.46 | S 1.15, W 0.35 |
| lampwarm6_wood_core_01 | barrel frame | the far edge of the wood desk (dark gap, wood below) | orange | 405, 111 | 1.16 | +0.76 | +1.40 | S 1.15, W 0.35 |
| lampwarm6_wood_held_01 | barrel frame | the far edge of the wood desk (dark gap, wood below) | orange | 411, 112 | 1.12 | +0.57 | +1.07 | S 1.15, W 0.35 |
| lampwarm6_wood_neg_02 | cluttered empty | the dark pouch lying on the warm wood desk (wood above and below it) | orange | 79, 197 | 1.33 | +0.64 | +1.39 | S 1.3, W 0.35 |
| lampwarm6_wood_occl_01 | barrel frame | the dark pouch lying on the warm wood desk (wood above and below it) | orange | 84, 198 | 1.28 | +0.53 | +1.25 | S 1.3, W 0.35 |
| lampwarm6_wood_occl_01 | barrel frame | the far edge of the wood desk (dark gap, wood below) | orange | 404, 112 | 1.19 | +0.84 | +1.16 | S 1.15, W 0.35 |
| lampwarm6_wood_occl_01 | barrel frame | the far edge of the wood desk (dark gap, wood below) | orange | 338, 113 | 1.17 | +0.51 | +1.31 | S 1.15, W 0.35 |
| lampwarm6_wood_touch_02 | barrel frame | the far edge of the wood desk (dark gap, wood below) | orange | 412, 112 | 1.18 | +0.75 | +1.24 | S 1.15, W 0.5 |
| overheaddim_palewood_core_01 | barrel frame | a red thing above an orange barrel | orange | 171, 129 | 1.11 | +1.30 | +0.55 | S 1.15, W 0.35 |
| overheaddim_palewood_edge_01 | barrel frame | a barrel, read in the other color (half hidden, or cut by the frame) | orange | 14, 146 | 1.38 | +0.84 | +2.39 | S 1.3, W 0.35 |
| window_abpwhite_occlx_10 | barrel frame | cardboard above two orange barrels | orange | 128, 114 | 1.29 | +0.42 | +1.40 | S 1.3, W 0.35 |
| window_black_far_01 | barrel frame | a barrel, read in the other color (half hidden, or cut by the frame) | blue | 301, 153 | 1.15 | -1.52 | -0.63 | S 1.15, W 0.35 |
| window_glass_neg_02 | cluttered empty | the red jar with the teal label | blue | 588, 129 | 1.86 | -0.80 | -2.08 | S 2.0, W 0.35 |
| window_glass_occlx_16 | cluttered empty | dark tin with a yellow thing on it | blue | 356, 124 | 1.71 | -0.90 | -1.56 | S 1.75, W 0.65 |
