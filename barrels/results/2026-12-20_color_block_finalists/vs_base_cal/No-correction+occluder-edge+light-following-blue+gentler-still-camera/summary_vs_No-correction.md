# No-correction+occluder-edge+light-following-blue+gentler-still-camera against No-correction

the No-correction finalist of the color block with the gentler still camera (M5a): a pixel is painted when two of the three copies paint it, and the memory keeps a pixel only where it touches such paint (2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 187.0 -> 188.44 | +1.44 | 5 / 0 | 3.47 -> 3.47 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 191.14 -> 191.56 | +0.42 | 8 / 3 | 9.22 -> 5.93 | 0 | 1.4 -> 0.2 |
| noise seed 2 | PASS | 188.16 -> 188.49 | +0.33 | 7 / 4 | 9.28 -> 7.59 | 0 | 2.4 -> 1.6 |
| noise seed 3 | FAIL | 188.83 -> 188.77 | -0.06 | 8 / 3 | 9.89 -> 7.44 | 0 | 3.4 -> 2.0 |
| noise seed 4 | NO CLEAR DIFFERENCE | 186.28 -> 188.63 | +2.36 | 12 / 6 | 9.28 -> 7.86 | 0 | 1.0 -> 1.0 |
| noise seed 5 | FAIL | 189.58 -> 190.91 | +1.33 | 10 / 6 | 10.03 -> 7.98 | 0 | 2.4 -> 2.4 |
| noise seed 6 | FAIL | 192.53 -> 192.31 | -0.22 | 11 / 5 | 10.89 -> 10.76 | 0 | 2.4 -> 0.4 |

Noise seeds: change -0.22 to +2.36, mean +0.69; verdicts ['PASS', 'PASS', 'FAIL', 'NO CLEAR DIFFERENCE', 'FAIL', 'FAIL'].

| place | No-correction | No-correction+occluder-edge+light-following-blue+gentler-still-camera |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.0 | 11.44 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 10.75 | 10.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 18.0 | 18.0 |

Reason: no count moved by more than a change that means nothing moves it.
