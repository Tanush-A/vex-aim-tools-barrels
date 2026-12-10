# Where the add pass helps: R1A0 against R1

CONTROL: R1 + add-only pass of R1 itself on the same picture shot again with camera-like noise. No correction

Diagnosis only. 261 train frames, runs: clean + noise seeds [1, 2, 3, 4, 5, 6]. Counts are per frame (a barrel once per light), not placements.

**The test of part 1:** every box of R1 is in the output unchanged in 1827 of 1827 runs; every added box is on no box of R1 in 1827 of 1827 runs; barrels found by R1 and not by R1A0: 0.

**Totals, every train frame:** 261 frames, 537 barrels; found 384 -> 391 (clean); gained 7 clean, 2.5 mean of the noise seeds; boxes added 16 (clean), stray among them 8 clean, 7.2 noise mean, 3 on empty frames (clean); the base's own stray boxes 16 clean, 20.7 noise mean.

**Totals, brightness 1 left out:** 231 frames, 474 barrels; found 384 -> 391 (clean); gained 7 clean, 2.5 mean of the noise seeds; boxes added 16 (clean), stray among them 8 clean, 7.2 noise mean, 3 on empty frames (clean); the base's own stray boxes 16 clean, 20.7 noise mean.

### By condition (light and table), darkest first

| group | frames | barrels | gain | cast | warm | base found | gained (clean) | gained (noise mean) | stray added (clean) | stray added (noise mean) | of them on empty frames | base stray (clean) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lampcool1_wood | 10 | 21 | 3.73 | 1.04 | +0.07 | 0 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampmid1_wood | 10 | 21 | 3.65 | 1.05 | +0.09 | 0 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampwarm1_wood | 10 | 21 | 3.54 | 1.07 | +0.13 | 0 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampmid3_ottoman | 7 | 15 | 2.82 | 1.11 | +0.21 | 1 | 1 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampcool6_ottoman | 7 | 15 | 1.27 | 1.07 | +0.13 | 12 | 1 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampwarm6_ottoman | 7 | 15 | 1.24 | 1.33 | +0.56 | 10 | 0 | 0.2 | 0 | 0.0 | 0 | 1 |
| lampmid6_ottoman | 7 | 15 | 1.22 | 1.20 | +0.36 | 12 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampcool3_wood | 10 | 21 | 1.13 | 1.32 | +0.54 | 17 | 2 | 0.7 | 0 | 0.3 | 0 | 0 |
| lampmid3_wood | 10 | 21 | 1.05 | 1.45 | +0.73 | 14 | 0 | 0.3 | 0 | 0.0 | 0 | 1 |
| lampwarm3_wood | 10 | 21 | 1.03 | 1.65 | +0.99 | 13 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| campus_light | 21 | 35 | 1.02 | 1.04 | -0.00 | 35 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampmid6_glass | 7 | 15 | 1.01 | 1.03 | +0.02 | 15 | 0 | 0.0 | 1 | 0.5 | 1 | 2 |
| lampcool6_bathtile | 7 | 15 | 1.00 | 1.24 | +0.42 | 15 | 0 | 0.0 | 0 | 0.5 | 0 | 1 |
| lampwarm6_glass | 7 | 15 | 1.00 | 1.08 | +0.15 | 15 | 0 | 0.0 | 0 | 0.3 | 0 | 1 |
| lampmid3_glass | 7 | 15 | 1.00 | 1.06 | -0.08 | 15 | 0 | 0.0 | 1 | 0.3 | 1 | 1 |
| window_abpwhite | 17 | 32 | 1.00 | 1.06 | +0.12 | 27 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| both_abpgray | 8 | 16 | 1.00 | 1.14 | +0.12 | 15 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampcool6_glass | 7 | 15 | 1.00 | 1.10 | -0.17 | 15 | 0 | 0.0 | 1 | 0.2 | 1 | 0 |
| lampcool6_wood | 10 | 21 | 1.00 | 1.39 | +0.63 | 11 | 1 | 0.3 | 0 | 0.0 | 0 | 2 |
| lampmid3_bathtile | 7 | 15 | 1.00 | 1.52 | +0.84 | 14 | 0 | 0.0 | 3 | 2.8 | 0 | 2 |
| lampmid6_bathtile | 7 | 15 | 1.00 | 1.61 | +0.95 | 14 | 0 | 0.0 | 0 | 0.2 | 0 | 1 |
| lampmid6_wood | 10 | 21 | 1.00 | 1.69 | +1.04 | 17 | 0 | 0.0 | 0 | 0.2 | 0 | 1 |
| lampwarm6_bathtile | 7 | 15 | 1.00 | 2.13 | +1.51 | 14 | 0 | 0.0 | 1 | 0.3 | 0 | 0 |
| lampwarm6_wood | 10 | 21 | 1.00 | 1.95 | +1.32 | 15 | 0 | 0.0 | 0 | 0.5 | 0 | 2 |
| overheaddim_palewood | 7 | 15 | 1.00 | 1.23 | +0.41 | 13 | 0 | 0.0 | 1 | 0.5 | 0 | 1 |
| window_black | 10 | 26 | 1.00 | 1.05 | +0.08 | 12 | 2 | 1.0 | 0 | 0.0 | 0 | 0 |
| window_glass | 8 | 15 | 1.00 | 1.12 | -0.22 | 15 | 0 | 0.0 | 0 | 0.5 | 0 | 0 |
| window_light | 16 | 29 | 1.00 | 1.04 | -0.03 | 28 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |

### By place

| group | frames | barrels | gain | cast | warm | base found | gained (clean) | gained (noise mean) | stray added (clean) | stray added (noise mean) | of them on empty frames | base stray (clean) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| home_wooddesk | 90 | 189 | 1.90 | 1.40 | +0.62 | 87 | 3 | 1.3 | 0 | 1.0 | 0 | 6 |
| home_ottoman | 28 | 60 | 1.64 | 1.18 | +0.31 | 35 | 2 | 0.2 | 0 | 0.0 | 0 | 1 |
| campus_study | 21 | 35 | 1.02 | 1.04 | -0.00 | 35 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| home_glass | 36 | 75 | 1.00 | 1.08 | -0.07 | 75 | 0 | 0.0 | 3 | 1.8 | 3 | 4 |
| abp_white | 17 | 32 | 1.00 | 1.06 | +0.12 | 27 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| home_bathtile | 28 | 60 | 1.00 | 1.62 | +0.93 | 57 | 0 | 0.0 | 4 | 3.8 | 0 | 4 |
| abp_gray | 8 | 16 | 1.00 | 1.14 | +0.12 | 15 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| uc_palewood | 7 | 15 | 1.00 | 1.23 | +0.41 | 13 | 0 | 0.0 | 1 | 0.5 | 0 | 1 |
| home_black | 10 | 26 | 1.00 | 1.05 | +0.08 | 12 | 2 | 1.0 | 0 | 0.0 | 0 | 0 |
| home_white | 16 | 29 | 1.00 | 1.04 | -0.03 | 28 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |

### By scene kind

| group | frames | barrels | gain | cast | warm | base found | gained (clean) | gained (noise mean) | stray added (clean) | stray added (noise mean) | of them on empty frames | base stray (clean) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| held | 12 | 14 | 1.79 | 1.24 | +0.36 | 3 | 1 | 0.5 | 0 | 0.0 | 0 | 0 |
| cluster | 13 | 52 | 1.55 | 1.32 | +0.48 | 34 | 0 | 0.0 | 0 | 0.2 | 0 | 3 |
| touch | 27 | 70 | 1.47 | 1.29 | +0.40 | 56 | 1 | 0.2 | 1 | 0.2 | 0 | 1 |
| occl | 66 | 103 | 1.40 | 1.26 | +0.38 | 55 | 2 | 0.7 | 0 | 1.7 | 0 | 4 |
| clutter | 26 | 103 | 1.37 | 1.31 | +0.42 | 75 | 3 | 0.7 | 1 | 0.8 | 0 | 2 |
| core | 28 | 105 | 1.35 | 1.30 | +0.41 | 84 | 0 | 0.0 | 2 | 1.7 | 0 | 3 |
| close | 28 | 30 | 1.34 | 1.21 | +0.33 | 21 | 0 | 0.2 | 0 | 0.0 | 0 | 2 |
| neg | 31 | 0 | 1.32 | 1.26 | +0.36 | 0 | 0 | 0.0 | 3 | 0.8 | 3 | 0 |
| edge | 17 | 32 | 1.29 | 1.22 | +0.28 | 28 | 0 | 0.0 | 1 | 1.8 | 0 | 1 |
| plain | 2 | 4 | 1.04 | 1.04 | -0.09 | 4 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| hand | 1 | 2 | 1.02 | 1.05 | -0.10 | 2 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| room | 2 | 4 | 1.01 | 1.04 | -0.08 | 4 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| far | 3 | 12 | 1.00 | 1.03 | -0.01 | 12 | 0 | 0.3 | 0 | 0.0 | 0 | 0 |
| top | 2 | 2 | 1.00 | 1.08 | +0.15 | 2 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| topstripe | 2 | 2 | 1.00 | 1.05 | +0.11 | 2 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| window | 1 | 2 | 1.00 | 1.03 | -0.04 | 2 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |

### What a rule would keep (every train frame)

| rule | frames corrected (clean) | gained (clean) | stray added (clean) | gained (noise mean) | stray added (noise mean) |
|---|---|---|---|---|---|
| gain >= 1 | 261 of 261 | 7 | 8 | 2.5 | 7.2 |
| gain >= 1.05 | 67 of 261 | 4 | 0 | 0.7 | 0.3 |
| gain >= 1.1 | 57 of 261 | 3 | 0 | 0.7 | 0.3 |
| gain >= 1.2 | 46 of 261 | 3 | 0 | 0.2 | 0.0 |
| gain >= 1.3 | 43 of 261 | 2 | 0 | 0.0 | 0.0 |
| gain >= 1.5 | 42 of 261 | 2 | 0 | 0.0 | 0.0 |
| gain >= 1.75 | 39 of 261 | 2 | 0 | 0.0 | 0.0 |
| gain >= 2 | 36 of 261 | 1 | 0 | 0.0 | 0.0 |
| gain >= 2.5 | 35 of 261 | 1 | 0 | 0.0 | 0.0 |
| gain >= 3 | 32 of 261 | 0 | 0 | 0.0 | 0.0 |
| gain >= 3.5 | 22 of 261 | 0 | 0 | 0.0 | 0.0 |
| gain >= 4 | 8 of 261 | 0 | 0 | 0.0 | 0.0 |

| rule | frames corrected (clean) | gained (clean) | stray added (clean) | gained (noise mean) | stray added (noise mean) |
|---|---|---|---|---|---|
| gain <= 4 | 261 of 261 | 7 | 8 | 2.5 | 7.2 |
| gain <= 3.9 | 252 of 261 | 7 | 8 | 2.5 | 7.2 |
| gain <= 3.5 | 239 of 261 | 7 | 8 | 2.5 | 7.2 |
| gain <= 3 | 229 of 261 | 7 | 8 | 2.5 | 7.2 |
| gain <= 2.5 | 226 of 261 | 6 | 8 | 2.5 | 7.2 |
| gain <= 2 | 225 of 261 | 6 | 8 | 2.5 | 7.2 |
| gain <= 1.5 | 219 of 261 | 5 | 8 | 2.5 | 7.2 |

| rule | frames corrected (clean) | gained (clean) | stray added (clean) | gained (noise mean) | stray added (noise mean) |
|---|---|---|---|---|---|
| cast >= 1 | 261 of 261 | 7 | 8 | 2.5 | 7.2 |
| cast >= 1.02 | 245 of 261 | 7 | 7 | 2.2 | 7.0 |
| cast >= 1.05 | 188 of 261 | 4 | 7 | 1.5 | 6.3 |
| cast >= 1.1 | 137 of 261 | 3 | 6 | 1.5 | 6.0 |
| cast >= 1.15 | 114 of 261 | 3 | 5 | 1.5 | 5.3 |
| cast >= 1.2 | 102 of 261 | 3 | 5 | 1.5 | 5.2 |
| cast >= 1.3 | 79 of 261 | 2 | 4 | 1.0 | 4.3 |
| cast >= 1.4 | 65 of 261 | 1 | 4 | 0.7 | 4.0 |
| cast >= 1.5 | 47 of 261 | 0 | 4 | 0.0 | 4.0 |

### What a rule would keep (brightness 1 left out)

| rule | frames corrected (clean) | gained (clean) | stray added (clean) | gained (noise mean) | stray added (noise mean) |
|---|---|---|---|---|---|
| gain >= 1 | 231 of 231 | 7 | 8 | 2.5 | 7.2 |
| gain >= 1.05 | 37 of 231 | 4 | 0 | 0.7 | 0.3 |
| gain >= 1.1 | 27 of 231 | 3 | 0 | 0.7 | 0.3 |
| gain >= 1.2 | 16 of 231 | 3 | 0 | 0.2 | 0.0 |
| gain >= 1.3 | 13 of 231 | 2 | 0 | 0.0 | 0.0 |
| gain >= 1.5 | 12 of 231 | 2 | 0 | 0.0 | 0.0 |
| gain >= 1.75 | 9 of 231 | 2 | 0 | 0.0 | 0.0 |
| gain >= 2 | 6 of 231 | 1 | 0 | 0.0 | 0.0 |
| gain >= 2.5 | 5 of 231 | 1 | 0 | 0.0 | 0.0 |
| gain >= 3 | 2 of 231 | 0 | 0 | 0.0 | 0.0 |
| gain >= 3.5 | 2 of 231 | 0 | 0 | 0.0 | 0.0 |
| gain >= 4 | 2 of 231 | 0 | 0 | 0.0 | 0.0 |

| rule | frames corrected (clean) | gained (clean) | stray added (clean) | gained (noise mean) | stray added (noise mean) |
|---|---|---|---|---|---|
| cast >= 1 | 231 of 231 | 7 | 8 | 2.5 | 7.2 |
| cast >= 1.02 | 219 of 231 | 7 | 7 | 2.2 | 7.0 |
| cast >= 1.05 | 171 of 231 | 4 | 7 | 1.5 | 6.3 |
| cast >= 1.1 | 136 of 231 | 3 | 6 | 1.5 | 6.0 |
| cast >= 1.15 | 114 of 231 | 3 | 5 | 1.5 | 5.3 |
| cast >= 1.2 | 102 of 231 | 3 | 5 | 1.5 | 5.2 |
| cast >= 1.3 | 79 of 231 | 2 | 4 | 1.0 | 4.3 |
| cast >= 1.4 | 65 of 231 | 1 | 4 | 0.7 | 4.0 |
| cast >= 1.5 | 47 of 231 | 0 | 4 | 0.0 | 4.0 |

### Every stray box the add pass adds on the clean frames

| frame | gain | cast | color | box | what it is | from |
|---|---|---|---|---|---|---|
| 4A8B_lampcool6_glass_neg_02 (empty, clutter) | 1.00 | 1.11 | orange | [564, 117, 612, 167] | nothing | add:shot2:det2 |
| 4A8B_lampmid3_bathtile_core_01 | 1.00 | 1.52 | orange | [177, 99, 204, 128] | nothing | add:shot2:stage12 |
| 4A8B_lampmid3_bathtile_edge_01 | 1.00 | 1.51 | orange | [214, 99, 244, 126] | nothing | add:shot2:stage12 |
| 4A8B_lampmid3_bathtile_touch_01 | 1.00 | 1.53 | orange | [309, 98, 338, 127] | nothing | add:shot2:stage12 |
| 4A8B_lampmid3_glass_neg_02 (empty, clutter) | 1.00 | 1.06 | orange | [560, 118, 609, 168] | nothing | add:shot2:det2 |
| 4A8B_lampmid6_glass_neg_02 (empty, clutter) | 1.00 | 1.01 | orange | [563, 117, 612, 168] | nothing | add:shot2:det2 |
| 4A8B_lampwarm6_bathtile_core_01 | 1.00 | 2.12 | orange | [463, 101, 496, 137] | nothing | add:shot2:contrast |
| 4A8B_overheaddim_palewood_clutter_01 | 1.00 | 1.23 | orange | [248, 338, 564, 480] | nothing | add:shot2:det1 |

### Per frame, the frames where the add pass changes anything (clean run; noise: mean of the seeds)

| frame | barrels | gain | cast | warm | base found | gained | stray added | gained (noise) | stray added (noise) |
|---|---|---|---|---|---|---|---|---|---|
| 4A8B_lampcool3_wood_clutter_01 | 4 | 1.09 | 1.39 | +0.65 | 3 | 1 | 0 | 0.0 | 0.0 |
| 4A8B_lampcool3_wood_held_01 | 1 | 1.20 | 1.21 | +0.38 | 0 | 1 | 0 | 0.5 | 0.0 |
| 4A8B_lampcool3_wood_occl_01 | 1 | 1.12 | 1.38 | +0.65 | 0 | 0 | 0 | 0.0 | 0.2 |
| 4A8B_lampcool3_wood_occl_02 | 2 | 1.16 | 1.37 | +0.63 | 2 | 0 | 0 | 0.2 | 0.2 |
| 4A8B_lampcool6_bathtile_occl_02 | 1 | 1.00 | 1.23 | +0.41 | 1 | 0 | 0 | 0.0 | 0.5 |
| 4A8B_lampcool6_glass_neg_02 | 0 | 1.00 | 1.11 | -0.21 | 0 | 0 | 1 | 0.0 | 0.2 |
| 4A8B_lampcool6_ottoman_touch_01 | 3 | 1.80 | 1.03 | +0.05 | 2 | 1 | 0 | 0.0 | 0.0 |
| 4A8B_lampcool6_wood_clutter_01 | 4 | 1.00 | 1.44 | +0.73 | 3 | 1 | 0 | 0.3 | 0.0 |
| 4A8B_lampmid3_bathtile_core_01 | 4 | 1.00 | 1.52 | +0.84 | 4 | 0 | 1 | 0.0 | 1.5 |
| 4A8B_lampmid3_bathtile_edge_01 | 2 | 1.00 | 1.51 | +0.83 | 2 | 0 | 1 | 0.0 | 1.3 |
| 4A8B_lampmid3_bathtile_touch_01 | 3 | 1.00 | 1.53 | +0.85 | 3 | 0 | 1 | 0.0 | 0.0 |
| 4A8B_lampmid3_glass_neg_02 | 0 | 1.00 | 1.06 | -0.12 | 0 | 0 | 1 | 0.0 | 0.3 |
| 4A8B_lampmid3_ottoman_clutter_01 | 4 | 2.74 | 1.09 | +0.17 | 0 | 1 | 0 | 0.0 | 0.0 |
| 4A8B_lampmid3_wood_clutter_01 | 4 | 1.00 | 1.50 | +0.80 | 1 | 0 | 0 | 0.3 | 0.0 |
| 4A8B_lampmid6_bathtile_touch_01 | 3 | 1.00 | 1.58 | +0.91 | 3 | 0 | 0 | 0.0 | 0.2 |
| 4A8B_lampmid6_glass_clutter_01 | 4 | 1.00 | 1.03 | -0.06 | 4 | 0 | 0 | 0.0 | 0.3 |
| 4A8B_lampmid6_glass_neg_02 | 0 | 1.00 | 1.01 | -0.01 | 0 | 0 | 1 | 0.0 | 0.2 |
| 4A8B_lampmid6_wood_cluster_01 | 4 | 1.00 | 1.75 | +1.11 | 4 | 0 | 0 | 0.0 | 0.2 |
| 4A8B_lampwarm6_bathtile_core_01 | 4 | 1.00 | 2.12 | +1.50 | 4 | 0 | 1 | 0.0 | 0.0 |
| 4A8B_lampwarm6_bathtile_edge_01 | 2 | 1.00 | 2.12 | +1.50 | 2 | 0 | 0 | 0.0 | 0.3 |
| 4A8B_lampwarm6_glass_clutter_01 | 4 | 1.00 | 1.04 | +0.04 | 4 | 0 | 0 | 0.0 | 0.3 |
| 4A8B_lampwarm6_ottoman_close_01 | 1 | 1.00 | 1.37 | +0.63 | 0 | 0 | 0 | 0.2 | 0.0 |
| 4A8B_lampwarm6_wood_core_01 | 4 | 1.00 | 2.07 | +1.46 | 3 | 0 | 0 | 0.0 | 0.2 |
| 4A8B_lampwarm6_wood_occl_02 | 2 | 1.00 | 2.06 | +1.44 | 2 | 0 | 0 | 0.0 | 0.3 |
| 4A8B_overheaddim_palewood_clutter_01 | 4 | 1.00 | 1.23 | +0.42 | 4 | 0 | 1 | 0.0 | 0.0 |
| 4A8B_overheaddim_palewood_edge_01 | 2 | 1.00 | 1.27 | +0.48 | 1 | 0 | 0 | 0.0 | 0.2 |
| 4A8B_overheaddim_palewood_neg_02 | 0 | 1.00 | 1.18 | +0.33 | 0 | 0 | 0 | 0.0 | 0.2 |
| 4A8B_overheaddim_palewood_occl_02 | 1 | 1.00 | 1.22 | +0.40 | 0 | 0 | 0 | 0.0 | 0.2 |
| 4A8B_window_black_far_01 | 4 | 1.00 | 1.02 | +0.03 | 4 | 0 | 0 | 0.3 | 0.0 |
| 4A8B_window_black_occl_02 | 2 | 1.00 | 1.02 | -0.02 | 0 | 0 | 0 | 0.5 | 0.0 |
| 4A8B_window_black_occl_03 | 2 | 1.00 | 1.02 | -0.03 | 0 | 2 | 0 | 0.0 | 0.0 |
| 4A8B_window_black_touch_02 | 2 | 1.00 | 1.04 | +0.08 | 2 | 0 | 0 | 0.2 | 0.0 |
| 4A8B_window_glass_clutter_01 | 4 | 1.00 | 1.13 | -0.25 | 4 | 0 | 0 | 0.0 | 0.2 |
| 4A8B_window_glass_occlx_16 | 0 | 1.00 | 1.14 | -0.26 | 0 | 0 | 0 | 0.0 | 0.3 |
