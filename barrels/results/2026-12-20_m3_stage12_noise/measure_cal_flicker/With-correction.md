# Where stage 12's paint sits: With-correction, noise cal, flicker replay (231 train frames, 11 runs each)

Pixels stage 12 paints before any rule, all runs: 3783958; still painted after the version's own rules: 3783958. Every table below is on the pixels still painted. Three numbers in a cell are the 10th / 50th / 90th percentile.

Scene kind read from the picture stage 12 reads against the kind of the clean photo: the same in 1873 of 2124 runs with stage 12 (read dim on a bright photo 251, read bright on a dim photo 0).

## By what the pixel ends as, every run

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 122856 | 0.23 / 0.42 / 0.66 | 10.77 / 43.75 / 78.92 | 0.02 / 0.05 / 0.17 | 2.66 / 11.31 / 23.53 | 0.66 / 4.48 / 30.52 | 3.63 / 15.97 / 33.72 | 66.00 / 234.00 / 245.00 |
| on a barrel found anyway | 18910 | 0.22 / 0.42 / 0.72 | 11.84 / 28.49 / 63.28 | 0.03 / 0.08 / 0.26 | 1.53 / 6.55 / 19.67 | 0.49 / 3.33 / 18.74 | 3.91 / 11.78 / 28.09 | 69.00 / 158.00 / 236.00 |
| on a missed barrel | 37632 | 0.22 / 0.46 / 0.82 | 6.35 / 15.50 / 59.65 | 0.05 / 0.16 / 0.57 | 0.61 / 3.02 / 11.32 | 0.39 / 2.72 / 19.18 | 2.11 / 6.28 / 33.42 | 45.00 / 84.00 / 233.00 |
| in a stray stage 12 box | 14887 | 0.41 / 0.55 / 0.81 | 17.45 / 30.88 / 49.09 | 0.04 / 0.07 / 0.16 | 1.55 / 6.18 / 10.70 | 0.25 / 1.37 / 4.26 | 5.88 / 13.20 / 19.38 | 53.00 / 84.00 / 156.00 |
| in a second or wrong-color stage 12 box | 1507 | 0.33 / 0.48 / 0.76 | 16.50 / 23.49 / 44.67 | 0.07 / 0.12 / 0.27 | 0.98 / 4.31 / 9.11 | 0.17 / 0.99 / 2.68 | 4.89 / 7.20 / 11.75 | 71.00 / 144.00 / 161.00 |
| in a box the guard refused | 1455 | 0.33 / 0.44 / 0.67 | 13.07 / 22.82 / 42.33 | 0.05 / 0.10 / 0.18 | 1.83 / 5.97 / 10.33 | 0.15 / 0.90 / 2.48 | 4.21 / 11.59 / 15.16 | 68.00 / 102.00 / 124.00 |
| nothing | 3586711 | 0.36 / 0.56 / 0.80 | 12.20 / 20.91 / 46.00 | 0.05 / 0.11 / 0.18 | 1.32 / 4.11 / 10.49 | 0.17 / 1.20 / 4.12 | 4.75 / 8.74 / 20.53 | 34.00 / 58.00 / 156.00 |

## By what the pixel ends as, the clean photo only (run 0)

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 11153 | 0.20 / 0.40 / 0.64 | 14.59 / 43.94 / 79.14 | 0.02 / 0.05 / 0.11 | 4.34 / 12.24 / 24.82 | 0.75 / 4.78 / 34.69 | 4.04 / 15.54 / 33.97 | 154.00 / 237.00 / 246.00 |
| on a barrel found anyway | 1529 | 0.20 / 0.40 / 0.59 | 9.55 / 26.53 / 57.10 | 0.03 / 0.08 / 0.33 | 1.76 / 6.74 / 23.17 | 0.46 / 2.74 / 28.09 | 2.89 / 12.04 / 24.13 | 84.80 / 135.00 / 240.00 |
| on a missed barrel | 3958 | 0.18 / 0.38 / 0.76 | 5.88 / 15.08 / 59.08 | 0.05 / 0.16 / 0.35 | 1.46 / 3.28 / 10.74 | 0.31 / 1.75 / 9.66 | 2.04 / 5.52 / 32.63 | 49.00 / 119.00 / 230.00 |
| in a stray stage 12 box | 1547 | 0.44 / 0.54 / 0.70 | 25.25 / 32.46 / 39.21 | 0.04 / 0.07 / 0.10 | 3.25 / 6.94 / 11.59 | 0.26 / 1.38 / 3.55 | 10.24 / 14.22 / 17.42 | 63.00 / 83.00 / 96.00 |
| in a second or wrong-color stage 12 box | 0 | - | - | - | - | - | - | - |
| in a box the guard refused | 0 | - | - | - | - | - | - | - |
| nothing | 296068 | 0.37 / 0.56 / 0.78 | 13.04 / 22.49 / 46.34 | 0.05 / 0.10 / 0.16 | 1.65 / 4.33 / 11.53 | 0.18 / 1.13 / 4.08 | 5.45 / 9.61 / 20.28 | 34.00 / 60.00 / 167.00 |

## By what the pixel ends as, the noisy runs only

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 111703 | 0.23 / 0.43 / 0.66 | 10.61 / 43.73 / 78.90 | 0.02 / 0.05 / 0.17 | 2.58 / 11.21 / 23.38 | 0.65 / 4.45 / 30.14 | 3.59 / 16.02 / 33.69 | 64.00 / 234.00 / 245.00 |
| on a barrel found anyway | 17381 | 0.22 / 0.42 / 0.73 | 12.00 / 28.59 / 63.84 | 0.03 / 0.08 / 0.25 | 1.51 / 6.54 / 19.38 | 0.49 / 3.38 / 17.66 | 4.03 / 11.77 / 28.78 | 69.00 / 159.00 / 236.00 |
| on a missed barrel | 33674 | 0.23 / 0.47 / 0.82 | 6.43 / 15.52 / 59.71 | 0.04 / 0.16 / 0.59 | 0.58 / 2.97 / 11.39 | 0.40 / 2.88 / 19.80 | 2.13 / 6.34 / 33.51 | 44.00 / 79.00 / 233.00 |
| in a stray stage 12 box | 13340 | 0.41 / 0.55 / 0.81 | 16.75 / 30.54 / 52.10 | 0.04 / 0.07 / 0.16 | 1.46 / 6.03 / 10.63 | 0.25 / 1.37 / 4.34 | 5.68 / 12.97 / 20.50 | 52.00 / 84.00 / 177.00 |
| in a second or wrong-color stage 12 box | 1507 | 0.33 / 0.48 / 0.76 | 16.50 / 23.49 / 44.67 | 0.07 / 0.12 / 0.27 | 0.98 / 4.31 / 9.11 | 0.17 / 0.99 / 2.68 | 4.89 / 7.20 / 11.75 | 71.00 / 144.00 / 161.00 |
| in a box the guard refused | 1455 | 0.33 / 0.44 / 0.67 | 13.07 / 22.82 / 42.33 | 0.05 / 0.10 / 0.18 | 1.83 / 5.97 / 10.33 | 0.15 / 0.90 / 2.48 | 4.21 / 11.59 / 15.16 | 68.00 / 102.00 / 124.00 |
| nothing | 3290643 | 0.36 / 0.56 / 0.80 | 12.14 / 20.75 / 45.97 | 0.05 / 0.11 / 0.18 | 1.30 / 4.09 / 10.39 | 0.17 / 1.21 / 4.13 | 4.70 / 8.66 / 20.56 | 34.00 / 58.00 / 155.00 |

## Barrels only stage 12 finds and stray stage 12 boxes, by place (every run)

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds, home_black | 96131 | 0.23 / 0.44 / 0.66 | 25.13 / 50.30 / 82.31 | 0.02 / 0.04 / 0.09 | 5.24 / 13.28 / 24.66 | 1.18 / 5.68 / 35.05 | 6.03 / 18.84 / 35.89 | 209.00 / 237.00 / 246.00 |
| on a barrel only stage 12 finds, home_ottoman | 18380 | 0.20 / 0.38 / 0.61 | 5.41 / 10.02 / 20.78 | 0.07 / 0.19 / 0.46 | 1.05 / 3.27 / 8.83 | 0.22 / 1.36 / 10.77 | 1.75 / 3.76 / 9.24 | 30.00 / 58.00 / 81.00 |
| on a barrel only stage 12 finds, home_wooddesk | 8066 | 0.28 / 0.41 / 0.66 | 13.13 / 31.08 / 57.08 | 0.04 / 0.09 / 0.18 | 2.18 / 6.19 / 15.43 | 0.24 / 1.79 / 7.01 | 4.12 / 17.16 / 30.28 | 65.00 / 198.00 / 227.00 |
| on a barrel only stage 12 finds, uc_palewood | 279 | 0.59 / 0.74 / 0.91 | 20.78 / 54.85 / 75.53 | 0.09 / 0.12 / 0.15 | 0.59 / 2.24 / 4.22 | 0.36 / 1.40 / 2.57 | 9.55 / 15.74 / 20.14 | 26.00 / 125.00 / 153.00 |
| in a stray stage 12 box, home_bathtile | 8415 | 0.43 / 0.53 / 0.71 | 23.24 / 31.11 / 38.09 | 0.05 / 0.07 / 0.13 | 1.93 / 6.89 / 10.12 | 0.21 / 1.13 / 2.93 | 7.77 / 13.06 / 16.71 | 71.00 / 86.00 / 98.00 |
| in a stray stage 12 box, home_glass | 5561 | 0.41 / 0.65 / 0.86 | 12.27 / 33.13 / 75.40 | 0.04 / 0.07 / 0.18 | 1.14 / 4.54 / 12.25 | 0.46 / 2.23 / 6.64 | 4.20 / 14.67 / 32.62 | 43.00 / 71.00 / 212.00 |
| in a stray stage 12 box, home_wooddesk | 911 | 0.31 / 0.44 / 0.52 | 15.31 / 18.75 / 23.03 | 0.06 / 0.09 / 0.14 | 4.26 / 6.07 / 11.70 | 0.14 / 0.70 / 2.06 | 4.63 / 6.82 / 9.03 | 70.00 / 79.00 / 113.00 |

## Does an axis tell the black-table barrels from the bathroom specks?

The chance that a pixel of a black-table barrel only stage 12 finds reads better than a pixel of a stray box at the bathroom tile (0.5 = the axis tells nothing, 1 = it tells them apart every time):

| axis | black-table barrels against bathroom strays | all barrels only stage 12 finds against all its stray boxes |
|---|---:|---:|
| the fixed distance (smaller is better) | 0.71 | 0.74 |
| units inside the limit (larger is better) | 0.83 | 0.74 |
| units clear of the nearest background color (larger) | 0.88 | 0.77 |
| the smaller of those two (larger) | 0.87 | 0.76 |
| units from the barrel's color (smaller is better) | 0.31 | 0.42 |
| brightness (larger) | 1.00 | 0.86 |
| noise / limit (smaller) | 0.80 | 0.67 |

Share of the pixels kept, units inside the limit at least k:

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 99 % | 98 % | 98 % | 97 % | 95 % | 93 % |
| barrels only stage 12 finds, other places | 100 % | 97 % | 93 % | 87 % | 80 % | 63 % | 48 % |
| stray stage 12 boxes, bathroom tile | 100 % | 98 % | 95 % | 92 % | 90 % | 86 % | 83 % |
| stray stage 12 boxes, other places | 100 % | 96 % | 92 % | 88 % | 84 % | 74 % | 61 % |
| on a barrel found anyway | 100 % | 97 % | 94 % | 90 % | 86 % | 77 % | 69 % |
| nothing | 100 % | 97 % | 93 % | 88 % | 82 % | 68 % | 52 % |

Share of the pixels kept, units clear of the nearest background color at least k:

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 96 % | 92 % | 87 % | 82 % | 72 % | 62 % |
| barrels only stage 12 finds, other places | 100 % | 79 % | 62 % | 49 % | 41 % | 30 % | 23 % |
| stray stage 12 boxes, bathroom tile | 100 % | 77 % | 55 % | 37 % | 23 % | 9 % | 3 % |
| stray stage 12 boxes, other places | 100 % | 86 % | 71 % | 59 % | 48 % | 32 % | 21 % |
| on a barrel found anyway | 100 % | 90 % | 80 % | 72 % | 64 % | 53 % | 43 % |
| nothing | 100 % | 74 % | 56 % | 42 % | 32 % | 18 % | 11 % |

Share of the pixels kept, both tests passed by at least k units (the smaller of the two):

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 95 % | 90 % | 85 % | 80 % | 69 % | 58 % |
| barrels only stage 12 finds, other places | 100 % | 76 % | 55 % | 38 % | 26 % | 12 % | 5 % |
| stray stage 12 boxes, bathroom tile | 100 % | 76 % | 53 % | 35 % | 22 % | 8 % | 2 % |
| stray stage 12 boxes, other places | 100 % | 83 % | 65 % | 51 % | 41 % | 24 % | 13 % |
| on a barrel found anyway | 100 % | 87 % | 75 % | 63 % | 53 % | 37 % | 27 % |
| nothing | 100 % | 72 % | 52 % | 37 % | 27 % | 13 % | 6 % |

Share of the pixels kept, units from the barrel's color at most K:

| pixels | 2.0 | 3.0 | 4.0 | 6.0 | 8.0 | 12.0 | 20.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 1 % | 2 % | 4 % | 10 % | 16 % | 28 % | 53 % |
| barrels only stage 12 finds, other places | 10 % | 26 % | 39 % | 57 % | 68 % | 76 % | 87 % |
| stray stage 12 boxes, bathroom tile | 0 % | 0 % | 0 % | 3 % | 11 % | 38 % | 98 % |
| stray stage 12 boxes, other places | 2 % | 4 % | 9 % | 20 % | 33 % | 44 % | 81 % |
| on a barrel found anyway | 1 % | 5 % | 11 % | 22 % | 33 % | 51 % | 78 % |
| nothing | 0 % | 2 % | 6 % | 21 % | 43 % | 70 % | 89 % |

Share of the pixels kept, the fixed distance at most t x the limit (no noise model: a smaller fixed distance):

| pixels | 1.0 | 0.9 | 0.8 | 0.7 | 0.6 | 0.5 |
|---|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 98 % | 96 % | 92 % | 83 % | 65 % |
| barrels only stage 12 finds, other places | 100 % | 99 % | 97 % | 93 % | 87 % | 76 % |
| stray stage 12 boxes, bathroom tile | 100 % | 98 % | 94 % | 89 % | 78 % | 35 % |
| stray stage 12 boxes, other places | 100 % | 95 % | 83 % | 65 % | 48 % | 33 % |
| on a barrel found anyway | 100 % | 98 % | 94 % | 89 % | 81 % | 66 % |
| nothing | 100 % | 96 % | 90 % | 79 % | 60 % | 36 % |

Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), units inside the limit at least k:

| boxes | box-runs | paint, pixels | k = 0.5 | k = 1.0 | k = 1.5 | k = 2.0 | k = 3.0 | k = 4.0 |
|---|---:|---|---|---|---|---|---|---|
| barrels only stage 12 finds, black table | 118 | 238.70 / 740.00 / 1720.40 | 0.99 / 1.00 / 1.00 | 0.98 / 1.00 / 1.00 | 0.97 / 1.00 / 1.00 | 0.95 / 1.00 / 1.00 | 0.90 / 0.99 / 1.00 | 0.86 / 0.99 / 1.00 |
| barrels only stage 12 finds, other places | 51 | 105.00 / 264.00 / 1246.00 | 0.94 / 0.98 / 1.00 | 0.87 / 0.96 / 1.00 | 0.77 / 0.93 / 0.99 | 0.62 / 0.89 / 0.96 | 0.38 / 0.77 / 0.90 | 0.17 / 0.69 / 0.84 |
| stray stage 12 boxes, bathroom tile | 40 | 28.00 / 58.50 / 474.50 | 0.84 / 0.98 / 1.00 | 0.62 / 0.91 / 0.98 | 0.28 / 0.84 / 0.98 | 0.09 / 0.78 / 0.97 | 0.00 / 0.44 / 0.96 | 0.00 / 0.26 / 0.93 |
| stray stage 12 boxes, other places | 20 | 97.50 / 364.00 / 473.00 | 0.87 / 0.98 / 1.00 | 0.73 / 0.95 / 1.00 | 0.57 / 0.92 / 1.00 | 0.45 / 0.90 / 1.00 | 0.23 / 0.81 / 0.98 | 0.12 / 0.70 / 0.95 |

Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), both tests passed by at least k units:

| boxes | box-runs | paint, pixels | k = 0.5 | k = 1.0 | k = 1.5 | k = 2.0 | k = 3.0 | k = 4.0 |
|---|---:|---|---|---|---|---|---|---|
| barrels only stage 12 finds, black table | 118 | 238.70 / 740.00 / 1720.40 | 0.89 / 0.94 / 0.98 | 0.77 / 0.89 / 0.95 | 0.67 / 0.83 / 0.92 | 0.57 / 0.76 / 0.88 | 0.40 / 0.61 / 0.80 | 0.29 / 0.48 / 0.73 |
| barrels only stage 12 finds, other places | 51 | 105.00 / 264.00 / 1246.00 | 0.49 / 0.76 / 0.89 | 0.19 / 0.55 / 0.78 | 0.10 / 0.38 / 0.67 | 0.03 / 0.24 / 0.57 | 0.00 / 0.09 / 0.36 | 0.00 / 0.02 / 0.19 |
| stray stage 12 boxes, bathroom tile | 40 | 28.00 / 58.50 / 474.50 | 0.53 / 0.68 / 0.83 | 0.23 / 0.45 / 0.65 | 0.03 / 0.27 / 0.45 | 0.00 / 0.15 / 0.34 | 0.00 / 0.03 / 0.13 | 0.00 / 0.00 / 0.06 |
| stray stage 12 boxes, other places | 20 | 97.50 / 364.00 / 473.00 | 0.59 / 0.82 / 0.94 | 0.24 / 0.66 / 0.84 | 0.10 / 0.50 / 0.76 | 0.03 / 0.38 / 0.65 | 0.01 / 0.19 / 0.51 | 0.00 / 0.08 / 0.32 |

## The distance between the two references (d), per place: runs with stage 12

| place | runs | d: 10 / 50 / 90 % | runs with one reference only |
|---|---:|---|---:|
| abp_gray | 79 | 1.38 / 2.68 / 2.84 | 11 |
| abp_white | 183 | 2.34 / 2.46 / 2.58 | 0 |
| campus_study | 187 | 1.44 / 1.84 / 2.20 | 12 |
| home_bathtile | 254 | 0.92 / 1.38 / 1.93 | 24 |
| home_black | 98 | 0.94 / 1.39 / 1.55 | 12 |
| home_glass | 361 | 1.53 / 2.23 / 2.37 | 0 |
| home_ottoman | 197 | 1.09 / 1.37 / 1.64 | 6 |
| home_white | 154 | 1.51 / 2.47 / 2.58 | 11 |
| home_wooddesk | 556 | 1.03 / 1.21 / 1.51 | 67 |
| uc_palewood | 55 | 1.25 / 2.36 / 2.46 | 0 |
