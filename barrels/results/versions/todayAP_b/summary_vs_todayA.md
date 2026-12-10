# todayAP_b against todayA

today + add-only pass 1: the color patches on the original picture; + add-only pass 2: corrected picture (K) with the patches

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 173.33 -> 174.3 | +0.97 | 6 / 1 | 3.69 -> 3.83 | 0 | 0.2 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 176.16 -> 176.74 | +0.58 | 4 / 0 | 5.09 -> 5.32 | 0 | 0.85 -> 0.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 174.52 -> 174.99 | +0.47 | 3 / 0 | 9.77 -> 9.66 | 0 | 2.6 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 176.88 -> 178.49 | +1.61 | 5 / 1 | 5.59 -> 5.79 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 175.97 -> 176.66 | +0.69 | 5 / 0 | 8.79 -> 8.99 | 0 | 2.6 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 172.96 -> 173.21 | +0.25 | 1 / 0 | 6.23 -> 6.23 | 0 | 1.4 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 177.86 -> 179.47 | +1.61 | 4 / 0 | 8.51 -> 8.96 | 0 | 2.6 -> 2.6 |

Noise seeds: change +0.25 to +1.61, mean +0.87; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | todayA | todayAP_b |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.78 | 10.0 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.5 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 8.0 | 8.0 |

Reason: no count moved by more than a change that means nothing moves it.
