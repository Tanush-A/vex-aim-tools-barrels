# C1 against today

R1 + the body-against-table proposer (R6 color 2, add-only) + the stripe boundary between touching barrels (R3k): the single-frame combination (2026-12-10)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 184.81 | +16.73 | 41 / 1 | 3.02 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 172.79 -> 180.19 | +7.40 | 25 / 2 | 4.24 -> 5.19 | 0 | 0.2 -> 0.2 |
| noise seed 2 | PASS | 171.8 -> 181.69 | +9.89 | 33 / 1 | 6.01 -> 7.37 | 0 | 0.4 -> 0.4 |
| noise seed 3 | PASS | 172.43 -> 185.44 | +13.01 | 32 / 1 | 4.19 -> 5.14 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 182.17 | +9.89 | 33 / 1 | 5.44 -> 6.76 | 0 | 0.4 -> 0.6 |
| noise seed 5 | PASS | 168.24 -> 179.19 | +10.96 | 33 / 2 | 4.98 -> 5.48 | 0 | 0.4 -> 0.4 |
| noise seed 6 | PASS | 173.41 -> 183.33 | +9.92 | 29 / 1 | 6.16 -> 7.82 | 0 | 1.4 -> 2.4 |

Noise seeds: change +7.40 to +13.01, mean +10.18; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | C1 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.56 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 17.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| C1 | 375 | 43 | 418 | 0.1029 | 76 | 426 | 38 | 11 | 416 | 24 | 414 | 398.6364 | 21.3636 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| C1 | 375 | 43 | 418 | 0.1029 | 76 | 426 | 38 | 11 | 416 | 24 | 414 | 398.6364 | 21.3636 | 0 |
