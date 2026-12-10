# N10S1_hystB against N10S1

N10S1 + pixel hysteresis, centred: seeds 1 noise unit inside the limits; up to 1 unit outside counts when joined to a seed (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | FAIL | 189.17 -> 188.36 | -0.81 | 11 / 9 | 2.72 -> 7.86 | 0 | 0.45 -> 1.05 |
| noise seed 1 | FAIL | 192.86 -> 185.19 | -7.67 | 3 / 14 | 4.85 -> 4.87 | 0 | 0.65 -> 0.85 |
| noise seed 2 | PASS | 180.94 -> 189.38 | +8.44 | 16 / 7 | 7.41 -> 6.56 | 0 | 2.6 -> 0.85 |
| noise seed 3 | NO CLEAR DIFFERENCE | 182.78 -> 185.83 | +3.05 | 14 / 11 | 4.73 -> 4.86 | 0 | 0.2 -> 0.65 |
| noise seed 4 | NO CLEAR DIFFERENCE | 186.39 -> 188.25 | +1.86 | 10 / 5 | 6.16 -> 4.86 | 0 | 2.6 -> 0.85 |
| noise seed 5 | NO CLEAR DIFFERENCE | 184.03 -> 186.22 | +2.19 | 9 / 7 | 6.73 -> 5.91 | 0 | 1.2 -> 0.65 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.66 -> 185.97 | +1.31 | 12 / 12 | 4.0 -> 6.26 | 0 | 1.4 -> 0.85 |

Noise seeds: change -7.67 to +8.44, mean +1.53; verdicts ['FAIL', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | N10S1 | N10S1_hystB |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.67 | 11.56 |
| home_bathtile | 14.25 | 14.75 |
| home_glass | 15.0 | 14.8 |
| home_ottoman | 9.25 | 10.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 21.0 | 19.0 |

Reason: worse than the baseline by more than the noise in: found at home_black.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 60 | 433 | 0.1386 | 98 | 31 | 57 | 411.09 | 17.55 | 0 |
| N10S1_hystB | 45 | 434 | 0.1037 | 87 | 26 | 48 | 412.82 | 21.55 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| N10S1_hystB | 48 | 438 | 0.1096 | 87 | 26 | 48 | 414.18 | 21.55 | 0 |
