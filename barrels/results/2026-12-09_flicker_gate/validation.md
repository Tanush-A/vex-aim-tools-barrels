# The flicker clause on today and on the judged versions

`python barrels/experiments/2026-12-09_flicker_gate/validate.py R1 S3F N10S1`. Baseline: today's stored flicker run (saved 2026-12-09 at git 7266170). Margins: flicker_margins.json, made 2026-12-09 at git 07c61a3. The clause decides on 231 frames (not gated: lampcool1_wood, lampmid1_wood, lampwarm1_wood). A share is given with its two counts. In brackets: the verdict of that number.

| number | today | margin | R1 | S3F | N10S1 |
|---|---|---|---|---|---|
| raw: barrels found in every run (steady) | 331 | 6 | 361 [better] | 362 [better] | 373 [better] |
| raw: barrels that flicker (found in some runs, not all), of those ever found | 15.3 % (60 of 391) | 2.59 points | 11.1 % (45 of 406) [better] | 14.8 % (63 of 425) [better] | 13.9 % (60 of 433) [better] |
| raw: barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs | 26.8 % (107 of 399) | 2.25 points | 18.2 % (75 of 413) [better] | 28.0 % (120 of 429) [worse, within the margin] | 23.1 % (101 of 438) [better] |
| raw: boxes on no barrel that come and go | 22 | 6 | 38 [WORSE] | 32 [WORSE] | 32 [WORSE] |
| shown: barrels whose shown box goes on or off, of those ever shown | 2.8 % (11 of 390) | 2.25 points | 3.2 % (13 of 406) [worse, within the margin] | 2.6 % (11 of 420) [better] | 4.2 % (18 of 432) [worse, within the margin] |
| shown: barrels whose shown box jumps over 10 %, of those shown twice in a row | 11.6 % (45 of 388) | 0.26 points | 6.2 % (25 of 405) [better] | 10.8 % (45 of 418) [better] | 7.5 % (32 of 425) [better] |
| **the flicker clause** | PASS (itself) | | **FAIL** | **FAIL** | **FAIL** |
| the counts of the gate (`--gate --no-flicker`) | PASS | | PASS | PASS | PASS |

For information (gated frames):

| | today | R1 | S3F | N10S1 |
|---|---|---|---|---|
| barrels ever found | 391 | 406 | 425 | 433 |
| flickering barrels | 60 | 45 | 63 | 60 |
| barrels whose box itself comes and goes | 34 | 37 | 43 | 38 |
| found per run, mean (per frame) | 367.9 | 386.1 | 404.4 | 411.1 |
| boxes not on their barrel per run, mean | 16.7 | 21.3 | 17.5 | 17.5 |
| distinct stray boxes | 26 | 43 | 37 | 36 |
| shown on/off changes | 17 | 23 | 20 | 31 |
| shown jumps | 89 | 50 | 86 | 56 |
| stray boxes ever shown | 14 | 22 | 16 | 15 |
| boxes on clean empty frames, all runs | 0 | 0 | 0 | 0 |
| barrels steady today and not steady in the version / the other way | | 2 / 32 | 24 / 55 | 18 / 60 |
| the replay took (s, wall, on a shared laptop) | 562.6 | 387.2 | 483.8 | 1006.9 |

Every train frame, the not-gated conditions included (information only):

| | today | R1 | S3F | N10S1 |
|---|---|---|---|---|
| steady barrels | 331 | 361 | 363 | 374 |
| flickering | 60 | 45 | 71 | 67 |
| ever found | 391 | 406 | 434 | 441 |
| stray boxes that come and go | 22 | 38 | 32 | 32 |
| shown box goes on or off | 11 | 13 | 12 | 19 |
| shown box jumps | 45 | 25 | 45 | 32 |

Stray boxes that come and go, by place (gated frames):

| place | today | R1 | S3F | N10S1 |
|---|---|---|---|---|
| abp_gray | 0 | 0 | 1 | 1 |
| abp_white | 0 | 0 | 1 | 1 |
| campus_study | 0 | 0 | 0 | 2 |
| home_bathtile | 8 | 19 | 6 | 6 |
| home_glass | 9 | 12 | 14 | 13 |
| home_ottoman | 0 | 0 | 1 | 1 |
| home_white | 1 | 1 | 0 | 0 |
| home_wooddesk | 2 | 4 | 9 | 8 |
| uc_palewood | 2 | 2 | 0 | 0 |
- R1: more than today on 11 frames: 4A8B_lampmid3_bathtile_edge_01 +4, 4A8B_window_glass_occlx_16 +2, 4A8B_lampwarm6_wood_occl_02 +2, 4A8B_lampmid3_bathtile_core_01 +2, 4A8B_lampwarm6_glass_occl_02 +1, 4A8B_lampwarm6_bathtile_touch_01 +1, 4A8B_lampwarm6_bathtile_edge_01 +1, 4A8B_lampmid6_glass_clutter_01 +1 ...
- S3F: more than today on 21 frames: 4A8B_lampwarm6_wood_clutter_01 +2, 4A8B_lampcool6_wood_clutter_01 +2, 4A8B_window_glass_occlx_16 +1, 4A8B_window_abpwhite_occlx_15 +1, 4A8B_lampwarm6_ottoman_core_01 +1, 4A8B_lampwarm6_glass_occl_02 +1, 4A8B_lampwarm6_bathtile_touch_01 +1, 4A8B_lampwarm6_bathtile_core_01 +1 ...
- N10S1: more than today on 20 frames: 4A8B_lampwarm6_wood_clutter_01 +2, 4A8B_lampcool6_wood_clutter_01 +2, 4A8B_campus_light_held_01 +2, 4A8B_window_glass_occlx_16 +1, 4A8B_window_abpwhite_occlx_15 +1, 4A8B_lampwarm6_ottoman_core_01 +1, 4A8B_lampwarm6_glass_occl_02 +1, 4A8B_lampwarm6_bathtile_touch_01 +1 ...
