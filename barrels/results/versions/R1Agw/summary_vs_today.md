# R1Agw against today

R1 + add-only pass of R1 on the picture with half of a gray-world white balance only (second half of the correction; whole pass, as mode W)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 183.39 | +15.31 | 40 / 1 | 3.02 -> 5.84 | 0 | 0.0 -> 1.2 |
| noise seed 1 | PASS | 172.79 -> 184.11 | +11.32 | 35 / 2 | 4.24 -> 7.49 | 0 | 0.2 -> 1.85 |
| noise seed 2 | PASS | 171.8 -> 179.92 | +8.12 | 30 / 1 | 6.01 -> 11.63 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 184.97 | +12.54 | 37 / 1 | 4.19 -> 8.74 | 0 | 0.4 -> 1.4 |
| noise seed 4 | PASS | 172.27 -> 183.72 | +11.45 | 39 / 1 | 5.44 -> 9.61 | 0 | 0.4 -> 2.8 |
| noise seed 5 | PASS | 168.24 -> 180.64 | +12.40 | 38 / 2 | 4.98 -> 7.48 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 173.41 -> 183.83 | +10.42 | 36 / 1 | 6.16 -> 9.83 | 0 | 1.4 -> 3.6 |

Noise seeds: change +8.12 to +12.54, mean +11.04; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | R1Agw |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.89 |
| home_bathtile | 13.5 | 14.5 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 16.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
