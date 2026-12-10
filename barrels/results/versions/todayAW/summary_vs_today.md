# todayAW against today

today + add-only correction, mode W (the added pass reads the corrected picture everywhere)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 174.8 | +6.72 | 24 / 0 | 3.02 -> 5.69 | 0 | 0.0 -> 1.2 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 177.77 | +4.97 | 23 / 0 | 4.24 -> 7.32 | 0 | 0.2 -> 1.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 175.88 | +4.08 | 23 / 0 | 6.01 -> 10.66 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 178.24 | +5.81 | 28 / 0 | 4.19 -> 7.48 | 0 | 0.4 -> 1.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 177.33 | +5.06 | 25 / 0 | 5.44 -> 9.91 | 0 | 0.4 -> 2.6 |
| noise seed 5 | PASS | 168.24 -> 174.57 | +6.33 | 26 / 0 | 4.98 -> 6.9 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 173.41 -> 179.36 | +5.94 | 28 / 0 | 6.16 -> 10.51 | 0 | 1.4 -> 3.6 |

Noise seeds: change +4.08 to +6.33, mean +5.36; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'PASS', 'PASS'].

| place | today | todayAW |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.0 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 9.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 8.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
