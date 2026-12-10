# R6 rank 5, step 1: the glare-proof statistic against today's (measuring only)

261 train frames (ordinary). LR = today's stage 11 strength; G2 = paint difference / max(chroma, 20) (the candidate statistic); G1 = paint difference / brightness (the report's wording, reported only). Definitions: PREREG.md.

## 1. Barrels against the strongest glare or smear (the three glossy places)

Per place: barrels (per frame), readable (some point in the box passes today's share test); for each statistic the strongest glare-or-smear negative point N and how many barrels are above it (C); then the strongest negative of any kind and the barrels above it.

| place | barrels | readable | N LR | C LR | N G2 | C G2 | N G1 | C G1 | any-neg LR | above | any-neg G2 | above | any-neg G1 | above |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| home_black | 26 | 20 | 0.000 | 20 | 0.000 | 20 | 0.000 | 20 | 0.000 | 20 | 0.000 | 20 | 0.000 | 20 |
| home_glass | 75 | 70 | 1.419 | 70 | 0.520 | 63 | 0.396 | 70 | 1.528 | 69 | 0.520 | 63 | 0.396 | 70 |
| abp_gray | 16 | 14 | 1.140 | 14 | 0.332 | 13 | 0.313 | 14 | 1.140 | 14 | 0.332 | 13 | 0.313 | 14 |

Sum of C: LR 104, G2 96, G1 104. **S1** (G2 minus LR, stop if under 3): -8 -> STOP.

Strongest negative by kind (LR / G2 / G1):

| place | smear | glare-like | empty frame | other |
|---|---|---|---|---|
| home_black | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 |
| home_glass | 0.00 / 0.00 / 0.00 | 1.29 / 0.37 / 0.21 | 1.42 / 0.52 / 0.40 | 1.53 / 0.44 / 0.37 |
| abp_gray | 0.00 / 0.00 / 0.00 | 1.14 / 0.33 / 0.31 | 1.14 / 0.24 / 0.22 | 1.11 / 0.22 / 0.25 |

## 2. The fit rule in-sample and S2

g_min fitted on every train place, brightness 1 left out: **0.62**.

The strongest non-barrel route candidates that pass measure (what sets g_min):

| G2 | frame | color | row | x |
|---|---|---|---|---|
| 0.614 | 4A8B_lampcool3_wood_occl_01 | orange | 131 | 230 |
| 0.541 | 4A8B_lampcool6_wood_occl_01 | orange | 131 | 225 |
| 0.344 | 4A8B_lampcool6_glass_occl_02 | blue | 128 | 588 |
| 0.335 | 4A8B_window_abpwhite_occlx_15 | blue | 150 | 388 |
| 0.326 | 4A8B_lampcool6_glass_neg_02 | blue | 128 | 588 |
| 0.286 | 4A8B_campus_light_clutter_02 | orange | 158 | 199 |
| 0.274 | 4A8B_lampcool6_wood_occl_01 | orange | 130 | 255 |
| 0.273 | 4A8B_window_glass_occlx_16 | blue | 176 | 246 |

**S2** (today-missed barrel-frames at the three places that the in-sample rule admits; stop if under 3): 0 -> STOP.

| frame | barrel | state | LR | G2 best route |
|---|---|---|---|---|

All places, brightness 1 left out: 0 today-missed barrel-frames admitted in-sample; brightness 1 alone: 0.

## 3. Every barrel today misses at the three places

| frame | barrel | state | readable | clipped share | LR | G2 | G1 | best route candidate (G2, reasons) |
|---|---|---|---|---|---|---|---|---|
| 4A8B_window_black_close_02 | orange [0, 132, 51, 207] | missed | True | 0.07 | 1.0045 | 0.4976 | 0.3055 | 0.483 passes |
| 4A8B_window_black_close_02 | blue [5, 127, 74, 186] | missed | True | 0.05 | 0.9607 | 0.4043 | 0.2361 | none |
| 4A8B_window_black_cluster_01 | blue [206, 122, 263, 182] | missed | True | 0.06 | 1.1024 | 0.6099 | 0.3882 | 0.610 orange_min |
| 4A8B_window_black_cluster_01 | orange [256, 119, 305, 173] | missed | True | 0.19 | 0.619 | 0.3842 | 0.2079 | 0.384 orange_min |
| 4A8B_window_black_cluster_01 | orange [350, 128, 418, 199] | missed | True | 0.16 | 1.0809 | 0.533 | 0.3484 | 0.523 passes |
| 4A8B_window_black_cluster_01 | blue [418, 129, 485, 203] | missed | True | 0.06 | 1.1086 | 0.685 | 0.3964 | 0.668 orange_min |
| 4A8B_window_black_clutter_02 | blue [0, 135, 73, 212] | missed | True | 0.07 | 1.5417 | 0.7577 | 0.4981 | 0.652 orange_min |
| 4A8B_window_black_clutter_02 | orange [246, 108, 276, 140] | missed | False | 0.53 | None | None | None | none |
| 4A8B_window_black_clutter_02 | orange [530, 144, 640, 247] | off | True | 0.24 | 1.445 | 0.5384 | 0.4424 | 0.438 found_already |
| 4A8B_window_black_far_01 | blue [194, 115, 239, 160] | missed | True | 0.08 | 0.9655 | 0.5752 | 0.338 | 0.575 orange_min |
| 4A8B_window_black_far_01 | orange [279, 112, 323, 157] | missed | True | 0.10 | 0.8573 | 0.5125 | 0.2955 | 0.512 orange_min |
| 4A8B_window_black_far_01 | orange [366, 114, 412, 158] | off | True | 0.06 | 1.2589 | 0.5908 | 0.4051 | 0.581 passes |
| 4A8B_window_black_far_01 | blue [508, 116, 565, 166] | missed | True | 0.03 | 1.3718 | 0.7732 | 0.4779 | 0.748 orange_min |
| 4A8B_window_black_held_01 | orange [0, 132, 48, 208] | missed | True | 0.05 | 0.9745 | 0.518 | 0.3013 | 0.505 passes |
| 4A8B_window_black_held_01 | blue [3, 127, 73, 189] | missed | True | 0.04 | 0.9219 | 0.392 | 0.2227 | none |
| 4A8B_window_black_occl_02 | blue [269, 156, 378, 273] | missed | True | 0.14 | 1.0054 | 0.3857 | 0.2846 | 0.367 orange_min |
| 4A8B_window_black_occl_02 | orange [271, 122, 327, 178] | missed | False | 0.27 | None | None | None | none |
| 4A8B_window_black_occl_03 | blue [270, 157, 376, 275] | missed | True | 0.13 | 1.0291 | 0.3806 | 0.2855 | 0.373 orange_min |
| 4A8B_window_black_occl_03 | orange [283, 121, 338, 178] | missed | False | 0.29 | None | None | None | none |
| 4A8B_window_black_occl_04 | orange [267, 129, 334, 193] | missed | False | 0.16 | None | None | None | none |
| 4A8B_window_black_touch_02 | orange [304, 136, 384, 219] | missed | True | 0.08 | 1.4565 | 0.6442 | 0.4613 | 0.546 orange_min |
| 4A8B_window_glass_occl_02 | blue [254, 114, 300, 163] | off | True | 0.00 | 1.7412 | 0.5808 | 0.6638 | 0.371 found_already |
| 4A8B_both_abpgray_clutter_01 | orange [205, 114, 246, 158] | off | True | 0.05 | 2.8552 | 0.6134 | 0.8044 | 0.315 orange_min |

## 4. Known limits

- Clipped glare: 4 barrels at the three places have at least 20 % clipped pixels in their box; readable 1; median G2 of those 0.5384 against 0.644 for the rest.
- Mirror image in glass: strongest smear G2 0.000; glass barrels below it: 0 of 70 readable.

## 5. Every place (context): barrels above the strongest negative of any kind

| place | barrels | readable | any-neg LR | above | any-neg G2 | above | today missed or off | admitted in-sample (G2 >= g_min) |
|---|---|---|---|---|---|---|---|---|
| *brightness 1 left out* | | | | | | | | |
| abp_gray | 16 | 14 | 1.140 | 14 | 0.332 | 13 | 1 | 0 |
| abp_white | 32 | 26 | 1.055 | 24 | 0.467 | 21 | 5 | 0 |
| campus_study | 35 | 32 | 1.272 | 31 | 0.185 | 32 | 0 | 0 |
| home_bathtile | 60 | 56 | 1.099 | 50 | 0.813 | 0 | 6 | 0 |
| home_black | 26 | 20 | 0.000 | 20 | 0.000 | 20 | 21 | 0 |
| home_glass | 75 | 70 | 1.528 | 69 | 0.520 | 63 | 1 | 0 |
| home_ottoman | 60 | 43 | 0.736 | 41 | 0.237 | 21 | 28 | 0 |
| home_white | 29 | 26 | 0.000 | 26 | 0.000 | 26 | 1 | 0 |
| home_wooddesk | 126 | 107 | 1.000 | 92 | 0.080 | 35 | 47 | 0 |
| uc_palewood | 15 | 13 | 1.690 | 11 | 0.332 | 11 | 2 | 0 |
| *brightness 1 only* | | | | | | | | |
| home_wooddesk | 63 | 0 | 0.842 | 0 | 0.087 | 0 | 63 | 0 |

## 6. The guard question (rule B)

Today's painted stage-11 candidates (brightness 1 left out): 142 on a true barrel of their color, 1 on none. Floor = lowest G2 on a barrel - 0.01 = -0.002; it would refuse 0 of the 1 -> rule B is NOT judged (fewer than 2).

| frame | color | row | x | LR | G2 |
|---|---|---|---|---|---|
| 4A8B_lampcool6_glass_occl_02 | blue | 129 | 574 | 1.0738 | 0.1972 |
