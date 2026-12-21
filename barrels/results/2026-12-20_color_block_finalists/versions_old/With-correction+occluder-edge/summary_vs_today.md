# With-correction+occluder-edge against today

With-correction (N2) + a barrel hidden at one side by a thing that is not a barrel gets its box when the photo shows the thing's straight edge running on past the barrel at exactly one end of what is seen (src/barrels/sidecut.py; the rule and numbers of 2026-11-27_occl_photo, arm cut) (M4, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 193.86 | +25.78 | 71 / 5 | 3.02 -> 2.72 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 172.79 -> 189.72 | +16.93 | 59 / 7 | 4.24 -> 5.08 | 0 | 0.2 -> 0.6 |
| noise seed 2 | PASS | 171.8 -> 190.94 | +19.14 | 66 / 5 | 6.01 -> 5.47 | 0 | 0.4 -> 0.8 |
| noise seed 3 | PASS | 172.43 -> 192.0 | +19.57 | 64 / 8 | 4.19 -> 6.34 | 0 | 0.4 -> 1.85 |
| noise seed 4 | PASS | 172.27 -> 193.06 | +20.78 | 65 / 4 | 5.44 -> 5.49 | 0 | 0.4 -> 0.4 |
| noise seed 5 | PASS | 168.24 -> 190.28 | +22.04 | 66 / 8 | 4.98 -> 4.58 | 0 | 0.4 -> 0.6 |
| noise seed 6 | PASS | 173.41 -> 192.64 | +19.23 | 62 / 7 | 6.16 -> 4.51 | 0 | 1.4 -> 0.2 |

Noise seeds: change +16.93 to +22.04, mean +19.62; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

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

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, OTTOMAN, boxes on empty frames with clutter; read the lists above. | FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: stray boxes that come and go.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| With-correction+occluder-edge | 402 | 36 | 438 | 0.0822 | 74 | 443 | 26 | 9 | 442 | 36 | 442 | 423.0909 | 20.5455 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| With-correction+occluder-edge | 403 | 38 | 441 | 0.0862 | 74 | 446 | 27 | 9 | 443 | 36 | 443 | 424.3636 | 20.6364 | 0 |
