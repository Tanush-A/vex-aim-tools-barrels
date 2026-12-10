# R1KP against R1A

REFERENCE: R1 with correction (mode K) and the color patches both replacing the color step

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 183.39 -> 189.17 | +5.78 | 21 / 9 | 5.09 -> 2.72 | 0 | 0.2 -> 0.45 |
| noise seed 1 | PASS | 184.94 -> 192.36 | +7.42 | 22 / 7 | 6.49 -> 3.85 | 0 | 0.85 -> 0.65 |
| noise seed 2 | PASS | 180.25 -> 180.44 | +0.19 | 16 / 13 | 11.74 -> 7.41 | 0 | 2.6 -> 2.6 |
| noise seed 3 | FAIL | 186.11 -> 182.78 | -3.33 | 9 / 15 | 7.72 -> 3.73 | 0 | 0.4 -> 0.2 |
| noise seed 4 | FAIL | 183.69 -> 185.89 | +2.19 | 14 / 12 | 10.11 -> 5.16 | 0 | 2.8 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 180.72 -> 183.78 | +3.06 | 16 / 7 | 7.23 -> 5.73 | 0 | 1.4 -> 1.2 |
| noise seed 6 | PASS | 184.19 -> 184.66 | +0.47 | 16 / 11 | 9.97 -> 4.0 | 0 | 3.6 -> 1.4 |

Noise seeds: change -3.33 to +7.42, mean +1.67; verdicts ['PASS', 'PASS', 'FAIL', 'FAIL', 'NO CLEAR DIFFERENCE', 'PASS'].

| place | R1A | R1KP |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 10.89 | 11.67 |
| home_bathtile | 14.5 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.0 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 16.0 | 21.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
