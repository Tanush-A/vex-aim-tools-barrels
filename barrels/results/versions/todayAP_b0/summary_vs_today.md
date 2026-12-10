# todayAP_b0 against today

today + add-only pass 1: corrected picture (K), no patches; + add-only pass 2: the color patches on the original picture

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 174.33 | +6.25 | 18 / 0 | 3.02 -> 3.69 | 0 | 0.0 -> 0.2 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 176.16 | +3.36 | 16 / 0 | 4.24 -> 5.41 | 0 | 0.2 -> 0.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 174.52 | +2.72 | 17 / 0 | 6.01 -> 9.77 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 177.88 | +5.44 | 23 / 0 | 4.19 -> 5.79 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 175.97 | +3.69 | 19 / 0 | 5.44 -> 8.99 | 0 | 0.4 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 172.96 | +4.72 | 19 / 0 | 4.98 -> 6.23 | 0 | 0.4 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 173.41 -> 178.86 | +5.44 | 23 / 0 | 6.16 -> 8.51 | 0 | 1.4 -> 2.6 |

Noise seeds: change +2.72 to +5.44, mean +4.23; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | today | todayAP_b0 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 9.78 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 8.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 9.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
