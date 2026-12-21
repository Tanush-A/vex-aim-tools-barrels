# M1a: the fitted distance T, leaving one place out; the stop conditions (measured; nothing judged)

Made by `experiments/2026-12-20_m1a_table_far/fit.py` from `measure.json.gz`. Window `w35`, distance `hs`, grid (2, 4, 6, 8, 12).

## 1. Where the window paints the table itself, and J(T) = right pixels kept minus mid-zone pixels kept

| family | place | class | band px per frame | J(2) | J(4) | J(6) | J(8) | J(12) |
|---|---|---|---|---|---|---|---|---|
| C | home_bathtile | orange | 8,039 | +0.58 | +0.79 | +0.83 | +0.84 | +0.79 |
| C | home_glass | blue | 26,972 | +0.42 | +0.69 | +0.74 | +0.67 | +0.50 |
| C | home_wooddesk | orange | 28,766 | +0.72 | +0.50 | +0.28 | +0.16 | +0.00 |
| C | uc_palewood | orange | 2,926 | +0.70 | +0.64 | +0.61 | +0.53 | +0.37 |
| N | abp_white | blue | 1,909 | +0.16 | +0.24 | +0.30 | +0.33 | +0.34 |
| N | home_glass | blue | 14,461 | +0.46 | +0.64 | +0.73 | +0.74 | +0.65 |
| N | home_ottoman | blue | 6,897 | +0.64 | +0.54 | +0.45 | +0.40 | +0.26 |
| N | home_wooddesk | orange | 5,503 | +0.83 | +0.78 | +0.54 | +0.36 | +0.06 |
| N | uc_palewood | orange | 2,108 | +0.86 | +0.87 | +0.87 | +0.86 | +0.83 |

## 2. The score of each T and the pick, all places and leaving one out

| left out | pairs | T = 2 | T = 4 | T = 6 | T = 8 | T = 12 | pick |
|---|---|---|---|---|---|---|---|
| none | 9 | +0.595 | +0.632 | +0.594 | +0.543 | +0.423 | **4** |
| abp_gray | 9 | +0.595 | +0.632 | +0.594 | +0.543 | +0.423 | **4** |
| abp_white | 8 | +0.650 | +0.682 | +0.631 | +0.569 | +0.433 | **4** |
| campus_study | 9 | +0.595 | +0.632 | +0.594 | +0.543 | +0.423 | **4** |
| home_bathtile | 8 | +0.597 | +0.613 | +0.564 | +0.506 | +0.377 | **4** |
| home_black | 9 | +0.595 | +0.632 | +0.594 | +0.543 | +0.423 | **4** |
| home_glass | 7 | +0.640 | +0.622 | +0.554 | +0.497 | +0.380 | **2** |
| home_ottoman | 8 | +0.589 | +0.644 | +0.612 | +0.561 | +0.444 | **4** |
| home_white | 9 | +0.595 | +0.632 | +0.594 | +0.543 | +0.423 | **4** |
| home_wooddesk | 7 | +0.544 | +0.631 | +0.646 | +0.623 | +0.535 | **6** |
| uc_palewood | 7 | +0.543 | +0.596 | +0.553 | +0.500 | +0.373 | **4** |

Every fold picks the same T as all places together: **False**. The folds differ: the judged run uses each place's own held-out T.

## 3. By place: the chance that a right pixel is farther from the table than a pixel of everything else (mid + far)

Pooled inside the place only. 0.5 = a coin; under 0.5 = everything else is the farther one. `-` = too few pixels (under 200 of either kind).

| family | place | class | right px per frame | everything else px per frame | hs | ab | med_ab | med_abz |
|---|---|---|---|---|---|---|---|---|
| C | abp_gray | orange | 15.2 | 8.5 | - | - | - | - |
| C | abp_gray | blue | 66.2 | 2,094 | 0.66 | 0.75 | 0.75 | 0.70 |
| C | abp_white | orange | 3.0 | 11,045 | - | - | - | - |
| C | abp_white | blue | 18.2 | 3,770 | 0.67 | 0.71 | 0.63 | 0.64 |
| C | campus_study | orange | 30.2 | 154 | 0.54 | 0.81 | 0.80 | 0.87 |
| C | campus_study | blue | 83.0 | 6,356 | 0.77 | 0.80 | 0.80 | 0.81 |
| C | home_bathtile | orange | 537 | 67,560 | 0.95 | 0.97 | 0.97 | 0.96 |
| C | home_bathtile | blue | 579 | 112 | 0.50 | 0.76 | 0.75 | 0.74 |
| C | home_black | orange | 3,271 | 137 | 0.12 | 0.45 | 0.91 | 0.50 |
| C | home_black | blue | 1,575 | 609 | 0.49 | 0.96 | 0.96 | 0.96 |
| C | home_glass | orange | 2.9 | 421 | - | - | - | - |
| C | home_glass | blue | 12.7 | 63,601 | 0.90 | 0.90 | 0.85 | 0.85 |
| C | home_ottoman | orange | 3,714 | 2,999 | 0.48 | 0.55 | 0.93 | 0.32 |
| C | home_ottoman | blue | 572 | 656 | 0.73 | 0.60 | 0.67 | 0.67 |
| C | home_white | orange | 0.0 | 90.8 | - | - | - | - |
| C | home_white | blue | 61.2 | 41,646 | 0.75 | 0.67 | 0.85 | 0.54 |
| C | home_wooddesk | orange | 650 | 84,512 | 0.87 | 0.91 | 0.81 | 0.83 |
| C | home_wooddesk | blue | 2,757 | 973 | 0.32 | 0.33 | 0.49 | 0.32 |
| C | uc_palewood | orange | 14.6 | 1,759 | - | - | - | - |
| C | uc_palewood | blue | 130 | 2,162 | 0.49 | 0.19 | 0.15 | 0.31 |
| N | abp_gray | orange | 119 | 35.6 | 0.92 | 0.91 | 0.91 | 0.97 |
| N | abp_gray | blue | 165 | 10,644 | 0.79 | 0.83 | 0.83 | 0.81 |
| N | abp_white | orange | 2.9 | 8,467 | - | - | - | - |
| N | abp_white | blue | 17.2 | 6,715 | 0.76 | 0.75 | 0.67 | 0.66 |
| N | campus_study | orange | 14.0 | 170 | 0.54 | 0.77 | 0.76 | 0.85 |
| N | campus_study | blue | 74.9 | 5,694 | 0.74 | 0.79 | 0.79 | 0.80 |
| N | home_bathtile | orange | 650 | 14,812 | 0.95 | 0.98 | 0.98 | 0.97 |
| N | home_bathtile | blue | 300 | 1,469 | 0.51 | 0.61 | 0.57 | 0.60 |
| N | home_black | orange | 4,010 | 103 | 0.09 | 0.09 | 0.42 | 0.24 |
| N | home_black | blue | 1,496 | 3,254 | 0.97 | 0.99 | 0.91 | 0.98 |
| N | home_glass | orange | 2.6 | 481 | - | - | - | - |
| N | home_glass | blue | 13.8 | 19,228 | 0.92 | 0.91 | 0.89 | 0.88 |
| N | home_ottoman | orange | 3,367 | 710 | 0.35 | 0.47 | 0.87 | 0.38 |
| N | home_ottoman | blue | 587 | 21,707 | 0.82 | 0.83 | 0.83 | 0.85 |
| N | home_white | orange | 0.0 | 96.2 | - | - | - | - |
| N | home_white | blue | 62.1 | 42,598 | 0.43 | 0.65 | 0.80 | 0.50 |
| N | home_wooddesk | orange | 608 | 28,710 | 0.94 | 0.96 | 0.93 | 0.92 |
| N | home_wooddesk | blue | 1,356 | 10,395 | 0.41 | 0.60 | 0.57 | 0.58 |
| N | uc_palewood | orange | 461 | 936 | 0.96 | 0.97 | 0.96 | 0.97 |
| N | uc_palewood | blue | 57.6 | 21,094 | 0.51 | 0.77 | 0.72 | 0.76 |

## 4. The two pixel-level stop conditions, each place at its own held-out T

Stop 1: the rule keeps under 50 % of the wanted pixels on the barrels the base misses (pooled over the in-scope frames, per family). Stop 2: at some place over 50 % of everything else (mid + far) survives, and that is at least 1000 pixels per frame.

| family | missed barrels' wanted pixels | kept at the held-out T | stop 1 |
|---|---|---|---|
| C | 141,711 | 16 % | HIT |
| N | 30,716 | 71 % | no |

For information, the same barrel by barrel (each missed barrel once per frame; a barrel counts when the window adds at least 50 wanted pixels to it):

| family | missed barrels | with at least 50 added pixels | of them at least half kept | of them none kept (under 5 %) |
|---|---|---|---|---|
| C | 64 | 51 | 33 | 13 |
| N | 49 | 42 | 29 | 2 |

| family | place | T | class | everything else, px per frame | survives | px per frame left | stop 2 |
|---|---|---|---|---|---|---|---|
| C | abp_gray | 4 | orange | 8.5 | 96 % | 8.1 | no |
| C | abp_gray | 4 | blue | 2,094 | 85 % | 1,772 | HIT |
| C | abp_white | 4 | orange | 11,045 | 94 % | 10,398 | HIT |
| C | abp_white | 4 | blue | 3,770 | 99 % | 3,745 | HIT |
| C | campus_study | 4 | orange | 154 | 99 % | 152 | no |
| C | campus_study | 4 | blue | 6,356 | 93 % | 5,885 | HIT |
| C | home_bathtile | 4 | orange | 67,560 | 21 % | 13,862 | no |
| C | home_bathtile | 4 | blue | 112 | 100 % | 112 | no |
| C | home_black | 4 | orange | 137 | 100 % | 137 | no |
| C | home_black | 4 | blue | 609 | 99 % | 603 | no |
| C | home_glass | 2 | orange | 421 | 100 % | 421 | no |
| C | home_glass | 2 | blue | 63,601 | 52 % | 33,050 | HIT |
| C | home_ottoman | 4 | orange | 2,999 | 97 % | 2,902 | HIT |
| C | home_ottoman | 4 | blue | 656 | 100 % | 656 | no |
| C | home_white | 4 | orange | 90.8 | 100 % | 90.8 | no |
| C | home_white | 4 | blue | 41,646 | 100 % | 41,646 | HIT |
| C | home_wooddesk | 6 | orange | 84,512 | 1 % | 491 | no |
| C | home_wooddesk | 6 | blue | 973 | 81 % | 784 | no |
| C | uc_palewood | 4 | orange | 1,759 | 1 % | 9.4 | no |
| C | uc_palewood | 4 | blue | 2,162 | 100 % | 2,156 | HIT |
| N | abp_gray | 4 | orange | 35.6 | 98 % | 34.9 | no |
| N | abp_gray | 4 | blue | 10,644 | 58 % | 6,201 | HIT |
| N | abp_white | 4 | orange | 8,467 | 98 % | 8,290 | HIT |
| N | abp_white | 4 | blue | 6,715 | 70 % | 4,681 | HIT |
| N | campus_study | 4 | orange | 170 | 99 % | 168 | no |
| N | campus_study | 4 | blue | 5,694 | 96 % | 5,478 | HIT |
| N | home_bathtile | 4 | orange | 14,812 | 70 % | 10,357 | HIT |
| N | home_bathtile | 4 | blue | 1,469 | 100 % | 1,469 | HIT |
| N | home_black | 4 | orange | 103 | 100 % | 103 | no |
| N | home_black | 4 | blue | 3,254 | 40 % | 1,309 | no |
| N | home_glass | 2 | orange | 481 | 100 % | 481 | no |
| N | home_glass | 2 | blue | 19,228 | 52 % | 10,061 | HIT |
| N | home_ottoman | 4 | orange | 710 | 100 % | 710 | no |
| N | home_ottoman | 4 | blue | 21,707 | 6 % | 1,222 | no |
| N | home_white | 4 | orange | 96.2 | 100 % | 96.2 | no |
| N | home_white | 4 | blue | 42,598 | 100 % | 42,598 | HIT |
| N | home_wooddesk | 6 | orange | 28,710 | 2 % | 533 | no |
| N | home_wooddesk | 6 | blue | 10,395 | 95 % | 9,917 | HIT |
| N | uc_palewood | 4 | orange | 936 | 4 % | 40.0 | no |
| N | uc_palewood | 4 | blue | 21,094 | 100 % | 21,094 | HIT |

Family C: stop 1 HIT; stop 2 hit at 7 of 10 places (abp_gray, abp_white, campus_study, home_glass, home_ottoman, home_white, uc_palewood).
Family N: stop 1 not hit; stop 2 hit at 8 of 10 places (abp_gray, abp_white, campus_study, home_bathtile, home_glass, home_white, home_wooddesk, uc_palewood).

## 5. The barrels the bases miss in the five warm-lamp sets, one by one

Parts' pixels in their own colors: painted by the fixed colors; added by `w35`; of the added, far from the table at the held-out T.

| family | frame | barrel | flags | part px | fixed | + w35 | of it far | reader |
|---|---|---|---|---|---|---|---|---|
| C | 4A8B_lampwarm3_wood_cluster_01 | orange #1 (missed) | plain | 1786 | 41 % | 36 % | 0 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm3_wood_core_01 | orange #0 (off) | truncated | 4278 | 10 % | 66 % | 0 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm3_wood_held_01 | blue #0 (missed) | held, no_stripe, truncated | 43172 | 0 % | 11 % | 0 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm3_wood_occl_01 | blue #0 (missed) | bottom_estimated, occluded | 1066 | 10 % | 3 % | 97 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm3_wood_occl_02 | orange #0 (missed) | bottom_estimated, occluded | 900 | 10 % | 33 % | 1 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm3_wood_occl_04 | orange #0 (off) | bottom_estimated, no_stripe, occluded | 1692 | 13 % | 27 % | 19 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm6_bathtile_occl_02 | orange #0 (missed) | occluded | 504 | 35 % | 36 % | 30 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm6_ottoman_clutter_01 | blue #1 (missed) | occluded | 999 | 9 % | 31 % | 100 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm6_ottoman_touch_01 | blue #0 (missed) | plain | 1862 | 6 % | 51 % | 100 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm6_wood_close_01 | blue #0 (missed) | truncated | 25926 | 50 % | 38 % | 0 % | no answer, 1 close-ups masked |
| C | 4A8B_lampwarm6_wood_clutter_01 | orange #1 (missed) | occluded | 1014 | 43 % | 27 % | 1 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm6_wood_core_01 | orange #0 (missed) | truncated | 4278 | 50 % | 24 % | 2 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm6_wood_held_01 | blue #0 (missed) | held, no_stripe, truncated | 43172 | 0 % | 4 % | 4 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm6_wood_occl_01 | blue #0 (missed) | bottom_estimated, occluded | 1066 | 14 % | 1 % | 67 % | ok, 0 close-ups masked |
| C | 4A8B_lampwarm6_wood_occl_04 | orange #0 (off) | bottom_estimated, no_stripe, occluded | 1692 | 21 % | 19 % | 27 % | ok, 0 close-ups masked |
| N | 4A8B_lampwarm3_wood_cluster_01 | orange #1 (missed) | plain | 1786 | 35 % | 50 % | 38 % | ok, 0 close-ups masked |
| N | 4A8B_lampwarm3_wood_core_01 | orange #0 (off) | truncated | 4278 | 5 % | 76 % | 33 % | ok, 0 close-ups masked |
| N | 4A8B_lampwarm3_wood_occl_01 | blue #0 (missed) | bottom_estimated, occluded | 1066 | 21 % | 9 % | 100 % | ok, 0 close-ups masked |
| N | 4A8B_lampwarm3_wood_occl_02 | orange #0 (missed) | bottom_estimated, occluded | 900 | 8 % | 29 % | 8 % | ok, 0 close-ups masked |
| N | 4A8B_lampwarm3_wood_occl_04 | orange #0 (missed) | bottom_estimated, no_stripe, occluded | 1692 | 28 % | 20 % | 1 % | ok, 0 close-ups masked |
| N | 4A8B_lampwarm6_bathtile_occl_02 | orange #0 (missed) | occluded | 504 | 18 % | 18 % | 84 % | ok, 0 close-ups masked |
| N | 4A8B_lampwarm6_ottoman_clutter_01 | blue #1 (missed) | occluded | 999 | 17 % | 50 % | 48 % | ok, 0 close-ups masked |
| N | 4A8B_lampwarm6_ottoman_touch_01 | blue #0 (missed) | plain | 1862 | 16 % | 69 % | 76 % | ok, 0 close-ups masked |
| N | 4A8B_lampwarm6_wood_cluster_01 | orange #3 (missed) | plain | 1376 | 66 % | 19 % | 54 % | ok, 0 close-ups masked |
| N | 4A8B_lampwarm6_wood_core_01 | orange #0 (missed) | truncated | 4278 | 47 % | 26 % | 42 % | ok, 0 close-ups masked |
| N | 4A8B_lampwarm6_wood_occl_01 | blue #0 (missed) | bottom_estimated, occluded | 1066 | 22 % | 8 % | 100 % | ok, 0 close-ups masked |
| N | 4A8B_lampwarm6_wood_occl_04 | orange #0 (missed) | bottom_estimated, no_stripe, occluded | 1692 | 34 % | 15 % | 0 % | ok, 0 close-ups masked |
