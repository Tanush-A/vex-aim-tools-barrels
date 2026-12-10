# todayKP against todayA

REFERENCE: today with correction (mode K) and the color patches both replacing the color step

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 173.33 -> 175.06 | +1.73 | 18 / 10 | 3.69 -> 2.02 | 0 | 0.2 -> 0.45 |
| noise seed 1 | PASS | 176.16 -> 177.77 | +1.61 | 19 / 15 | 5.09 -> 3.4 | 0 | 0.85 -> 0.65 |
| noise seed 2 | FAIL | 174.52 -> 173.11 | -1.41 | 16 / 19 | 9.77 -> 6.8 | 0 | 2.6 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 176.88 -> 174.78 | -2.10 | 15 / 17 | 5.59 -> 3.01 | 0 | 0.4 -> 0.2 |
| noise seed 4 | NO CLEAR DIFFERENCE | 175.97 -> 175.3 | -0.67 | 20 / 18 | 8.79 -> 4.71 | 0 | 2.6 -> 2.6 |
| noise seed 5 | FAIL | 172.96 -> 171.52 | -1.44 | 15 / 14 | 6.23 -> 4.2 | 0 | 1.4 -> 1.2 |
| noise seed 6 | NO CLEAR DIFFERENCE | 177.86 -> 176.28 | -1.58 | 17 / 16 | 8.51 -> 3.8 | 0 | 2.6 -> 1.4 |

Noise seeds: change -2.10 to +1.61, mean -0.93; verdicts ['PASS', 'FAIL', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE'].

| place | todayA | todayKP |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 16.0 |
| home_wooddesk | 9.78 | 10.56 |
| home_bathtile | 14.25 | 13.5 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.5 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 8.0 | 8.0 |

Reason: boxes that are not on their barrel are down by more than the noise, found is not lower, and nothing is worse by more than the noise.
