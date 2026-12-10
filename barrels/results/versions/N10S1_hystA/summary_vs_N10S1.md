# N10S1_hystA against N10S1

N10S1 + pixel hysteresis: today's pixels are seeds; a pixel up to 2 noise units outside a limit counts when joined to a seed (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | FAIL | 189.17 -> 189.72 | +0.55 | 13 / 8 | 2.72 -> 8.63 | 0 | 0.45 -> 1.96 |
| noise seed 1 | FAIL | 192.86 -> 186.63 | -6.23 | 6 / 12 | 4.85 -> 8.71 | 0 | 0.65 -> 2.25 |
| noise seed 2 | PASS | 180.94 -> 187.86 | +6.92 | 23 / 7 | 7.41 -> 8.13 | 0 | 2.6 -> 2.25 |
| noise seed 3 | PASS | 182.78 -> 189.05 | +6.27 | 18 / 7 | 4.73 -> 7.78 | 0 | 0.2 -> 1.85 |
| noise seed 4 | NO CLEAR DIFFERENCE | 186.39 -> 187.52 | +1.13 | 16 / 10 | 6.16 -> 9.59 | 0 | 2.6 -> 2.05 |
| noise seed 5 | NO CLEAR DIFFERENCE | 184.03 -> 188.05 | +4.02 | 17 / 9 | 6.73 -> 7.91 | 0 | 1.2 -> 2.25 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.66 -> 185.77 | +1.11 | 15 / 10 | 4.0 -> 8.34 | 0 | 1.4 -> 2.05 |

Noise seeds: change -6.23 to +6.92, mean +2.20; verdicts ['FAIL', 'PASS', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | N10S1 | N10S1_hystA |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.67 | 11.67 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 15.0 | 14.8 |
| home_ottoman | 9.25 | 10.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 21.0 | 19.0 |

Reason: worse than the baseline by more than the noise in: found at home_black.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 60 | 433 | 0.1386 | 98 | 31 | 57 | 411.09 | 17.55 | 0 |
| N10S1_hystA | 47 | 432 | 0.1088 | 84 | 27 | 48 | 415.45 | 31.91 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| N10S1_hystA | 52 | 438 | 0.1187 | 86 | 32 | 48 | 417.82 | 31.91 | 0 |
