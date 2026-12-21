# No-correction+occluder-edge+light-following-blue+gentler-still-camera against No-correction

the No-correction finalist of the color block with the gentler still camera (M5a): a pixel is painted when two of the three copies paint it, and the memory keeps a pixel only where it touches such paint (2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 187.0 -> 188.44 | +1.44 | 5 / 0 | 3.47 -> 3.47 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 187.92 -> 189.69 | +1.78 | 9 / 1 | 5.53 -> 4.64 | 0 | 0.4 -> 0.4 |
| noise seed 2 | NO CLEAR DIFFERENCE | 185.8 -> 185.36 | -0.44 | 10 / 8 | 5.53 -> 5.73 | 0 | 0.4 -> 0.6 |
| noise seed 3 | FAIL | 188.75 -> 187.69 | -1.06 | 10 / 6 | 5.48 -> 5.99 | 0 | 0.4 -> 0.8 |
| noise seed 4 | NO CLEAR DIFFERENCE | 188.0 -> 189.56 | +1.56 | 7 / 1 | 6.72 -> 6.72 | 0 | 0.4 -> 0.4 |
| noise seed 5 | NO CLEAR DIFFERENCE | 187.36 -> 190.92 | +3.56 | 8 / 0 | 6.59 -> 7.28 | 0 | 1.6 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 189.11 -> 192.81 | +3.69 | 9 / 1 | 8.04 -> 6.73 | 0 | 1.4 -> 1.4 |

Noise seeds: change -1.06 to +3.69, mean +1.51; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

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
