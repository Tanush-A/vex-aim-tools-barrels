# R6 rank 2, step 1: the body against the table beside it (measured; nothing judged)

Train frames only. Score = how much more orange (orange barrel) or more blue (blue barrel) the body box reads
than the table beside it, in q = log((R+8)/(B+8)), the smaller over the two sides kept (PREREG.md). 1.0 in q is a
factor e = 2.7 in R/B. 'ovt' = the orange part minus the less red side (the guard's number). 'abs' = the orange
part's own q (today's check: at least 0.8). The floors of step 2 (not picked here): score 0.5, ovt 0.5.

## 1. Barrels, per place and light

| place | light (condition) | barrels o/b | no table | score median o / b | score 10th pct o / b | score >= 0.5 | ovt median | ovt >= 0.5 | abs >= 0.8 |
|---|---|---|---|---|---|---|---|---|---|
| abp_gray | both_abpgray | 7/9 | 3 | 1.95 / 1.91 | 1.3 / 0.89 | 1.0 | 1.91 | 0.923 | 0.933 |
| abp_white | window_abpwhite | 15/17 | 5 | 0.93 / 1.9 | 0.58 / 1.66 | 0.963 | 1.41 | 0.926 | 0.929 |
| campus_study | campus_light | 17/18 | 4 | 1.51 / 1.31 | 1.15 / 0.99 | 0.968 | 1.49 | 1.0 | 0.943 |
| home_bathtile | lampcool6_bathtile | 8/7 | 1 | 1.16 / 1.56 | 0.28 / 1.46 | 0.857 | 1.19 | 1.0 | 1.0 |
| home_bathtile | lampmid3_bathtile | 8/7 | 1 | 0.67 / 1.02 | 0.2 / 0.95 | 0.857 | 0.75 | 1.0 | 1.0 |
| home_bathtile | lampmid6_bathtile | 8/7 | 1 | 0.7 / 1.17 | 0.28 / 1.1 | 0.857 | 0.79 | 1.0 | 1.0 |
| home_bathtile | lampwarm6_bathtile | 8/7 | 1 | 0.26 / 1.31 | 0.17 / 1.06 | 0.5 | 0.33 | 0.214 | 1.0 |
| home_black | window_black | 15/11 | 7 | 0.71 / 0.79 | 0.33 / 0.2 | 0.842 | 0.6 | 0.722 | 0.182 |
| home_glass | lampcool6_glass | 8/7 | 2 | 1.55 / 1.48 | 0.99 / 1.05 | 1.0 | 1.67 | 1.0 | 0.8 |
| home_glass | lampmid3_glass | 8/7 | 2 | 1.49 / 1.56 | 0.94 / 1.07 | 1.0 | 1.6 | 1.0 | 0.8 |
| home_glass | lampmid6_glass | 8/7 | 2 | 1.56 / 1.67 | 0.99 / 1.12 | 1.0 | 1.63 | 1.0 | 0.8 |
| home_glass | lampwarm6_glass | 8/7 | 2 | 1.44 / 1.59 | 0.91 / 1.15 | 1.0 | 1.56 | 0.923 | 0.933 |
| home_glass | window_glass | 8/7 | 2 | 1.55 / 1.48 | 0.98 / 1.03 | 1.0 | 1.56 | 1.0 | 0.8 |
| home_ottoman | lampcool6_ottoman | 8/7 | 3 | 1.19 / 0.92 | 0.69 / 0.7 | 1.0 | 1.3 | 1.0 | 0.867 |
| home_ottoman | lampmid3_ottoman | 8/7 | 14 | 1.35 / None | 1.35 / None | 1.0 | 1.35 | 1.0 | 1.0 |
| home_ottoman | lampmid6_ottoman | 8/7 | 3 | 1.15 / 0.65 | 0.85 / 0.49 | 0.917 | 1.45 | 1.0 | 0.933 |
| home_ottoman | lampwarm6_ottoman | 8/7 | 2 | 1.13 / 0.37 | 0.82 / 0.3 | 0.538 | 1.33 | 1.0 | 1.0 |
| home_white | window_light | 16/13 | 5 | 1.81 / 1.85 | 0.54 / 1.3 | 0.875 | 1.83 | 0.917 | 0.897 |
| home_wooddesk | lampcool1_wood (brightness 1: out) | 10/11 | 17 | 0.87 / None | 0.65 / None | 1.0 | 0.93 | 1.0 | 0.889 |
| home_wooddesk | lampcool3_wood | 10/11 | 3 | 0.61 / 0.95 | 0.12 / 0.66 | 0.778 | 0.64 | 0.722 | 0.85 |
| home_wooddesk | lampcool6_wood | 10/11 | 3 | 0.71 / 1.22 | -0.04 / 0.88 | 0.778 | 0.72 | 0.722 | 0.85 |
| home_wooddesk | lampmid1_wood (brightness 1: out) | 10/11 | 17 | 0.86 / None | 0.68 / None | 1.0 | 0.92 | 1.0 | 0.9 |
| home_wooddesk | lampmid3_wood | 10/11 | 3 | 0.43 / 0.85 | 0.04 / 0.66 | 0.5 | 0.44 | 0.333 | 0.85 |
| home_wooddesk | lampmid6_wood | 10/11 | 3 | 0.36 / 1.28 | -0.2 / 0.97 | 0.611 | 0.39 | 0.333 | 0.9 |
| home_wooddesk | lampwarm1_wood (brightness 1: out) | 10/11 | 14 | 0.62 / None | 0.53 / None | 0.857 | 0.66 | 0.7 | 0.733 |
| home_wooddesk | lampwarm3_wood | 10/11 | 3 | 0.31 / 1.01 | 0.01 / 0.71 | 0.5 | 0.31 | 0.222 | 0.95 |
| home_wooddesk | lampwarm6_wood | 10/11 | 3 | 0.16 / 1.43 | -0.37 / 1.06 | 0.5 | 0.2 | 0.0 | 0.95 |
| uc_palewood | overheaddim_palewood | 9/6 | 1 | 1.09 / 1.75 | 0.91 / 0.45 | 0.929 | 1.32 | 1.0 | 1.0 |

## 2. Empty frames and the stop condition (brightness 1 left out)

A grid box 'scores like a barrel' when its orange score >= the place's orange median or its blue score >= the blue
median (colors with at least 3 scored barrels there). A place fires above 5%. STOP at 2 places.

| place | barrel median o / b | empty frames (clean) | grid boxes | 99th pct o / b | like a barrel | ... clean frames only | like a 10th-pct barrel | fires |
|---|---|---|---|---|---|---|---|---|
| abp_gray | 1.95 / 1.91 | 1 (0) | 451 | 0.52 / 0.75 | 0.0% | n/a | 0.7% | no |
| abp_white | 0.93 / 1.9 | 1 (0) | 458 | 0.69 / 0.62 | 0.0% | n/a | 1.5% | no |
| campus_study | 1.51 / 1.31 | 4 (4) | 1555 | 0.48 / 0.4 | 0.3% | 0.3% | 0.8% | no |
| home_bathtile | 0.66 / 1.24 | 4 (0) | 1677 | 0.39 / 0.5 | 0.1% | n/a | 12.8% | no |
| home_black | 0.71 / 0.79 | 1 (1) | 446 | 0.31 / 0.08 | 0.0% | 0.0% | 0.9% | no |
| home_glass | 1.54 / 1.56 | 6 (0) | 2517 | 0.98 / 1.12 | 0.3% | n/a | 3.3% | no |
| home_ottoman | 1.15 / 0.58 | 4 (0) | 1204 | 0.29 / 0.22 | 0.0% | n/a | 0.2% | no |
| home_white | 1.81 / 1.85 | 2 (2) | 785 | 0.15 / 0.15 | 0.0% | 0.0% | 0.0% | no |
| home_wooddesk | 0.35 / 1.08 | 6 (0) | 2716 | 0.49 / 0.44 | 2.0% | n/a | 47.4% | no |
| uc_palewood | 1.09 / 1.75 | 1 (0) | 394 | 0.36 / 0.67 | 0.0% | n/a | 1.8% | no |

**Places that fire: 0 (none). Stop condition: not fired: step 2 may run.**

## 3. By how the barrel is seen and by its width (brightness 1 left out)

| group | barrels | no table | score median | 10th pct | score >= 0.5 | ovt median | ovt >= 0.5 |
|---|---|---|---|---|---|---|---|
| plain (no flag) | 324 | 50 | 1.26 | 0.45 | 0.891 | 1.27 | 0.817 |
| occluded | 90 | 13 | 0.65 | -0.04 | 0.571 | 0.79 | 0.701 |
| truncated | 61 | 16 | 1.13 | 0.31 | 0.822 | 0.55 | 0.667 |
| width < 25 px (far) | 1 | 0 | 0.88 | 0.88 | 1.0 | 1.49 | 1.0 |
| width 25-40 px | 65 | 2 | 1.16 | 0.37 | 0.857 | 0.97 | 0.762 |
| width >= 40 px (near) | 408 | 77 | 1.12 | 0.29 | 0.813 | 1.01 | 0.779 |
| orange barrels | 243 | 45 | 0.89 | 0.12 | 0.722 | 1.06 | 0.763 |
| blue barrels | 231 | 34 | 1.22 | 0.61 | 0.919 | 0.89 | 0.791 |

## 4. The two channels: body minus table, median (da = log R/G, db = log B/G), per place (brightness 1 left out)

| place | orange barrels da / db | blue barrels da / db |
|---|---|---|
| abp_gray | 1.44 / -0.53 (n 6) | -1.2 / 0.74 (n 7) |
| abp_white | 0.59 / -0.36 (n 10) | -1.21 / 0.69 (n 17) |
| campus_study | 0.83 / -0.66 (n 15) | -0.84 / 0.53 (n 16) |
| home_bathtile | 0.53 / -0.12 (n 32) | -0.43 / 0.74 (n 24) |
| home_black | 0.22 / -0.49 (n 8) | -0.6 / 0.23 (n 11) |
| home_glass | 0.84 / -0.69 (n 30) | -0.98 / 0.68 (n 35) |
| home_ottoman | 0.29 / -0.87 (n 22) | -0.38 / 0.18 (n 16) |
| home_white | 0.97 / -0.81 (n 13) | -1.06 / 0.75 (n 11) |
| home_wooddesk | 0.25 / -0.08 (n 54) | -0.36 / 0.65 (n 54) |
| uc_palewood | 0.57 / -0.61 (n 8) | -1.16 / 0.59 (n 6) |

Side boxes dropped (all barrels): {'edge': 122, 'barrel': 238, 'unusable': 79}. A barrel with both dropped has no score ('no table').
