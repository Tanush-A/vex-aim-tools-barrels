# With-correction+occluder-edge against today

With-correction (N2) + a barrel hidden at one side by a thing that is not a barrel gets its box when the photo shows the thing's straight edge running on past the barrel at exactly one end of what is seen (src/barrels/sidecut.py; the rule and numbers of 2026-11-27_occl_photo, arm cut) (M4, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 193.86 | +25.78 | 71 / 5 | 3.02 -> 2.72 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 166.87 -> 193.83 | +26.96 | 72 / 8 | 7.19 -> 10.44 | 0 | 1.4 -> 3.65 |
| noise seed 2 | PASS | 170.7 -> 192.44 | +21.74 | 70 / 7 | 5.82 -> 8.06 | 0 | 0.2 -> 2.85 |
| noise seed 3 | PASS | 169.9 -> 192.44 | +22.54 | 71 / 8 | 7.48 -> 7.87 | 0 | 1.2 -> 3.65 |
| noise seed 4 | FAIL | 164.71 -> 193.63 | +28.93 | 82 / 7 | 8.54 -> 10.23 | 0 | 0.45 -> 5.51 |
| noise seed 5 | PASS | 168.71 -> 197.19 | +28.48 | 73 / 11 | 7.94 -> 10.07 | 0 | 2.2 -> 4.4 |
| noise seed 6 | PASS | 168.84 -> 194.61 | +25.77 | 75 / 6 | 6.81 -> 11.29 | 0 | 0.4 -> 2.85 |

Noise seeds: change +21.74 to +28.93, mean +25.74; verdicts ['PASS', 'PASS', 'PASS', 'FAIL', 'PASS', 'PASS'].

| place | today | With-correction+occluder-edge |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 12.11 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 11.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 5.0 | 22.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, OTTOMAN, boxes on empty frames with clutter; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| With-correction+occluder-edge | 385 | 62 | 447 | 0.1387 | 113 | 454 | 48 | 15 | 446 | 48 | 442 | 422.8182 | 23.4545 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| With-correction+occluder-edge | 385 | 71 | 456 | 0.1557 | 116 | 460 | 49 | 16 | 448 | 48 | 443 | 424.7273 | 23.6364 | 0 |
