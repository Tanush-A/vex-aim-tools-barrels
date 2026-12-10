# todayA0 against today

CONTROL: today + add-only pass of today itself on the same picture shot again with camera-like noise. No correction

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 171.66 | +3.58 | 7 / 0 | 3.02 -> 4.82 | 0 | 0.0 -> 0.6 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 172.91 | +0.11 | 1 / 0 | 4.24 -> 4.64 | 0 | 0.2 -> 0.4 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 172.27 | +0.47 | 3 / 0 | 6.01 -> 6.01 | 0 | 0.4 -> 0.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 172.93 | +0.50 | 2 / 0 | 4.19 -> 7.84 | 0 | 0.4 -> 1.6 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 173.24 | +0.97 | 5 / 0 | 5.44 -> 5.56 | 0 | 0.4 -> 0.4 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 169.24 | +1.00 | 1 / 0 | 4.98 -> 6.29 | 0 | 0.4 -> 1.6 |
| noise seed 6 | NO CLEAR DIFFERENCE | 173.41 -> 175.13 | +1.72 | 5 / 0 | 6.16 -> 6.36 | 0 | 1.4 -> 1.6 |

Noise seeds: change +0.11 to +1.72, mean +0.79; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | today | todayA0 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 9.11 |
| home_bathtile | 13.5 | 13.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 8.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 8.0 |

Reason: no count moved by more than a change that means nothing moves it.
