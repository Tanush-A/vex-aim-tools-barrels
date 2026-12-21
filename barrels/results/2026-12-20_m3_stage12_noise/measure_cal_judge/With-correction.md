# Where stage 12's paint sits: With-correction, noise cal, judge replay (42 train frames, 7 runs each)

Pixels stage 12 paints before any rule, all runs: 149060; still painted after the version's own rules: 149060. Every table below is on the pixels still painted. Three numbers in a cell are the 10th / 50th / 90th percentile.

Scene kind read from the picture stage 12 reads against the kind of the clean photo: the same in 85 of 91 runs with stage 12 (read dim on a bright photo 6, read bright on a dim photo 0).

## By what the pixel ends as, every run

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 62654 | 0.26 / 0.46 / 0.68 | 27.50 / 52.18 / 81.71 | 0.02 / 0.04 / 0.09 | 4.44 / 12.80 / 24.13 | 1.23 / 6.14 / 36.25 | 7.28 / 19.47 / 35.28 | 206.00 / 237.00 / 246.00 |
| on a barrel found anyway | 5443 | 0.26 / 0.51 / 0.82 | 22.53 / 49.42 / 86.09 | 0.02 / 0.05 / 0.09 | 2.46 / 9.95 / 22.57 | 1.02 / 5.79 / 27.84 | 8.78 / 20.67 / 42.08 | 132.00 / 232.00 / 244.00 |
| on a missed barrel | 5438 | 0.23 / 0.65 / 0.88 | 21.98 / 50.80 / 73.04 | 0.03 / 0.07 / 0.11 | 1.48 / 5.36 / 15.70 | 1.37 / 4.32 / 34.60 | 5.63 / 22.67 / 39.01 | 192.00 / 233.00 / 243.00 |
| in a stray stage 12 box | 2486 | 0.29 / 0.59 / 0.84 | 11.78 / 23.54 / 71.28 | 0.03 / 0.12 / 0.24 | 1.07 / 3.47 / 26.52 | 0.41 / 2.35 / 8.49 | 3.99 / 8.51 / 32.89 | 37.00 / 67.00 / 211.00 |
| in a second or wrong-color stage 12 box | 0 | - | - | - | - | - | - | - |
| in a box the guard refused | 0 | - | - | - | - | - | - | - |
| nothing | 73039 | 0.24 / 0.51 / 0.86 | 11.53 / 29.50 / 58.24 | 0.03 / 0.08 / 0.21 | 0.89 / 5.75 / 18.42 | 0.34 / 2.38 / 9.91 | 3.58 / 10.62 / 24.82 | 37.00 / 119.00 / 239.00 |

## By what the pixel ends as, the clean photo only (run 0)

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 10138 | 0.20 / 0.41 / 0.65 | 21.68 / 46.67 / 80.50 | 0.02 / 0.04 / 0.09 | 5.16 / 13.08 / 25.24 | 1.14 / 5.54 / 38.10 | 5.12 / 16.99 / 34.77 | 206.00 / 238.00 / 246.00 |
| on a barrel found anyway | 563 | 0.23 / 0.39 / 0.53 | 21.17 / 42.29 / 69.50 | 0.02 / 0.04 / 0.08 | 6.14 / 15.84 / 28.69 | 0.68 / 6.64 / 26.36 | 13.92 / 21.66 / 26.14 | 132.00 / 229.00 / 245.80 |
| on a missed barrel | 668 | 0.33 / 0.73 / 0.90 | 25.55 / 57.23 / 76.86 | 0.04 / 0.07 / 0.14 | 1.16 / 3.32 / 11.88 | 1.20 / 3.53 / 8.58 | 8.12 / 33.32 / 39.31 | 161.60 / 233.00 / 240.00 |
| in a stray stage 12 box | 0 | - | - | - | - | - | - | - |
| in a second or wrong-color stage 12 box | 0 | - | - | - | - | - | - | - |
| in a box the guard refused | 0 | - | - | - | - | - | - | - |
| nothing | 6141 | 0.18 / 0.38 / 0.76 | 16.74 / 31.06 / 47.22 | 0.04 / 0.08 / 0.12 | 2.14 / 8.68 / 21.14 | 0.28 / 2.04 / 8.14 | 5.09 / 10.51 / 21.70 | 69.00 / 186.00 / 242.00 |

## By what the pixel ends as, the noisy runs only

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 52516 | 0.27 / 0.47 / 0.68 | 28.70 / 53.20 / 81.93 | 0.02 / 0.04 / 0.09 | 4.33 / 12.76 / 23.91 | 1.25 / 6.27 / 36.07 | 7.93 / 19.93 / 35.35 | 206.00 / 237.00 / 246.00 |
| on a barrel found anyway | 4880 | 0.27 / 0.53 / 0.83 | 23.01 / 50.31 / 87.73 | 0.02 / 0.05 / 0.10 | 2.26 / 9.52 / 21.22 | 1.09 / 5.75 / 28.18 | 8.42 / 20.36 / 42.58 | 132.00 / 232.00 / 244.00 |
| on a missed barrel | 4770 | 0.23 / 0.63 / 0.88 | 21.68 / 49.72 / 72.45 | 0.03 / 0.07 / 0.11 | 1.52 / 5.86 / 16.20 | 1.41 / 4.59 / 37.43 | 5.37 / 20.37 / 38.96 | 195.00 / 233.00 / 243.00 |
| in a stray stage 12 box | 2486 | 0.29 / 0.59 / 0.84 | 11.78 / 23.54 / 71.28 | 0.03 / 0.12 / 0.24 | 1.07 / 3.47 / 26.52 | 0.41 / 2.35 / 8.49 | 3.99 / 8.51 / 32.89 | 37.00 / 67.00 / 211.00 |
| in a second or wrong-color stage 12 box | 0 | - | - | - | - | - | - | - |
| in a box the guard refused | 0 | - | - | - | - | - | - | - |
| nothing | 66898 | 0.25 / 0.52 / 0.87 | 11.20 / 29.26 / 59.85 | 0.03 / 0.08 / 0.21 | 0.84 / 5.52 / 18.15 | 0.35 / 2.41 / 10.08 | 3.49 / 10.63 / 25.60 | 36.00 / 111.00 / 239.00 |

## Barrels only stage 12 finds and stray stage 12 boxes, by place (every run)

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds, home_black | 62654 | 0.26 / 0.46 / 0.68 | 27.50 / 52.18 / 81.71 | 0.02 / 0.04 / 0.09 | 4.44 / 12.80 / 24.13 | 1.23 / 6.14 / 36.25 | 7.28 / 19.47 / 35.28 | 206.00 / 237.00 / 246.00 |
| in a stray stage 12 box, home_glass | 2486 | 0.29 / 0.59 / 0.84 | 11.78 / 23.54 / 71.28 | 0.03 / 0.12 / 0.24 | 1.07 / 3.47 / 26.52 | 0.41 / 2.35 / 8.49 | 3.99 / 8.51 / 32.89 | 37.00 / 67.00 / 211.00 |

## Does an axis tell the black-table barrels from the bathroom specks?

The chance that a pixel of a black-table barrel only stage 12 finds reads better than a pixel of a stray box at the bathroom tile (0.5 = the axis tells nothing, 1 = it tells them apart every time):

| axis | black-table barrels against bathroom strays | all barrels only stage 12 finds against all its stray boxes |
|---|---:|---:|
| the fixed distance (smaller is better) | nan | 0.66 |
| units inside the limit (larger is better) | nan | 0.79 |
| units clear of the nearest background color (larger) | nan | 0.73 |
| the smaller of those two (larger) | nan | 0.76 |
| units from the barrel's color (smaller is better) | nan | 0.31 |
| brightness (larger) | nan | 0.97 |
| noise / limit (smaller) | nan | 0.76 |

Share of the pixels kept, units inside the limit at least k:

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 99 % | 98 % | 97 % | 96 % | 94 % | 91 % |
| barrels only stage 12 finds, other places | - | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | - | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 100 % | 95 % | 91 % | 85 % | 76 % | 57 % | 45 % |
| on a barrel found anyway | 100 % | 98 % | 96 % | 94 % | 92 % | 88 % | 83 % |
| nothing | 100 % | 94 % | 89 % | 83 % | 78 % | 70 % | 62 % |

Share of the pixels kept, units clear of the nearest background color at least k:

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 96 % | 92 % | 88 % | 83 % | 73 % | 64 % |
| barrels only stage 12 finds, other places | - | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | - | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 100 % | 88 % | 75 % | 65 % | 55 % | 42 % | 34 % |
| on a barrel found anyway | 100 % | 95 % | 90 % | 85 % | 80 % | 71 % | 62 % |
| nothing | 100 % | 86 % | 74 % | 64 % | 56 % | 41 % | 31 % |

Share of the pixels kept, both tests passed by at least k units (the smaller of the two):

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 95 % | 90 % | 85 % | 80 % | 69 % | 58 % |
| barrels only stage 12 finds, other places | - | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | - | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 100 % | 84 % | 69 % | 56 % | 44 % | 29 % | 21 % |
| on a barrel found anyway | 100 % | 93 % | 86 % | 80 % | 75 % | 64 % | 54 % |
| nothing | 100 % | 81 % | 65 % | 53 % | 43 % | 29 % | 20 % |

Share of the pixels kept, units from the barrel's color at most K:

| pixels | 2.0 | 3.0 | 4.0 | 6.0 | 8.0 | 12.0 | 20.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 0 % | 1 % | 2 % | 7 % | 12 % | 24 % | 52 % |
| barrels only stage 12 finds, other places | - | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | - | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 2 % | 5 % | 10 % | 31 % | 47 % | 61 % | 74 % |
| on a barrel found anyway | 0 % | 1 % | 1 % | 4 % | 8 % | 21 % | 48 % |
| nothing | 2 % | 6 % | 13 % | 24 % | 36 % | 57 % | 83 % |

Share of the pixels kept, the fixed distance at most t x the limit (no noise model: a smaller fixed distance):

| pixels | 1.0 | 0.9 | 0.8 | 0.7 | 0.6 | 0.5 |
|---|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 98 % | 95 % | 91 % | 81 % | 60 % |
| barrels only stage 12 finds, other places | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 100 % | 95 % | 86 % | 70 % | 52 % | 36 % |
| on a barrel found anyway | 100 % | 95 % | 89 % | 79 % | 67 % | 49 % |
| nothing | 100 % | 93 % | 85 % | 75 % | 63 % | 49 % |

Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), units inside the limit at least k:

| boxes | box-runs | paint, pixels | k = 0.5 | k = 1.0 | k = 1.5 | k = 2.0 | k = 3.0 | k = 4.0 |
|---|---:|---|---|---|---|---|---|---|
| barrels only stage 12 finds, black table | 79 | 239.00 / 736.00 / 1581.00 | 0.99 / 1.00 / 1.00 | 0.97 / 1.00 / 1.00 | 0.95 / 1.00 / 1.00 | 0.93 / 0.99 / 1.00 | 0.89 / 0.99 / 1.00 | 0.85 / 0.98 / 1.00 |
| barrels only stage 12 finds, other places | 0 | - | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | 0 | - | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 9 | 38.20 / 172.00 / 523.80 | 0.87 / 0.95 / 0.99 | 0.77 / 0.92 / 0.96 | 0.63 / 0.88 / 0.93 | 0.49 / 0.74 / 0.87 | 0.31 / 0.54 / 0.76 | 0.14 / 0.49 / 0.72 |

Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), both tests passed by at least k units:

| boxes | box-runs | paint, pixels | k = 0.5 | k = 1.0 | k = 1.5 | k = 2.0 | k = 3.0 | k = 4.0 |
|---|---:|---|---|---|---|---|---|---|
| barrels only stage 12 finds, black table | 79 | 239.00 / 736.00 / 1581.00 | 0.88 / 0.94 / 0.97 | 0.76 / 0.89 / 0.95 | 0.66 / 0.85 / 0.92 | 0.57 / 0.77 / 0.88 | 0.42 / 0.64 / 0.81 | 0.30 / 0.50 / 0.72 |
| barrels only stage 12 finds, other places | 0 | - | - | - | - | - | - | - |
| stray stage 12 boxes, bathroom tile | 0 | - | - | - | - | - | - | - |
| stray stage 12 boxes, other places | 9 | 38.20 / 172.00 / 523.80 | 0.67 / 0.80 / 0.93 | 0.42 / 0.64 / 0.83 | 0.23 / 0.40 / 0.75 | 0.11 / 0.31 / 0.64 | 0.02 / 0.15 / 0.49 | 0.00 / 0.06 / 0.38 |

## The distance between the two references (d), per place: runs with stage 12

| place | runs | d: 10 / 50 / 90 % | runs with one reference only |
|---|---:|---|---:|
| abp_gray | 1 | 0.98 / 0.98 / 0.98 | 0 |
| abp_white | 0 | - | 0 |
| campus_study | 0 | - | 0 |
| home_bathtile | 5 | 1.02 / 1.03 / 1.05 | 0 |
| home_black | 63 | 0.94 / 1.38 / 1.53 | 8 |
| home_glass | 21 | 1.33 / 1.47 / 1.79 | 0 |
| home_ottoman | 0 | - | 0 |
| home_white | 0 | - | 0 |
| home_wooddesk | 1 | 0.97 / 0.97 / 0.97 | 0 |
| uc_palewood | 0 | - | 0 |
