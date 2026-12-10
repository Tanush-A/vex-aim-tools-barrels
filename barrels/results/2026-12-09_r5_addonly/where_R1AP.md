# Where the add pass helps: R1AP against R1A

R1 + add-only correction (mode K) + add-only color patches (C10) on the original picture: R1's boxes kept, each pass only adds; the safest patch form of R5 (= R1AP_b0)

Diagnosis only. 261 train frames, runs: clean + noise seeds [1, 2, 3, 4, 5, 6]. Counts are per frame (a barrel once per light), not placements.

**The test of part 1:** every box of R1A is in the output unchanged in 1827 of 1827 runs; every added box is on no box of R1A in 1827 of 1827 runs; barrels found by R1A and not by R1AP: 0.

**Totals, every train frame:** 261 frames, 537 barrels; found 401 -> 405 (clean); gained 4 clean, 3.3 mean of the noise seeds; boxes added 4 (clean), stray among them 0 clean, 0.5 noise mean, 0 on empty frames (clean); the base's own stray boxes 23 clean, 28.2 noise mean.

**Totals, brightness 1 left out:** 231 frames, 474 barrels; found 400 -> 404 (clean); gained 4 clean, 3.3 mean of the noise seeds; boxes added 4 (clean), stray among them 0 clean, 0.5 noise mean, 0 on empty frames (clean); the base's own stray boxes 23 clean, 28.2 noise mean.

### By condition (light and table), darkest first

| group | frames | barrels | gain | cast | warm | base found | gained (clean) | gained (noise mean) | stray added (clean) | stray added (noise mean) | of them on empty frames | base stray (clean) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lampcool1_wood | 10 | 21 | 3.73 | 1.04 | +0.07 | 1 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampmid1_wood | 10 | 21 | 3.65 | 1.05 | +0.09 | 0 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampwarm1_wood | 10 | 21 | 3.54 | 1.07 | +0.13 | 0 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampmid3_ottoman | 7 | 15 | 2.82 | 1.11 | +0.21 | 1 | 1 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampcool6_ottoman | 7 | 15 | 1.27 | 1.07 | +0.13 | 12 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampwarm6_ottoman | 7 | 15 | 1.24 | 1.33 | +0.56 | 10 | 0 | 0.0 | 0 | 0.0 | 0 | 1 |
| lampmid6_ottoman | 7 | 15 | 1.22 | 1.20 | +0.36 | 13 | 0 | 0.0 | 0 | 0.0 | 0 | 1 |
| lampcool3_wood | 10 | 21 | 1.13 | 1.32 | +0.54 | 18 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampmid3_wood | 10 | 21 | 1.05 | 1.45 | +0.73 | 17 | 0 | 0.0 | 0 | 0.0 | 0 | 1 |
| lampwarm3_wood | 10 | 21 | 1.03 | 1.65 | +0.99 | 14 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| campus_light | 21 | 35 | 1.02 | 1.04 | -0.00 | 35 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampmid6_glass | 7 | 15 | 1.01 | 1.03 | +0.02 | 15 | 0 | 0.0 | 0 | 0.3 | 0 | 2 |
| lampcool6_bathtile | 7 | 15 | 1.00 | 1.24 | +0.42 | 15 | 0 | 0.0 | 0 | 0.0 | 0 | 1 |
| lampwarm6_glass | 7 | 15 | 1.00 | 1.08 | +0.15 | 15 | 0 | 0.0 | 0 | 0.0 | 0 | 1 |
| lampmid3_glass | 7 | 15 | 1.00 | 1.06 | -0.08 | 15 | 0 | 0.0 | 0 | 0.0 | 0 | 1 |
| window_abpwhite | 17 | 32 | 1.00 | 1.06 | +0.12 | 27 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| both_abpgray | 8 | 16 | 1.00 | 1.14 | +0.12 | 15 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| lampcool6_glass | 7 | 15 | 1.00 | 1.10 | -0.17 | 15 | 0 | 0.0 | 0 | 0.0 | 0 | 2 |
| lampcool6_wood | 10 | 21 | 1.00 | 1.39 | +0.63 | 14 | 0 | 0.0 | 0 | 0.0 | 0 | 2 |
| lampmid3_bathtile | 7 | 15 | 1.00 | 1.52 | +0.84 | 14 | 0 | 0.0 | 0 | 0.0 | 0 | 2 |
| lampmid6_bathtile | 7 | 15 | 1.00 | 1.61 | +0.95 | 15 | 0 | 0.0 | 0 | 0.0 | 0 | 2 |
| lampmid6_wood | 10 | 21 | 1.00 | 1.69 | +1.04 | 18 | 0 | 0.0 | 0 | 0.2 | 0 | 2 |
| lampwarm6_bathtile | 7 | 15 | 1.00 | 2.13 | +1.51 | 14 | 0 | 0.0 | 0 | 0.0 | 0 | 1 |
| lampwarm6_wood | 10 | 21 | 1.00 | 1.95 | +1.32 | 16 | 0 | 0.0 | 0 | 0.0 | 0 | 3 |
| overheaddim_palewood | 7 | 15 | 1.00 | 1.23 | +0.41 | 13 | 0 | 0.0 | 0 | 0.0 | 0 | 1 |
| window_black | 10 | 26 | 1.00 | 1.05 | +0.08 | 16 | 3 | 3.3 | 0 | 0.0 | 0 | 0 |
| window_glass | 8 | 15 | 1.00 | 1.12 | -0.22 | 15 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| window_light | 16 | 29 | 1.00 | 1.04 | -0.03 | 28 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |

### By place

| group | frames | barrels | gain | cast | warm | base found | gained (clean) | gained (noise mean) | stray added (clean) | stray added (noise mean) | of them on empty frames | base stray (clean) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| home_wooddesk | 90 | 189 | 1.90 | 1.40 | +0.62 | 98 | 0 | 0.0 | 0 | 0.2 | 0 | 8 |
| home_ottoman | 28 | 60 | 1.64 | 1.18 | +0.31 | 36 | 1 | 0.0 | 0 | 0.0 | 0 | 2 |
| campus_study | 21 | 35 | 1.02 | 1.04 | -0.00 | 35 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| home_glass | 36 | 75 | 1.00 | 1.08 | -0.07 | 75 | 0 | 0.0 | 0 | 0.3 | 0 | 6 |
| abp_white | 17 | 32 | 1.00 | 1.06 | +0.12 | 27 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| home_bathtile | 28 | 60 | 1.00 | 1.62 | +0.93 | 58 | 0 | 0.0 | 0 | 0.0 | 0 | 6 |
| abp_gray | 8 | 16 | 1.00 | 1.14 | +0.12 | 15 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| uc_palewood | 7 | 15 | 1.00 | 1.23 | +0.41 | 13 | 0 | 0.0 | 0 | 0.0 | 0 | 1 |
| home_black | 10 | 26 | 1.00 | 1.05 | +0.08 | 16 | 3 | 3.3 | 0 | 0.0 | 0 | 0 |
| home_white | 16 | 29 | 1.00 | 1.04 | -0.03 | 28 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |

### By scene kind

| group | frames | barrels | gain | cast | warm | base found | gained (clean) | gained (noise mean) | stray added (clean) | stray added (noise mean) | of them on empty frames | base stray (clean) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| held | 12 | 14 | 1.79 | 1.24 | +0.36 | 8 | 1 | 0.7 | 0 | 0.0 | 0 | 0 |
| cluster | 13 | 52 | 1.55 | 1.32 | +0.48 | 34 | 0 | 1.0 | 0 | 0.0 | 0 | 3 |
| touch | 27 | 70 | 1.47 | 1.29 | +0.40 | 56 | 0 | 0.0 | 0 | 0.0 | 0 | 2 |
| occl | 66 | 103 | 1.40 | 1.26 | +0.38 | 61 | 0 | 0.0 | 0 | 0.2 | 0 | 7 |
| clutter | 26 | 103 | 1.37 | 1.31 | +0.42 | 79 | 1 | 0.0 | 0 | 0.3 | 0 | 4 |
| core | 28 | 105 | 1.35 | 1.30 | +0.41 | 85 | 0 | 0.0 | 0 | 0.0 | 0 | 3 |
| close | 28 | 30 | 1.34 | 1.21 | +0.33 | 22 | 2 | 1.7 | 0 | 0.0 | 0 | 2 |
| neg | 31 | 0 | 1.32 | 1.26 | +0.36 | 0 | 0 | 0.0 | 0 | 0.0 | 0 | 1 |
| edge | 17 | 32 | 1.29 | 1.22 | +0.28 | 28 | 0 | 0.0 | 0 | 0.0 | 0 | 1 |
| plain | 2 | 4 | 1.04 | 1.04 | -0.09 | 4 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| hand | 1 | 2 | 1.02 | 1.05 | -0.10 | 2 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| room | 2 | 4 | 1.01 | 1.04 | -0.08 | 4 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| far | 3 | 12 | 1.00 | 1.03 | -0.01 | 12 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| top | 2 | 2 | 1.00 | 1.08 | +0.15 | 2 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| topstripe | 2 | 2 | 1.00 | 1.05 | +0.11 | 2 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |
| window | 1 | 2 | 1.00 | 1.03 | -0.04 | 2 | 0 | 0.0 | 0 | 0.0 | 0 | 0 |

### What a rule would keep (every train frame)

| rule | frames corrected (clean) | gained (clean) | stray added (clean) | gained (noise mean) | stray added (noise mean) |
|---|---|---|---|---|---|
| gain >= 1 | 261 of 261 | 4 | 0 | 3.3 | 0.5 |
| gain >= 1.05 | 67 of 261 | 1 | 0 | 0.0 | 0.0 |
| gain >= 1.1 | 57 of 261 | 1 | 0 | 0.0 | 0.0 |
| gain >= 1.2 | 46 of 261 | 1 | 0 | 0.0 | 0.0 |
| gain >= 1.3 | 43 of 261 | 1 | 0 | 0.0 | 0.0 |
| gain >= 1.5 | 42 of 261 | 1 | 0 | 0.0 | 0.0 |
| gain >= 1.75 | 39 of 261 | 1 | 0 | 0.0 | 0.0 |
| gain >= 2 | 36 of 261 | 1 | 0 | 0.0 | 0.0 |
| gain >= 2.5 | 35 of 261 | 1 | 0 | 0.0 | 0.0 |
| gain >= 3 | 32 of 261 | 0 | 0 | 0.0 | 0.0 |
| gain >= 3.5 | 22 of 261 | 0 | 0 | 0.0 | 0.0 |
| gain >= 4 | 8 of 261 | 0 | 0 | 0.0 | 0.0 |

| rule | frames corrected (clean) | gained (clean) | stray added (clean) | gained (noise mean) | stray added (noise mean) |
|---|---|---|---|---|---|
| gain <= 4 | 261 of 261 | 4 | 0 | 3.3 | 0.5 |
| gain <= 3.9 | 252 of 261 | 4 | 0 | 3.3 | 0.5 |
| gain <= 3.5 | 239 of 261 | 4 | 0 | 3.3 | 0.5 |
| gain <= 3 | 229 of 261 | 4 | 0 | 3.3 | 0.5 |
| gain <= 2.5 | 226 of 261 | 3 | 0 | 3.3 | 0.5 |
| gain <= 2 | 225 of 261 | 3 | 0 | 3.3 | 0.5 |
| gain <= 1.5 | 219 of 261 | 3 | 0 | 3.3 | 0.5 |

| rule | frames corrected (clean) | gained (clean) | stray added (clean) | gained (noise mean) | stray added (noise mean) |
|---|---|---|---|---|---|
| cast >= 1 | 261 of 261 | 4 | 0 | 3.3 | 0.5 |
| cast >= 1.02 | 245 of 261 | 4 | 0 | 2.3 | 0.5 |
| cast >= 1.05 | 188 of 261 | 4 | 0 | 2.3 | 0.2 |
| cast >= 1.1 | 137 of 261 | 3 | 0 | 2.3 | 0.2 |
| cast >= 1.15 | 114 of 261 | 2 | 0 | 0.7 | 0.2 |
| cast >= 1.2 | 102 of 261 | 0 | 0 | 0.0 | 0.2 |
| cast >= 1.3 | 79 of 261 | 0 | 0 | 0.0 | 0.2 |
| cast >= 1.4 | 65 of 261 | 0 | 0 | 0.0 | 0.2 |
| cast >= 1.5 | 47 of 261 | 0 | 0 | 0.0 | 0.2 |

### What a rule would keep (brightness 1 left out)

| rule | frames corrected (clean) | gained (clean) | stray added (clean) | gained (noise mean) | stray added (noise mean) |
|---|---|---|---|---|---|
| gain >= 1 | 231 of 231 | 4 | 0 | 3.3 | 0.5 |
| gain >= 1.05 | 37 of 231 | 1 | 0 | 0.0 | 0.0 |
| gain >= 1.1 | 27 of 231 | 1 | 0 | 0.0 | 0.0 |
| gain >= 1.2 | 16 of 231 | 1 | 0 | 0.0 | 0.0 |
| gain >= 1.3 | 13 of 231 | 1 | 0 | 0.0 | 0.0 |
| gain >= 1.5 | 12 of 231 | 1 | 0 | 0.0 | 0.0 |
| gain >= 1.75 | 9 of 231 | 1 | 0 | 0.0 | 0.0 |
| gain >= 2 | 6 of 231 | 1 | 0 | 0.0 | 0.0 |
| gain >= 2.5 | 5 of 231 | 1 | 0 | 0.0 | 0.0 |
| gain >= 3 | 2 of 231 | 0 | 0 | 0.0 | 0.0 |
| gain >= 3.5 | 2 of 231 | 0 | 0 | 0.0 | 0.0 |
| gain >= 4 | 2 of 231 | 0 | 0 | 0.0 | 0.0 |

| rule | frames corrected (clean) | gained (clean) | stray added (clean) | gained (noise mean) | stray added (noise mean) |
|---|---|---|---|---|---|
| cast >= 1 | 231 of 231 | 4 | 0 | 3.3 | 0.5 |
| cast >= 1.02 | 219 of 231 | 4 | 0 | 2.3 | 0.5 |
| cast >= 1.05 | 171 of 231 | 4 | 0 | 2.3 | 0.2 |
| cast >= 1.1 | 136 of 231 | 3 | 0 | 2.3 | 0.2 |
| cast >= 1.15 | 114 of 231 | 2 | 0 | 0.7 | 0.2 |
| cast >= 1.2 | 102 of 231 | 0 | 0 | 0.0 | 0.2 |
| cast >= 1.3 | 79 of 231 | 0 | 0 | 0.0 | 0.2 |
| cast >= 1.4 | 65 of 231 | 0 | 0 | 0.0 | 0.2 |
| cast >= 1.5 | 47 of 231 | 0 | 0 | 0.0 | 0.2 |

### Every stray box the add pass adds on the clean frames

| frame | gain | cast | color | box | what it is | from |
|---|---|---|---|---|---|---|

### Per frame, the frames where the add pass changes anything (clean run; noise: mean of the seeds)

| frame | barrels | gain | cast | warm | base found | gained | stray added | gained (noise) | stray added (noise) |
|---|---|---|---|---|---|---|---|---|---|
| 4A8B_lampmid3_ottoman_clutter_01 | 4 | 2.74 | 1.09 | +0.17 | 0 | 1 | 0 | 0.0 | 0.0 |
| 4A8B_lampmid6_glass_clutter_01 | 4 | 1.00 | 1.03 | -0.06 | 4 | 0 | 0 | 0.0 | 0.3 |
| 4A8B_lampmid6_wood_occl_04 | 2 | 1.00 | 1.79 | +1.17 | 1 | 0 | 0 | 0.0 | 0.2 |
| 4A8B_window_black_close_02 | 3 | 1.00 | 1.15 | +0.28 | 1 | 2 | 0 | 1.7 | 0.0 |
| 4A8B_window_black_cluster_01 | 4 | 1.00 | 1.02 | +0.02 | 1 | 0 | 0 | 1.0 | 0.0 |
| 4A8B_window_black_held_01 | 3 | 1.00 | 1.12 | +0.24 | 1 | 1 | 0 | 0.7 | 0.0 |
