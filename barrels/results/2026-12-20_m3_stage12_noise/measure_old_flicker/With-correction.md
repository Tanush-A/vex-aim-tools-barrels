# Where stage 12's paint sits: With-correction, noise old, flicker replay (231 train frames, 11 runs each)

Pixels stage 12 paints before any rule, all runs: 3596171; still painted after the version's own rules: 3596171. Every table below is on the pixels still painted. Three numbers in a cell are the 10th / 50th / 90th percentile.

Scene kind read from the picture stage 12 reads against the kind of the clean photo: the same in 1930 of 2096 runs with stage 12 (read dim on a bright photo 166, read bright on a dim photo 0).

## By what the pixel ends as, every run

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 116583 | 0.23 / 0.43 / 0.67 | 12.35 / 44.36 / 78.50 | 0.02 / 0.05 / 0.16 | 2.61 / 11.01 / 23.35 | 0.80 / 4.74 / 34.23 | 3.91 / 15.77 / 33.57 | 71.00 / 235.00 / 246.00 |
| on a barrel found anyway | 15329 | 0.19 / 0.38 / 0.58 | 10.22 / 27.26 / 59.55 | 0.03 / 0.08 / 0.33 | 1.82 / 7.61 / 23.07 | 0.65 / 5.28 / 30.02 | 3.42 / 11.24 / 24.94 | 95.00 / 154.00 / 240.00 |
| on a missed barrel | 53820 | 0.24 / 0.51 / 0.83 | 6.46 / 14.50 / 65.88 | 0.03 / 0.19 / 0.73 | 0.39 / 2.53 / 14.38 | 0.70 / 4.79 / 27.43 | 2.29 / 6.44 / 33.70 | 52.00 / 74.00 / 237.00 |
| in a stray stage 12 box | 15420 | 0.43 / 0.51 / 0.62 | 18.08 / 30.54 / 38.02 | 0.05 / 0.07 / 0.11 | 3.85 / 6.57 / 10.26 | 0.22 / 1.08 / 2.86 | 6.21 / 12.55 / 16.12 | 70.00 / 84.00 / 98.00 |
| in a second or wrong-color stage 12 box | 509 | 0.30 / 0.41 / 0.74 | 14.71 / 19.72 / 36.73 | 0.07 / 0.12 / 0.26 | 1.14 / 4.44 / 9.47 | 0.13 / 0.70 / 1.85 | 4.16 / 5.49 / 8.04 | 73.00 / 142.00 / 152.00 |
| in a box the guard refused | 2299 | 0.27 / 0.38 / 0.48 | 10.70 / 14.61 / 25.75 | 0.08 / 0.10 / 0.13 | 4.37 / 6.16 / 8.75 | 0.24 / 0.89 / 2.13 | 3.66 / 5.03 / 12.38 | 68.00 / 72.00 / 116.00 |
| nothing | 3392211 | 0.36 / 0.55 / 0.80 | 12.10 / 21.23 / 45.89 | 0.05 / 0.10 / 0.17 | 1.48 / 4.27 / 10.36 | 0.18 / 1.23 / 4.20 | 4.87 / 8.89 / 20.17 | 34.00 / 58.00 / 156.00 |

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
| on a barrel only stage 12 finds | 105430 | 0.23 / 0.43 / 0.67 | 12.17 / 44.41 / 78.45 | 0.02 / 0.05 / 0.17 | 2.52 / 10.89 / 23.18 | 0.81 / 4.74 / 34.19 | 3.89 / 15.80 / 33.53 | 70.00 / 235.00 / 246.00 |
| on a barrel found anyway | 13800 | 0.19 / 0.38 / 0.58 | 10.29 / 27.30 / 59.86 | 0.03 / 0.08 / 0.33 | 1.84 / 7.70 / 23.06 | 0.68 / 5.56 / 30.22 | 3.48 / 11.19 / 25.13 | 95.00 / 156.00 / 240.00 |
| on a missed barrel | 49862 | 0.25 / 0.52 / 0.83 | 6.53 / 14.46 / 66.36 | 0.03 / 0.19 / 0.75 | 0.37 / 2.41 / 14.77 | 0.79 / 5.31 / 28.42 | 2.34 / 6.49 / 33.77 | 52.00 / 74.00 / 237.00 |
| in a stray stage 12 box | 13873 | 0.43 / 0.51 / 0.61 | 17.81 / 30.25 / 37.86 | 0.05 / 0.07 / 0.12 | 3.94 / 6.51 / 10.15 | 0.21 / 1.05 / 2.74 | 6.13 / 12.31 / 16.00 | 72.00 / 84.00 / 98.00 |
| in a second or wrong-color stage 12 box | 509 | 0.30 / 0.41 / 0.74 | 14.71 / 19.72 / 36.73 | 0.07 / 0.12 / 0.26 | 1.14 / 4.44 / 9.47 | 0.13 / 0.70 / 1.85 | 4.16 / 5.49 / 8.04 | 73.00 / 142.00 / 152.00 |
| in a box the guard refused | 2299 | 0.27 / 0.38 / 0.48 | 10.70 / 14.61 / 25.75 | 0.08 / 0.10 / 0.13 | 4.37 / 6.16 / 8.75 | 0.24 / 0.89 / 2.13 | 3.66 / 5.03 / 12.38 | 68.00 / 72.00 / 116.00 |
| nothing | 3096143 | 0.36 / 0.55 / 0.80 | 12.03 / 21.09 / 45.84 | 0.05 / 0.10 / 0.17 | 1.47 / 4.27 / 10.24 | 0.18 / 1.24 / 4.21 | 4.83 / 8.81 / 20.16 | 34.00 / 58.00 / 155.00 |

## Barrels only stage 12 finds and stray stage 12 boxes, by place (every run)

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds, home_black | 93730 | 0.23 / 0.44 / 0.68 | 24.49 / 49.89 / 81.28 | 0.02 / 0.04 / 0.09 | 4.62 / 12.70 / 24.28 | 1.25 / 5.86 / 38.82 | 6.10 / 17.58 / 35.34 | 206.00 / 238.00 / 246.00 |
| on a barrel only stage 12 finds, home_ottoman | 13530 | 0.19 / 0.35 / 0.56 | 4.96 / 9.55 / 16.31 | 0.10 / 0.19 / 0.47 | 1.12 / 3.34 / 6.87 | 0.34 / 1.48 / 11.56 | 1.60 / 3.30 / 6.58 | 32.00 / 58.00 / 74.00 |
| on a barrel only stage 12 finds, home_wooddesk | 9117 | 0.30 / 0.45 / 0.67 | 20.40 / 34.39 / 57.97 | 0.04 / 0.11 / 0.23 | 1.64 / 4.92 / 15.17 | 0.32 / 2.49 / 6.96 | 5.51 / 19.06 / 30.61 | 134.60 / 200.00 / 228.00 |
| on a barrel only stage 12 finds, uc_palewood | 206 | 0.58 / 0.71 / 0.89 | 24.11 / 54.51 / 73.03 | 0.08 / 0.11 / 0.14 | 0.67 / 2.60 / 4.76 | 0.29 / 1.84 / 2.90 | 10.13 / 16.67 / 21.49 | 27.50 / 137.00 / 154.00 |
| in a stray stage 12 box, home_bathtile | 10915 | 0.44 / 0.52 / 0.61 | 24.72 / 31.68 / 37.57 | 0.05 / 0.07 / 0.10 | 4.01 / 7.00 / 9.99 | 0.27 / 1.24 / 2.77 | 9.40 / 13.32 / 16.32 | 77.00 / 87.00 / 97.00 |
| in a stray stage 12 box, home_glass | 1498 | 0.43 / 0.53 / 0.79 | 27.66 / 36.00 / 46.00 | 0.04 / 0.06 / 0.13 | 1.68 / 8.07 / 13.81 | 0.35 / 2.14 / 5.92 | 10.74 / 14.21 / 18.53 | 59.00 / 77.00 / 111.00 |
| in a stray stage 12 box, home_wooddesk | 3007 | 0.40 / 0.47 / 0.53 | 15.35 / 18.35 / 20.72 | 0.08 / 0.10 / 0.12 | 4.18 / 5.26 / 6.55 | 0.12 / 0.57 / 1.24 | 5.05 / 6.41 / 7.88 | 57.00 / 76.00 / 80.00 |

## Does an axis tell the black-table barrels from the bathroom specks?

The chance that a pixel of a black-table barrel only stage 12 finds reads better than a pixel of a stray box at the bathroom tile (0.5 = the axis tells nothing, 1 = it tells them apart every time):

| axis | black-table barrels against bathroom strays | all barrels only stage 12 finds against all its stray boxes |
|---|---:|---:|
| the fixed distance (smaller is better) | 0.68 | 0.68 |
| units inside the limit (larger is better) | 0.80 | 0.70 |
| units clear of the nearest background color (larger) | 0.88 | 0.84 |
| the smaller of those two (larger) | 0.87 | 0.81 |
| units from the barrel's color (smaller is better) | 0.34 | 0.37 |
| brightness (larger) | 1.00 | 0.89 |
| noise / limit (smaller) | 0.77 | 0.67 |

Share of the pixels kept, units inside the limit at least k:

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 99 % | 98 % | 97 % | 96 % | 94 % | 92 % |
| barrels only stage 12 finds, other places | 100 % | 98 % | 93 % | 88 % | 81 % | 63 % | 46 % |
| stray stage 12 boxes, bathroom tile | 100 % | 99 % | 97 % | 95 % | 94 % | 92 % | 90 % |
| stray stage 12 boxes, other places | 100 % | 99 % | 98 % | 97 % | 96 % | 93 % | 87 % |
| on a barrel found anyway | 100 % | 98 % | 96 % | 93 % | 88 % | 79 % | 73 % |
| nothing | 100 % | 97 % | 94 % | 90 % | 85 % | 71 % | 54 % |

Share of the pixels kept, units clear of the nearest background color at least k:

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 96 % | 92 % | 88 % | 83 % | 73 % | 63 % |
| barrels only stage 12 finds, other places | 100 % | 85 % | 68 % | 55 % | 46 % | 36 % | 28 % |
| stray stage 12 boxes, bathroom tile | 100 % | 81 % | 59 % | 39 % | 23 % | 8 % | 3 % |
| stray stage 12 boxes, other places | 100 % | 66 % | 38 % | 24 % | 18 % | 11 % | 7 % |
| on a barrel found anyway | 100 % | 92 % | 84 % | 77 % | 71 % | 62 % | 56 % |
| nothing | 100 % | 75 % | 56 % | 43 % | 32 % | 18 % | 11 % |

Share of the pixels kept, both tests passed by at least k units (the smaller of the two):

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 95 % | 90 % | 85 % | 80 % | 69 % | 57 % |
| barrels only stage 12 finds, other places | 100 % | 83 % | 62 % | 44 % | 30 % | 14 % | 6 % |
| stray stage 12 boxes, bathroom tile | 100 % | 80 % | 58 % | 37 % | 21 % | 6 % | 2 % |
| stray stage 12 boxes, other places | 100 % | 66 % | 37 % | 22 % | 16 % | 9 % | 5 % |
| on a barrel found anyway | 100 % | 91 % | 81 % | 70 % | 60 % | 47 % | 38 % |
| nothing | 100 % | 73 % | 53 % | 39 % | 28 % | 14 % | 7 % |

Share of the pixels kept, units from the barrel's color at most K:

| pixels | 2.0 | 3.0 | 4.0 | 6.0 | 8.0 | 12.0 | 20.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 1 % | 1 % | 3 % | 10 % | 16 % | 30 % | 57 % |
| barrels only stage 12 finds, other places | 11 % | 26 % | 39 % | 55 % | 64 % | 70 % | 82 % |
| stray stage 12 boxes, bathroom tile | 0 % | 0 % | 0 % | 2 % | 6 % | 31 % | 98 % |
| stray stage 12 boxes, other places | 0 % | 0 % | 2 % | 21 % | 61 % | 76 % | 99 % |
| on a barrel found anyway | 2 % | 8 % | 14 % | 26 % | 39 % | 53 % | 76 % |
| nothing | 0 % | 1 % | 5 % | 20 % | 42 % | 69 % | 90 % |

Share of the pixels kept, the fixed distance at most t x the limit (no noise model: a smaller fixed distance):

| pixels | 1.0 | 0.9 | 0.8 | 0.7 | 0.6 | 0.5 |
|---|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 98 % | 96 % | 91 % | 82 % | 63 % |
| barrels only stage 12 finds, other places | 100 % | 99 % | 98 % | 94 % | 88 % | 74 % |
| stray stage 12 boxes, bathroom tile | 100 % | 99 % | 97 % | 95 % | 86 % | 38 % |
| stray stage 12 boxes, other places | 100 % | 99 % | 97 % | 93 % | 86 % | 62 % |
| on a barrel found anyway | 100 % | 99 % | 98 % | 96 % | 92 % | 77 % |
| nothing | 100 % | 96 % | 90 % | 80 % | 61 % | 37 % |

Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), units inside the limit at least k:

| boxes | box-runs | paint, pixels | k = 0.5 | k = 1.0 | k = 1.5 | k = 2.0 | k = 3.0 | k = 4.0 |
|---|---:|---|---|---|---|---|---|---|
| barrels only stage 12 finds, black table | 126 | 243.50 / 652.00 / 1732.00 | 0.99 / 1.00 / 1.00 | 0.97 / 1.00 / 1.00 | 0.95 / 1.00 / 1.00 | 0.93 / 1.00 / 1.00 | 0.89 / 0.99 / 1.00 | 0.85 / 0.98 / 1.00 |
| barrels only stage 12 finds, other places | 37 | 134.60 / 554.00 / 1224.40 | 0.95 / 0.99 / 1.00 | 0.85 / 0.97 / 0.99 | 0.75 / 0.96 / 0.97 | 0.64 / 0.94 / 0.96 | 0.39 / 0.84 / 0.90 | 0.23 / 0.69 / 0.82 |
| stray stage 12 boxes, bathroom tile | 33 | 31.20 / 457.00 / 504.80 | 0.91 / 0.99 / 1.00 | 0.74 / 0.97 / 0.98 | 0.51 / 0.96 / 0.98 | 0.46 / 0.96 / 0.97 | 0.37 / 0.94 / 0.95 | 0.20 / 0.92 / 0.93 |
| stray stage 12 boxes, other places | 16 | 68.00 / 346.00 / 419.50 | 0.96 / 1.00 / 1.00 | 0.92 / 1.00 / 1.00 | 0.88 / 1.00 / 1.00 | 0.83 / 1.00 / 1.00 | 0.78 / 0.99 / 1.00 | 0.72 / 0.90 / 0.97 |

Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), both tests passed by at least k units:

| boxes | box-runs | paint, pixels | k = 0.5 | k = 1.0 | k = 1.5 | k = 2.0 | k = 3.0 | k = 4.0 |
|---|---:|---|---|---|---|---|---|---|
| barrels only stage 12 finds, black table | 126 | 243.50 / 652.00 / 1732.00 | 0.88 / 0.95 / 0.98 | 0.76 / 0.90 / 0.95 | 0.64 / 0.85 / 0.93 | 0.54 / 0.79 / 0.89 | 0.38 / 0.66 / 0.81 | 0.29 / 0.51 / 0.72 |
| barrels only stage 12 finds, other places | 37 | 134.60 / 554.00 / 1224.40 | 0.48 / 0.80 / 0.90 | 0.19 / 0.58 / 0.80 | 0.10 / 0.42 / 0.70 | 0.06 / 0.30 / 0.62 | 0.00 / 0.11 / 0.43 | 0.00 / 0.02 / 0.26 |
| stray stage 12 boxes, bathroom tile | 33 | 31.20 / 457.00 / 504.80 | 0.71 / 0.77 / 0.85 | 0.46 / 0.55 / 0.66 | 0.29 / 0.38 / 0.47 | 0.17 / 0.22 / 0.37 | 0.02 / 0.08 / 0.23 | 0.00 / 0.02 / 0.13 |
| stray stage 12 boxes, other places | 16 | 68.00 / 346.00 / 419.50 | 0.36 / 0.57 / 0.87 | 0.12 / 0.23 / 0.72 | 0.02 / 0.06 / 0.59 | 0.00 / 0.01 / 0.45 | 0.00 / 0.00 / 0.25 | 0.00 / 0.00 / 0.11 |

## The distance between the two references (d), per place: runs with stage 12

| place | runs | d: 10 / 50 / 90 % | runs with one reference only |
|---|---:|---|---:|
| abp_gray | 77 | 1.40 / 2.71 / 2.92 | 11 |
| abp_white | 184 | 2.34 / 2.45 / 2.55 | 0 |
| campus_study | 187 | 1.44 / 1.84 / 2.20 | 12 |
| home_bathtile | 249 | 1.03 / 1.39 / 1.94 | 22 |
| home_black | 99 | 0.94 / 1.38 / 1.55 | 12 |
| home_glass | 346 | 1.54 / 2.24 / 2.38 | 0 |
| home_ottoman | 197 | 1.11 / 1.40 / 1.63 | 3 |
| home_white | 154 | 1.51 / 2.46 / 2.56 | 11 |
| home_wooddesk | 548 | 1.03 / 1.21 / 1.51 | 67 |
| uc_palewood | 55 | 1.25 / 2.36 / 2.48 | 0 |
