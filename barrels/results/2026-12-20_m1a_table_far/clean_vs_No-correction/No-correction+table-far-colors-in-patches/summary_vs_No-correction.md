# No-correction+table-far-colors-in-patches against No-correction

No-correction + wider colors far from the table, in barrel-sized patches: a pixel may take a wider color range (orange hue to 20, blue hue from 95, blue S from 35) only when its color is at least 4 hue steps from every color the table shows in the bottom rows, and only in a patch the size of a barrel (M1a, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 187.0 -> 186.53 | -0.47 | 4 / 7 | 3.47 -> 3.11 | 0 | 0.0 -> 0.0 |

Noise seeds: not run (--clean, the first stage: the clean photos only).

| place | No-correction | No-correction+table-far-colors-in-patches |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.0 | 10.78 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 10.75 | 10.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 18.0 | 18.0 |

Reason: no count moved by more than a change that means nothing moves it.
