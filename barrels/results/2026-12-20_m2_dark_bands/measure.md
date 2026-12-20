# M2 step 1: stage 11's two sides on dark bands, measured (no detector change)

231 in-scope train frames (brightness 1 never opened), 474 labelled barrels, 30 empty frames (7 clean). Noise scene class of the camera-matched model: {'bright': 91, 'dim': 140}.

TODAY = stage 11 as it runs: per pixel log((R + 8) / (B + 8)), pixels darker than 25 left out, the mean of the logs. SUMS at offset o = the band's R and B averaged first (dark pixels read), then log((mean R + o) / (mean B + o)). A side = body band minus stripe band, signed for the barrel's color; the reading is the smaller of the two sides. Brightness = the mean of the pixels' brightest channel over a band; a barrel's or a candidate's brightness is its darkest band's.

## 1. Does the + 8 squeeze dark stripes? The same point read at every offset

Plain barrels (no occluded, truncated, held, no-stripe flag) whose stripe zone can be searched, read at one point (the best point of the sums reading at offset 8), by the brightness of their darkest band. Medians.

| darkest band | barrels | today | sums o 8 | o 4 | o 2 | o 1 | o 0 | o 8 as a share of o 0 | spread of a side, o 8 | spread, o 0 | o 0 reading in spreads |
|---|---|---|---|---|---|---|---|---|---|---|---|
| under 25 | 12 | 0.00 | 1.03 | 1.20 | 1.31 | 1.38 | 1.45 | 0.70 | 0.132 | 0.239 | 5.4 |
| 25 to 50 | 25 | 1.57 | 1.69 | 1.80 | 1.89 | 1.93 | 1.96 | 0.86 | 0.089 | 0.125 | 16.2 |
| 50 to 100 | 161 | 1.68 | 1.70 | 1.78 | 1.83 | 1.86 | 1.89 | 0.88 | 0.075 | 0.101 | 19.3 |
| 100 and up | 126 | 3.27 | 3.26 | 3.49 | 3.63 | 3.70 | 3.78 | 0.87 | 0.067 | 0.093 | 39.2 |

The same, by place group (plain barrels):

| group | barrels | darkest band, median | today | sums o 8 | o 2 | o 0 | today reads nothing (under half the window readable) |
|---|---|---|---|---|---|---|---|
| black table | 14 | 209 | 1.09 | 1.53 | 1.59 | 1.61 | 1 |
| elsewhere | 206 | 99 | 2.79 | 2.74 | 3.02 | 3.14 | 0 |
| lamp 3 | 64 | 60 | 1.42 | 1.44 | 1.56 | 1.61 | 0 |
| ottoman | 30 | 57 | 1.69 | 2.08 | 2.33 | 2.40 | 0 |
| ottoman at brightness 3 | 10 | 16 | 0.00 | 1.00 | 1.29 | 1.43 | 6 |

## 2. The barrels each version misses: what each reading says at the stripe

A missed barrel = not a strict hit in the version's stored clean boxes. "Passes" = at the best point of its stripe zone the width share is at least 0.5 and the smaller side is at least 1.15; for the sums also each side at least 5 times its own spread. (No check, no paint, no box yet: section 3.)

| version | group | missed (per frame) | today passes | today: under half the window readable | sums o 8 passes | o 4 | o 2 | o 1 | o 0 |
|---|---|---|---|---|---|---|---|---|---|
| Current | ottoman | 28 | 4 | 10 | 14 | 18 | 19 | 17 | 17 |
| Current | black table | 21 | 5 | 3 | 15 | 15 | 15 | 15 | 15 |
| Current | lamp 3 | 26 | 4 | 0 | 8 | 10 | 11 | 11 | 13 |
| Current | elsewhere | 37 | 14 | 1 | 20 | 20 | 20 | 20 | 21 |
| Current | all | 112 | 27 | 14 | 57 | 63 | 65 | 63 | 66 |
| No-correction | ottoman | 17 | 0 | 10 | 6 | 10 | 11 | 9 | 9 |
| No-correction | black table | 8 | 1 | 2 | 5 | 5 | 5 | 5 | 5 |
| No-correction | lamp 3 | 13 | 1 | 0 | 2 | 3 | 3 | 3 | 3 |
| No-correction | elsewhere | 26 | 6 | 1 | 10 | 10 | 10 | 10 | 11 |
| No-correction | all | 64 | 8 | 13 | 23 | 28 | 29 | 27 | 28 |
| With-correction | ottoman | 15 | 0 | 10 | 4 | 8 | 9 | 7 | 7 |
| With-correction | black table | 4 | 0 | 1 | 2 | 2 | 2 | 2 | 2 |
| With-correction | lamp 3 | 12 | 3 | 0 | 4 | 4 | 4 | 4 | 4 |
| With-correction | elsewhere | 18 | 5 | 1 | 9 | 9 | 9 | 9 | 9 |
| With-correction | all | 49 | 8 | 12 | 19 | 23 | 24 | 22 | 22 |

## 3. New candidates under each offset and floor: missed barrels against places that are not barrels

A candidate = the strongest point of its neighbourhood (stage 11's own search) where the width share is at least 0.5, both sides have the color's sign, the smaller side is at least the floor, each side is at least k times its own spread, stage 11's two extent checks pass, and the orange part reads at least 0.8 at the candidate's own offset. NEW = no stage 11 candidate's predicted box holds it and the version has no box there. Each cell: **missed barrels that get a candidate** / candidates on clean empty frames / on cluttered empty frames / off a barrel (or on a barrel of the other color, or a second one on a found barrel) in frames with barrels. Floor 1.15 is stage 11's own.

### Current, each side at least 5 spreads

| offset | floor 0.6 | floor 0.8 | floor 0.95 | floor 1.15 | floor 1.3 | floor 1.5 |
|---|---|---|---|---|---|---|
| 8 | **33** / 2 / 44 / 77 | **32** / 0 / 24 / 40 | **27** / 0 / 20 / 26 | **17** / 0 / 11 / 13 | **13** / 0 / 2 / 2 | **10** / 0 / 1 / 0 |
| 4 | **34** / 2 / 47 / 85 | **33** / 0 / 29 / 47 | **30** / 0 / 22 / 31 | **22** / 0 / 14 / 17 | **17** / 0 / 7 / 7 | **12** / 0 / 1 / 0 |
| 2 | **33** / 2 / 50 / 91 | **33** / 1 / 35 / 49 | **30** / 0 / 25 / 34 | **24** / 0 / 16 / 18 | **19** / 0 / 11 / 8 | **14** / 0 / 3 / 0 |
| 1 | **34** / 2 / 53 / 90 | **34** / 1 / 38 / 50 | **31** / 0 / 28 / 35 | **25** / 0 / 18 / 20 | **20** / 0 / 14 / 10 | **15** / 0 / 4 / 1 |
| 0 | **32** / 2 / 51 / 95 | **32** / 1 / 37 / 52 | **29** / 0 / 27 / 36 | **26** / 0 / 20 / 20 | **20** / 0 / 13 / 11 | **15** / 0 / 5 / 3 |

### Current, each side at least 3 spreads

| offset | floor 0.6 | floor 0.8 | floor 0.95 | floor 1.15 | floor 1.3 | floor 1.5 |
|---|---|---|---|---|---|---|
| 8 | **33** / 2 / 44 / 76 | **32** / 0 / 24 / 40 | **27** / 0 / 20 / 26 | **17** / 0 / 11 / 13 | **13** / 0 / 2 / 2 | **10** / 0 / 1 / 0 |
| 4 | **35** / 2 / 47 / 92 | **34** / 0 / 29 / 51 | **30** / 0 / 22 / 34 | **22** / 0 / 14 / 19 | **17** / 0 / 7 / 8 | **12** / 0 / 1 / 0 |
| 2 | **37** / 2 / 50 / 103 | **36** / 1 / 35 / 54 | **31** / 0 / 24 / 38 | **24** / 0 / 16 / 21 | **18** / 0 / 11 / 12 | **14** / 0 / 3 / 1 |
| 1 | **37** / 2 / 53 / 106 | **36** / 1 / 38 / 53 | **32** / 0 / 27 / 37 | **25** / 0 / 17 / 23 | **21** / 0 / 14 / 13 | **15** / 0 / 4 / 2 |
| 0 | **37** / 2 / 54 / 114 | **36** / 1 / 38 / 60 | **32** / 0 / 26 / 39 | **28** / 0 / 19 / 24 | **22** / 0 / 13 / 13 | **16** / 0 / 5 / 5 |

### No-correction, each side at least 5 spreads

| offset | floor 0.6 | floor 0.8 | floor 0.95 | floor 1.15 | floor 1.3 | floor 1.5 |
|---|---|---|---|---|---|---|
| 8 | **17** / 2 / 44 / 73 | **16** / 0 / 24 / 37 | **12** / 0 / 20 / 25 | **7** / 0 / 11 / 12 | **6** / 0 / 2 / 2 | **4** / 0 / 1 / 0 |
| 4 | **18** / 2 / 47 / 81 | **17** / 0 / 29 / 44 | **14** / 0 / 22 / 28 | **11** / 0 / 14 / 16 | **7** / 0 / 7 / 6 | **5** / 0 / 1 / 0 |
| 2 | **17** / 2 / 50 / 87 | **17** / 1 / 35 / 46 | **14** / 0 / 25 / 31 | **12** / 0 / 16 / 17 | **9** / 0 / 11 / 7 | **7** / 0 / 3 / 0 |
| 1 | **17** / 2 / 53 / 86 | **17** / 1 / 38 / 47 | **14** / 0 / 28 / 32 | **12** / 0 / 18 / 18 | **9** / 0 / 14 / 9 | **7** / 0 / 4 / 0 |
| 0 | **15** / 2 / 51 / 91 | **15** / 1 / 37 / 49 | **12** / 0 / 27 / 33 | **12** / 0 / 20 / 18 | **9** / 0 / 13 / 10 | **7** / 0 / 5 / 2 |

### No-correction, each side at least 3 spreads

| offset | floor 0.6 | floor 0.8 | floor 0.95 | floor 1.15 | floor 1.3 | floor 1.5 |
|---|---|---|---|---|---|---|
| 8 | **17** / 2 / 44 / 72 | **16** / 0 / 24 / 37 | **12** / 0 / 20 / 25 | **7** / 0 / 11 / 12 | **6** / 0 / 2 / 2 | **4** / 0 / 1 / 0 |
| 4 | **19** / 2 / 47 / 88 | **18** / 0 / 29 / 48 | **14** / 0 / 22 / 31 | **11** / 0 / 14 / 18 | **7** / 0 / 7 / 7 | **5** / 0 / 1 / 0 |
| 2 | **21** / 2 / 50 / 99 | **20** / 1 / 35 / 51 | **15** / 0 / 24 / 35 | **12** / 0 / 16 / 20 | **8** / 0 / 11 / 11 | **7** / 0 / 3 / 1 |
| 1 | **20** / 2 / 53 / 102 | **19** / 1 / 38 / 50 | **15** / 0 / 27 / 34 | **12** / 0 / 17 / 21 | **10** / 0 / 14 / 12 | **7** / 0 / 4 / 1 |
| 0 | **20** / 2 / 54 / 110 | **19** / 1 / 38 / 57 | **15** / 0 / 26 / 36 | **14** / 0 / 19 / 22 | **11** / 0 / 13 / 12 | **8** / 0 / 5 / 4 |

### With-correction, each side at least 5 spreads

| offset | floor 0.6 | floor 0.8 | floor 0.95 | floor 1.15 | floor 1.3 | floor 1.5 |
|---|---|---|---|---|---|---|
| 8 | **13** / 2 / 44 / 77 | **12** / 0 / 24 / 42 | **9** / 0 / 20 / 27 | **6** / 0 / 11 / 14 | **5** / 0 / 2 / 3 | **4** / 0 / 1 / 0 |
| 4 | **14** / 2 / 47 / 85 | **13** / 0 / 29 / 49 | **10** / 0 / 22 / 32 | **9** / 0 / 14 / 18 | **6** / 0 / 7 / 8 | **5** / 0 / 1 / 1 |
| 2 | **13** / 2 / 49 / 91 | **13** / 1 / 34 / 51 | **10** / 0 / 24 / 36 | **9** / 0 / 16 / 19 | **8** / 0 / 11 / 9 | **6** / 0 / 3 / 1 |
| 1 | **13** / 2 / 52 / 90 | **13** / 1 / 37 / 52 | **10** / 0 / 27 / 37 | **9** / 0 / 18 / 21 | **8** / 0 / 14 / 11 | **6** / 0 / 4 / 2 |
| 0 | **11** / 2 / 50 / 95 | **11** / 1 / 36 / 54 | **8** / 0 / 26 / 38 | **8** / 0 / 20 / 21 | **7** / 0 / 13 / 12 | **6** / 0 / 5 / 4 |

### With-correction, each side at least 3 spreads

| offset | floor 0.6 | floor 0.8 | floor 0.95 | floor 1.15 | floor 1.3 | floor 1.5 |
|---|---|---|---|---|---|---|
| 8 | **13** / 2 / 44 / 76 | **12** / 0 / 24 / 42 | **9** / 0 / 20 / 27 | **6** / 0 / 11 / 14 | **5** / 0 / 2 / 3 | **4** / 0 / 1 / 0 |
| 4 | **14** / 2 / 47 / 92 | **13** / 0 / 29 / 53 | **10** / 0 / 22 / 35 | **9** / 0 / 14 / 20 | **6** / 0 / 7 / 9 | **5** / 0 / 1 / 1 |
| 2 | **16** / 2 / 49 / 104 | **15** / 1 / 34 / 57 | **11** / 0 / 23 / 41 | **9** / 0 / 16 / 23 | **7** / 0 / 11 / 13 | **6** / 0 / 3 / 2 |
| 1 | **16** / 2 / 52 / 106 | **15** / 1 / 37 / 55 | **11** / 0 / 26 / 39 | **9** / 0 / 17 / 24 | **9** / 0 / 14 / 14 | **6** / 0 / 4 / 3 |
| 0 | **16** / 2 / 53 / 114 | **15** / 1 / 37 / 62 | **11** / 0 / 25 / 41 | **10** / 0 / 19 / 25 | **9** / 0 / 13 / 14 | **7** / 0 / 5 / 6 |

### The same at floor 1.15 and 5 spreads, by place group (missed barrels with a candidate; candidates not on a missed barrel)

| version | offset | ottoman | black table | lamp 3 | elsewhere |
|---|---|---|---|---|---|
| Current | 8 | **7**; 0 | **0**; 0 | **4**; 4 | **6**; 20 |
| Current | 4 | **10**; 0 | **0**; 0 | **6**; 5 | **6**; 26 |
| Current | 2 | **11**; 0 | **0**; 0 | **7**; 6 | **6**; 28 |
| Current | 1 | **11**; 0 | **1**; 0 | **7**; 7 | **6**; 31 |
| Current | 0 | **10**; 0 | **1**; 0 | **8**; 7 | **7**; 33 |
| No-correction | 8 | **3**; 0 | **0**; 0 | **0**; 4 | **4**; 19 |
| No-correction | 4 | **6**; 0 | **0**; 0 | **1**; 5 | **4**; 25 |
| No-correction | 2 | **7**; 0 | **0**; 0 | **1**; 6 | **4**; 27 |
| No-correction | 1 | **7**; 0 | **0**; 0 | **1**; 7 | **4**; 29 |
| No-correction | 0 | **6**; 0 | **0**; 0 | **1**; 7 | **5**; 31 |
| With-correction | 8 | **2**; 0 | **0**; 0 | **0**; 5 | **4**; 20 |
| With-correction | 4 | **5**; 0 | **0**; 0 | **0**; 6 | **4**; 26 |
| With-correction | 2 | **5**; 0 | **0**; 0 | **0**; 7 | **4**; 28 |
| With-correction | 1 | **5**; 0 | **0**; 0 | **0**; 8 | **4**; 31 |
| With-correction | 0 | **4**; 0 | **0**; 0 | **0**; 8 | **4**; 33 |

### By the brightness of the candidate's darkest band (No-correction, floor 1.15, 5 spreads)

| offset | under 25 | 25 to 50 | 50 to 100 | 100 and up |
|---|---|---|---|---|
| 8 | **3**; 19 | **1**; 2 | **3**; 0 | **0**; 2 |
| 4 | **6**; 24 | **1**; 3 | **4**; 1 | **0**; 2 |
| 2 | **8**; 24 | **0**; 5 | **4**; 1 | **0**; 3 |
| 1 | **8**; 25 | **0**; 7 | **4**; 1 | **0**; 3 |
| 0 | **7**; 26 | **0**; 8 | **5**; 1 | **0**; 3 |

### The orange check read stage 11's way (per pixel, offset 8) in place of at the candidate's offset (No-correction, 5 spreads)

| offset | floor 0.6 | floor 0.8 | floor 0.95 | floor 1.15 | floor 1.3 | floor 1.5 |
|---|---|---|---|---|---|---|
| 8 | **18** / 2 / 44 / 74 | **16** / 0 / 25 / 39 | **12** / 0 / 20 / 26 | **7** / 0 / 11 / 12 | **6** / 0 / 2 / 2 | **4** / 0 / 1 / 0 |
| 4 | **18** / 2 / 46 / 78 | **17** / 0 / 29 / 44 | **14** / 0 / 22 / 29 | **11** / 0 / 14 / 17 | **7** / 0 / 7 / 6 | **5** / 0 / 1 / 0 |
| 2 | **17** / 2 / 49 / 82 | **17** / 1 / 35 / 45 | **14** / 0 / 25 / 30 | **12** / 0 / 16 / 17 | **9** / 0 / 11 / 7 | **7** / 0 / 3 / 0 |
| 1 | **16** / 2 / 49 / 80 | **16** / 1 / 35 / 45 | **14** / 0 / 27 / 30 | **12** / 0 / 18 / 17 | **9** / 0 / 14 / 8 | **7** / 0 / 4 / 0 |
| 0 | **14** / 2 / 48 / 84 | **14** / 1 / 35 / 47 | **12** / 0 / 27 / 31 | **12** / 0 / 20 / 16 | **9** / 0 / 13 / 9 | **7** / 0 / 5 / 2 |

### Where the new reading is used: a dark window, and no band far darker than the others

Two more conditions, read off the tables above. DARK: the candidate's darkest band is under 25 (stage 11's own brightness floor: the windows stage 11 mostly cannot read; elsewhere stage 11's own reading stands). RATIO: the brightest band is at most r times the darkest, brightness = the mean of the band's R and B means; r = the largest such ratio among the plain barrels Current finds = **2.93** (without each place in turn: abp_gray 2.93, abp_white 2.93, campus_study 2.93, home_bathtile 2.93, home_black 2.93, home_glass 2.93, home_ottoman 2.93, home_white 2.93, home_wooddesk 2.93, uc_palewood 2.63). Cells as above, at floor 1.15 and 5 spreads: **missed barrels** / clean empty / cluttered empty / off a barrel.

| version | offset | no condition | DARK | DARK and RATIO | RATIO alone |
|---|---|---|---|---|---|
| Current | 8 | **17** / 0 / 11 / 13 | **4** / 0 / 9 / 11 | **1** / 0 / 0 / 0 | **14** / 0 / 1 / 1 |
| Current | 4 | **22** / 0 / 14 / 17 | **7** / 0 / 12 / 13 | **4** / 0 / 0 / 0 | **19** / 0 / 1 / 3 |
| Current | 2 | **24** / 0 / 16 / 18 | **9** / 0 / 12 / 13 | **5** / 0 / 0 / 0 | **20** / 0 / 3 / 4 |
| Current | 1 | **25** / 0 / 18 / 20 | **9** / 0 / 13 / 13 | **5** / 0 / 0 / 0 | **21** / 0 / 4 / 6 |
| Current | 0 | **26** / 0 / 20 / 20 | **8** / 0 / 15 / 12 | **4** / 0 / 0 / 0 | **22** / 0 / 4 / 7 |
| No-correction | 8 | **7** / 0 / 11 / 12 | **3** / 0 / 9 / 10 | **1** / 0 / 0 / 0 | **5** / 0 / 1 / 1 |
| No-correction | 4 | **11** / 0 / 14 / 16 | **6** / 0 / 12 / 12 | **4** / 0 / 0 / 0 | **9** / 0 / 1 / 3 |
| No-correction | 2 | **12** / 0 / 16 / 17 | **8** / 0 / 12 / 12 | **5** / 0 / 0 / 0 | **9** / 0 / 3 / 4 |
| No-correction | 1 | **12** / 0 / 18 / 18 | **8** / 0 / 13 / 12 | **5** / 0 / 0 / 0 | **9** / 0 / 4 / 5 |
| No-correction | 0 | **12** / 0 / 20 / 18 | **7** / 0 / 15 / 11 | **4** / 0 / 0 / 0 | **9** / 0 / 4 / 6 |
| With-correction | 8 | **6** / 0 / 11 / 14 | **3** / 0 / 9 / 12 | **1** / 0 / 0 / 0 | **4** / 0 / 1 / 1 |
| With-correction | 4 | **9** / 0 / 14 / 18 | **6** / 0 / 12 / 14 | **4** / 0 / 0 / 0 | **7** / 0 / 1 / 3 |
| With-correction | 2 | **9** / 0 / 16 / 19 | **6** / 0 / 12 / 14 | **4** / 0 / 0 / 0 | **7** / 0 / 3 / 4 |
| With-correction | 1 | **9** / 0 / 18 / 21 | **6** / 0 / 13 / 14 | **4** / 0 / 0 / 0 | **7** / 0 / 4 / 6 |
| With-correction | 0 | **8** / 0 / 20 / 21 | **5** / 0 / 15 / 13 | **3** / 0 / 0 / 0 | **6** / 0 / 4 / 7 |

The missed barrels with a candidate under DARK and RATIO, offset 2 (the frames a gain would rest on):

| version | frame | barrel | band ratio | sides (above / below) | in spreads | darkest band |
|---|---|---|---|---|---|---|
| Current | lampmid3_ottoman_clutter_01 | #2 orange | 1.79 | 1.58 / 1.19 | 10.1 / 6.7 | 23 |
| Current | lampmid3_ottoman_core_01 | #0 blue | 2.20 | 1.78 / 1.56 | 8.9 / 7.5 | 15 |
| Current | lampmid3_ottoman_core_01 | #2 blue | 2.59 | 1.53 / 1.27 | 7.8 / 5.8 | 12 |
| Current | lampmid3_ottoman_touch_01 | #0 blue | 2.66 | 1.37 / 1.30 | 6.3 / 5.2 | 9 |
| Current | lampmid3_ottoman_touch_01 | #1 blue | 2.62 | 1.32 / 1.32 | 5.9 / 5.2 | 10 |
| No-correction | lampmid3_ottoman_clutter_01 | #2 orange | 1.79 | 1.58 / 1.19 | 10.1 / 6.7 | 23 |
| No-correction | lampmid3_ottoman_core_01 | #0 blue | 2.20 | 1.78 / 1.56 | 8.9 / 7.5 | 15 |
| No-correction | lampmid3_ottoman_core_01 | #2 blue | 2.59 | 1.53 / 1.27 | 7.8 / 5.8 | 12 |
| No-correction | lampmid3_ottoman_touch_01 | #0 blue | 2.66 | 1.37 / 1.30 | 6.3 / 5.2 | 9 |
| No-correction | lampmid3_ottoman_touch_01 | #1 blue | 2.62 | 1.32 / 1.32 | 5.9 / 5.2 | 10 |
| With-correction | lampmid3_ottoman_core_01 | #0 blue | 2.20 | 1.78 / 1.56 | 8.9 / 7.5 | 15 |
| With-correction | lampmid3_ottoman_core_01 | #2 blue | 2.59 | 1.53 / 1.27 | 7.8 / 5.8 | 12 |
| With-correction | lampmid3_ottoman_touch_01 | #0 blue | 2.66 | 1.37 / 1.30 | 6.3 / 5.2 | 9 |
| With-correction | lampmid3_ottoman_touch_01 | #1 blue | 2.62 | 1.32 / 1.32 | 5.9 / 5.2 | 10 |

The band ratio of every DARK candidate at offset 2 (floor 1.15, 5 spreads, new for No-correction): on a missed barrel 1.79, 2.20, 2.59, 2.62, 2.66, 3.41, 5.04, 7.40; not on a barrel 3.88, 4.78, 5.16, 5.30, 5.35, 6.14, 6.23, 6.25, 6.73, 6.83, 6.99, 7.10, 7.32, 7.57, 7.82, 9.05, 9.67, 10.67, 11.33, 15.66, 18.30, 18.99, 20.17, 27.57.

The same list with brightness = the band's brightest channel (the measure NOT used; found plain barrels reach 4.18): on a missed barrel 2.75, 3.73, 4.16, 4.25, 4.32, 5.44, 5.72, 10.55; not on a barrel 5.64, 6.31, 6.37, 6.62, 6.64, 6.73, 7.07, 7.20, 7.56, 7.61, 7.75, 7.82, 8.07, 8.83, 9.29, 9.67, 10.06, 10.51, 11.24, 14.78, 15.14, 15.69, 17.27, 24.32.

Noise scene class of the frames with a DARK candidate (offset 2): on a missed barrel {'dim': 8}; not on a barrel {'bright': 24}.

## 4. The places that are not barrels (No-correction, 5 spreads, floor 1.15), by frame

| offset | frame | kind of frame | color | stripe point (row, x) | sides (above / below) | spreads | darkest band | orange part |
|---|---|---|---|---|---|---|---|---|
| 8 | both_abpgray_neg_02 | cluttered empty | blue | 123, 459 | 1.19 / 1.29 | 0.06 / 0.06 | 138 | 1.46 |
| 8 | lampmid3_glass_neg_02 | cluttered empty | blue | 112, 502 | 1.18 / 1.51 | 0.07 / 0.05 | 16 | 1.306 |
| 8 | lampmid3_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.17 / 1.30 | 0.09 / 0.04 | 11 | 1.073 |
| 8 | lampmid6_glass_neg_02 | cluttered empty | blue | 113, 522 | 1.27 / 1.32 | 0.09 / 0.04 | 13 | 1.174 |
| 8 | lampmid6_glass_neg_02 | cluttered empty | orange | 122, 615 | 1.22 / 1.40 | 0.09 / 0.10 | 9 | 1.267 |
| 8 | lampmid6_glass_neg_02 | cluttered empty | blue | 112, 501 | 1.19 / 1.38 | 0.08 / 0.05 | 15 | 1.281 |
| 8 | lampwarm6_glass_neg_02 | cluttered empty | blue | 112, 501 | 1.36 / 1.42 | 0.07 / 0.05 | 17 | 1.422 |
| 8 | lampwarm6_glass_neg_02 | cluttered empty | orange | 122, 607 | 1.32 / 1.19 | 0.09 / 0.08 | 11 | 1.335 |
| 8 | lampwarm6_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.27 / 1.29 | 0.07 / 0.04 | 17 | 1.274 |
| 8 | window_glass_occlx_16 | cluttered empty | blue | 128, 390 | 2.04 / 2.93 | 0.13 / 0.12 | 24 | 0.965 |
| 8 | window_glass_occlx_16 | cluttered empty | blue | 121, 344 | 1.24 / 1.37 | 0.05 / 0.04 | 32 | 1.098 |
| 8 | both_abpgray_clutter_01 | has barrels | blue | 123, 460 | 1.16 / 1.24 | 0.06 / 0.06 | 152 | 1.408 |
| 8 | lampcool6_glass_occl_02 | has barrels | blue | 112, 502 | 1.20 / 1.53 | 0.14 / 0.06 | 5 | 1.182 |
| 8 | lampmid3_bathtile_clutter_01 | has barrels | orange | 119, 530 | 1.18 / 1.48 | 0.08 / 0.08 | 39 | 1.406 |
| 8 | lampmid3_glass_occl_02 | has barrels | blue | 113, 522 | 1.21 / 1.40 | 0.16 / 0.04 | 3 | 1.143 |
| 8 | lampmid6_glass_clutter_01 | has barrels | blue | 112, 502 | 1.17 / 1.40 | 0.07 / 0.05 | 16 | 1.215 |
| 8 | lampmid6_glass_clutter_01 | has barrels | blue | 113, 515 | 1.17 / 1.28 | 0.07 / 0.04 | 18 | 1.107 |
| 8 | lampmid6_glass_occl_02 | has barrels | blue | 113, 523 | 1.41 / 1.38 | 0.15 / 0.04 | 4 | 1.21 |
| 8 | lampmid6_glass_occl_02 | has barrels | blue | 112, 502 | 1.28 / 1.52 | 0.14 / 0.06 | 5 | 1.361 |
| 8 | lampwarm6_glass_clutter_01 | has barrels | blue | 112, 502 | 1.32 / 1.50 | 0.07 / 0.05 | 18 | 1.449 |
| 8 | lampwarm6_glass_occl_02 | has barrels | blue | 112, 502 | 1.30 / 1.49 | 0.12 / 0.05 | 7 | 1.492 |
| 8 | lampwarm6_glass_occl_02 | has barrels | orange | 123, 616 | 1.20 / 1.59 | 0.10 / 0.10 | 8 | 1.329 |
| 8 | lampwarm6_glass_occl_02 | has barrels | blue | 113, 524 | 1.24 / 1.28 | 0.11 / 0.04 | 9 | 1.281 |
| 4 | both_abpgray_neg_02 | cluttered empty | blue | 123, 459 | 1.25 / 1.36 | 0.07 / 0.07 | 138 | 1.527 |
| 4 | lampcool6_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.20 / 1.51 | 0.11 / 0.05 | 12 | 1.142 |
| 4 | lampmid3_glass_neg_02 | cluttered empty | orange | 121, 606 | 1.27 / 1.29 | 0.13 / 0.13 | 8 | 1.324 |
| 4 | lampmid3_glass_neg_02 | cluttered empty | blue | 112, 502 | 1.26 / 1.62 | 0.09 / 0.06 | 16 | 1.413 |
| 4 | lampmid3_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.26 / 1.37 | 0.12 / 0.05 | 11 | 1.14 |
| 4 | lampmid6_glass_neg_02 | cluttered empty | orange | 122, 615 | 1.37 / 1.59 | 0.13 / 0.13 | 9 | 1.427 |
| 4 | lampmid6_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.39 / 1.38 | 0.11 / 0.05 | 14 | 1.242 |
| 4 | lampmid6_glass_neg_02 | cluttered empty | blue | 112, 501 | 1.25 / 1.48 | 0.10 / 0.06 | 15 | 1.377 |
| 4 | lampwarm6_glass_neg_02 | cluttered empty | blue | 112, 501 | 1.46 / 1.54 | 0.09 / 0.06 | 17 | 1.538 |
| 4 | lampwarm6_glass_neg_02 | cluttered empty | orange | 121, 607 | 1.45 / 1.44 | 0.10 / 0.10 | 14 | 1.539 |
| 4 | lampwarm6_glass_neg_02 | cluttered empty | blue | 113, 524 | 1.36 / 1.35 | 0.09 / 0.05 | 17 | 1.368 |
| 4 | lampwarm6_glass_neg_02 | cluttered empty | orange | 123, 619 | 1.24 / 1.65 | 0.12 / 0.13 | 9 | 1.509 |
| 4 | window_glass_occlx_16 | cluttered empty | blue | 128, 390 | 2.43 / 3.34 | 0.22 / 0.19 | 24 | 1.01 |
| 4 | window_glass_occlx_16 | cluttered empty | blue | 121, 344 | 1.32 / 1.43 | 0.06 / 0.04 | 32 | 1.153 |
| 4 | both_abpgray_clutter_01 | has barrels | blue | 124, 458 | 1.19 / 1.37 | 0.07 / 0.07 | 159 | 1.58 |
| 4 | lampcool6_glass_occl_02 | has barrels | blue | 112, 502 | 1.31 / 1.65 | 0.22 / 0.07 | 5 | 1.288 |
| 4 | lampcool6_glass_occl_02 | has barrels | orange | 121, 593 | 1.25 / 1.17 | 0.17 / 0.17 | 7 | 0.969 |
| 4 | lampmid3_bathtile_clutter_01 | has barrels | orange | 119, 528 | 1.21 / 1.56 | 0.09 / 0.09 | 39 | 1.483 |
| 4 | lampmid3_bathtile_occl_02 | has barrels | orange | 118, 527 | 1.16 / 1.30 | 0.09 / 0.09 | 38 | 1.432 |
| 4 | lampmid6_glass_clutter_01 | has barrels | blue | 112, 502 | 1.25 / 1.49 | 0.09 / 0.05 | 16 | 1.303 |
| 4 | lampmid6_glass_clutter_01 | has barrels | blue | 113, 516 | 1.26 / 1.35 | 0.08 / 0.04 | 18 | 1.182 |
| 4 | lampmid6_glass_occl_02 | has barrels | blue | 113, 523 | 1.58 / 1.47 | 0.26 / 0.05 | 4 | 1.286 |
| 4 | lampmid6_glass_occl_02 | has barrels | blue | 112, 502 | 1.35 / 1.64 | 0.21 / 0.06 | 5 | 1.471 |
| 4 | lampwarm6_glass_clutter_01 | has barrels | blue | 112, 502 | 1.41 / 1.61 | 0.08 / 0.06 | 18 | 1.562 |
| 4 | lampwarm6_glass_clutter_01 | has barrels | orange | 122, 615 | 1.23 / 1.63 | 0.12 / 0.13 | 9 | 1.419 |
| 4 | lampwarm6_glass_clutter_01 | has barrels | blue | 113, 515 | 1.17 / 1.36 | 0.08 / 0.04 | 17 | 1.246 |
| 4 | lampwarm6_glass_occl_02 | has barrels | orange | 123, 616 | 1.34 / 1.81 | 0.13 / 0.14 | 8 | 1.489 |
| 4 | lampwarm6_glass_occl_02 | has barrels | blue | 112, 501 | 1.34 / 1.58 | 0.18 / 0.06 | 7 | 1.605 |
| 4 | lampwarm6_glass_occl_02 | has barrels | blue | 113, 524 | 1.29 / 1.36 | 0.15 / 0.05 | 9 | 1.361 |
| 4 | window_abpwhite_occlx_03 | has barrels (wrong a barrel) | blue | 130, 116 | 1.24 / 1.38 | 0.06 / 0.06 | 82 | 1.477 |
| 2 | both_abpgray_neg_02 | cluttered empty | blue | 123, 459 | 1.28 / 1.39 | 0.07 / 0.07 | 138 | 1.564 |
| 2 | lampcool6_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.24 / 1.56 | 0.13 / 0.05 | 12 | 1.179 |
| 2 | lampmid3_glass_neg_02 | cluttered empty | orange | 121, 606 | 1.36 / 1.38 | 0.16 / 0.16 | 8 | 1.417 |
| 2 | lampmid3_glass_neg_02 | cluttered empty | blue | 112, 502 | 1.31 / 1.68 | 0.10 / 0.07 | 16 | 1.474 |
| 2 | lampmid3_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.31 / 1.42 | 0.14 / 0.05 | 11 | 1.177 |
| 2 | lampmid6_glass_neg_02 | cluttered empty | orange | 122, 611 | 1.52 / 1.52 | 0.15 / 0.15 | 9 | 1.518 |
| 2 | lampmid6_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.45 / 1.42 | 0.12 / 0.05 | 14 | 1.282 |
| 2 | lampmid6_glass_neg_02 | cluttered empty | blue | 112, 501 | 1.29 / 1.54 | 0.11 / 0.06 | 15 | 1.431 |
| 2 | lampwarm6_glass_neg_02 | cluttered empty | blue | 112, 501 | 1.52 / 1.60 | 0.10 / 0.07 | 17 | 1.604 |
| 2 | lampwarm6_glass_neg_02 | cluttered empty | orange | 121, 601 | 1.50 / 1.41 | 0.11 / 0.11 | 15 | 1.58 |
| 2 | lampwarm6_glass_neg_02 | cluttered empty | blue | 113, 524 | 1.40 / 1.40 | 0.10 / 0.05 | 17 | 1.413 |
| 2 | lampwarm6_glass_neg_02 | cluttered empty | orange | 123, 618 | 1.33 / 1.82 | 0.14 / 0.15 | 9 | 1.615 |
| 2 | window_abpwhite_occlx_15 | cluttered empty | orange | 386, 639 | 1.18 / 1.32 | 0.01 / 0.02 | 140 | 1.25 |
| 2 | window_glass_occlx_16 | cluttered empty | blue | 128, 390 | 2.75 / 3.64 | 0.32 / 0.26 | 24 | 1.033 |
| 2 | window_glass_occlx_16 | cluttered empty | blue | 121, 344 | 1.36 / 1.46 | 0.06 / 0.04 | 32 | 1.183 |
| 2 | window_glass_occlx_16 | cluttered empty | blue | 131, 632 | 1.15 / 1.52 | 0.10 / 0.11 | 35 | 1.275 |
| 2 | both_abpgray_clutter_01 | has barrels | blue | 124, 458 | 1.23 / 1.41 | 0.08 / 0.08 | 159 | 1.619 |
| 2 | lampcool6_glass_occl_02 | has barrels | orange | 121, 597 | 1.40 / 1.42 | 0.27 / 0.27 | 6 | 1.09 |
| 2 | lampmid3_bathtile_clutter_01 | has barrels | orange | 119, 527 | 1.22 / 1.60 | 0.10 / 0.09 | 39 | 1.524 |
| 2 | lampmid3_bathtile_occl_02 | has barrels | orange | 118, 527 | 1.20 / 1.34 | 0.10 / 0.10 | 38 | 1.488 |
| 2 | lampmid3_glass_occl_02 | has barrels | blue | 127, 572 | 1.23 / 2.29 | 0.09 / 0.10 | 35 | 2.002 |
| 2 | lampmid6_glass_clutter_01 | has barrels | blue | 112, 502 | 1.29 / 1.54 | 0.10 / 0.06 | 16 | 1.352 |
| 2 | lampmid6_glass_clutter_01 | has barrels | blue | 113, 516 | 1.31 / 1.39 | 0.09 / 0.05 | 18 | 1.218 |
| 2 | lampmid6_glass_occl_02 | has barrels | blue | 114, 525 | 1.59 / 1.29 | 0.32 / 0.04 | 6 | 1.197 |
| 2 | lampwarm6_glass_clutter_01 | has barrels | blue | 112, 502 | 1.46 / 1.67 | 0.09 / 0.07 | 18 | 1.628 |
| 2 | lampwarm6_glass_clutter_01 | has barrels | orange | 122, 615 | 1.31 / 1.75 | 0.14 / 0.15 | 9 | 1.512 |
| 2 | lampwarm6_glass_clutter_01 | has barrels | blue | 113, 515 | 1.20 / 1.40 | 0.09 / 0.05 | 17 | 1.283 |
| 2 | lampwarm6_glass_occl_02 | has barrels | orange | 123, 616 | 1.44 / 1.95 | 0.16 / 0.18 | 8 | 1.588 |
| 2 | lampwarm6_glass_occl_02 | has barrels | blue | 112, 501 | 1.34 / 1.65 | 0.24 / 0.07 | 7 | 1.676 |
| 2 | lampwarm6_glass_occl_02 | has barrels | blue | 113, 524 | 1.31 / 1.41 | 0.19 / 0.05 | 9 | 1.406 |
| 2 | window_abpwhite_occlx_03 | has barrels (wrong a barrel) | blue | 130, 116 | 1.30 / 1.44 | 0.06 / 0.06 | 82 | 1.553 |
| 2 | window_abpwhite_occlx_14 | has barrels | blue | 105, 187 | 1.72 / 1.27 | 0.25 / 0.25 | 13 | 1.514 |
| 2 | window_glass_occl_02 | has barrels | blue | 113, 517 | 1.24 / 1.24 | 0.21 / 0.04 | 10 | 0.804 |
| 1 | both_abpgray_neg_02 | cluttered empty | blue | 123, 459 | 1.30 / 1.41 | 0.07 / 0.07 | 138 | 1.583 |
| 1 | lampcool6_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.26 / 1.58 | 0.14 / 0.06 | 12 | 1.199 |
| 1 | lampmid3_glass_neg_02 | cluttered empty | orange | 121, 606 | 1.41 / 1.42 | 0.17 / 0.17 | 8 | 1.47 |
| 1 | lampmid3_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.34 / 1.44 | 0.16 / 0.05 | 11 | 1.197 |
| 1 | lampmid3_glass_neg_02 | cluttered empty | blue | 112, 502 | 1.33 / 1.72 | 0.11 / 0.07 | 16 | 1.507 |
| 1 | lampmid6_glass_neg_02 | cluttered empty | orange | 122, 611 | 1.58 / 1.58 | 0.17 / 0.17 | 9 | 1.571 |
| 1 | lampmid6_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.48 / 1.44 | 0.13 / 0.05 | 14 | 1.303 |
| 1 | lampmid6_glass_neg_02 | cluttered empty | blue | 112, 501 | 1.31 / 1.57 | 0.12 / 0.06 | 15 | 1.46 |
| 1 | lampmid6_glass_neg_02 | cluttered empty | orange | 122, 623 | 1.16 / 1.51 | 0.15 / 0.15 | 9 | 1.377 |
| 1 | lampwarm6_glass_neg_02 | cluttered empty | blue | 112, 501 | 1.55 / 1.64 | 0.11 / 0.07 | 17 | 1.64 |
| 1 | lampwarm6_glass_neg_02 | cluttered empty | orange | 121, 601 | 1.53 / 1.44 | 0.12 / 0.12 | 15 | 1.628 |
| 1 | lampwarm6_glass_neg_02 | cluttered empty | blue | 113, 524 | 1.42 / 1.42 | 0.10 / 0.05 | 17 | 1.437 |
| 1 | lampwarm6_glass_neg_02 | cluttered empty | orange | 123, 618 | 1.37 / 1.89 | 0.15 / 0.17 | 9 | 1.673 |
| 1 | window_abpwhite_occlx_15 | cluttered empty | orange | 386, 639 | 1.20 / 1.33 | 0.01 / 0.02 | 140 | 1.268 |
| 1 | window_glass_occlx_16 | cluttered empty | blue | 128, 390 | 2.98 / 3.83 | 0.42 / 0.32 | 24 | 1.046 |
| 1 | window_glass_occlx_16 | cluttered empty | blue | 130, 606 | 1.73 / 1.71 | 0.19 / 0.20 | 26 | 1.926 |
| 1 | window_glass_occlx_16 | cluttered empty | blue | 121, 344 | 1.39 / 1.48 | 0.06 / 0.04 | 32 | 1.199 |
| 1 | window_glass_occlx_16 | cluttered empty | blue | 131, 632 | 1.21 / 1.59 | 0.11 / 0.12 | 35 | 1.33 |
| 1 | both_abpgray_clutter_01 | has barrels | blue | 124, 458 | 1.25 / 1.43 | 0.08 / 0.08 | 159 | 1.64 |
| 1 | lampcool6_glass_occl_02 | has barrels | orange | 120, 595 | 1.35 / 1.42 | 0.19 / 0.19 | 10 | 1.196 |
| 1 | lampmid3_bathtile_clutter_01 | has barrels | orange | 119, 527 | 1.24 / 1.62 | 0.10 / 0.09 | 39 | 1.548 |
| 1 | lampmid3_bathtile_clutter_01 | has barrels | orange | 119, 550 | 1.16 / 1.25 | 0.09 / 0.08 | 49 | 1.45 |
| 1 | lampmid3_bathtile_occl_02 | has barrels | orange | 118, 527 | 1.22 / 1.36 | 0.10 / 0.10 | 38 | 1.517 |
| 1 | lampmid3_glass_occl_02 | has barrels | blue | 127, 572 | 1.27 / 2.36 | 0.10 / 0.11 | 35 | 2.09 |
| 1 | lampmid6_glass_clutter_01 | has barrels | blue | 112, 502 | 1.31 / 1.57 | 0.10 / 0.06 | 16 | 1.379 |
| 1 | lampmid6_glass_clutter_01 | has barrels | orange | 122, 612 | 1.18 / 1.36 | 0.17 / 0.17 | 8 | 1.367 |
| 1 | lampmid6_glass_clutter_01 | has barrels | blue | 113, 516 | 1.33 / 1.41 | 0.10 / 0.05 | 18 | 1.237 |
| 1 | lampmid6_glass_occl_02 | has barrels | orange | 122, 623 | 1.16 / 1.59 | 0.19 / 0.20 | 7 | 1.406 |
| 1 | lampwarm6_glass_clutter_01 | has barrels | blue | 112, 502 | 1.49 / 1.70 | 0.10 / 0.07 | 18 | 1.663 |
| 1 | lampwarm6_glass_clutter_01 | has barrels | orange | 122, 615 | 1.35 / 1.82 | 0.15 / 0.17 | 9 | 1.565 |
| 1 | lampwarm6_glass_clutter_01 | has barrels | blue | 113, 515 | 1.22 / 1.42 | 0.10 / 0.05 | 17 | 1.302 |
| 1 | lampwarm6_glass_occl_02 | has barrels | orange | 123, 616 | 1.50 / 2.04 | 0.19 / 0.20 | 8 | 1.644 |
| 1 | lampwarm6_glass_occl_02 | has barrels | blue | 112, 508 | 1.43 / 1.72 | 0.23 / 0.07 | 8 | 1.695 |
| 1 | window_abpwhite_occlx_03 | has barrels (wrong a barrel) | blue | 130, 117 | 1.35 / 1.51 | 0.07 / 0.07 | 77 | 1.511 |
| 1 | window_abpwhite_occlx_14 | has barrels | blue | 105, 186 | 1.45 / 1.35 | 0.24 / 0.24 | 15 | 1.726 |
| 1 | window_glass_occl_02 | has barrels | blue | 113, 517 | 1.31 / 1.25 | 0.25 / 0.04 | 10 | 0.813 |
| 0 | both_abpgray_neg_02 | cluttered empty | blue | 123, 459 | 1.32 / 1.43 | 0.07 / 0.07 | 138 | 1.602 |
| 0 | lampcool6_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.28 / 1.61 | 0.15 / 0.06 | 12 | 1.22 |
| 0 | lampcool6_glass_neg_02 | cluttered empty | blue | 112, 502 | 1.16 / 1.70 | 0.12 / 0.07 | 16 | 1.368 |
| 0 | lampmid3_glass_neg_02 | cluttered empty | orange | 121, 606 | 1.47 / 1.48 | 0.20 / 0.20 | 8 | 1.527 |
| 0 | lampmid3_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.38 / 1.46 | 0.18 / 0.05 | 11 | 1.217 |
| 0 | lampmid3_glass_neg_02 | cluttered empty | blue | 112, 502 | 1.35 / 1.75 | 0.12 / 0.07 | 16 | 1.542 |
| 0 | lampmid6_glass_neg_02 | cluttered empty | orange | 122, 611 | 1.64 / 1.64 | 0.19 / 0.19 | 9 | 1.628 |
| 0 | lampmid6_glass_neg_02 | cluttered empty | blue | 113, 523 | 1.51 / 1.47 | 0.15 / 0.05 | 14 | 1.325 |
| 0 | lampmid6_glass_neg_02 | cluttered empty | blue | 112, 501 | 1.33 / 1.60 | 0.13 / 0.07 | 15 | 1.491 |
| 0 | lampmid6_glass_neg_02 | cluttered empty | orange | 122, 623 | 1.19 / 1.57 | 0.16 / 0.17 | 9 | 1.423 |
| 0 | lampwarm6_glass_neg_02 | cluttered empty | orange | 122, 612 | 1.63 / 1.65 | 0.16 / 0.16 | 10 | 1.773 |
| 0 | lampwarm6_glass_neg_02 | cluttered empty | blue | 112, 501 | 1.58 / 1.68 | 0.11 / 0.08 | 17 | 1.678 |
| 0 | lampwarm6_glass_neg_02 | cluttered empty | blue | 113, 522 | 1.39 / 1.48 | 0.11 / 0.05 | 17 | 1.444 |
| 0 | lampwarm6_glass_neg_02 | cluttered empty | orange | 123, 624 | 1.20 / 1.46 | 0.18 / 0.18 | 8 | 1.451 |
| 0 | window_abpwhite_occlx_15 | cluttered empty | orange | 386, 639 | 1.21 / 1.35 | 0.02 / 0.02 | 140 | 1.286 |
| 0 | window_glass_neg_02 | cluttered empty | blue | 112, 500 | 1.20 / 1.36 | 0.15 / 0.05 | 15 | 1.0 |
| 0 | window_glass_occlx_16 | cluttered empty | blue | 128, 390 | 3.30 / 4.07 | 0.60 / 0.40 | 24 | 1.059 |
| 0 | window_glass_occlx_16 | cluttered empty | blue | 130, 606 | 1.85 / 1.84 | 0.23 / 0.23 | 26 | 2.054 |
| 0 | window_glass_occlx_16 | cluttered empty | blue | 121, 344 | 1.41 / 1.50 | 0.07 / 0.04 | 32 | 1.215 |
| 0 | window_glass_occlx_16 | cluttered empty | blue | 131, 632 | 1.27 / 1.66 | 0.13 / 0.13 | 35 | 1.392 |
| 0 | both_abpgray_clutter_01 | has barrels | blue | 124, 458 | 1.26 / 1.45 | 0.08 / 0.08 | 159 | 1.661 |
| 0 | lampcool6_glass_occl_02 | has barrels | orange | 120, 595 | 1.41 / 1.49 | 0.22 / 0.22 | 10 | 1.234 |
| 0 | lampmid3_bathtile_clutter_01 | has barrels | orange | 119, 527 | 1.26 / 1.64 | 0.10 / 0.10 | 39 | 1.574 |
| 0 | lampmid3_bathtile_clutter_01 | has barrels | orange | 119, 550 | 1.18 / 1.26 | 0.09 / 0.08 | 49 | 1.472 |
| 0 | lampmid3_bathtile_occl_02 | has barrels | orange | 118, 527 | 1.24 / 1.39 | 0.11 / 0.11 | 38 | 1.549 |
| 0 | lampmid3_glass_occl_02 | has barrels | blue | 127, 572 | 1.31 / 2.43 | 0.11 / 0.11 | 35 | 2.188 |
| 0 | lampmid6_glass_clutter_01 | has barrels | blue | 112, 502 | 1.34 / 1.60 | 0.11 / 0.06 | 16 | 1.407 |
| 0 | lampmid6_glass_clutter_01 | has barrels | orange | 122, 612 | 1.22 / 1.41 | 0.19 / 0.19 | 8 | 1.414 |
| 0 | lampmid6_glass_clutter_01 | has barrels | blue | 113, 516 | 1.36 / 1.43 | 0.11 / 0.05 | 18 | 1.257 |
| 0 | lampwarm6_glass_clutter_01 | has barrels | blue | 112, 502 | 1.52 / 1.74 | 0.10 / 0.07 | 18 | 1.7 |
| 0 | lampwarm6_glass_clutter_01 | has barrels | orange | 122, 615 | 1.40 / 1.90 | 0.17 / 0.19 | 9 | 1.623 |
| 0 | lampwarm6_glass_clutter_01 | has barrels | blue | 113, 515 | 1.23 / 1.44 | 0.11 / 0.05 | 17 | 1.322 |
| 0 | lampwarm6_glass_occl_02 | has barrels | orange | 123, 616 | 1.56 / 2.13 | 0.21 / 0.23 | 8 | 1.705 |
| 0 | lampwarm6_glass_occl_02 | has barrels | blue | 112, 508 | 1.43 / 1.76 | 0.27 / 0.08 | 8 | 1.736 |
| 0 | window_abpwhite_occlx_02 | has barrels (wrong a barrel) | blue | 130, 119 | 1.20 / 1.23 | 0.07 / 0.08 | 47 | 1.286 |
| 0 | window_abpwhite_occlx_03 | has barrels (wrong a barrel) | blue | 130, 117 | 1.39 / 1.55 | 0.07 / 0.08 | 77 | 1.555 |
| 0 | window_abpwhite_occlx_14 | has barrels | blue | 105, 186 | 1.53 / 1.47 | 0.27 / 0.28 | 15 | 1.848 |
| 0 | window_glass_occl_02 | has barrels | blue | 113, 518 | 1.52 / 1.26 | 0.29 / 0.04 | 11 | 0.823 |

## 5. The missed barrels that get a candidate (No-correction, 5 spreads, floor 1.15), by frame

| offset | frame | barrel | flags | sides (above / below) | spreads | darkest band | today's reading there |
|---|---|---|---|---|---|---|---|
| 8 | lampmid3_ottoman_core_01 | #0 blue |  | 1.44 / 1.26 | 0.13 / 0.14 | 15 | 0.025 (share 0.0, readable 0.878) |
| 8 | lampmid6_ottoman_clutter_01 | #1 blue | occluded | 1.94 / 1.44 | 0.09 / 0.09 | 38 | 0.888 (share 0.568, readable 0.622) |
| 8 | lampmid6_wood_core_01 | #0 orange | truncated | 1.68 / 1.62 | 0.05 / 0.06 | 69 | 1.101 (share 0.753, readable 0.903) |
| 8 | lampwarm6_ottoman_touch_01 | #0 blue |  | 1.83 / 1.59 | 0.10 / 0.11 | 20 | 0.981 (share 0.673, readable 0.673) |
| 8 | lampwarm6_wood_core_01 | #0 orange | truncated | 1.46 / 1.42 | 0.05 / 0.06 | 68 | 0.898 (share 0.684, readable 0.989) |
| 8 | overheaddim_palewood_edge_01 | #0 blue | truncated | 2.75 / 2.19 | 0.13 / 0.14 | 14 | 0.504 (share 0.286, readable 0.714) |
| 8 | overheaddim_palewood_occl_02 | #0 orange | occluded | 1.98 / 2.33 | 0.09 / 0.11 | 73 | 0.675 (share 0.515, readable 0.515) |
| 4 | lampmid3_ottoman_core_01 | #0 blue |  | 1.65 / 1.45 | 0.17 / 0.18 | 15 | 0.025 (share 0.0, readable 0.878) |
| 4 | lampmid3_ottoman_core_01 | #2 blue |  | 1.42 / 1.18 | 0.17 / 0.19 | 12 | 0.0 (share 0.0, readable 0.065) |
| 4 | lampmid3_ottoman_touch_01 | #0 blue |  | 1.28 / 1.23 | 0.19 / 0.22 | 9 | 0.0 (share 0.0, readable 0.17) |
| 4 | lampmid3_ottoman_touch_01 | #1 blue |  | 1.20 / 1.19 | 0.19 / 0.21 | 10 | 0.0 (share 0.0, readable 0.0) |
| 4 | lampmid3_wood_clutter_01 | #1 orange | occluded | 1.32 / 1.17 | 0.05 / 0.06 | 69 | 1.146 (share 1.0, readable 1.0) |
| 4 | lampmid6_ottoman_clutter_01 | #1 blue | occluded | 2.09 / 1.48 | 0.10 / 0.10 | 42 | 0.888 (share 0.568, readable 0.622) |
| 4 | lampmid6_wood_core_01 | #0 orange | truncated | 1.76 / 1.73 | 0.05 / 0.07 | 69 | 1.101 (share 0.753, readable 0.903) |
| 4 | lampwarm6_ottoman_touch_01 | #0 blue |  | 1.99 / 1.74 | 0.12 / 0.14 | 20 | 0.981 (share 0.673, readable 0.673) |
| 4 | lampwarm6_wood_core_01 | #0 orange | truncated | 1.53 / 1.51 | 0.06 / 0.07 | 68 | 0.898 (share 0.684, readable 0.989) |
| 4 | overheaddim_palewood_edge_01 | #0 blue | truncated | 3.00 / 2.44 | 0.15 / 0.18 | 14 | 0.504 (share 0.286, readable 0.714) |
| 4 | overheaddim_palewood_occl_02 | #0 orange | occluded | 2.16 / 2.56 | 0.10 / 0.13 | 73 | 0.675 (share 0.515, readable 0.515) |
| 2 | lampmid3_ottoman_clutter_01 | #2 orange |  | 1.58 / 1.19 | 0.16 / 0.18 | 23 | 0.665 (share 0.6, readable 0.615) |
| 2 | lampmid3_ottoman_core_01 | #0 blue |  | 1.78 / 1.56 | 0.20 / 0.21 | 15 | 0.025 (share 0.0, readable 0.878) |
| 2 | lampmid3_ottoman_core_01 | #2 blue |  | 1.53 / 1.27 | 0.20 / 0.22 | 12 | 0.0 (share 0.0, readable 0.065) |
| 2 | lampmid3_ottoman_touch_01 | #0 blue |  | 1.37 / 1.30 | 0.22 / 0.25 | 9 | 0.0 (share 0.0, readable 0.17) |
| 2 | lampmid3_ottoman_touch_01 | #1 blue |  | 1.32 / 1.32 | 0.22 / 0.25 | 10 | 0.0 (share 0.0, readable 0.0) |
| 2 | lampmid3_wood_clutter_01 | #1 orange | occluded | 1.35 / 1.21 | 0.05 / 0.06 | 69 | 1.146 (share 1.0, readable 1.0) |
| 2 | lampmid6_ottoman_clutter_01 | #1 blue | occluded | 1.99 / 1.74 | 0.15 / 0.17 | 18 | 0.888 (share 0.568, readable 0.622) |
| 2 | lampmid6_wood_core_01 | #0 orange | truncated | 1.81 / 1.78 | 0.06 / 0.07 | 69 | 1.101 (share 0.753, readable 0.903) |
| 2 | lampwarm6_ottoman_touch_01 | #0 blue |  | 2.09 / 1.83 | 0.13 / 0.15 | 20 | 0.981 (share 0.673, readable 0.673) |
| 2 | lampwarm6_wood_core_01 | #0 orange | truncated | 1.56 / 1.56 | 0.06 / 0.07 | 68 | 0.898 (share 0.684, readable 0.989) |
| 2 | overheaddim_palewood_edge_01 | #0 blue | truncated | 3.15 / 2.59 | 0.17 / 0.21 | 14 | 0.504 (share 0.286, readable 0.714) |
| 2 | overheaddim_palewood_occl_02 | #0 orange | occluded | 2.27 / 2.69 | 0.11 / 0.15 | 73 | 0.675 (share 0.515, readable 0.515) |
| 1 | lampmid3_ottoman_clutter_01 | #2 orange |  | 1.64 / 1.25 | 0.17 / 0.19 | 23 | 0.665 (share 0.6, readable 0.615) |
| 1 | lampmid3_ottoman_core_01 | #0 blue |  | 1.85 / 1.63 | 0.22 / 0.23 | 15 | 0.025 (share 0.0, readable 0.878) |
| 1 | lampmid3_ottoman_core_01 | #2 blue |  | 1.59 / 1.33 | 0.21 / 0.24 | 12 | 0.0 (share 0.0, readable 0.065) |
| 1 | lampmid3_ottoman_touch_01 | #0 blue |  | 1.36 / 1.29 | 0.22 / 0.26 | 10 | 0.0 (share 0.0, readable 0.17) |
| 1 | lampmid3_ottoman_touch_01 | #1 blue |  | 1.35 / 1.34 | 0.23 / 0.27 | 10 | 0.0 (share 0.0, readable 0.0) |
| 1 | lampmid3_wood_clutter_01 | #1 orange | occluded | 1.37 / 1.22 | 0.05 / 0.06 | 69 | 1.146 (share 1.0, readable 1.0) |
| 1 | lampmid6_ottoman_clutter_01 | #1 blue | occluded | 2.04 / 1.80 | 0.16 / 0.18 | 18 | 0.888 (share 0.568, readable 0.622) |
| 1 | lampmid6_wood_core_01 | #0 orange | truncated | 1.83 / 1.82 | 0.06 / 0.08 | 69 | 1.101 (share 0.753, readable 0.903) |
| 1 | lampwarm6_ottoman_touch_01 | #0 blue |  | 2.14 / 1.87 | 0.14 / 0.16 | 20 | 0.981 (share 0.673, readable 0.673) |
| 1 | lampwarm6_wood_core_01 | #0 orange | truncated | 1.58 / 1.59 | 0.06 / 0.08 | 68 | 0.898 (share 0.684, readable 0.989) |
| 1 | overheaddim_palewood_edge_01 | #0 blue | truncated | 3.23 / 2.68 | 0.19 / 0.23 | 14 | 0.504 (share 0.286, readable 0.714) |
| 1 | overheaddim_palewood_occl_02 | #0 orange | occluded | 2.33 / 2.77 | 0.12 / 0.16 | 73 | 0.675 (share 0.515, readable 0.515) |
| 0 | lampmid3_ottoman_clutter_01 | #2 orange |  | 1.71 / 1.31 | 0.18 / 0.21 | 23 | 0.665 (share 0.6, readable 0.615) |
| 0 | lampmid3_ottoman_core_01 | #0 blue |  | 1.94 / 1.71 | 0.24 / 0.25 | 15 | 0.025 (share 0.0, readable 0.878) |
| 0 | lampmid3_ottoman_core_01 | #1 orange |  | 1.61 / 1.20 | 0.18 / 0.20 | 20 | 0.142 (share 0.108, readable 0.484) |
| 0 | lampmid3_ottoman_core_01 | #2 blue |  | 1.66 / 1.39 | 0.23 / 0.26 | 12 | 0.0 (share 0.0, readable 0.065) |
| 0 | lampmid3_wood_clutter_01 | #1 orange | occluded | 1.38 / 1.24 | 0.06 / 0.07 | 69 | 1.146 (share 1.0, readable 1.0) |
| 0 | lampmid6_bathtile_occl_02 | #0 orange | occluded | 1.15 / 1.24 | 0.09 / 0.08 | 84 | 1.016 (share 0.667, readable 1.0) |
| 0 | lampmid6_ottoman_clutter_01 | #1 blue | occluded | 2.09 / 1.86 | 0.17 / 0.19 | 18 | 0.888 (share 0.568, readable 0.622) |
| 0 | lampmid6_wood_core_01 | #0 orange | truncated | 1.86 / 1.85 | 0.06 / 0.08 | 69 | 1.101 (share 0.753, readable 0.903) |
| 0 | lampwarm6_ottoman_touch_01 | #0 blue |  | 2.19 / 1.93 | 0.15 / 0.17 | 20 | 0.981 (share 0.673, readable 0.673) |
| 0 | lampwarm6_wood_core_01 | #0 orange | truncated | 1.60 / 1.62 | 0.06 / 0.08 | 68 | 0.898 (share 0.684, readable 0.989) |
| 0 | overheaddim_palewood_edge_01 | #0 blue | truncated | 3.31 / 2.78 | 0.20 / 0.25 | 14 | 0.504 (share 0.286, readable 0.714) |
| 0 | overheaddim_palewood_occl_02 | #0 orange | occluded | 2.39 / 2.85 | 0.12 / 0.17 | 73 | 0.675 (share 0.515, readable 0.515) |

## 6. The noise of a side: the formula against re-shot copies

58 frames (every 4th), 10 copies each re-shot with the camera-matched noise. Per point (a labelled barrel's stripe, or a fixed grid point) and side: the spread seen over the copies divided by the spread the formula gives on the clean photo. 1 = the formula is right; over 1 = it says too little noise.

| scene class | darkest band | points x sides | offset 8: median (10th to 90th pct) | offset 2 | offset 0 | spread of a side at offset 8, median | at offset 0 |
|---|---|---|---|---|---|---|---|
| bright | under 25 | 76 | 0.92 (0.69 to 1.20) | 0.92 (0.66 to 1.22) | 0.92 (0.64 to 1.23) | 0.065 | 0.101 |
| bright | 25 to 50 | 40 | 0.85 (0.68 to 1.15) | 0.85 (0.71 to 1.14) | 0.85 (0.70 to 1.14) | 0.044 | 0.054 |
| bright | 50 to 100 | 108 | 0.93 (0.66 to 1.30) | 0.95 (0.67 to 1.30) | 0.94 (0.67 to 1.31) | 0.034 | 0.039 |
| bright | 100 and up | 808 | 0.95 (0.68 to 1.27) | 0.95 (0.67 to 1.28) | 0.95 (0.68 to 1.27) | 0.005 | 0.006 |
| dim | under 25 | 126 | 0.91 (0.65 to 1.22) | 0.91 (0.66 to 1.24) | 0.91 (0.66 to 1.26) | 0.098 | 0.142 |
| dim | 25 to 50 | 196 | 0.96 (0.69 to 1.34) | 0.96 (0.69 to 1.36) | 0.95 (0.69 to 1.37) | 0.059 | 0.073 |
| dim | 50 to 100 | 286 | 1.00 (0.64 to 1.32) | 1.00 (0.64 to 1.33) | 0.99 (0.64 to 1.33) | 0.058 | 0.070 |
| dim | 100 and up | 892 | 0.97 (0.66 to 1.26) | 0.97 (0.66 to 1.26) | 0.97 (0.66 to 1.26) | 0.033 | 0.037 |

