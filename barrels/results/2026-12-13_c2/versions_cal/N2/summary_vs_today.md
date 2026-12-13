# N2 against today

N10S1 + body proposer + touching boundary + still camera (L-e's N10S1_Cs) + the already-there rule with color and depth (L-a) + the one-sided stripe on frame-cut rows (L-c) (2026-12-13)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 192.61 | +24.53 | 69 / 5 | 3.02 -> 2.72 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 166.87 -> 192.83 | +25.96 | 71 / 8 | 7.19 -> 10.33 | 0 | 1.4 -> 3.65 |
| noise seed 2 | PASS | 170.7 -> 191.44 | +20.74 | 69 / 7 | 5.82 -> 7.94 | 0 | 0.2 -> 2.85 |
| noise seed 3 | PASS | 169.9 -> 191.44 | +21.54 | 70 / 8 | 7.48 -> 7.76 | 0 | 1.2 -> 3.65 |
| noise seed 4 | FAIL | 164.71 -> 193.63 | +28.93 | 81 / 6 | 8.54 -> 9.89 | 0 | 0.45 -> 5.51 |
| noise seed 5 | PASS | 168.71 -> 196.19 | +27.48 | 72 / 11 | 7.94 -> 9.96 | 0 | 2.2 -> 4.4 |
| noise seed 6 | PASS | 168.84 -> 193.61 | +24.77 | 74 / 6 | 6.81 -> 11.29 | 0 | 0.4 -> 2.85 |

Noise seeds: change +20.74 to +28.93, mean +24.90; verdicts ['PASS', 'PASS', 'PASS', 'FAIL', 'PASS', 'PASS'].

| place | today | N2 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 12.11 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 11.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 22.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, OTTOMAN, boxes on empty frames with clutter; read the lists above. | FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: stray boxes that come and go.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| N2 | 382 | 62 | 444 | 0.1396 | 113 | 451 | 45 | 14 | 444 | 48 | 441 | 421.0909 | 22.9091 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| N2 | 382 | 71 | 453 | 0.1567 | 116 | 457 | 46 | 15 | 446 | 48 | 442 | 423.0 | 23.0909 | 0 |
