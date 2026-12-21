# Where stage 12's paint sits: No-correction, noise old, flicker replay (231 train frames, 11 runs each)

Pixels stage 12 paints before any rule, all runs: 2910163; still painted after the version's own rules: 1078138. Every table below is on the pixels still painted. Three numbers in a cell are the 10th / 50th / 90th percentile.

Scene kind read from the picture stage 12 reads against the kind of the clean photo: the same in 1838 of 2001 runs with stage 12 (read dim on a bright photo 163, read bright on a dim photo 0).

## By what the pixel ends as, every run

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds | 126078 | 0.25 / 0.47 / 0.76 | 13.04 / 44.71 / 72.52 | 0.02 / 0.06 / 0.22 | 1.39 / 9.69 / 22.69 | 1.26 / 7.37 / 35.39 | 5.30 / 16.55 / 31.87 | 78.00 / 227.00 / 244.00 |
| on a barrel found anyway | 41699 | 0.33 / 0.62 / 0.84 | 16.44 / 34.33 / 70.41 | 0.04 / 0.09 / 0.29 | 0.88 / 3.60 / 11.38 | 1.70 / 7.29 / 26.40 | 5.92 / 18.00 / 38.35 | 119.00 / 197.00 / 234.00 |
| on a missed barrel | 41599 | 0.23 / 0.42 / 0.81 | 7.76 / 18.65 / 59.43 | 0.04 / 0.11 / 0.40 | 1.08 / 4.10 / 12.87 | 0.54 / 3.56 / 20.97 | 2.46 / 6.78 / 30.56 | 51.00 / 112.00 / 237.00 |
| in a stray stage 12 box | 9464 | 0.36 / 0.48 / 0.63 | 11.89 / 29.36 / 37.63 | 0.05 / 0.07 / 0.13 | 2.94 / 7.62 / 11.19 | 0.30 / 1.55 / 3.95 | 5.18 / 10.93 / 14.65 | 41.00 / 88.00 / 101.70 |
| in a second or wrong-color stage 12 box | 0 | - | - | - | - | - | - | - |
| in a box the guard refused | 872 | 0.41 / 0.46 / 0.54 | 12.25 / 44.51 / 54.25 | 0.03 / 0.03 / 0.12 | 4.22 / 16.01 / 20.57 | 0.20 / 1.09 / 4.01 | 6.12 / 21.57 / 23.34 | 37.00 / 116.00 / 141.00 |
| nothing | 858426 | 0.36 / 0.57 / 0.81 | 17.51 / 35.79 / 60.15 | 0.04 / 0.09 / 0.19 | 1.12 / 4.72 / 14.43 | 0.09 / 0.62 / 2.80 | 6.66 / 13.49 / 23.17 | 44.00 / 121.00 / 200.00 |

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
| on a barrel only stage 12 finds | 112869 | 0.25 / 0.46 / 0.74 | 12.37 / 43.99 / 72.44 | 0.02 / 0.06 / 0.23 | 1.48 / 9.85 / 22.65 | 1.21 / 7.53 / 35.77 | 5.09 / 15.66 / 31.36 | 77.00 / 228.00 / 244.00 |
| on a barrel found anyway | 31953 | 0.32 / 0.63 / 0.85 | 17.12 / 35.25 / 72.09 | 0.04 / 0.09 / 0.29 | 0.87 / 3.71 / 12.08 | 1.55 / 6.84 / 26.78 | 5.91 / 18.69 / 38.59 | 118.00 / 208.00 / 235.00 |
| on a missed barrel | 35623 | 0.23 / 0.42 / 0.83 | 7.84 / 19.83 / 61.33 | 0.04 / 0.11 / 0.39 | 1.10 / 4.20 / 13.49 | 0.53 / 3.37 / 20.00 | 2.49 / 7.10 / 32.78 | 51.00 / 119.00 / 238.00 |
| in a stray stage 12 box | 8463 | 0.36 / 0.48 / 0.62 | 11.50 / 29.58 / 37.62 | 0.05 / 0.07 / 0.14 | 3.05 / 7.72 / 11.21 | 0.28 / 1.46 / 3.74 | 5.05 / 10.83 / 14.09 | 40.00 / 88.00 / 102.00 |
| in a second or wrong-color stage 12 box | 0 | - | - | - | - | - | - | - |
| in a box the guard refused | 123 | 0.35 / 0.46 / 0.56 | 9.31 / 11.52 / 13.45 | 0.08 / 0.11 / 0.15 | 3.09 / 4.82 / 7.44 | 0.26 / 1.31 / 6.49 | 4.90 / 5.64 / 6.42 | 30.00 / 35.00 / 39.80 |
| nothing | 791719 | 0.36 / 0.58 / 0.82 | 17.39 / 35.77 / 60.24 | 0.04 / 0.09 / 0.19 | 1.11 / 4.68 / 14.31 | 0.09 / 0.62 / 2.77 | 6.63 / 13.42 / 23.27 | 43.00 / 121.00 / 200.00 |

## Barrels only stage 12 finds and stray stage 12 boxes, by place (every run)

| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | units from the color | brightness |
|---|---:|---|---|---|---|---|---|---|
| on a barrel only stage 12 finds, home_black | 88766 | 0.25 / 0.46 / 0.69 | 25.99 / 50.90 / 76.61 | 0.02 / 0.04 / 0.09 | 4.34 / 13.49 / 24.26 | 1.48 / 9.34 / 41.41 | 7.71 / 17.94 / 34.13 | 197.00 / 235.00 / 245.00 |
| on a barrel only stage 12 finds, home_ottoman | 33932 | 0.26 / 0.50 / 0.85 | 8.30 / 20.31 / 54.79 | 0.09 / 0.19 / 0.43 | 0.67 / 2.04 / 6.38 | 0.96 / 5.37 / 17.90 | 3.11 / 9.51 / 25.64 | 57.00 / 91.00 / 168.00 |
| on a barrel only stage 12 finds, home_wooddesk | 3238 | 0.16 / 0.37 / 0.57 | 8.84 / 24.62 / 42.51 | 0.04 / 0.07 / 0.13 | 4.12 / 9.51 / 17.40 | 0.45 / 3.71 / 9.38 | 3.00 / 8.05 / 30.00 | 73.00 / 109.00 / 199.00 |
| on a barrel only stage 12 finds, uc_palewood | 142 | 0.57 / 0.74 / 0.93 | 25.01 / 53.23 / 73.24 | 0.07 / 0.11 / 0.14 | 0.54 / 2.50 / 5.88 | 0.26 / 1.82 / 3.34 | 10.36 / 16.95 / 22.73 | 28.00 / 117.00 / 153.00 |
| in a stray stage 12 box, home_bathtile | 9150 | 0.35 / 0.48 / 0.61 | 11.77 / 29.12 / 37.18 | 0.05 / 0.07 / 0.13 | 3.28 / 7.72 / 11.19 | 0.30 / 1.53 / 3.80 | 5.12 / 10.82 / 14.06 | 41.00 / 88.00 / 102.00 |
| in a stray stage 12 box, home_glass | 314 | 0.52 / 0.68 / 0.96 | 28.74 / 35.61 / 45.73 | 0.05 / 0.10 / 0.13 | 0.34 / 3.54 / 10.11 | 0.35 / 2.36 / 6.36 | 12.68 / 16.07 / 19.11 | 57.60 / 75.00 / 96.00 |

## Does an axis tell the black-table barrels from the bathroom specks?

The chance that a pixel of a black-table barrel only stage 12 finds reads better than a pixel of a stray box at the bathroom tile (0.5 = the axis tells nothing, 1 = it tells them apart every time):

| axis | black-table barrels against bathroom strays | all barrels only stage 12 finds against all its stray boxes |
|---|---:|---:|
| the fixed distance (smaller is better) | 0.53 | 0.53 |
| units inside the limit (larger is better) | 0.76 | 0.60 |
| units clear of the nearest background color (larger) | 0.87 | 0.85 |
| the smaller of those two (larger) | 0.86 | 0.76 |
| units from the barrel's color (smaller is better) | 0.21 | 0.30 |
| brightness (larger) | 1.00 | 0.88 |
| noise / limit (smaller) | 0.79 | 0.60 |

Share of the pixels kept, units inside the limit at least k:

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 99 % | 98 % | 97 % | 96 % | 94 % | 91 % |
| barrels only stage 12 finds, other places | 100 % | 94 % | 83 % | 68 % | 55 % | 37 % | 27 % |
| stray stage 12 boxes, bathroom tile | 100 % | 99 % | 97 % | 96 % | 94 % | 91 % | 87 % |
| stray stage 12 boxes, other places | 100 % | 88 % | 80 % | 74 % | 69 % | 56 % | 41 % |
| on a barrel found anyway | 100 % | 95 % | 88 % | 79 % | 70 % | 57 % | 46 % |
| nothing | 100 % | 96 % | 91 % | 86 % | 81 % | 68 % | 57 % |

Share of the pixels kept, units clear of the nearest background color at least k:

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 96 % | 93 % | 90 % | 87 % | 80 % | 73 % |
| barrels only stage 12 finds, other places | 100 % | 94 % | 89 % | 85 % | 81 % | 73 % | 64 % |
| stray stage 12 boxes, bathroom tile | 100 % | 83 % | 67 % | 51 % | 37 % | 17 % | 9 % |
| stray stage 12 boxes, other places | 100 % | 87 % | 74 % | 67 % | 58 % | 45 % | 35 % |
| on a barrel found anyway | 100 % | 97 % | 95 % | 91 % | 88 % | 80 % | 72 % |
| nothing | 100 % | 57 % | 35 % | 23 % | 16 % | 9 % | 5 % |

Share of the pixels kept, both tests passed by at least k units (the smaller of the two):

| pixels | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 96 % | 92 % | 87 % | 83 % | 74 % | 65 % |
| barrels only stage 12 finds, other places | 100 % | 88 % | 72 % | 54 % | 39 % | 18 % | 7 % |
| stray stage 12 boxes, bathroom tile | 100 % | 82 % | 65 % | 49 % | 35 % | 15 % | 7 % |
| stray stage 12 boxes, other places | 100 % | 77 % | 63 % | 54 % | 46 % | 30 % | 14 % |
| on a barrel found anyway | 100 % | 93 % | 84 % | 73 % | 63 % | 47 % | 34 % |
| nothing | 100 % | 54 % | 31 % | 18 % | 12 % | 5 % | 2 % |

Share of the pixels kept, units from the barrel's color at most K:

| pixels | 2.0 | 3.0 | 4.0 | 6.0 | 8.0 | 12.0 | 20.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 0 % | 1 % | 2 % | 5 % | 11 % | 27 % | 56 % |
| barrels only stage 12 finds, other places | 4 % | 9 % | 16 % | 31 % | 46 % | 55 % | 70 % |
| stray stage 12 boxes, bathroom tile | 0 % | 1 % | 5 % | 16 % | 23 % | 68 % | 100 % |
| stray stage 12 boxes, other places | 0 % | 0 % | 0 % | 0 % | 0 % | 7 % | 95 % |
| on a barrel found anyway | 1 % | 2 % | 5 % | 10 % | 17 % | 30 % | 63 % |
| nothing | 0 % | 1 % | 2 % | 8 % | 16 % | 42 % | 79 % |

Share of the pixels kept, the fixed distance at most t x the limit (no noise model: a smaller fixed distance):

| pixels | 1.0 | 0.9 | 0.8 | 0.7 | 0.6 | 0.5 |
|---|---:|---:|---:|---:|---:|---:|
| barrels only stage 12 finds, black table | 100 % | 98 % | 95 % | 91 % | 81 % | 60 % |
| barrels only stage 12 finds, other places | 100 % | 95 % | 84 % | 74 % | 63 % | 52 % |
| stray stage 12 boxes, bathroom tile | 100 % | 99 % | 97 % | 94 % | 89 % | 63 % |
| stray stage 12 boxes, other places | 100 % | 84 % | 71 % | 55 % | 27 % | 5 % |
| on a barrel found anyway | 100 % | 95 % | 85 % | 69 % | 46 % | 28 % |
| nothing | 100 % | 96 % | 89 % | 77 % | 56 % | 35 % |

Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), units inside the limit at least k:

| boxes | box-runs | paint, pixels | k = 0.5 | k = 1.0 | k = 1.5 | k = 2.0 | k = 3.0 | k = 4.0 |
|---|---:|---|---|---|---|---|---|---|
| barrels only stage 12 finds, black table | 91 | 274.00 / 866.00 / 2111.00 | 0.98 / 1.00 / 1.00 | 0.97 / 1.00 / 1.00 | 0.95 / 0.99 / 1.00 | 0.93 / 0.98 / 1.00 | 0.89 / 0.96 / 1.00 | 0.84 / 0.94 / 0.99 |
| barrels only stage 12 finds, other places | 34 | 155.00 / 235.00 / 2072.80 | 0.93 / 0.99 / 1.00 | 0.81 / 0.97 / 1.00 | 0.68 / 0.96 / 1.00 | 0.54 / 0.93 / 1.00 | 0.34 / 0.85 / 1.00 | 0.21 / 0.77 / 0.99 |
| stray stage 12 boxes, bathroom tile | 41 | 50.00 / 69.00 / 652.00 | 0.93 / 0.99 / 1.00 | 0.83 / 0.98 / 1.00 | 0.78 / 0.96 / 1.00 | 0.73 / 0.91 / 0.99 | 0.61 / 0.77 / 0.97 | 0.29 / 0.63 / 0.95 |
| stray stage 12 boxes, other places | 3 | 35.80 / 51.00 / 195.00 | 0.48 / 0.91 / 0.97 | 0.34 / 0.84 / 0.91 | 0.27 / 0.78 / 0.85 | 0.23 / 0.78 / 0.80 | 0.18 / 0.59 / 0.65 | 0.10 / 0.48 / 0.50 |

Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), both tests passed by at least k units:

| boxes | box-runs | paint, pixels | k = 0.5 | k = 1.0 | k = 1.5 | k = 2.0 | k = 3.0 | k = 4.0 |
|---|---:|---|---|---|---|---|---|---|
| barrels only stage 12 finds, black table | 91 | 274.00 / 866.00 / 2111.00 | 0.86 / 0.95 / 0.98 | 0.76 / 0.91 / 0.95 | 0.66 / 0.86 / 0.92 | 0.58 / 0.82 / 0.89 | 0.44 / 0.72 / 0.82 | 0.29 / 0.63 / 0.75 |
| barrels only stage 12 finds, other places | 34 | 155.00 / 235.00 / 2072.80 | 0.75 / 0.87 / 0.96 | 0.57 / 0.72 / 0.92 | 0.39 / 0.53 / 0.88 | 0.26 / 0.36 / 0.84 | 0.06 / 0.16 / 0.76 | 0.01 / 0.03 / 0.69 |
| stray stage 12 boxes, bathroom tile | 41 | 50.00 / 69.00 / 652.00 | 0.54 / 0.72 / 0.88 | 0.29 / 0.46 / 0.71 | 0.12 / 0.35 / 0.52 | 0.03 / 0.27 / 0.37 | 0.00 / 0.14 / 0.31 | 0.00 / 0.04 / 0.29 |
| stray stage 12 boxes, other places | 3 | 35.80 / 51.00 / 195.00 | 0.32 / 0.72 / 0.87 | 0.14 / 0.41 / 0.71 | 0.08 / 0.22 / 0.60 | 0.04 / 0.19 / 0.52 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.15 |

## The distance between the two references (d), per place: runs with stage 12

| place | runs | d: 10 / 50 / 90 % | runs with one reference only |
|---|---:|---|---:|
| abp_gray | 77 | 1.40 / 2.69 / 2.98 | 11 |
| abp_white | 176 | 2.42 / 2.46 / 2.54 | 0 |
| campus_study | 187 | 1.23 / 1.86 / 2.20 | 22 |
| home_bathtile | 231 | 0.71 / 1.30 / 1.98 | 33 |
| home_black | 96 | 0.89 / 1.33 / 1.43 | 27 |
| home_glass | 359 | 1.55 / 2.24 / 2.37 | 0 |
| home_ottoman | 194 | 1.12 / 1.41 / 1.66 | 18 |
| home_white | 154 | 1.63 / 2.45 / 2.56 | 11 |
| home_wooddesk | 470 | 0.98 / 1.11 / 1.55 | 7 |
| uc_palewood | 57 | 1.19 / 1.85 / 2.46 | 2 |
