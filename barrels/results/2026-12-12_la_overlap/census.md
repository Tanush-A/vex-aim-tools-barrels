# L-a census: what the add-only "already there" tests drop (231 clean train photos, brightness 1 out)

Measuring only. `census.py`; every record in `census.json`. Kinds: **loss** = on a labelled barrel of its color that ends up missed; **duplicate** = on a barrel of its color that has its box anyway; **wrong_color** = on a barrel of the other color only; **nothing** = on no barrel. Earlier box: other / same color as the new box (mixed = it lies on boxes of both colors). Nearer = whose bottom edge is lower in the picture.

- `today`: boxes equal to the stored `results/versions/today/boxes.json` on 231 of 231 frames
- `R1`: boxes equal to the stored `results/versions/R1/boxes.json` on 231 of 231 frames
- `C1s`: boxes equal to the stored `results/versions/C1s/boxes.json` on 231 of 231 frames
- `N10S1`: boxes equal to the stored `results/versions/N10S1/boxes.json` on 231 of 231 frames

## today

Boxes not added: 21 records. Stage 11 candidates left alone (`found_already`): 210 records.

### By call site and color of the earlier box (records)

| site | earlier box | loss | duplicate | wrong_color | nothing |
|---|---|---:|---:|---:|---:|
| found_already | mixed | 0 | 1 | 0 | 0 |
| found_already | other | 3 | 0 | 4 | 0 |
| found_already | same | 3 | 199 | 0 | 0 |
| stage11 | other | 1 | 0 | 0 | 0 |
| stage11 | same | 2 | 17 | 0 | 1 |

### Earlier box of the OTHER color, by who is nearer (records)

| site | nearer | loss | duplicate | wrong_color | nothing |
|---|---|---:|---:|---:|---:|
| found_already | new | 3 | 0 | 0 | 0 |
| found_already | old | 0 | 0 | 4 | 0 |
| stage11 | new | 1 | 0 | 0 | 0 |

### What each candidate rule would let in (each barrel or place once)

| part | rule | loss | duplicate | wrong_color | nothing |
|---|---|---:|---:|---:|---:|
| boxes not added | A | 1 | 0 | 0 | 0 |
| boxes not added | B | 1 | 0 | 0 | 0 |
| boxes not added | C | 1 | 0 | 0 | 0 |
| boxes not added | D | 1 | 0 | 0 | 0 |
| stage 11 candidates | A | 3 | 0 | 4 | 0 |
| stage 11 candidates | B | 1 | 0 | 4 | 0 |
| stage 11 candidates | C | 3 | 0 | 4 | 0 |
| stage 11 candidates | D | 1 | 0 | 4 | 0 |

### Every loss (9 barrels)

| frame | barrel | site(s) | earlier box | nearer | a strict hit? | let in by | the earlier box is |
|---|---|---|---|---|---|---|---|
| 4A8B_lampcool3_wood_occl_04 | blue #1 | stage11 | other | new | yes | ABCD | orange the box of another barrel (0.61, 70.3 mm) |
| 4A8B_lampcool6_ottoman_touch_01 | blue #0 | stage11 | same | old | yes | - | blue the box of another barrel (0.56, 15.6 mm) |
| 4A8B_lampcool6_wood_cluster_01 | blue #2 | found_already | other | new | yes | ABCD | orange a wrong-color box of the SAME barrel (0.88, 40.9 mm) |
| 4A8B_lampcool6_wood_occl_02 | blue #1 | found_already | other | new | yes | AC | orange the box of another barrel (0.83, 22.1 mm) |
| 4A8B_lampcool6_wood_occl_04 | blue #1 | found_already | other | new | yes | AC | orange the box of another barrel (0.95, 23.2 mm) |
| 4A8B_lampcool6_wood_touch_02 | orange #0 | found_already | same | old | yes | - | orange the box of another barrel (0.68, 11.1 mm) |
| 4A8B_lampmid6_ottoman_touch_01 | blue #0 | stage11 | same | level | no | - | blue the box of another barrel (0.71, 9.8 mm) |
| 4A8B_lampwarm6_ottoman_core_01 | orange #1 | found_already | same | old | yes | - | orange nothing (0.36, 42.2 mm) |
| 4A8B_window_black_touch_02 | orange #1 | found_already | same | new | no | - | orange the box of another barrel (0.54, 14.1 mm) |

### Every correct drop with an earlier box of the other color only (4): what a color rule could let in wrongly

| frame | new | kind | site(s) | nearer | let in by | the earlier box is |
|---|---|---|---|---|---|---|
| 4A8B_overheaddim_palewood_clutter_01 | orange (148, 107, 185, 148) | wrong_color | found_already | old | ABCD | blue the box of the SAME barrel (0.65, 64.7 mm) |
| 4A8B_window_abpwhite_occlx_07 | blue (111, 106, 146, 145) | wrong_color | found_already | old | ABCD | orange the box of the SAME barrel (0.69, 74.1 mm) |
| 4A8B_window_light_occl_01 | orange (392, 105, 425, 141) | wrong_color | found_already | old | ABCD | blue the box of the SAME barrel (0.81, 63.5 mm) |
| 4A8B_window_light_occl_02 | blue (405, 105, 438, 141) | wrong_color | found_already | old | ABCD | orange the box of the SAME barrel (0.67, 76.5 mm) |

## R1

Boxes not added: 336 records. Stage 11 candidates left alone (`found_already`): 211 records.

### By call site and color of the earlier box (records)

| site | earlier box | loss | duplicate | wrong_color | nothing |
|---|---|---:|---:|---:|---:|
| edge | same | 0 | 17 | 0 | 0 |
| found_already | mixed | 0 | 1 | 0 | 0 |
| found_already | other | 3 | 0 | 4 | 0 |
| found_already | same | 1 | 202 | 0 | 0 |
| stage11 | other | 1 | 0 | 0 | 0 |
| stage11 | same | 1 | 15 | 0 | 1 |
| stage12 | mixed | 0 | 9 | 1 | 0 |
| stage12 | other | 4 | 0 | 0 | 0 |
| stage12 | same | 2 | 279 | 2 | 4 |

### Earlier box of the OTHER color, by who is nearer (records)

| site | nearer | loss | duplicate | wrong_color | nothing |
|---|---|---:|---:|---:|---:|
| found_already | new | 3 | 0 | 0 | 0 |
| found_already | old | 0 | 0 | 4 | 0 |
| stage11 | new | 1 | 0 | 0 | 0 |
| stage12 | new | 3 | 0 | 0 | 0 |
| stage12 | old | 1 | 0 | 0 | 0 |

### What each candidate rule would let in (each barrel or place once)

| part | rule | loss | duplicate | wrong_color | nothing |
|---|---|---:|---:|---:|---:|
| boxes not added | A | 4 | 0 | 0 | 0 |
| boxes not added | B | 4 | 0 | 0 | 0 |
| boxes not added | C | 4 | 0 | 0 | 0 |
| boxes not added | D | 4 | 0 | 0 | 0 |
| stage 11 candidates | A | 3 | 0 | 4 | 0 |
| stage 11 candidates | B | 3 | 0 | 4 | 0 |
| stage 11 candidates | C | 3 | 0 | 4 | 0 |
| stage 11 candidates | D | 3 | 0 | 4 | 0 |

### Every loss (7 barrels)

| frame | barrel | site(s) | earlier box | nearer | a strict hit? | let in by | the earlier box is |
|---|---|---|---|---|---|---|---|
| 4A8B_lampcool3_wood_occl_04 | blue #1 | stage11, stage12 | other | new | yes | ABCD | orange the box of another barrel (0.65, 62.1 mm) |
| 4A8B_lampcool6_ottoman_touch_01 | blue #0 | stage11, stage12 | same | old | yes | - | blue the box of another barrel (0.56, 17.8 mm); blue the box of another barrel (0.55, 18.0 mm) |
| 4A8B_lampcool6_wood_cluster_01 | blue #2 | stage12, found_already | other | new | yes | ABCD | orange a wrong-color box of the SAME barrel (0.82, 43.0 mm); orange a wrong-color box of the SAME barrel (0.88, 40.9 mm) |
| 4A8B_lampcool6_wood_occl_02 | blue #1 | found_already | other | new | yes | ABCD | orange the box of another barrel (0.82, 30.1 mm) |
| 4A8B_lampcool6_wood_occl_04 | blue #1 | stage12, found_already | other | new | yes | ABCD | orange the box of another barrel (0.73, 32.2 mm); orange the box of another barrel (0.83, 31.3 mm) |
| 4A8B_lampcool6_wood_touch_02 | orange #0 | stage12, found_already | same | new | yes | - | orange the box of another barrel (0.7, 9.3 mm); orange the box of another barrel (0.62, 10.8 mm) |
| 4A8B_window_black_occl_04 | orange #0 | stage12 | other | old | yes | ABCD | blue the box of another barrel (0.55, 65.7 mm) |

### Every correct drop with an earlier box of the other color only (4): what a color rule could let in wrongly

| frame | new | kind | site(s) | nearer | let in by | the earlier box is |
|---|---|---|---|---|---|---|
| 4A8B_overheaddim_palewood_clutter_01 | orange (148, 107, 185, 148) | wrong_color | found_already | old | ABCD | blue the box of the SAME barrel (0.65, 64.7 mm) |
| 4A8B_window_abpwhite_occlx_07 | blue (111, 106, 146, 145) | wrong_color | found_already | old | ABCD | orange the box of the SAME barrel (0.69, 74.1 mm) |
| 4A8B_window_light_occl_01 | orange (392, 105, 425, 141) | wrong_color | found_already | old | ABCD | blue the box of the SAME barrel (0.81, 63.5 mm) |
| 4A8B_window_light_occl_02 | blue (405, 105, 438, 141) | wrong_color | found_already | old | ABCD | orange the box of the SAME barrel (0.67, 76.5 mm) |

## C1s

Boxes not added: 335 records. Stage 11 candidates left alone (`found_already`): 208 records.

### By call site and color of the earlier box (records)

| site | earlier box | loss | duplicate | wrong_color | nothing |
|---|---|---:|---:|---:|---:|
| body | other | 1 | 0 | 0 | 0 |
| edge | same | 0 | 17 | 0 | 0 |
| found_already | mixed | 0 | 1 | 0 | 0 |
| found_already | other | 3 | 0 | 4 | 0 |
| found_already | same | 0 | 200 | 0 | 0 |
| stage11 | other | 1 | 0 | 0 | 0 |
| stage11 | same | 0 | 17 | 0 | 1 |
| stage12 | mixed | 0 | 9 | 1 | 0 |
| stage12 | other | 4 | 0 | 0 | 0 |
| stage12 | same | 0 | 278 | 2 | 4 |

### Earlier box of the OTHER color, by who is nearer (records)

| site | nearer | loss | duplicate | wrong_color | nothing |
|---|---|---:|---:|---:|---:|
| body | new | 1 | 0 | 0 | 0 |
| found_already | new | 3 | 0 | 0 | 0 |
| found_already | old | 0 | 0 | 4 | 0 |
| stage11 | new | 1 | 0 | 0 | 0 |
| stage12 | new | 3 | 0 | 0 | 0 |
| stage12 | old | 1 | 0 | 0 | 0 |

### What each candidate rule would let in (each barrel or place once)

| part | rule | loss | duplicate | wrong_color | nothing |
|---|---|---:|---:|---:|---:|
| boxes not added | A | 4 | 0 | 0 | 0 |
| boxes not added | B | 4 | 0 | 0 | 0 |
| boxes not added | C | 4 | 0 | 0 | 0 |
| boxes not added | D | 4 | 0 | 0 | 0 |
| stage 11 candidates | A | 3 | 0 | 4 | 0 |
| stage 11 candidates | B | 3 | 0 | 4 | 0 |
| stage 11 candidates | C | 3 | 0 | 4 | 0 |
| stage 11 candidates | D | 3 | 0 | 4 | 0 |

### Every loss (5 barrels)

| frame | barrel | site(s) | earlier box | nearer | a strict hit? | let in by | the earlier box is |
|---|---|---|---|---|---|---|---|
| 4A8B_lampcool3_wood_occl_04 | blue #1 | stage11, stage12, body | other | new | yes | ABCD | orange the box of another barrel (0.65, 62.1 mm) |
| 4A8B_lampcool6_wood_cluster_01 | blue #2 | stage12, found_already | other | new | yes | ABCD | orange a wrong-color box of the SAME barrel (0.82, 43.0 mm); orange a wrong-color box of the SAME barrel (0.88, 40.9 mm) |
| 4A8B_lampcool6_wood_occl_02 | blue #1 | found_already | other | new | yes | ABCD | orange the box of another barrel (0.82, 30.1 mm) |
| 4A8B_lampcool6_wood_occl_04 | blue #1 | stage12, found_already | other | new | yes | ABCD | orange the box of another barrel (0.73, 32.2 mm); orange the box of another barrel (0.83, 31.3 mm) |
| 4A8B_window_black_occl_04 | orange #0 | stage12 | other | old | yes | ABCD | blue the box of another barrel (0.55, 65.7 mm) |

### Every correct drop with an earlier box of the other color only (4): what a color rule could let in wrongly

| frame | new | kind | site(s) | nearer | let in by | the earlier box is |
|---|---|---|---|---|---|---|
| 4A8B_overheaddim_palewood_clutter_01 | orange (148, 107, 185, 148) | wrong_color | found_already | old | ABCD | blue the box of the SAME barrel (0.65, 64.7 mm) |
| 4A8B_window_abpwhite_occlx_07 | blue (111, 106, 146, 145) | wrong_color | found_already | old | ABCD | orange the box of the SAME barrel (0.69, 74.1 mm) |
| 4A8B_window_light_occl_01 | orange (392, 105, 425, 141) | wrong_color | found_already | old | ABCD | blue the box of the SAME barrel (0.81, 63.5 mm) |
| 4A8B_window_light_occl_02 | blue (405, 105, 438, 141) | wrong_color | found_already | old | ABCD | orange the box of the SAME barrel (0.67, 76.5 mm) |

## N10S1

Boxes not added: 386 records. Stage 11 candidates left alone (`found_already`): 320 records.

### By call site and color of the earlier box (records)

| site | earlier box | loss | duplicate | wrong_color | nothing |
|---|---|---:|---:|---:|---:|
| edge | same | 0 | 15 | 0 | 0 |
| found_already | mixed | 0 | 2 | 0 | 0 |
| found_already | other | 0 | 0 | 7 | 0 |
| found_already | same | 0 | 310 | 1 | 0 |
| stage11 | same | 1 | 34 | 0 | 0 |
| stage12 | mixed | 0 | 5 | 0 | 0 |
| stage12 | other | 1 | 0 | 1 | 0 |
| stage12 | same | 1 | 321 | 0 | 7 |

### Earlier box of the OTHER color, by who is nearer (records)

| site | nearer | loss | duplicate | wrong_color | nothing |
|---|---|---:|---:|---:|---:|
| found_already | old | 0 | 0 | 7 | 0 |
| stage12 | level | 0 | 0 | 1 | 0 |
| stage12 | old | 1 | 0 | 0 | 0 |

### What each candidate rule would let in (each barrel or place once)

| part | rule | loss | duplicate | wrong_color | nothing |
|---|---|---:|---:|---:|---:|
| boxes not added | A | 1 | 0 | 1 | 0 |
| boxes not added | B | 1 | 0 | 0 | 0 |
| boxes not added | C | 1 | 0 | 0 | 0 |
| boxes not added | D | 1 | 0 | 0 | 0 |
| stage 11 candidates | A | 0 | 0 | 7 | 0 |
| stage 11 candidates | B | 0 | 0 | 7 | 0 |
| stage 11 candidates | C | 0 | 0 | 7 | 0 |
| stage 11 candidates | D | 0 | 0 | 7 | 0 |

### Every loss (2 barrels)

| frame | barrel | site(s) | earlier box | nearer | a strict hit? | let in by | the earlier box is |
|---|---|---|---|---|---|---|---|
| 4A8B_lampmid6_ottoman_touch_01 | blue #0 | stage11, stage12 | same | old | no | - | blue the box of another barrel (0.53, 15.1 mm) |
| 4A8B_window_black_occl_04 | orange #0 | stage12 | other | old | yes | ABCD | blue the box of another barrel (0.59, 69.2 mm) |

### Every correct drop with an earlier box of the other color only (8): what a color rule could let in wrongly

| frame | new | kind | site(s) | nearer | let in by | the earlier box is |
|---|---|---|---|---|---|---|
| 4A8B_both_abpgray_close_01 | blue (337, 91, 349, 480) | wrong_color | stage12 | level | A | orange the box of the SAME barrel (0.59, 2.1 mm) |
| 4A8B_lampcool3_wood_occl_01 | orange (216, 108, 253, 149) | wrong_color | found_already | old | ABCD | blue the box of the SAME barrel (0.73, 56.6 mm) |
| 4A8B_lampcool6_wood_occl_01 | orange (218, 108, 255, 149) | wrong_color | found_already | old | ABCD | blue the box of the SAME barrel (0.76, 56.2 mm) |
| 4A8B_lampmid6_wood_occl_01 | orange (217, 108, 254, 149) | wrong_color | found_already | old | ABCD | blue the box of the SAME barrel (0.76, 56.3 mm) |
| 4A8B_overheaddim_palewood_clutter_01 | orange (148, 107, 185, 148) | wrong_color | found_already | old | ABCD | blue the box of the SAME barrel (0.69, 64.8 mm) |
| 4A8B_window_abpwhite_occlx_07 | blue (111, 106, 146, 145) | wrong_color | found_already | old | ABCD | orange the box of the SAME barrel (0.67, 74.1 mm) |
| 4A8B_window_light_occl_01 | orange (392, 105, 425, 141) | wrong_color | found_already | old | ABCD | blue the box of the SAME barrel (0.72, 63.5 mm) |
| 4A8B_window_light_occl_02 | blue (405, 105, 438, 141) | wrong_color | found_already | old | ABCD | orange the box of the SAME barrel (0.67, 76.5 mm) |
