# With-correction+table-far-colors-in-patches against today

With-correction + wider colors far from the table, in barrel-sized patches: a pixel may take a wider color range (orange hue to 20, blue hue from 95, blue S from 35) only when its color is at least 4 hue steps from every color the table shows in the bottom rows, and only in a patch the size of a barrel (M1a, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 192.61 | +24.53 | 67 / 3 | 3.02 -> 2.72 | 0 | 0.0 -> 0.45 |

Noise seeds: not run (--clean, the first stage: the clean photos only).

| place | today | With-correction+table-far-colors-in-patches |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 12.11 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 11.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 5.0 | 21.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
