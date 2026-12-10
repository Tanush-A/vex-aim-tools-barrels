# R1A0 against today

CONTROL: R1 + add-only pass of R1 itself on the same picture shot again with camera-like noise. No correction

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 180.5 | +12.42 | 30 / 1 | 3.02 -> 6.32 | 0 | 0.0 -> 0.6 |
| noise seed 1 | PASS | 172.79 -> 179.11 | +6.32 | 19 / 2 | 4.24 -> 6.14 | 0 | 0.2 -> 0.4 |
| noise seed 2 | PASS | 171.8 -> 177.78 | +5.98 | 20 / 1 | 6.01 -> 8.18 | 0 | 0.4 -> 0.4 |
| noise seed 3 | FAIL | 172.43 -> 183.03 | +10.59 | 22 / 1 | 4.19 -> 10.58 | 0 | 0.4 -> 1.6 |
| noise seed 4 | PASS | 172.27 -> 181.0 | +8.73 | 25 / 1 | 5.44 -> 7.32 | 0 | 0.4 -> 0.6 |
| noise seed 5 | PASS | 168.24 -> 177.31 | +9.07 | 21 / 2 | 4.98 -> 8.49 | 0 | 0.4 -> 2.6 |
| noise seed 6 | PASS | 173.41 -> 181.25 | +7.84 | 22 / 1 | 6.16 -> 9.77 | 0 | 1.4 -> 2.6 |

Noise seeds: change +5.98 to +10.59, mean +8.09; verdicts ['PASS', 'PASS', 'FAIL', 'PASS', 'PASS', 'PASS'].

| place | today | R1A0 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.0 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 14.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
