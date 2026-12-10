# todayAP_c against today

today with the color patches in the BASE pass (not add-only) + add-only pass: corrected picture (K) with the patches

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 174.27 | +6.19 | 27 / 4 | 3.02 -> 3.72 | 0 | 0.0 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 174.65 | +1.86 | 24 / 6 | 4.24 -> 5.21 | 0 | 0.2 -> 0.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 174.99 | +3.19 | 24 / 4 | 6.01 -> 9.54 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 176.6 | +4.17 | 30 / 5 | 4.19 -> 5.68 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 174.55 | +2.28 | 27 / 6 | 5.44 -> 8.68 | 0 | 0.4 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 170.96 | +2.72 | 23 / 6 | 4.98 -> 6.12 | 0 | 0.4 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 173.41 -> 176.27 | +2.86 | 30 / 8 | 6.16 -> 8.84 | 0 | 1.4 -> 2.6 |

Noise seeds: change +1.86 to +4.17, mean +2.85; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | today | todayAP_c |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.22 |
| home_bathtile | 13.5 | 14.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 8.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 8.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
