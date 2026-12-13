# C1s_asym against today

C1s + the asymmetric sandwich (L-f): upper side at 1.15, lower side down to 0.95, run last, add-only (2026-12-12)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 184.92 | +16.84 | 42 / 1 | 3.02 -> 5.72 | 0 | 0.0 -> 2.0 |
| noise seed 1 | PASS | 172.79 -> 185.83 | +13.04 | 33 / 3 | 4.24 -> 9.28 | 0 | 0.2 -> 2.4 |
| noise seed 2 | PASS | 171.8 -> 183.47 | +11.67 | 38 / 4 | 6.01 -> 9.53 | 0 | 0.4 -> 2.4 |
| noise seed 3 | PASS | 172.43 -> 186.67 | +14.23 | 36 / 2 | 4.19 -> 7.98 | 0 | 0.4 -> 2.4 |
| noise seed 4 | PASS | 172.27 -> 185.81 | +13.53 | 37 / 3 | 5.44 -> 10.11 | 0 | 0.4 -> 2.4 |
| noise seed 5 | PASS | 168.24 -> 184.28 | +16.04 | 42 / 1 | 4.98 -> 8.84 | 0 | 0.4 -> 3.6 |
| noise seed 6 | PASS | 173.41 -> 185.31 | +11.89 | 35 / 4 | 6.16 -> 11.66 | 0 | 1.4 -> 3.4 |

Noise seeds: change +11.67 to +16.04, mean +13.40; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | C1s_asym |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.67 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 17.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, ABPGRAY, boxes on empty frames with clutter; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| C1s_asym | 391 | 27 | 418 | 0.0646 | 56 | 429 | 30 | 18 | 427 | 26 | 426 | 407.3636 | 26.5455 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| C1s_asym | 391 | 27 | 418 | 0.0646 | 56 | 429 | 30 | 18 | 427 | 26 | 426 | 407.3636 | 26.5455 | 0 |
