# today_asym against today

today + the asymmetric sandwich (L-f): upper side at 1.15, lower side down to 0.95, run last, add-only (2026-12-12)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 169.49 | +1.42 | 9 / 0 | 3.02 -> 5.02 | 0 | 0.0 -> 2.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 174.1 | +1.31 | 8 / 0 | 4.24 -> 8.24 | 0 | 0.2 -> 2.2 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 173.11 | +1.31 | 8 / 0 | 6.01 -> 8.01 | 0 | 0.4 -> 2.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 173.49 | +1.06 | 7 / 0 | 4.19 -> 7.44 | 0 | 0.4 -> 2.65 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 173.58 | +1.31 | 8 / 0 | 5.44 -> 7.44 | 0 | 0.4 -> 2.4 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 169.41 | +1.17 | 8 / 0 | 4.98 -> 6.98 | 0 | 0.4 -> 2.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 173.41 -> 174.72 | +1.31 | 8 / 0 | 6.16 -> 7.41 | 0 | 1.4 -> 2.4 |

Noise seeds: change +1.06 to +1.31, mean +1.25; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | today | today_asym |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 9.44 |
| home_bathtile | 13.5 | 13.75 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 8.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 5.0 |

Reason: no count moved by more than a change that means nothing moves it.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, ABPGRAY, boxes on empty frames with clutter; read the lists above. | FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: edge moves, stray boxes that come and go, shown jumps.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| today_asym | 340 | 59 | 399 | 0.1479 | 111 | 408 | 27 | 9 | 398 | 46 | 396 | 376.0 | 19.3636 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| today_asym | 340 | 59 | 399 | 0.1479 | 111 | 408 | 27 | 9 | 398 | 46 | 396 | 376.0 | 19.3636 | 0 |
