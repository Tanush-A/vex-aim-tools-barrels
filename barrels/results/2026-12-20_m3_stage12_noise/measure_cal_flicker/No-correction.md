# Where stage 12's paint sits: No-correction, noise cal, flicker replay (231 train frames, 11 runs each)

Pixels stage 12 paints before any rule, all runs: 3025871; still painted after the version's own rules: 1124051. Every table below is on the pixels still painted. Three numbers in a cell are the 10th / 50th / 90th percentile.

Scene kind read from the picture stage 12 reads against the kind of the clean photo: the same in 1771 of 2017 runs with stage 12 (read dim on a bright photo 246, read bright on a dim photo 0).

## By what the pixel ends as, every run

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 138260 | 0.27 / 0.48 / 0.76 | 15.77 / 48.27 / 76.24 | 0.02 / 0.05 / 0.19 | 1.51 / 10.59 / 24.09 | 1.25 / 7.94 / 34.24 | 5.86 / 18.47 / 33.84 | 79.00 / 230.00 / 244.00 |
| on a barrel found anyway | 55558 | 0.30 / 0.57 / 0.86 | 14.30 / 30.00 / 61.84 | 0.04 / 0.11 / 0.29 | 0.82 / 3.69 / 10.77 | 1.43 / 8.34 / 25.39 | 4.01 / 12.76 / 34.13 | 111.00 / 143.00 / 234.00 |
| on a missed barrel | 36515 | 0.22 / 0.42 / 0.79 | 7.92 / 19.62 / 59.13 | 0.04 / 0.11 / 0.40 | 0.99 / 4.30 / 15.78 | 0.49 / 3.33 / 19.42 | 2.67 / 7.13 / 26.32 | 52.00 / 115.00 / 235.00 |
| in a stray stage 12 box | 9735 | 0.37 / 0.51 / 0.76 | 11.82 / 30.30 / 40.65 | 0.05 / 0.07 / 0.17 | 1.67 / 6.83 / 11.05 | 0.20 / 1.26 / 3.62 | 4.69 / 11.37 / 15.96 | 40.00 / 87.00 / 109.00 |
| in a second or wrong-color stage 12 box | 94 | 0.34 / 0.44 / 0.53 | 13.63 / 18.39 / 31.61 | 0.06 / 0.08 / 0.12 | 4.59 / 6.56 / 9.53 | 0.05 / 0.56 / 1.94 | 3.84 / 5.92 / 11.39 | 57.00 / 64.00 / 156.70 |
| in a box the guard refused | 1254 | 0.39 / 0.46 / 0.57 | 10.49 / 40.43 / 52.29 | 0.03 / 0.05 / 0.15 | 3.02 / 10.03 / 19.81 | 0.17 / 1.05 / 3.90 | 4.87 / 20.66 / 23.06 | 32.00 / 109.00 / 136.00 |
| nothing | 882635 | 0.36 / 0.56 / 0.82 | 14.78 / 33.29 / 58.19 | 0.04 / 0.09 / 0.21 | 1.01 / 4.73 / 14.74 | 0.09 / 0.64 / 3.01 | 5.36 / 12.93 / 22.47 | 40.00 / 116.00 / 197.00 |

## By what the pixel ends as, the clean photo only (run 0)

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 13209 | 0.30 / 0.55 / 0.84 | 24.89 / 50.84 / 73.37 | 0.02 / 0.07 / 0.20 | 1.04 / 7.63 / 22.97 | 1.76 / 6.28 / 30.69 | 9.41 / 22.52 / 34.57 | 162.00 / 213.00 / 242.00 |
| on a barrel found anyway | 9746 | 0.35 / 0.58 / 0.83 | 15.44 / 29.56 / 63.48 | 0.04 / 0.12 / 0.29 | 0.90 / 3.31 / 10.01 | 2.40 / 8.52 / 24.89 | 5.96 / 13.90 / 37.17 | 122.00 / 169.00 / 230.00 |
| on a missed barrel | 5976 | 0.23 / 0.39 / 0.73 | 7.41 / 13.64 / 48.83 | 0.05 / 0.15 / 0.46 | 1.00 / 3.43 / 10.59 | 0.62 / 5.16 / 23.61 | 2.26 / 6.01 / 19.01 | 51.00 / 78.00 / 234.00 |
| in a stray stage 12 box | 1001 | 0.36 / 0.49 / 0.72 | 20.53 / 28.23 / 37.71 | 0.05 / 0.08 / 0.12 | 2.30 / 6.68 / 10.79 | 0.60 / 2.22 / 5.10 | 7.42 / 11.80 / 16.54 | 70.00 / 87.00 / 98.00 |
| in a second or wrong-color stage 12 box | 0 | - | - | - | - | - | - | - |
| in a box the guard refused | 749 | 0.42 / 0.46 / 0.54 | 38.76 / 45.93 / 55.06 | 0.03 / 0.03 / 0.08 | 6.41 / 16.92 / 20.82 | 0.19 / 1.05 / 3.36 | 20.17 / 21.84 / 23.44 | 99.00 / 119.00 / 144.00 |
| nothing | 66707 | 0.36 / 0.55 / 0.79 | 18.63 / 36.00 / 59.28 | 0.04 / 0.08 / 0.18 | 1.33 / 5.23 / 15.34 | 0.09 / 0.66 / 3.11 | 6.97 / 14.16 / 21.85 | 48.00 / 119.00 / 201.00 |

## By what the pixel ends as, the noisy runs only

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 125051 | 0.27 / 0.47 / 0.74 | 14.96 / 48.05 / 76.50 | 0.02 / 0.05 / 0.19 | 1.67 / 10.82 / 24.23 | 1.21 / 8.19 / 34.48 | 5.68 / 17.91 / 33.73 | 78.00 / 230.00 / 244.00 |
| on a barrel found anyway | 45812 | 0.29 / 0.57 / 0.86 | 14.10 / 30.07 / 61.51 | 0.04 / 0.11 / 0.29 | 0.80 / 3.80 / 10.96 | 1.27 / 8.27 / 25.50 | 3.83 / 12.34 / 33.38 | 109.00 / 141.00 / 235.00 |
| on a missed barrel | 30539 | 0.22 / 0.42 / 0.80 | 8.05 / 20.92 / 61.07 | 0.03 / 0.11 / 0.38 | 0.99 / 4.52 / 17.03 | 0.46 / 3.12 / 18.52 | 2.75 / 7.53 / 28.57 | 52.00 / 121.00 / 235.00 |
| in a stray stage 12 box | 8734 | 0.37 / 0.51 / 0.76 | 11.45 / 30.63 / 40.90 | 0.05 / 0.07 / 0.17 | 1.60 / 6.84 / 11.07 | 0.18 / 1.15 / 3.37 | 4.52 / 11.30 / 15.71 | 39.00 / 87.00 / 112.00 |
| in a second or wrong-color stage 12 box | 94 | 0.34 / 0.44 / 0.53 | 13.63 / 18.39 / 31.61 | 0.06 / 0.08 / 0.12 | 4.59 / 6.56 / 9.53 | 0.05 / 0.56 / 1.94 | 3.84 / 5.92 / 11.39 | 57.00 / 64.00 / 156.70 |
| in a box the guard refused | 505 | 0.35 / 0.46 / 0.62 | 9.36 / 12.35 / 25.07 | 0.07 / 0.11 / 0.18 | 2.19 / 4.77 / 8.31 | 0.16 / 1.04 / 4.15 | 4.20 / 5.72 / 13.26 | 30.00 / 37.00 / 117.00 |
| nothing | 815928 | 0.36 / 0.56 / 0.82 | 14.51 / 33.04 / 58.09 | 0.04 / 0.09 / 0.21 | 0.99 / 4.69 / 14.69 | 0.09 / 0.63 / 3.00 | 5.23 / 12.78 / 22.52 | 39.00 / 115.00 / 196.00 |

## Barrels only stage 12 finds and stray stage 12 boxes, by place (every run)

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds, home_black | 105278 | 0.27 / 0.47 / 0.69 | 28.05 / 53.27 / 79.73 | 0.02 / 0.04 / 0.08 | 4.31 / 13.90 / 25.49 | 1.55 / 9.52 / 38.49 | 8.59 / 19.75 / 35.65 | 204.00 / 235.00 / 245.00 |
| on a barrel only stage 12 finds, home_ottoman | 31004 | 0.27 / 0.53 / 0.87 | 8.39 / 21.01 / 54.91 | 0.08 / 0.18 / 0.45 | 0.55 / 2.12 / 6.67 | 0.87 / 5.12 / 19.78 | 2.98 / 8.75 / 25.84 | 46.00 / 84.00 / 169.00 |
| on a barrel only stage 12 finds, home_wooddesk | 1582 | 0.34 / 0.45 / 0.64 | 17.93 / 34.20 / 50.46 | 0.03 / 0.08 / 0.18 | 2.06 / 7.52 / 17.88 | 0.23 / 1.43 / 5.56 | 6.05 / 22.98 / 33.63 | 69.00 / 184.00 / 205.00 |
| on a barrel only stage 12 finds, uc_palewood | 396 | 0.58 / 0.74 / 0.90 | 22.82 / 51.10 / 72.08 | 0.08 / 0.11 / 0.14 | 0.74 / 2.43 / 4.75 | 0.26 / 1.67 / 3.25 | 9.81 / 16.27 / 20.59 | 27.00 / 119.50 / 152.00 |
| in a stray stage 12 box, home_bathtile | 8689 | 0.37 / 0.50 / 0.69 | 11.79 / 30.50 / 40.15 | 0.05 / 0.07 / 0.16 | 2.18 / 7.24 / 11.18 | 0.19 / 1.21 / 3.32 | 4.74 / 11.28 / 15.35 | 39.00 / 88.00 / 110.00 |
| in a stray stage 12 box, home_glass | 1046 | 0.46 / 0.69 / 0.91 | 12.36 / 28.63 / 48.12 | 0.05 / 0.11 / 0.19 | 0.66 / 2.80 / 7.05 | 0.38 / 1.79 / 6.39 | 4.26 / 14.22 / 18.49 | 41.50 / 65.00 / 100.00 |

## Does an axis tell the black-table barrels from the bathroom specks?

The chance that a pixel of a black-table barrel only stage 12 finds reads better than a pixel of a stray box at the bathroom tile (0.5 = the axis tells nothing, 1 = it tells them apart every time):

| axis | black-table barrels against bathroom strays | all barrels only stage 12 finds against all its stray boxes |
|---|---:|---:|
| the fixed distance (smaller is better) | 0.56 | 0.57 |
| units inside the limit (larger is better) | 0.79 | 0.66 |
| units clear of the nearest background color (larger) | 0.90 | 0.87 |
| the smaller of those two (larger) | 0.89 | 0.81 |
| units from the barrel's color (smaller is better) | 0.19 | 0.26 |
| brightness (larger) | 1.00 | 0.90 |
| noise / limit (smaller) | 0.81 | 0.66 |

Share of the pixels kept, units inside the limit at least k:

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 99 % | 99 % | 98 % | 97 % | 94 % | 91 % |
| barrels only stage 12 finds, other places | 100 % | 91 % | 79 % | 66 % | 55 % | 38 % | 27 % |
| stray stage 12 boxes, bathroom tile | 100 % | 98 % | 95 % | 93 % | 91 % | 86 % | 81 % |
| stray stage 12 boxes, other places | 100 % | 92 % | 83 % | 73 % | 63 % | 46 % | 30 % |
| on a barrel found anyway | 100 % | 94 % | 87 % | 80 % | 72 % | 58 % | 47 % |
| nothing | 100 % | 95 % | 90 % | 84 % | 79 % | 67 % | 57 % |

Share of the pixels kept, units clear of the nearest background color at least k:

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 97 % | 93 % | 90 % | 87 % | 81 % | 75 % |
| barrels only stage 12 finds, other places | 100 % | 93 % | 87 % | 81 % | 76 % | 67 % | 57 % |
| stray stage 12 boxes, bathroom tile | 100 % | 75 % | 56 % | 42 % | 30 % | 13 % | 6 % |
| stray stage 12 boxes, other places | 100 % | 87 % | 70 % | 55 % | 45 % | 31 % | 24 % |
| on a barrel found anyway | 100 % | 96 % | 93 % | 90 % | 86 % | 79 % | 72 % |
| nothing | 100 % | 57 % | 36 % | 25 % | 18 % | 10 % | 6 % |

Share of the pixels kept, both tests passed by at least k units (the smaller of the two):

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 96 % | 92 % | 88 % | 84 % | 75 % | 66 % |
| barrels only stage 12 finds, other places | 100 % | 85 % | 67 % | 48 % | 33 % | 13 % | 4 % |
| stray stage 12 boxes, bathroom tile | 100 % | 74 % | 53 % | 38 % | 26 % | 10 % | 4 % |
| stray stage 12 boxes, other places | 100 % | 81 % | 60 % | 43 % | 32 % | 17 % | 7 % |
| on a barrel found anyway | 100 % | 91 % | 81 % | 71 % | 61 % | 45 % | 32 % |
| nothing | 100 % | 54 % | 31 % | 19 % | 12 % | 5 % | 2 % |

Share of the pixels kept, units from the barrel's color at most K:

| pixels | 2.0 | 3.0 | 4.0 | 6.0 | 8.0 | 12.0 | 20.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 0 % | 0 % | 1 % | 4 % | 8 % | 22 % | 51 % |
| barrels only stage 12 finds, other places | 3 % | 10 % | 18 % | 32 % | 45 % | 54 % | 68 % |
| stray stage 12 boxes, bathroom tile | 0 % | 1 % | 6 % | 19 % | 24 % | 58 % | 100 % |
| stray stage 12 boxes, other places | 1 % | 4 % | 9 % | 21 % | 32 % | 45 % | 93 % |
| on a barrel found anyway | 1 % | 4 % | 10 % | 22 % | 30 % | 46 % | 75 % |
| nothing | 0 % | 2 % | 4 % | 12 % | 22 % | 46 % | 81 % |

Share of the pixels kept, the fixed distance at most t x the limit (no noise model: a smaller fixed distance):

| pixels | 1.0 | 0.9 | 0.8 | 0.7 | 0.6 | 0.5 |
|---|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 98 % | 96 % | 91 % | 79 % | 57 % |
| barrels only stage 12 finds, other places | 100 % | 94 % | 82 % | 70 % | 58 % | 46 % |
| stray stage 12 boxes, bathroom tile | 100 % | 98 % | 95 % | 91 % | 83 % | 50 % |
| stray stage 12 boxes, other places | 100 % | 89 % | 72 % | 52 % | 31 % | 14 % |
| on a barrel found anyway | 100 % | 94 % | 84 % | 71 % | 55 % | 38 % |
| nothing | 100 % | 95 % | 88 % | 77 % | 58 % | 37 % |

Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), units inside the limit at least k:

| boxes | box-runs | paint, pixels | k = 0.5 | k = 1.0 | k = 1.5 | k = 2.0 | k = 3.0 | k = 4.0 |
|---|---:|---|---|---|---|---|---|---|
| barrels only stage 12 finds, black table | 91 | 292.00 / 1022.00 / 2259.00 | 0.98 / 1.00 / 1.00 | 0.97 / 0.99 / 1.00 | 0.95 / 0.99 / 1.00 | 0.93 / 0.98 / 1.00 | 0.89 / 0.96 / 1.00 | 0.85 / 0.93 / 0.99 |
| barrels only stage 12 finds, other places | 32 | 128.20 / 194.00 / 1874.70 | 0.88 / 0.96 / 0.99 | 0.74 / 0.90 / 0.96 | 0.60 / 0.82 / 0.95 | 0.50 / 0.76 / 0.93 | 0.32 / 0.58 / 0.89 | 0.13 / 0.40 / 0.82 |
| stray stage 12 boxes, bathroom tile | 49 | 43.60 / 69.00 / 549.60 | 0.87 / 0.98 / 1.00 | 0.82 / 0.97 / 1.00 | 0.67 / 0.94 / 1.00 | 0.57 / 0.89 / 0.98 | 0.42 / 0.71 / 0.96 | 0.25 / 0.59 / 0.94 |
| stray stage 12 boxes, other places | 5 | 76.60 / 192.00 / 369.60 | 0.90 / 0.95 / 0.98 | 0.79 / 0.88 / 0.91 | 0.67 / 0.81 / 0.85 | 0.55 / 0.74 / 0.81 | 0.36 / 0.57 / 0.66 | 0.23 / 0.41 / 0.46 |

Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), both tests passed by at least k units:

| boxes | box-runs | paint, pixels | k = 0.5 | k = 1.0 | k = 1.5 | k = 2.0 | k = 3.0 | k = 4.0 |
|---|---:|---|---|---|---|---|---|---|
| barrels only stage 12 finds, black table | 91 | 292.00 / 1022.00 / 2259.00 | 0.88 / 0.96 / 0.98 | 0.77 / 0.92 / 0.95 | 0.64 / 0.87 / 0.93 | 0.57 / 0.82 / 0.90 | 0.43 / 0.73 / 0.82 | 0.32 / 0.64 / 0.75 |
| barrels only stage 12 finds, other places | 32 | 128.20 / 194.00 / 1874.70 | 0.76 / 0.82 / 0.93 | 0.55 / 0.59 / 0.86 | 0.37 / 0.44 / 0.75 | 0.21 / 0.30 / 0.67 | 0.05 / 0.12 / 0.50 | 0.01 / 0.02 / 0.38 |
| stray stage 12 boxes, bathroom tile | 49 | 43.60 / 69.00 / 549.60 | 0.51 / 0.64 / 0.79 | 0.24 / 0.41 / 0.60 | 0.08 / 0.29 / 0.44 | 0.01 / 0.20 / 0.33 | 0.00 / 0.06 / 0.21 | 0.00 / 0.01 / 0.12 |
| stray stage 12 boxes, other places | 5 | 76.60 / 192.00 / 369.60 | 0.76 / 0.85 / 0.89 | 0.50 / 0.69 / 0.77 | 0.31 / 0.55 / 0.64 | 0.20 / 0.39 / 0.53 | 0.08 / 0.18 / 0.34 | 0.02 / 0.05 / 0.16 |

## The distance between the two references (d), per place: runs with stage 12

| place | runs | d: 10 / 50 / 90 % | runs with one reference only |
|---|---:|---|---:|
| abp_gray | 79 | 1.38 / 2.69 / 2.92 | 11 |
| abp_white | 176 | 2.40 / 2.47 / 2.56 | 0 |
| campus_study | 187 | 1.23 / 1.85 / 2.20 | 22 |
| home_bathtile | 233 | 0.72 / 1.30 / 1.99 | 33 |
| home_black | 90 | 0.89 / 1.32 / 1.44 | 25 |
| home_glass | 357 | 1.55 / 2.24 / 2.37 | 2 |
| home_ottoman | 192 | 1.11 / 1.38 / 1.64 | 17 |
| home_white | 154 | 1.62 / 2.46 / 2.57 | 11 |
| home_wooddesk | 480 | 0.98 / 1.12 / 1.54 | 9 |
| uc_palewood | 69 | 0.32 / 1.80 / 2.43 | 14 |
