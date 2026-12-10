# today_hystA against today

today + pixel hysteresis: today's pixels are seeds; a pixel up to 2 noise units outside a limit counts when joined to a seed (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | FAIL | 168.08 -> 174.27 | +6.19 | 21 / 12 | 3.02 -> 10.83 | 0 | 0.0 -> 2.6 |
| noise seed 1 | FAIL | 172.79 -> 173.09 | +0.30 | 14 / 16 | 4.24 -> 13.43 | 0 | 0.2 -> 2.0 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 172.47 | +0.67 | 15 / 9 | 6.01 -> 10.77 | 0 | 0.4 -> 1.6 |
| noise seed 3 | FAIL | 172.43 -> 172.43 | +0.00 | 14 / 17 | 4.19 -> 10.8 | 0 | 0.4 -> 1.6 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 172.18 | -0.09 | 14 / 14 | 5.44 -> 11.03 | 0 | 0.4 -> 1.6 |
| noise seed 5 | FAIL | 168.24 -> 167.45 | -0.79 | 15 / 18 | 4.98 -> 11.42 | 0 | 0.4 -> 1.6 |
| noise seed 6 | NO CLEAR DIFFERENCE | 173.41 -> 170.18 | -3.23 | 12 / 18 | 6.16 -> 11.11 | 0 | 1.4 -> 1.6 |

Noise seeds: change -3.23 to +0.67, mean -0.52; verdicts ['FAIL', 'NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE'].

| place | today | today_hystA |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 9.22 |
| home_bathtile | 13.5 | 12.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 8.75 |
| uc_palewood | 13.0 | 12.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 5.0 | 11.0 |

Reason: worse than the baseline by more than the noise in: boxes that are not on their barrel.

## The never-regress gate

exit code 1: RESULT: FAIL. 2 protected set(s) worse by more than the margin (PALEWOOD, BATHROOM). This change must not become the default as it is.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| today_hystA | 57 | 395 | 0.1443 | 90 | 32 | 71 | 368.09 | 31.0 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| today_hystA | 57 | 395 | 0.1443 | 90 | 32 | 71 | 368.09 | 31.0 | 0 |
