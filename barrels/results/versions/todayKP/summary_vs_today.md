# todayKP against today

REFERENCE: today with correction (mode K) and the color patches both replacing the color step

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 175.06 | +6.98 | 34 / 9 | 3.02 -> 2.02 | 0 | 0.0 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 177.77 | +4.97 | 35 / 15 | 4.24 -> 3.4 | 0 | 0.2 -> 0.65 |
| noise seed 2 | FAIL | 171.8 -> 173.11 | +1.31 | 33 / 19 | 6.01 -> 6.8 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 174.78 | +2.34 | 36 / 16 | 4.19 -> 3.01 | 0 | 0.4 -> 0.2 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 175.3 | +3.03 | 39 / 18 | 5.44 -> 4.71 | 0 | 0.4 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 171.52 | +3.28 | 34 / 14 | 4.98 -> 4.2 | 0 | 0.4 -> 1.2 |
| noise seed 6 | PASS | 173.41 -> 176.28 | +2.87 | 39 / 16 | 6.16 -> 3.8 | 0 | 1.4 -> 1.4 |

Noise seeds: change +1.31 to +4.97, mean +2.97; verdicts ['NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS'].

| place | today | todayKP |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 16.0 |
| home_wooddesk | 8.78 | 10.56 |
| home_bathtile | 13.5 | 13.5 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 8.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
