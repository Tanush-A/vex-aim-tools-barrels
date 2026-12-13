# N10S1_asym against today

N10S1 + the asymmetric sandwich (L-f): upper side at 1.15, lower side down to 0.95, run last, add-only (2026-12-12)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 190.11 | +22.03 | 63 / 6 | 3.02 -> 4.72 | 0 | 0.0 -> 2.45 |
| noise seed 1 | PASS | 172.79 -> 193.47 | +20.68 | 61 / 6 | 4.24 -> 8.85 | 0 | 0.2 -> 2.65 |
| noise seed 2 | FAIL | 171.8 -> 181.67 | +9.87 | 52 / 11 | 6.01 -> 9.41 | 0 | 0.4 -> 4.6 |
| noise seed 3 | PASS | 172.43 -> 183.14 | +10.71 | 53 / 12 | 4.19 -> 7.98 | 0 | 0.4 -> 2.45 |
| noise seed 4 | FAIL | 172.27 -> 187.0 | +14.73 | 56 / 10 | 5.44 -> 8.16 | 0 | 0.4 -> 4.6 |
| noise seed 5 | PASS | 168.24 -> 184.5 | +16.26 | 57 / 6 | 4.98 -> 8.98 | 0 | 0.4 -> 3.2 |
| noise seed 6 | PASS | 173.41 -> 185.27 | +11.86 | 54 / 9 | 6.16 -> 6.25 | 0 | 1.4 -> 3.4 |

Noise seeds: change +9.87 to +20.68, mean +14.02; verdicts ['PASS', 'FAIL', 'PASS', 'FAIL', 'PASS', 'PASS'].

| place | today | N10S1_asym |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 12.11 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 21.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, OTTOMAN, ABPGRAY, boxes on empty frames with clutter; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| N10S1_asym | 379 | 58 | 437 | 0.1327 | 104 | 442 | 38 | 15 | 434 | 35 | 428 | 414.4545 | 20.5455 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| N10S1_asym | 380 | 65 | 445 | 0.1461 | 105 | 446 | 38 | 16 | 436 | 35 | 430 | 416.4545 | 20.5455 | 0 |
