# N10S1 against today

S3F + wider colors in barrel-sized patches + side blend + horizon clip + close-up yield + two-color close-up (2026-12-04)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 189.17 | +21.09 | 57 / 6 | 3.02 -> 2.72 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 172.79 -> 192.86 | +20.07 | 58 / 6 | 4.24 -> 4.85 | 0 | 0.2 -> 0.65 |
| noise seed 2 | PASS | 171.8 -> 180.94 | +9.14 | 48 / 11 | 6.01 -> 7.41 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 182.78 | +10.34 | 51 / 12 | 4.19 -> 4.73 | 0 | 0.4 -> 0.2 |
| noise seed 4 | PASS | 172.27 -> 186.39 | +14.12 | 53 / 10 | 5.44 -> 6.16 | 0 | 0.4 -> 2.6 |
| noise seed 5 | PASS | 168.24 -> 184.03 | +15.79 | 54 / 6 | 4.98 -> 6.73 | 0 | 0.4 -> 1.2 |
| noise seed 6 | PASS | 173.41 -> 184.66 | +11.25 | 51 / 9 | 6.16 -> 4.0 | 0 | 1.4 -> 1.4 |

Noise seeds: change +9.14 to +20.07, mean +13.45; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | N10S1 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.67 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 21.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, OTTOMAN, boxes on empty frames with clutter; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| N10S1 | 373 | 60 | 433 | 0.1386 | 101 | 438 | 32 | 18 | 432 | 32 | 425 | 411.0909 | 17.5455 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| N10S1 | 374 | 67 | 441 | 0.1519 | 102 | 442 | 32 | 19 | 434 | 32 | 427 | 413.0909 | 17.5455 | 0 |
