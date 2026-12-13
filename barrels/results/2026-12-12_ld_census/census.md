# L-d census: for every miss, was the barrel painted? (2026-12-12)

Made by `experiments/2026-12-12_ld_census/tables.py` from `misses.json`. Plan and definitions: `PREREG.md` (committed before the first run).
Train frames only, the clean photo, the clean judge's boxes. **In scope:** every condition but brightness 1.

- **A, a color problem:** no step painted it (under a quarter of its body, or of its stripe, in every mask a pass of stages 1 to 10 read).
- **B, logic, never proposed:** painted, and no pass made a box of its color on it.
- **C, logic, proposed then dropped:** a pass made a box of its color on it, and a rule removed it.
- **D, a box is there but does not count:** its own box is loose, or a box of the other color or a neighbour's sits on it.

A cell reads `placements (barrels per frame)`: each physical barrel once, weighted by the share of the row's frames in which it has that class.
The last two columns recount A and B with the loose (0.10) and the strict (0.50) threshold; C and D do not move.

## Checks

| version | found, this run | stored | frames | traced boxes differ on | misses (per frame) | classes add up to 219 minus found |
|---|---:|---:|---:|---:|---:|---|
| today | 168.08 | 168.08 | 261 | 0 | 175 | 50.92 = 219 - 168.08 |
| C1s | 184.81 | 184.81 | 261 | 0 | 135 | 34.19 = 219 - 184.81 |
| N10S1 | 189.17 | 189.17 | 261 | 0 | 124 | 29.83 = 219 - 189.17 |

C1 was not run again: on one clean photo C1s is C1 (the still camera needs more than one frame). The stored clean boxes of the two (`results/versions/C1/boxes.json`, `C1s/boxes.json`, from `check.py`) are the same on 261 of 261 frames, so C1's tables are C1s's.

## today

In scope: 219 placements, 172.47 found, 46.53 not found. **Color (A) 37.67. Logic (B + C) 1.67: never proposed 0.25, dropped 1.42. A box that does not count (D) 7.20.**

### By place

| place | placements | found | A color | B never proposed | C proposed, dropped | D box not counted | not found | A / B, loose 0.10 | A / B, strict 0.50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| home, white table | 29 | 28.00 | 0 | 0 | 1.00 (1) | 0 | 1.00 (1) | 0.00 / 0.00 | 0.00 / 0.00 |
| campus study room | 35 | 35.00 | 0 | 0 | 0 | 0 | 0 | 0.00 / 0.00 | 0.00 / 0.00 |
| ABP white table | 32 | 27.00 | 4.00 (4) | 0 | 0 | 1.00 (1) | 5.00 (5) | 1.00 / 3.00 | 4.00 / 0.00 |
| ABP gray table | 16 | 15.00 | 0 | 0 | 0 | 1.00 (1) | 1.00 (1) | 0.00 / 0.00 | 0.00 / 0.00 |
| pale wood (UC) | 15 | 13.00 | 2.00 (2) | 0 | 0 | 0 | 2.00 (2) | 0.00 / 2.00 | 2.00 / 0.00 |
| glass table | 15 | 14.80 | 0 | 0 | 0 | 0.20 (1) | 0.20 (1) | 0.00 / 0.00 | 0.00 / 0.00 |
| bathroom tile | 15 | 13.50 | 1.50 (6) | 0 | 0 | 0 | 1.50 (6) | 1.50 / 0.00 | 1.50 / 0.00 |
| ottoman | 15 | 8.00 | 6.00 (24) | 0.25 (1) | 0.25 (1) | 0.50 (2) | 7.00 (28) | 5.25 / 1.00 | 6.00 / 0.25 |
| wood desk | 21 | 13.17 | 5.17 (31) | 0 | 0.17 (1) | 2.50 (15) | 7.83 (47) | 4.00 / 1.17 | 5.17 / 0.00 |
| black table | 26 | 5.00 | 19.00 (19) | 0 | 0 | 2.00 (2) | 21.00 (21) | 18.00 / 1.00 | 19.00 / 0.00 |
| **all, in scope** | **219** | **172.47** | **37.67 (86)** | **0.25 (1)** | **1.42 (3)** | **7.20 (22)** | **46.53 (112)** | **29.75 / 8.17** | **37.67 / 0.25** |
| wood desk at brightness 1 (out of scope) | 21 | 0.00 | 20.00 (60) | 1.00 (3) | 0 | 0 | 21.00 (63) | 20.00 / 1.00 | 20.00 / 1.00 |
| every train frame (the judge's 219) | 219 | 168.08 | 42.61 (146) | 0.58 (4) | 1.36 (3) | 6.37 (22) | 50.92 (175) | 35.08 / 8.11 | 42.61 / 0.58 |

### By light

A placement shot under several lights counts once in each light's row, so the rows do not add up to the total.

| light | placements | found | A color | B never proposed | C proposed, dropped | D box not counted | not found | A / B, loose 0.10 | A / B, strict 0.50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| window | 102 | 74.00 | 23.00 (23) | 0 | 1.00 (1) | 4.00 (4) | 28.00 (28) | 19.00 / 4.00 | 23.00 / 0.00 |
| overhead | 50 | 48.00 | 2.00 (2) | 0 | 0 | 0 | 2.00 (2) | 0.00 / 2.00 | 2.00 / 0.00 |
| window + ceiling | 16 | 15.00 | 0 | 0 | 0 | 1.00 (1) | 1.00 (1) | 0.00 / 0.00 | 0.00 / 0.00 |
| lamp 6 | 66 | 52.33 | 8.33 (25) | 0.33 (1) | 0.33 (1) | 4.67 (14) | 13.67 (41) | 7.00 / 1.67 | 8.33 / 0.33 |
| lamp 3 | 66 | 42.00 | 22.00 (36) | 0 | 0.33 (1) | 1.67 (3) | 24.00 (40) | 20.00 / 2.00 | 22.00 / 0.00 |
| **all, in scope** | **219** | **172.47** | **37.67 (86)** | **0.25 (1)** | **1.42 (3)** | **7.20 (22)** | **46.53 (112)** | **29.75 / 8.17** | **37.67 / 0.25** |
| lamp 1 (out of scope) | 21 | 0.00 | 20.00 (60) | 1.00 (3) | 0 | 0 | 21.00 (63) | 20.00 / 1.00 | 20.00 / 1.00 |

The glass table's lamp sets (a lamp with some window light) are in the lamp rows.

### Inside B: the stage that refused (the reason log of the pass that saw the barrel painted best)

| stage/why | placements | per frame | where (per frame) |
|---|---:|---:|---|
| barrel/kept | 0.25 | 1 | ottoman 1 |

B by the step that first painted the barrel:

| first painted by | placements | per frame | where (per frame) |
|---|---:|---:|---|
| fixed | 0.25 | 1 | ottoman 1 |

### Inside C: the rule that dropped the box

| rule | placements | per frame | where (per frame) |
|---|---:|---:|---|
| inside the pass: verify, front (box made on the mask of: fixed; it would be loose) | 1.00 | 1 | home, white table 1 |
| add-only: already there, on a box of its own color (box made on the mask of: contrast; it would count) | 0.25 | 1 | ottoman 1 |
| add-only: already there, on a box of the other color (box made on the mask of: contrast; it would count) | 0.17 | 1 | wood desk 1 |

### Inside D: the box that does not count

| kind | placements | per frame | where (per frame) |
|---|---:|---:|---|
| loose box: bottom edge, drawn by contrast | 3.17 | 9 | wood desk 7, ABP white table 1, black table 1 |
| loose box: bottom edge, drawn by det2 | 2.70 | 5 | ottoman 2, ABP gray table 1, black table 1, glass table 1 |
| wrong color, drawn by det2 | 0.50 | 3 | wood desk 3 |
| loose box: overlap and bottom edge, drawn by contrast | 0.17 | 1 | wood desk 1 |
| loose box: overlap and bottom edge, drawn by det2 | 0.17 | 1 | wood desk 1 |
| loose box: overlap, drawn by det2 | 0.17 | 1 | wood desk 1 |
| two barrels in one box, drawn by det2 | 0.17 | 1 | wood desk 1 |
| wrong color, drawn by det1 | 0.17 | 1 | wood desk 1 |

### Inside A: which color is missing, and what stage 11 said there

| missing | placements | per frame | where (per frame) |
|---|---:|---:|---|
| body and stripe not painted | 16.50 | 25 | black table 12, ottoman 8, wood desk 3, ABP white table 2 |
| body not painted | 12.92 | 41 | wood desk 22, ottoman 10, black table 4, bathroom tile 3, pale wood (UC) 2 |
| stripe not painted | 8.25 | 20 | wood desk 6, ottoman 6, bathroom tile 3, black table 3, ABP white table 2 |

| stage 11 at the barrel | placements | per frame | where (per frame) |
|---|---:|---:|---|
| too weak | 18.50 | 39 | wood desk 12, black table 12, ottoman 8, bathroom tile 6, pale wood (UC) 1 |
| no candidate | 13.42 | 33 | ottoman 15, wood desk 10, black table 4, ABP white table 3, pale wood (UC) 1 |
| refused: found_already | 2.25 | 3 | ottoman 1, ABP white table 1, black table 1 |
| refused: orange_min | 2.00 | 2 | black table 2 |
| refused: extent_top (as the other color) | 1.00 | 6 | wood desk 6 |
| refused: extent_bottom | 0.33 | 2 | wood desk 2 |
| refused: extent_top | 0.17 | 1 | wood desk 1 |

### A miss with two causes (per frame, in scope)

| class | second answer | per frame |
|---|---|---:|
| A | - | 82 |
| A | under a neighbour's box | 4 |
| B | - | 1 |
| C | - | 2 |
| C | not painted | 1 |
| D | - | 14 |
| D | not painted | 8 |

### By kind of scene (per frame, in scope)

| scene | A | B | C | D |
|---|---:|---:|---:|---:|
| occl | 23 | 0 | 1 | 7 |
| clutter | 15 | 0 | 0 | 3 |
| touch | 6 | 1 | 1 | 5 |
| core | 11 | 0 | 0 | 1 |
| held | 8 | 0 | 0 | 0 |
| cluster | 5 | 0 | 1 | 2 |
| edge | 6 | 0 | 0 | 1 |
| close | 5 | 0 | 0 | 1 |
| occlx | 4 | 0 | 0 | 1 |
| far | 3 | 0 | 0 | 1 |

## C1s

In scope: 219 placements, 190.08 found, 28.92 not found. **Color (A) 19.83. Logic (B + C) 4.50: never proposed 1.50, dropped 3.00. A box that does not count (D) 4.58.**

### By place

| place | placements | found | A color | B never proposed | C proposed, dropped | D box not counted | not found | A / B, loose 0.10 | A / B, strict 0.50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| home, white table | 29 | 28.00 | 0 | 0 | 1.00 (1) | 0 | 1.00 (1) | 0.00 / 0.00 | 0.00 / 0.00 |
| campus study room | 35 | 35.00 | 0 | 0 | 0 | 0 | 0 | 0.00 / 0.00 | 0.00 / 0.00 |
| ABP white table | 32 | 27.00 | 4.00 (4) | 0 | 0 | 1.00 (1) | 5.00 (5) | 1.00 / 3.00 | 4.00 / 0.00 |
| ABP gray table | 16 | 15.00 | 0 | 0 | 0 | 1.00 (1) | 1.00 (1) | 0.00 / 0.00 | 0.00 / 0.00 |
| pale wood (UC) | 15 | 13.00 | 1.00 (1) | 1.00 (1) | 0 | 0 | 2.00 (2) | 0.00 / 2.00 | 2.00 / 0.00 |
| glass table | 15 | 15.00 | 0 | 0 | 0 | 0 | 0 | 0.00 / 0.00 | 0.00 / 0.00 |
| bathroom tile | 15 | 14.25 | 0.75 (3) | 0 | 0 | 0 | 0.75 (3) | 0.75 / 0.00 | 0.75 / 0.00 |
| ottoman | 15 | 10.00 | 4.25 (17) | 0.50 (2) | 0 | 0.25 (1) | 5.00 (20) | 4.25 / 0.50 | 4.75 / 0.00 |
| wood desk | 21 | 15.83 | 2.83 (17) | 0 | 1.00 (6) | 1.33 (8) | 5.17 (31) | 2.00 / 0.83 | 2.83 / 0.00 |
| black table | 26 | 17.00 | 7.00 (7) | 0 | 1.00 (1) | 1.00 (1) | 9.00 (9) | 7.00 / 0.00 | 7.00 / 0.00 |
| **all, in scope** | **219** | **190.08** | **19.83 (49)** | **1.50 (3)** | **3.00 (8)** | **4.58 (12)** | **28.92 (72)** | **15.00 / 6.33** | **21.33 / 0.00** |
| wood desk at brightness 1 (out of scope) | 21 | 0.00 | 20.00 (60) | 1.00 (3) | 0 | 0 | 21.00 (63) | 20.00 / 1.00 | 20.00 / 1.00 |
| every train frame (the judge's 219) | 219 | 184.81 | 25.56 (109) | 1.83 (6) | 2.67 (8) | 4.14 (12) | 34.19 (135) | 21.00 / 6.39 | 27.06 / 0.33 |

### By light

A placement shot under several lights counts once in each light's row, so the rows do not add up to the total.

| light | placements | found | A color | B never proposed | C proposed, dropped | D box not counted | not found | A / B, loose 0.10 | A / B, strict 0.50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| window | 102 | 87.00 | 11.00 (11) | 0 | 2.00 (2) | 2.00 (2) | 15.00 (15) | 8.00 / 3.00 | 11.00 / 0.00 |
| overhead | 50 | 48.00 | 1.00 (1) | 1.00 (1) | 0 | 0 | 2.00 (2) | 0.00 / 2.00 | 2.00 / 0.00 |
| window + ceiling | 16 | 15.00 | 0 | 0 | 0 | 1.00 (1) | 1.00 (1) | 0.00 / 0.00 | 0.00 / 0.00 |
| lamp 6 | 66 | 57.33 | 4.67 (14) | 0.33 (1) | 1.67 (5) | 2.00 (6) | 8.67 (26) | 4.33 / 0.67 | 5.00 / 0.00 |
| lamp 3 | 66 | 46.67 | 16.33 (23) | 1.00 (1) | 0.33 (1) | 1.67 (3) | 19.33 (28) | 15.00 / 2.33 | 17.33 / 0.00 |
| **all, in scope** | **219** | **190.08** | **19.83 (49)** | **1.50 (3)** | **3.00 (8)** | **4.58 (12)** | **28.92 (72)** | **15.00 / 6.33** | **21.33 / 0.00** |
| lamp 1 (out of scope) | 21 | 0.00 | 20.00 (60) | 1.00 (3) | 0 | 0 | 21.00 (63) | 20.00 / 1.00 | 20.00 / 1.00 |

The glass table's lamp sets (a lamp with some window light) are in the lamp rows.

### Inside B: the stage that refused (the reason log of the pass that saw the barrel painted best)

| stage/why | placements | per frame | where (per frame) |
|---|---:|---:|---|
| barrel/slice_not_full | 1.00 | 1 | pale wood (UC) 1 |
| stripe/area | 0.25 | 1 | ottoman 1 |
| stripe/height | 0.25 | 1 | ottoman 1 |

B by the step that first painted the barrel:

| first painted by | placements | per frame | where (per frame) |
|---|---:|---:|---|
| stage12 | 1.50 | 3 | ottoman 2, pale wood (UC) 1 |

### Inside C: the rule that dropped the box

| rule | placements | per frame | where (per frame) |
|---|---:|---:|---|
| add-only: already there, on a box of the other color (box made on the mask of: stage12; it would count) | 1.33 | 3 | wood desk 2, black table 1 |
| inside the pass: verify, front (box made on the mask of: fixed; it would be loose) | 1.00 | 1 | home, white table 1 |
| inside the pass: verify, readings (box made on the mask of: edge; it would be loose) | 0.33 | 2 | wood desk 2 |
| add-only: already there, on a box of the other color (box made on the mask of: contrast; it would count) | 0.17 | 1 | wood desk 1 |
| stage 12 guard: extent_top (box made on the mask of: stage12; it would count) | 0.17 | 1 | wood desk 1 |

### Inside D: the box that does not count

| kind | placements | per frame | where (per frame) |
|---|---:|---:|---|
| loose box: bottom edge, drawn by det2 | 2.25 | 3 | ABP gray table 1, ottoman 1, black table 1 |
| loose box: bottom edge, drawn by contrast | 1.33 | 3 | wood desk 2, ABP white table 1 |
| loose box: overlap and bottom edge, drawn by contrast | 0.33 | 2 | wood desk 2 |
| loose box: bottom edge, drawn by contrast_edge | 0.17 | 1 | wood desk 1 |
| loose box: overlap and bottom edge, drawn by det2 | 0.17 | 1 | wood desk 1 |
| wrong color, drawn by det1 | 0.17 | 1 | wood desk 1 |
| wrong color, drawn by det2 | 0.17 | 1 | wood desk 1 |

### Inside A: which color is missing, and what stage 11 said there

| missing | placements | per frame | where (per frame) |
|---|---:|---:|---|
| body and stripe not painted | 10.50 | 15 | black table 7, ottoman 6, ABP white table 2 |
| body not painted | 5.08 | 22 | wood desk 14, ottoman 7, pale wood (UC) 1 |
| stripe not painted | 4.25 | 12 | ottoman 4, bathroom tile 3, wood desk 3, ABP white table 2 |

| stage 11 at the barrel | placements | per frame | where (per frame) |
|---|---:|---:|---|
| no candidate | 10.83 | 28 | ottoman 14, wood desk 8, ABP white table 3, black table 3 |
| too weak | 6.67 | 12 | black table 4, bathroom tile 3, ottoman 3, wood desk 1, pale wood (UC) 1 |
| refused: found_already | 1.00 | 1 | ABP white table 1 |
| refused: extent_top (as the other color) | 1.00 | 6 | wood desk 6 |
| refused: extent_bottom | 0.33 | 2 | wood desk 2 |

### A miss with two causes (per frame, in scope)

| class | second answer | per frame |
|---|---|---:|
| A | - | 47 |
| A | under a neighbour's box | 2 |
| B | - | 3 |
| C | - | 4 |
| C | D | 2 |
| C | not painted | 2 |
| D | - | 8 |
| D | not painted | 4 |

### By kind of scene (per frame, in scope)

| scene | A | B | C | D |
|---|---:|---:|---:|---:|
| occl | 17 | 0 | 3 | 5 |
| clutter | 6 | 2 | 1 | 2 |
| core | 4 | 0 | 2 | 2 |
| held | 6 | 0 | 0 | 0 |
| cluster | 3 | 0 | 2 | 0 |
| occlx | 4 | 0 | 0 | 1 |
| edge | 2 | 1 | 0 | 1 |
| close | 3 | 0 | 0 | 1 |
| touch | 4 | 0 | 0 | 0 |

## N10S1

In scope: 219 placements, 194.83 found, 24.17 not found. **Color (A) 12.83. Logic (B + C) 6.00: never proposed 2.42, dropped 3.58. A box that does not count (D) 5.33.**

### By place

| place | placements | found | A color | B never proposed | C proposed, dropped | D box not counted | not found | A / B, loose 0.10 | A / B, strict 0.50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| home, white table | 29 | 28.00 | 0 | 0 | 1.00 (1) | 0 | 1.00 (1) | 0.00 / 0.00 | 0.00 / 0.00 |
| campus study room | 35 | 35.00 | 0 | 0 | 0 | 0 | 0 | 0.00 / 0.00 | 0.00 / 0.00 |
| ABP white table | 32 | 27.00 | 4.00 (4) | 0 | 0 | 1.00 (1) | 5.00 (5) | 1.00 / 3.00 | 4.00 / 0.00 |
| ABP gray table | 16 | 15.00 | 0 | 0 | 0 | 1.00 (1) | 1.00 (1) | 0.00 / 0.00 | 0.00 / 0.00 |
| pale wood (UC) | 15 | 13.00 | 1.00 (1) | 1.00 (1) | 0 | 0 | 2.00 (2) | 0.00 / 2.00 | 2.00 / 0.00 |
| glass table | 15 | 15.00 | 0 | 0 | 0 | 0 | 0 | 0.00 / 0.00 | 0.00 / 0.00 |
| bathroom tile | 15 | 14.25 | 0.50 (2) | 0 | 0 | 0.25 (1) | 0.75 (3) | 0.25 / 0.25 | 0.50 / 0.00 |
| ottoman | 15 | 9.25 | 5.00 (20) | 0.25 (1) | 0.25 (1) | 0.25 (1) | 5.75 (23) | 4.25 / 1.00 | 5.25 / 0.00 |
| wood desk | 21 | 17.33 | 1.33 (8) | 1.17 (7) | 0.33 (2) | 0.83 (5) | 3.67 (22) | 0.33 / 2.17 | 2.33 / 0.17 |
| black table | 26 | 21.00 | 1.00 (1) | 0 | 2.00 (2) | 2.00 (2) | 5.00 (5) | 0.00 / 1.00 | 1.00 / 0.00 |
| **all, in scope** | **219** | **194.83** | **12.83 (36)** | **2.42 (9)** | **3.58 (6)** | **5.33 (11)** | **24.17 (62)** | **5.83 / 9.42** | **15.08 / 0.17** |
| wood desk at brightness 1 (out of scope) | 21 | 0.33 | 19.67 (59) | 1.00 (3) | 0 | 0 | 20.67 (62) | 19.67 / 1.00 | 19.67 / 1.00 |
| every train frame (the judge's 219) | 219 | 189.17 | 18.94 (95) | 2.36 (12) | 3.47 (6) | 5.06 (11) | 29.83 (124) | 12.28 / 9.03 | 20.86 / 0.44 |

### By light

A placement shot under several lights counts once in each light's row, so the rows do not add up to the total.

| light | placements | found | A color | B never proposed | C proposed, dropped | D box not counted | not found | A / B, loose 0.10 | A / B, strict 0.50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| window | 102 | 91.00 | 5.00 (5) | 0 | 3.00 (3) | 3.00 (3) | 11.00 (11) | 1.00 / 4.00 | 5.00 / 0.00 |
| overhead | 50 | 48.00 | 1.00 (1) | 1.00 (1) | 0 | 0 | 2.00 (2) | 0.00 / 2.00 | 2.00 / 0.00 |
| window + ceiling | 16 | 15.00 | 0 | 0 | 0 | 1.00 (1) | 1.00 (1) | 0.00 / 0.00 | 0.00 / 0.00 |
| lamp 6 | 66 | 60.00 | 3.33 (10) | 0.67 (2) | 1.00 (3) | 1.00 (3) | 6.00 (18) | 2.00 / 2.00 | 3.67 / 0.33 |
| lamp 3 | 66 | 45.33 | 15.33 (20) | 2.67 (6) | 0 | 2.67 (4) | 20.67 (30) | 12.67 / 5.33 | 18.00 / 0.00 |
| **all, in scope** | **219** | **194.83** | **12.83 (36)** | **2.42 (9)** | **3.58 (6)** | **5.33 (11)** | **24.17 (62)** | **5.83 / 9.42** | **15.08 / 0.17** |
| lamp 1 (out of scope) | 21 | 0.33 | 19.67 (59) | 1.00 (3) | 0 | 0 | 20.67 (62) | 19.67 / 1.00 | 19.67 / 1.00 |

The glass table's lamp sets (a lamp with some window light) are in the lamp rows.

### Inside B: the stage that refused (the reason log of the pass that saw the barrel painted best)

| stage/why | placements | per frame | where (per frame) |
|---|---:|---:|---|
| barrel/slice_not_full | 1.33 | 3 | wood desk 2, pale wood (UC) 1 |
| stripe/area | 0.33 | 2 | wood desk 2 |
| cap/kept, a box of the other color | 0.25 | 1 | ottoman 1 |
| barrel/kept, a box of the other color | 0.17 | 1 | wood desk 1 |
| barrel/side_unexplained | 0.17 | 1 | wood desk 1 |
| stripe/height | 0.17 | 1 | wood desk 1 |

B by the step that first painted the barrel:

| first painted by | placements | per frame | where (per frame) |
|---|---:|---:|---|
| corrected | 1.67 | 5 | wood desk 4, pale wood (UC) 1 |
| stage12 | 0.58 | 3 | wood desk 2, ottoman 1 |
| fixed | 0.17 | 1 | wood desk 1 |

### Inside C: the rule that dropped the box

| rule | placements | per frame | where (per frame) |
|---|---:|---:|---|
| add-only: already there, on a box of the other color (box made on the mask of: stage12; it would count) | 1.00 | 1 | black table 1 |
| inside the pass: verify, front (box made on the mask of: sized; it would be loose) | 1.00 | 1 | home, white table 1 |
| inside the pass: verify, readings (box made on the mask of: stage12; it would be loose) | 1.00 | 1 | black table 1 |
| inside the pass: verify, readings (box made on the mask of: edge; it would be loose) | 0.33 | 2 | wood desk 2 |
| add-only: already there, on a box of its own color (box made on the mask of: contrast; it would be loose) | 0.25 | 1 | ottoman 1 |

### Inside D: the box that does not count

| kind | placements | per frame | where (per frame) |
|---|---:|---:|---|
| loose box: bottom edge, drawn by det2 | 2.83 | 6 | wood desk 2, ABP gray table 1, bathroom tile 1, ottoman 1, black table 1 |
| loose box: bottom edge, drawn by contrast | 1.00 | 1 | ABP white table 1 |
| loose box: bottom edge, drawn by stage12 | 1.00 | 1 | black table 1 |
| loose box: bottom edge, drawn by contrast_edge | 0.17 | 1 | wood desk 1 |
| loose box: overlap and bottom edge, drawn by det3 | 0.17 | 1 | wood desk 1 |
| wrong color, drawn by det2 | 0.17 | 1 | wood desk 1 |

### Inside A: which color is missing, and what stage 11 said there

| missing | placements | per frame | where (per frame) |
|---|---:|---:|---|
| body not painted | 7.08 | 18 | ottoman 9, wood desk 5, ABP white table 2, pale wood (UC) 1, black table 1 |
| stripe not painted | 4.17 | 11 | ottoman 6, bathroom tile 2, ABP white table 2, wood desk 1 |
| body and stripe not painted | 1.58 | 7 | ottoman 5, wood desk 2 |

| stage 11 at the barrel | placements | per frame | where (per frame) |
|---|---:|---:|---|
| no candidate | 8.00 | 21 | ottoman 14, wood desk 3, ABP white table 3, black table 1 |
| too weak | 3.50 | 12 | ottoman 6, wood desk 3, bathroom tile 2, pale wood (UC) 1 |
| refused: found_already | 1.00 | 1 | ABP white table 1 |
| refused: extent_bottom | 0.17 | 1 | wood desk 1 |
| refused: extent_top (as the other color) | 0.17 | 1 | wood desk 1 |

### A miss with two causes (per frame, in scope)

| class | second answer | per frame |
|---|---|---:|
| A | - | 31 |
| A | under a neighbour's box | 5 |
| B | - | 8 |
| B | under a neighbour's box | 1 |
| C | - | 5 |
| C | not painted | 1 |
| D | - | 6 |
| D | not painted | 5 |

### By kind of scene (per frame, in scope)

| scene | A | B | C | D |
|---|---:|---:|---:|---:|
| occl | 12 | 4 | 1 | 4 |
| clutter | 5 | 3 | 0 | 2 |
| core | 4 | 0 | 2 | 3 |
| touch | 5 | 0 | 1 | 0 |
| occlx | 4 | 0 | 0 | 1 |
| edge | 2 | 1 | 0 | 1 |
| close | 3 | 0 | 0 | 0 |
| cluster | 1 | 1 | 1 | 0 |
| held | 0 | 0 | 1 | 0 |

## How the classes move (in scope)

Rows: the barrel's class in the first version. Columns: its class in the second.

### today to C1s

| in today \ in C1s | found | A | B | C | D | all |
|---|---:|---:|---:|---:|---:|---:|
| found | 171.47 (361) | 0 | 0 | 0 | 1.00 (1) | 172.47 (362) |
| A color | 14.50 (28) | 19.83 (49) | 1.50 (3) | 1.50 (4) | 0.33 (2) | 37.67 (86) |
| B never proposed | 0.25 (1) | 0 | 0 | 0 | 0 | 0.25 (1) |
| C proposed, dropped | 0.25 (1) | 0 | 0 | 1.17 (2) | 0 | 1.42 (3) |
| D box not counted | 3.62 (11) | 0 | 0 | 0.33 (2) | 3.25 (9) | 7.20 (22) |
| **all** | **190.08 (402)** | **19.83 (49)** | **1.50 (3)** | **3.00 (8)** | **4.58 (12)** | |

Fixed by C1s (a miss of today, found by C1s), by place and by its class in today: black table A 11.00 (11); wood desk A 1.50 (9); ottoman A 1.25 (5); wood desk D 1.17 (7); ABP gray table D 1.00 (1); black table D 1.00 (1); bathroom tile A 0.75 (3); ottoman C 0.25 (1); ottoman D 0.25 (1); ottoman B 0.25 (1); glass table D 0.20 (1).

New misses of C1s (found by today), by place and by their class in C1s: ABP gray table D 1.00 (1).

### C1s to N10S1

| in C1s \ in N10S1 | found | A | B | C | D | all |
|---|---:|---:|---:|---:|---:|---:|
| found | 186.00 (386) | 1.75 (8) | 0.67 (4) | 1.25 (2) | 0.42 (2) | 190.08 (402) |
| A color | 6.33 (17) | 10.75 (26) | 0.33 (2) | 0 | 2.42 (4) | 19.83 (49) |
| B never proposed | 0.25 (1) | 0 | 1.25 (2) | 0 | 0 | 1.50 (3) |
| C proposed, dropped | 0.67 (4) | 0 | 0 | 2.33 (4) | 0 | 3.00 (8) |
| D box not counted | 1.58 (4) | 0.33 (2) | 0.17 (1) | 0 | 2.50 (5) | 4.58 (12) |
| **all** | **194.83 (412)** | **12.83 (36)** | **2.42 (9)** | **3.58 (6)** | **5.33 (11)** | |

Fixed by N10S1 (a miss of C1s, found by N10S1), by place and by its class in C1s: black table A 4.00 (4); wood desk A 1.83 (11); black table D 1.00 (1); wood desk C 0.67 (4); wood desk D 0.33 (2); ottoman A 0.25 (1); ottoman D 0.25 (1); bathroom tile A 0.25 (1); ottoman B 0.25 (1).

New misses of N10S1 (found by C1s), by place and by their class in N10S1: ottoman A 1.25 (5); black table C 1.00 (1); wood desk B 0.67 (4); wood desk A 0.50 (3); bathroom tile D 0.25 (1); ottoman C 0.25 (1); wood desk D 0.17 (1).

### today to N10S1

| in today \ in N10S1 | found | A | B | C | D | all |
|---|---:|---:|---:|---:|---:|---:|
| found | 170.47 (356) | 0.42 (2) | 0.17 (1) | 0 | 1.42 (3) | 172.47 (362) |
| A color | 18.58 (38) | 12.25 (33) | 1.92 (6) | 2.33 (4) | 2.58 (5) | 37.67 (86) |
| B never proposed | 0 | 0 | 0 | 0.25 (1) | 0 | 0.25 (1) |
| C proposed, dropped | 0.42 (2) | 0 | 0 | 1.00 (1) | 0 | 1.42 (3) |
| D box not counted | 5.37 (16) | 0.17 (1) | 0.33 (2) | 0 | 1.33 (3) | 7.20 (22) |
| **all** | **194.83 (412)** | **12.83 (36)** | **2.42 (9)** | **3.58 (6)** | **5.33 (11)** | |

Fixed by N10S1 (a miss of today, found by N10S1), by place and by its class in today: black table A 14.00 (14); wood desk A 2.83 (17); black table D 2.00 (2); wood desk D 1.67 (10); ABP gray table D 1.00 (1); bathroom tile A 1.00 (4); ottoman A 0.75 (3); ottoman D 0.50 (2); ottoman C 0.25 (1); glass table D 0.20 (1); wood desk C 0.17 (1).

New misses of N10S1 (found by today), by place and by their class in N10S1: ABP gray table D 1.00 (1); bathroom tile D 0.25 (1); ottoman A 0.25 (1); wood desk D 0.17 (1); wood desk A 0.17 (1); wood desk B 0.17 (1).

