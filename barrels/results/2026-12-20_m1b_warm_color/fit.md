# M1b: the numbers of the two rules, chosen on train pixels, leaving one place out

Made by `experiments/2026-12-20_m1b_warm_color/fit.py`. 231 in-scope train frames at 10 places; no detector ran. Fixed blue limits: hue from 103, saturation from 113.
Budget: 400 px of new paint off the barrels in any one training frame (the smallest plain barrel's label box is 812 px).

## Rule 1, blue follows the light

Grid: w0 in (0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16), h1 in (80, 85, 90, 95), s1 in (25, 35, 45, 60); the ramp is 0.05 wide. A setting is allowed when no training frame goes over the budget; the allowed setting that paints the most target pixels wins.

| fitted without | w0 | h1 | s1 | allowed settings (of 112) | worst training frame, new px off the barrels | held-out place: frames the rule changes | held-out: worst frame, new px off the barrels | held-out: frames over the budget | held-out: target px painted, fixed colors -> with the rule (of all target px) |
|---|---|---|---|---|---|---|---|---|---|
| nothing (all ten places; the numbers the named versions carry) | 0.1 | 80 | 25 | 64 | 392 | 74 of 231 | 392 | 0 | 42 % -> 59 % (724697) |
| abp_gray | 0.1 | 80 | 25 | 64 | 392 | 0 of 8 | 0 | 0 | 92 % -> 92 % (41995) |
| abp_white | 0.1 | 80 | 25 | 64 | 392 | 0 of 17 | 0 | 0 | 96 % -> 96 % (23765) |
| campus_study | 0.1 | 80 | 25 | 64 | 392 | 0 of 21 | 0 | 0 | 79 % -> 79 % (64660) |
| home_bathtile | 0.1 | 80 | 25 | 64 | 392 | 21 of 28 | 355 | 0 | 12 % -> 48 % (39616) |
| home_black | 0.1 | 80 | 25 | 64 | 392 | 0 of 10 | 0 | 0 | 19 % -> 19 % (23188) |
| home_glass | 0.1 | 80 | 25 | 64 | 392 | 0 of 36 | 0 | 0 | 92 % -> 92 % (43905) |
| home_ottoman | 0.1 | 80 | 25 | 64 | 355 | 17 of 28 | 392 | 0 | 29 % -> 51 % (55070) |
| home_white | 0.1 | 80 | 25 | 64 | 392 | 0 of 16 | 0 | 0 | 94 % -> 94 % (15983) |
| home_wooddesk | 0.1 | 80 | 25 | 64 | 392 | 36 of 60 | 262 | 0 | 25 % -> 50 % (410013) |
| uc_palewood | 0.1 | 80 | 25 | 64 | 392 | 0 of 7 | 0 | 0 | 80 % -> 80 % (6502) |

For the first row the last four columns are over all frames (in-sample). For the others they are the held-out place under the numbers fitted without it.

The frames that decide (in-sample winner): new px off the barrels, the ten largest:

| frame | light reading | limits (hue from, saturation from) | new px off the barrels |
|---|---|---|---|
| 4A8B_lampmid6_ottoman_neg_02 | 0.107 | (100, 101) | 392 |
| 4A8B_lampmid6_bathtile_clutter_01 | 0.217 | (80, 25) | 355 |
| 4A8B_lampwarm6_ottoman_occl_02 | 0.206 | (80, 25) | 296 |
| 4A8B_lampwarm6_ottoman_neg_02 | 0.200 | (80, 25) | 275 |
| 4A8B_lampmid6_bathtile_neg_02 | 0.217 | (80, 25) | 272 |
| 4A8B_lampwarm3_wood_occl_01 | 0.176 | (80, 25) | 262 |
| 4A8B_lampmid6_bathtile_occl_02 | 0.225 | (80, 25) | 244 |
| 4A8B_lampmid3_bathtile_occl_02 | 0.192 | (80, 25) | 235 |
| 4A8B_lampmid6_ottoman_clutter_01 | 0.158 | (80, 25) | 235 |
| 4A8B_lampwarm3_wood_clutter_01 | 0.162 | (80, 25) | 234 |

## Rule 2, bluer than both sides (with the size guard)

Grid: delta in (0.5, 0.6, 0.8, 1.0, 1.2). On from w_rel = w0 + 0.05 of the same fold. Allowed when no training frame where it is on goes over the budget after the guard.

| fitted without | w_rel | frames where it is on | delta 0.5: worst frame px / frames over / share of the target paint rule 1 leaves | delta 0.6: worst frame px / frames over / share of the target paint rule 1 leaves | delta 0.8: worst frame px / frames over / share of the target paint rule 1 leaves | delta 1.0: worst frame px / frames over / share of the target paint rule 1 leaves | delta 1.2: worst frame px / frames over / share of the target paint rule 1 leaves | chosen delta |
|---|---|---|---|---|---|---|---|---|
| all | 0.15 | 59 | 1156 / 8 / 27 % | 860 / 1 / 28 % | 130 / 0 / 23 % | 12 / 0 / 13 % | 0 / 0 / 6 % | 0.8 |
| abp_gray | 0.15 | 59 | 1156 / 8 / 27 % | 860 / 1 / 28 % | 130 / 0 / 23 % | 12 / 0 / 13 % | 0 / 0 / 6 % | 0.8 |
| abp_white | 0.15 | 59 | 1156 / 8 / 27 % | 860 / 1 / 28 % | 130 / 0 / 23 % | 12 / 0 / 13 % | 0 / 0 / 6 % | 0.8 |
| campus_study | 0.15 | 59 | 1156 / 8 / 27 % | 860 / 1 / 28 % | 130 / 0 / 23 % | 12 / 0 / 13 % | 0 / 0 / 6 % | 0.8 |
| home_bathtile | 0.15 | 38 | 1156 / 5 / 27 % | 860 / 1 / 28 % | 130 / 0 / 24 % | 12 / 0 / 14 % | 0 / 0 / 6 % | 0.8 |
| home_black | 0.15 | 59 | 1156 / 8 / 27 % | 860 / 1 / 28 % | 130 / 0 / 23 % | 12 / 0 / 13 % | 0 / 0 / 6 % | 0.8 |
| home_glass | 0.15 | 59 | 1156 / 8 / 27 % | 860 / 1 / 28 % | 130 / 0 / 23 % | 12 / 0 / 13 % | 0 / 0 / 6 % | 0.8 |
| home_ottoman | 0.15 | 48 | 1156 / 8 / 31 % | 860 / 1 / 32 % | 130 / 0 / 26 % | 12 / 0 / 15 % | 0 / 0 / 7 % | 0.8 |
| home_white | 0.15 | 59 | 1156 / 8 / 27 % | 860 / 1 / 28 % | 130 / 0 / 23 % | 12 / 0 / 13 % | 0 / 0 / 6 % | 0.8 |
| home_wooddesk | 0.15 | 32 | 482 / 3 / 17 % | 363 / 0 / 17 % | 72 / 0 / 11 % | 0 / 0 / 4 % | 0 / 0 / 3 % | 0.6 |
| uc_palewood | 0.15 | 59 | 1156 / 8 / 27 % | 860 / 1 / 28 % | 130 / 0 / 23 % | 12 / 0 / 13 % | 0 / 0 / 6 % | 0.8 |

**Stop condition for rule 2: not fired** (no allowed delta, or the winner paints under 10 % of the target paint rule 1 leaves, in-sample).

