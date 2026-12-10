# Do the robust measures shrink boxes? (clean train frames, matched boxes)

| base -> candidate | boxes matched | unchanged | left edge (+ = grew) mean px | top | right | bottom | width, median change | width: share narrower by over 5 % | wider by over 5 % |
|---|---|---|---|---|---|---|---|---|---|
| today -> today_rb25 | 386 | 10 % | -1.58 | -1.29 | -1.23 | -0.22 | -2.0 % | 24.9 % | 2.1 % |
| today -> today_rb50 | 375 | 2 % | -2.45 | -2.22 | -2.32 | -0.84 | -5.4 % | 53.9 % | 3.7 % |
| today -> today_rc25 | 390 | 36 % | -0.82 | -0.00 | -0.81 | +0.02 | -1.7 % | 22.1 % | 2.1 % |
| R1 -> R1_rb25 | 401 | 14 % | -1.50 | -0.97 | -1.24 | -0.02 | -2.0 % | 25.4 % | 1.7 % |
| R1 -> R1_rb50 | 392 | 3 % | -2.34 | -1.54 | -2.38 | -0.43 | -5.4 % | 53.6 % | 2.8 % |
| R1 -> R1_rc25 | 407 | 37 % | -0.80 | -0.01 | -0.83 | +0.01 | -1.5 % | 23.1 % | 1.7 % |
