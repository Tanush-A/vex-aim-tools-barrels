# Where stage 12's paint sits: No-correction, noise cal, judge replay (42 train frames, 7 runs each)

Pixels stage 12 paints before any rule, all runs: 155971; still painted after the version's own rules: 119664. Every table below is on the pixels still painted. Three numbers in a cell are the 10th / 50th / 90th percentile.

Scene kind read from the picture stage 12 reads against the kind of the clean photo: the same in 74 of 78 runs with stage 12 (read dim on a bright photo 4, read bright on a dim photo 0).

## By what the pixel ends as, every run

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 63291 | 0.28 / 0.47 / 0.70 | 27.67 / 52.37 / 79.40 | 0.02 / 0.04 / 0.09 | 4.23 / 13.27 / 24.38 | 1.45 / 9.48 / 39.18 | 8.12 / 18.53 / 34.86 | 194.00 / 235.00 / 245.00 |
| on a barrel found anyway | 13577 | 0.36 / 0.63 / 0.90 | 21.97 / 46.77 / 75.67 | 0.03 / 0.06 / 0.15 | 1.35 / 5.25 / 14.51 | 1.80 / 5.60 / 26.64 | 8.39 / 22.35 / 42.20 | 146.60 / 221.00 / 242.00 |
| on a missed barrel | 6023 | 0.30 / 0.61 / 0.89 | 25.07 / 50.51 / 76.88 | 0.03 / 0.05 / 0.10 | 1.74 / 7.24 / 19.33 | 1.52 / 6.30 / 32.40 | 7.96 / 19.41 / 42.51 | 203.00 / 234.00 / 243.00 |
| in a stray stage 12 box | 212 | 0.27 / 0.53 / 0.89 | 6.95 / 14.64 / 82.12 | 0.05 / 0.15 / 0.23 | 1.18 / 3.04 / 6.73 | 0.29 / 1.37 / 9.60 | 2.31 / 4.70 / 30.25 | 35.10 / 52.00 / 199.90 |
| in a second or wrong-color stage 12 box | 0 | - | - | - | - | - | - | - |
| in a box the guard refused | 0 | - | - | - | - | - | - | - |
| nothing | 36561 | 0.35 / 0.57 / 0.90 | 9.29 / 24.25 / 46.08 | 0.04 / 0.10 / 0.30 | 0.50 / 3.42 / 13.55 | 0.14 / 1.18 / 6.68 | 3.17 / 8.87 / 21.40 | 39.00 / 122.00 / 175.00 |

## By what the pixel ends as, the clean photo only (run 0)

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 7888 | 0.25 / 0.48 / 0.67 | 25.37 / 54.63 / 79.95 | 0.02 / 0.04 / 0.08 | 4.99 / 15.12 / 25.24 | 1.41 / 8.80 / 42.79 | 7.53 / 22.91 / 37.53 | 200.00 / 234.00 / 244.00 |
| on a barrel found anyway | 5158 | 0.38 / 0.60 / 0.87 | 19.74 / 36.42 / 62.56 | 0.04 / 0.07 / 0.19 | 1.46 / 4.63 / 10.74 | 2.47 / 6.71 / 25.63 | 8.39 / 18.83 / 37.82 | 157.00 / 194.00 / 236.00 |
| on a missed barrel | 1157 | 0.40 / 0.63 / 0.84 | 28.27 / 44.32 / 61.17 | 0.04 / 0.05 / 0.10 | 2.15 / 6.51 / 12.36 | 2.05 / 10.88 / 32.78 | 9.99 / 15.91 / 26.21 | 215.00 / 234.00 / 242.00 |
| in a stray stage 12 box | 0 | - | - | - | - | - | - | - |
| in a second or wrong-color stage 12 box | 0 | - | - | - | - | - | - | - |
| in a box the guard refused | 0 | - | - | - | - | - | - | - |
| nothing | 1982 | 0.27 / 0.43 / 0.66 | 18.82 / 29.58 / 60.65 | 0.03 / 0.07 / 0.10 | 4.43 / 8.29 / 15.96 | 0.24 / 1.00 / 9.85 | 5.37 / 13.52 / 24.88 | 117.00 / 150.00 / 212.00 |

## By what the pixel ends as, the noisy runs only

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 55403 | 0.28 / 0.47 / 0.70 | 27.95 / 52.03 / 79.33 | 0.02 / 0.04 / 0.09 | 4.14 / 13.04 / 24.21 | 1.46 / 9.57 / 38.75 | 8.21 / 18.09 / 34.23 | 194.00 / 235.00 / 245.00 |
| on a barrel found anyway | 8419 | 0.34 / 0.66 / 0.92 | 24.32 / 57.50 / 79.34 | 0.03 / 0.05 / 0.11 | 1.27 / 5.76 / 17.92 | 1.52 / 4.96 / 27.55 | 8.39 / 29.08 / 43.18 | 135.00 / 232.00 / 243.00 |
| on a missed barrel | 4866 | 0.27 / 0.60 / 0.90 | 24.08 / 53.09 / 78.67 | 0.03 / 0.05 / 0.10 | 1.70 / 7.55 / 20.31 | 1.43 / 5.71 / 32.18 | 7.13 / 21.51 / 42.97 | 200.00 / 234.00 / 243.00 |
| in a stray stage 12 box | 212 | 0.27 / 0.53 / 0.89 | 6.95 / 14.64 / 82.12 | 0.05 / 0.15 / 0.23 | 1.18 / 3.04 / 6.73 | 0.29 / 1.37 / 9.60 | 2.31 / 4.70 / 30.25 | 35.10 / 52.00 / 199.90 |
| in a second or wrong-color stage 12 box | 0 | - | - | - | - | - | - | - |
| in a box the guard refused | 0 | - | - | - | - | - | - | - |
| nothing | 34579 | 0.35 / 0.59 / 0.91 | 9.19 / 23.39 / 45.15 | 0.05 / 0.11 / 0.31 | 0.47 / 3.06 / 13.29 | 0.13 / 1.20 / 6.62 | 3.12 / 8.53 / 21.26 | 38.00 / 121.00 / 173.00 |

## Barrels only stage 12 finds and stray stage 12 boxes, by place (every run)

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds, home_black | 63291 | 0.28 / 0.47 / 0.70 | 27.67 / 52.37 / 79.40 | 0.02 / 0.04 / 0.09 | 4.23 / 13.27 / 24.38 | 1.45 / 9.48 / 39.18 | 8.12 / 18.53 / 34.86 | 194.00 / 235.00 / 245.00 |
| in a stray stage 12 box, home_glass | 212 | 0.27 / 0.53 / 0.89 | 6.95 / 14.64 / 82.12 | 0.05 / 0.15 / 0.23 | 1.18 / 3.04 / 6.73 | 0.29 / 1.37 / 9.60 | 2.31 / 4.70 / 30.25 | 35.10 / 52.00 / 199.90 |

## Does an axis tell the black-table barrels from the bathroom specks?

The chance that a pixel of a black-table barrel only stage 12 finds reads better than a pixel of a stray box at the bathroom tile (0.5 = the axis tells nothing, 1 = it tells them apart every time):

| axis | black-table barrels against bathroom strays | all barrels only stage 12 finds against all its stray boxes |
|---|---:|---:|
| the fixed distance (smaller is better) | nan | 0.60 |
| units inside the limit (larger is better) | nan | 0.91 |
| units clear of the nearest background color (larger) | nan | 0.83 |
| the smaller of those two (larger) | nan | 0.87 |
| units from the barrel's color (smaller is better) | nan | 0.17 |
| brightness (larger) | nan | 0.98 |
| noise / limit (smaller) | nan | 0.90 |

Share of the pixels kept, units inside the limit at least k:

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 99 % | 98 % | 98 % | 96 % | 94 % | 91 % |
| barrels only stage 12 finds, other places | - | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | - | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 100 % | 93 % | 91 % | 87 % | 81 % | 51 % | 33 % |
| on a barrel found anyway | 100 % | 97 % | 93 % | 89 % | 83 % | 72 % | 61 % |
| nothing | 100 % | 90 % | 81 % | 71 % | 62 % | 53 % | 46 % |

Share of the pixels kept, units clear of the nearest background color at least k:

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 96 % | 93 % | 90 % | 87 % | 80 % | 73 % |
| barrels only stage 12 finds, other places | - | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | - | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 100 % | 83 % | 63 % | 48 % | 37 % | 25 % | 21 % |
| on a barrel found anyway | 100 % | 98 % | 95 % | 92 % | 89 % | 78 % | 67 % |
| nothing | 100 % | 70 % | 54 % | 44 % | 37 % | 27 % | 19 % |

Share of the pixels kept, both tests passed by at least k units (the smaller of the two):

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 96 % | 92 % | 87 % | 83 % | 74 % | 65 % |
| barrels only stage 12 finds, other places | - | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | - | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 100 % | 76 % | 55 % | 39 % | 26 % | 10 % | 5 % |
| on a barrel found anyway | 100 % | 95 % | 89 % | 83 % | 76 % | 61 % | 47 % |
| nothing | 100 % | 63 % | 43 % | 32 % | 24 % | 15 % | 9 % |

Share of the pixels kept, units from the barrel's color at most K:

| pixels | 2.0 | 3.0 | 4.0 | 6.0 | 8.0 | 12.0 | 20.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 0 % | 1 % | 1 % | 5 % | 10 % | 24 % | 55 % |
| barrels only stage 12 finds, other places | - | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | - | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 7 % | 17 % | 36 % | 68 % | 76 % | 81 % | 84 % |
| on a barrel found anyway | 0 % | 0 % | 1 % | 4 % | 9 % | 20 % | 43 % |
| nothing | 2 % | 8 % | 20 % | 35 % | 46 % | 61 % | 87 % |

Share of the pixels kept, the fixed distance at most t x the limit (no noise model: a smaller fixed distance):

| pixels | 1.0 | 0.9 | 0.8 | 0.7 | 0.6 | 0.5 |
|---|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 98 % | 96 % | 90 % | 79 % | 57 % |
| barrels only stage 12 finds, other places | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 100 % | 92 % | 77 % | 70 % | 62 % | 44 % |
| on a barrel found anyway | 100 % | 89 % | 75 % | 60 % | 45 % | 28 % |
| nothing | 100 % | 90 % | 80 % | 69 % | 54 % | 38 % |

Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), units inside the limit at least k:

| boxes | box-runs | paint, pixels | k = 0.5 | k = 1.0 | k = 1.5 | k = 2.0 | k = 3.0 | k = 4.0 |
|---|---:|---|---|---|---|---|---|---|
| barrels only stage 12 finds, black table | 59 | 294.20 / 999.00 / 2303.20 | 0.98 / 1.00 / 1.00 | 0.97 / 0.99 / 1.00 | 0.95 / 0.98 / 1.00 | 0.93 / 0.97 / 1.00 | 0.89 / 0.95 / 1.00 | 0.86 / 0.93 / 1.00 |
| barrels only stage 12 finds, other places | 0 | - | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | 0 | - | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 1 | 212.00 / 212.00 / 212.00 | 0.93 / 0.93 / 0.93 | 0.91 / 0.91 / 0.91 | 0.87 / 0.87 / 0.87 | 0.81 / 0.81 / 0.81 | 0.51 / 0.51 / 0.51 | 0.33 / 0.33 / 0.33 |

Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), both tests passed by at least k units:

| boxes | box-runs | paint, pixels | k = 0.5 | k = 1.0 | k = 1.5 | k = 2.0 | k = 3.0 | k = 4.0 |
|---|---:|---|---|---|---|---|---|---|
| barrels only stage 12 finds, black table | 59 | 294.20 / 999.00 / 2303.20 | 0.90 / 0.95 / 0.97 | 0.79 / 0.91 / 0.95 | 0.69 / 0.87 / 0.92 | 0.60 / 0.82 / 0.89 | 0.47 / 0.72 / 0.82 | 0.32 / 0.62 / 0.74 |
| barrels only stage 12 finds, other places | 0 | - | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | 0 | - | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 1 | 212.00 / 212.00 / 212.00 | 0.76 / 0.76 / 0.76 | 0.55 / 0.55 / 0.55 | 0.39 / 0.39 / 0.39 | 0.26 / 0.26 / 0.26 | 0.10 / 0.10 / 0.10 | 0.05 / 0.05 / 0.05 |

## The distance between the two references (d), per place: runs with stage 12

| place | runs | d: 10 / 50 / 90 % | runs with one reference only |
|---|---:|---|---:|
| abp_gray | 1 | 1.02 / 1.02 / 1.02 | 0 |
| abp_white | 0 | - | 0 |
| campus_study | 0 | - | 0 |
| home_bathtile | 0 | - | 0 |
| home_black | 59 | 0.88 / 1.33 / 1.43 | 15 |
| home_glass | 14 | 1.29 / 1.44 / 1.50 | 0 |
| home_ottoman | 0 | - | 0 |
| home_white | 0 | - | 0 |
| home_wooddesk | 0 | - | 0 |
| uc_palewood | 4 | 0.31 / 0.33 / 0.34 | 4 |
