# R1P against today

REFERENCE: R1 with the color patches (C10) in its color step, no correction

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 183.19 | +15.12 | 38 / 5 | 3.02 -> 3.41 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 172.79 -> 185.13 | +12.34 | 32 / 8 | 4.24 -> 4.94 | 0 | 0.2 -> 0.2 |
| noise seed 2 | PASS | 171.8 -> 178.44 | +6.64 | 27 / 8 | 6.01 -> 7.26 | 0 | 0.4 -> 0.4 |
| noise seed 3 | PASS | 172.43 -> 181.77 | +9.34 | 29 / 8 | 4.19 -> 5.03 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 185.61 | +13.34 | 36 / 8 | 5.44 -> 6.64 | 0 | 0.4 -> 0.6 |
| noise seed 5 | PASS | 168.24 -> 176.28 | +8.04 | 28 / 9 | 4.98 -> 5.12 | 0 | 0.4 -> 0.4 |
| noise seed 6 | PASS | 173.41 -> 182.91 | +9.50 | 31 / 9 | 6.16 -> 7.71 | 0 | 1.4 -> 2.4 |

Noise seeds: change +6.64 to +13.34, mean +9.87; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | R1P |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.44 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 8.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 17.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
