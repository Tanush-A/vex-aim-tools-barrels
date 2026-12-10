# todayAP_b against today

today + add-only pass 1: the color patches on the original picture; + add-only pass 2: corrected picture (K) with the patches

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 174.3 | +6.22 | 22 / 0 | 3.02 -> 3.83 | 0 | 0.0 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 176.74 | +3.94 | 20 / 0 | 4.24 -> 5.32 | 0 | 0.2 -> 0.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 174.99 | +3.19 | 20 / 0 | 6.01 -> 9.66 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 178.49 | +6.06 | 26 / 0 | 4.19 -> 5.79 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 176.66 | +4.39 | 24 / 0 | 5.44 -> 8.99 | 0 | 0.4 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 173.21 | +4.97 | 20 / 0 | 4.98 -> 6.23 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 173.41 -> 179.47 | +6.06 | 26 / 0 | 6.16 -> 8.96 | 0 | 1.4 -> 2.6 |

Noise seeds: change +3.19 to +6.06, mean +4.77; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS'].

| place | today | todayAP_b |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.0 |
| home_bathtile | 13.5 | 14.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 8.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
