# N2 against today

N10S1 + body proposer + touching boundary + still camera (L-e's N10S1_Cs) + the already-there rule with color and depth (L-a) + the one-sided stripe on frame-cut rows (L-c) (2026-12-13)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 192.61 | +24.53 | 69 / 5 | 3.02 -> 2.72 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 172.79 -> 188.72 | +15.93 | 58 / 7 | 4.24 -> 5.08 | 0 | 0.2 -> 0.6 |
| noise seed 2 | PASS | 171.8 -> 189.94 | +18.14 | 65 / 5 | 6.01 -> 5.36 | 0 | 0.4 -> 0.8 |
| noise seed 3 | PASS | 172.43 -> 191.0 | +18.57 | 63 / 8 | 4.19 -> 6.23 | 0 | 0.4 -> 1.85 |
| noise seed 4 | PASS | 172.27 -> 192.06 | +19.78 | 64 / 4 | 5.44 -> 5.27 | 0 | 0.4 -> 0.4 |
| noise seed 5 | PASS | 168.24 -> 189.28 | +21.04 | 65 / 8 | 4.98 -> 4.38 | 0 | 0.4 -> 0.6 |
| noise seed 6 | PASS | 173.41 -> 191.64 | +18.23 | 61 / 7 | 6.16 -> 4.51 | 0 | 1.4 -> 0.2 |

Noise seeds: change +15.93 to +21.04, mean +18.62; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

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
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| N2 | 401 | 35 | 436 | 0.0803 | 76 | 441 | 25 | 8 | 440 | 37 | 440 | 421.6364 | 19.8182 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| N2 | 402 | 37 | 439 | 0.0843 | 76 | 444 | 26 | 8 | 441 | 37 | 441 | 422.9091 | 19.9091 | 0 |
