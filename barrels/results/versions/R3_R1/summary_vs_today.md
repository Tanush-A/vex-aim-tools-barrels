# R3_R1 against today

R1 + the cutout: wider colors inside a stripe's outline + no stripe join across two outlines (R3, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 177.42 | +9.34 | 32 / 11 | 3.02 -> 3.22 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 172.79 -> 179.69 | +6.89 | 25 / 10 | 4.24 -> 5.17 | 0 | 0.2 -> 0.2 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 177.24 | +5.44 | 28 / 13 | 6.01 -> 6.23 | 0 | 0.4 -> 0.4 |
| noise seed 3 | PASS | 172.43 -> 182.47 | +10.03 | 30 / 12 | 4.19 -> 6.59 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 182.14 | +9.87 | 31 / 9 | 5.44 -> 6.09 | 0 | 0.4 -> 0.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 173.06 | +4.82 | 28 / 14 | 4.98 -> 5.57 | 0 | 0.4 -> 0.4 |
| noise seed 6 | PASS | 173.41 -> 179.24 | +5.83 | 26 / 13 | 6.16 -> 7.12 | 0 | 1.4 -> 2.4 |

Noise seeds: change +4.82 to +10.03, mean +7.15; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'PASS', 'PASS', 'NO CLEAR DIFFERENCE', 'PASS'].

| place | today | R3_R1 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 9.67 |
| home_bathtile | 13.5 | 13.5 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 12.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. Lower inside the margin: GLASS, BATHROOM; read the lists above.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| R3_R1 | 58 | 410 | 0.1415 | 80 | 26 | 35 | 384.73 | 20.45 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| R3_R1 | 58 | 410 | 0.1415 | 80 | 26 | 35 | 384.73 | 20.45 | 0 |
