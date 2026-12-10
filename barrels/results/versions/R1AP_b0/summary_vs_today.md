# R1AP_b0 against today

R1 + add-only pass 1: corrected picture (K), no patches; + add-only pass 2: the color patches on the original picture

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 186.64 | +18.56 | 44 / 1 | 3.02 -> 5.09 | 0 | 0.0 -> 0.2 |
| noise seed 1 | PASS | 172.79 -> 189.94 | +17.15 | 42 / 2 | 4.24 -> 6.81 | 0 | 0.2 -> 0.85 |
| noise seed 2 | PASS | 171.8 -> 182.25 | +10.45 | 35 / 1 | 6.01 -> 11.74 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 187.11 | +14.68 | 47 / 1 | 4.19 -> 7.72 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 189.69 | +17.42 | 46 / 1 | 5.44 -> 10.31 | 0 | 0.4 -> 2.8 |
| noise seed 5 | PASS | 168.24 -> 183.72 | +15.48 | 43 / 2 | 4.98 -> 7.23 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 173.41 -> 187.19 | +13.78 | 41 / 1 | 6.16 -> 9.97 | 0 | 1.4 -> 3.6 |

Noise seeds: change +10.45 to +17.42, mean +14.83; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | R1AP_b0 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.89 |
| home_bathtile | 13.5 | 14.5 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 19.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
