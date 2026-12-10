# N10S1_avg5 against N10S1

N10S1 + each pixel reads the mean of its last 5 frames (still camera, still scene) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 189.17 -> 189.17 | +0.00 | 0 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 192.86 -> 190.56 | -2.31 | 3 / 12 | 4.85 -> 3.65 | 0 | 0.65 -> 0.65 |
| noise seed 2 | PASS | 180.94 -> 188.03 | +7.08 | 18 / 9 | 7.41 -> 3.12 | 0 | 2.6 -> 0.65 |
| noise seed 3 | NO CLEAR DIFFERENCE | 182.78 -> 187.69 | +4.92 | 14 / 14 | 4.73 -> 3.75 | 0 | 0.2 -> 0.65 |
| noise seed 4 | NO CLEAR DIFFERENCE | 186.39 -> 186.03 | -0.36 | 7 / 9 | 6.16 -> 4.25 | 0 | 2.6 -> 1.25 |
| noise seed 5 | NO CLEAR DIFFERENCE | 184.03 -> 187.53 | +3.50 | 8 / 6 | 6.73 -> 5.25 | 0 | 1.2 -> 1.2 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.66 -> 186.28 | +1.62 | 11 / 12 | 4.0 -> 3.81 | 0 | 1.4 -> 0.45 |

Noise seeds: change -2.31 to +7.08, mean +2.41; verdicts ['NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | N10S1 | N10S1_avg5 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.67 | 11.67 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.25 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 21.0 | 21.0 |

Reason: no count moved by more than a change that means nothing moves it.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 60 | 433 | 0.1386 | 98 | 31 | 57 | 411.09 | 17.55 | 0 |
| N10S1_avg5 | 35 | 421 | 0.0831 | 62 | 17 | 41 | 409.55 | 13.73 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| N10S1_avg5 | 37 | 424 | 0.0873 | 63 | 19 | 41 | 410.91 | 13.73 | 0 |
