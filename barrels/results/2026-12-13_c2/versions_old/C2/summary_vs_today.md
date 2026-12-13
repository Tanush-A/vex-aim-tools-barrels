# C2 against today

C1s + the pieces of the block L-a to L-g that pass on the clean photos: the already-there rule with color and depth (L-a), the one-sided stripe on frame-cut rows (L-c), stage 12 paints only clumps that fit one barrel (L-b) (2026-12-13)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 187.0 | +18.92 | 49 / 1 | 3.02 -> 3.47 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 172.79 -> 187.92 | +15.12 | 40 / 3 | 4.24 -> 5.53 | 0 | 0.2 -> 0.4 |
| noise seed 2 | PASS | 171.8 -> 185.8 | +14.00 | 47 / 5 | 6.01 -> 5.53 | 0 | 0.4 -> 0.4 |
| noise seed 3 | PASS | 172.43 -> 188.75 | +16.32 | 43 / 2 | 4.19 -> 5.48 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 188.0 | +15.73 | 45 / 3 | 5.44 -> 6.72 | 0 | 0.4 -> 0.4 |
| noise seed 5 | PASS | 168.24 -> 187.36 | +19.12 | 50 / 1 | 4.98 -> 6.59 | 0 | 0.4 -> 1.6 |
| noise seed 6 | PASS | 173.41 -> 189.11 | +15.70 | 45 / 2 | 6.16 -> 8.04 | 0 | 1.4 -> 1.4 |

Noise seeds: change +14.00 to +19.12, mean +16.00; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | C2 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.0 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 18.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM; read the lists above. | FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: shown on/off.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| C2 | 401 | 22 | 423 | 0.052 | 52 | 433 | 22 | 14 | 432 | 26 | 431 | 414.6364 | 21.9091 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| C2 | 401 | 22 | 423 | 0.052 | 52 | 433 | 22 | 14 | 432 | 26 | 431 | 414.6364 | 21.9091 | 0 |
