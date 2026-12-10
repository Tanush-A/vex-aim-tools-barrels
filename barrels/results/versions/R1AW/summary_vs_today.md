# R1AW against today

R1 + add-only correction, mode W (the added pass reads the corrected picture everywhere)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 184.86 | +16.78 | 47 / 1 | 3.02 -> 7.2 | 0 | 0.0 -> 1.2 |
| noise seed 1 | PASS | 172.79 -> 185.44 | +12.65 | 42 / 2 | 4.24 -> 8.72 | 0 | 0.2 -> 1.85 |
| noise seed 2 | FAIL | 171.8 -> 182.0 | +10.20 | 40 / 1 | 6.01 -> 12.88 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 187.39 | +14.96 | 50 / 1 | 4.19 -> 9.74 | 0 | 0.4 -> 1.4 |
| noise seed 4 | PASS | 172.27 -> 185.19 | +12.92 | 46 / 1 | 5.44 -> 11.33 | 0 | 0.4 -> 2.8 |
| noise seed 5 | PASS | 168.24 -> 182.22 | +13.98 | 46 / 2 | 4.98 -> 8.37 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 173.41 -> 185.69 | +12.28 | 44 / 1 | 6.16 -> 11.19 | 0 | 1.4 -> 3.6 |

Noise seeds: change +10.20 to +14.96, mean +12.83; verdicts ['PASS', 'FAIL', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | R1AW |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.11 |
| home_bathtile | 13.5 | 14.5 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 16.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
