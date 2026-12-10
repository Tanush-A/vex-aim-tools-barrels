# R1AP_b against today

R1 + add-only pass 1: the color patches on the original picture; + add-only pass 2: corrected picture (K) with the patches

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 188.33 | +20.26 | 50 / 1 | 3.02 -> 5.23 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 172.79 -> 190.17 | +17.37 | 44 / 2 | 4.24 -> 6.61 | 0 | 0.2 -> 0.65 |
| noise seed 2 | PASS | 171.8 -> 182.47 | +10.67 | 37 / 1 | 6.01 -> 11.63 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 187.03 | +14.59 | 45 / 1 | 4.19 -> 7.52 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 188.92 | +16.64 | 47 / 1 | 5.44 -> 10.31 | 0 | 0.4 -> 2.8 |
| noise seed 5 | PASS | 168.24 -> 182.83 | +14.59 | 43 / 2 | 4.98 -> 7.09 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 173.41 -> 188.67 | +15.26 | 45 / 1 | 6.16 -> 10.17 | 0 | 1.4 -> 3.6 |

Noise seeds: change +10.67 to +17.37, mean +14.85; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | R1AP_b |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.33 |
| home_bathtile | 13.5 | 14.5 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 20.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
