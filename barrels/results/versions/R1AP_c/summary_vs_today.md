# R1AP_c against today

R1 with the color patches in the BASE pass (not add-only) + add-only pass: corrected picture (K) with the patches

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 188.06 | +19.98 | 54 / 5 | 3.02 -> 4.92 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 172.79 -> 189.19 | +16.39 | 48 / 6 | 4.24 -> 6.29 | 0 | 0.2 -> 0.65 |
| noise seed 2 | PASS | 171.8 -> 181.13 | +9.33 | 40 / 6 | 6.01 -> 11.52 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 184.55 | +12.12 | 47 / 6 | 4.19 -> 7.41 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 187.78 | +15.51 | 51 / 6 | 5.44 -> 9.99 | 0 | 0.4 -> 2.8 |
| noise seed 5 | PASS | 168.24 -> 181.69 | +13.46 | 46 / 6 | 4.98 -> 6.98 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 173.41 -> 187.33 | +13.92 | 49 / 7 | 6.16 -> 10.06 | 0 | 1.4 -> 3.6 |

Noise seeds: change +9.33 to +16.39, mean +13.46; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | R1AP_c |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.56 |
| home_bathtile | 13.5 | 14.5 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 20.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
