# todayW against today

REFERENCE: today on the corrected picture, color step, stage 11 and stage 12 (mode W)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 175.44 | +7.37 | 41 / 15 | 3.02 -> 3.63 | 0 | 0.0 -> 1.2 |
| noise seed 1 | PASS | 172.79 -> 178.79 | +6.00 | 40 / 17 | 4.24 -> 4.57 | 0 | 0.2 -> 1.85 |
| noise seed 2 | FAIL | 171.8 -> 173.39 | +1.59 | 36 / 22 | 6.01 -> 6.55 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 175.31 | +2.87 | 38 / 17 | 4.19 -> 4.45 | 0 | 0.4 -> 1.2 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 177.97 | +5.69 | 41 / 17 | 5.44 -> 5.57 | 0 | 0.4 -> 2.6 |
| noise seed 5 | PASS | 168.24 -> 174.38 | +6.14 | 40 / 14 | 4.98 -> 4.12 | 0 | 0.4 -> 1.2 |
| noise seed 6 | NO CLEAR DIFFERENCE | 173.41 -> 176.69 | +3.28 | 40 / 17 | 6.16 -> 5.55 | 0 | 1.4 -> 2.6 |

Noise seeds: change +1.59 to +6.14, mean +4.26; verdicts ['PASS', 'FAIL', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | today | todayW |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 16.0 |
| home_wooddesk | 8.78 | 10.44 |
| home_bathtile | 13.5 | 13.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 8.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
