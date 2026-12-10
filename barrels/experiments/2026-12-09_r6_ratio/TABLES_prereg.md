# R6 part 0: the measuring tables, variant `prereg` (made by `measure13.py tables`; definitions in PREREG.md)

Variant `prereg`: clean exactly as PREREG.md words it (only the frame's SIDES excluded). Close-ups cut by the frame's bottom are in, with their bands on the wrong rows: see MEASURE.md.

261 train frames, 537 boxed barrels (331 clean and readable), 557 stage 11 candidates at the floor 0.6. (b1) = brightness 1, out of every fitted or stop number.

## Rank 1: the stripe as a three-channel ratio

Daylight reference (home white, `window_light`, clean readable barrels): orange 178.5 deg (n 10), blue 5.7 deg (n 11). The two differ by 172.8 deg (180 = exactly opposite). Angle error = the angle to the reference of the thing's own color (0 to 180 deg). Length = |v| in log units.

### Boxed barrels per condition (clean = not occluded, not at the frame's side, readable, predicted box matches)

| condition | light | color | boxed | clean | not readable | angle error median | 90th pct | max | length median | 5th pct |
|---|---|---|---|---|---|---|---|---|---|---|
| both_abpgray | mixed | orange | 7 | 6 | 0 | 15.8 | 74.6 | 132.8 | 3.24 | 0.90 |
| both_abpgray | mixed | blue | 9 | 5 | 0 | 8.9 | 9.5 | 9.8 | 3.54 | 3.51 |
| window_abpwhite | window | orange | 15 | 3 | 5 | 5.6 | 6.3 | 6.5 | 2.77 | 2.53 |
| window_abpwhite | window | blue | 17 | 14 | 0 | 1.4 | 2.6 | 3.3 | 2.71 | 2.48 |
| campus_light | overhead | orange | 17 | 17 | 0 | 4.2 | 31.9 | 179.7 | 1.94 | 0.60 |
| campus_light | overhead | blue | 18 | 14 | 0 | 2.1 | 4.7 | 5.9 | 2.20 | 1.64 |
| lampcool6_bathtile | lamp | orange | 8 | 7 | 0 | 6.0 | 73.2 | 171.7 | 2.08 | 0.64 |
| lampcool6_bathtile | lamp | blue | 7 | 6 | 0 | 1.8 | 3.6 | 3.9 | 2.25 | 2.19 |
| lampmid3_bathtile | lamp | orange | 8 | 7 | 0 | 3.2 | 58.5 | 136.3 | 1.44 | 0.42 |
| lampmid3_bathtile | lamp | blue | 7 | 6 | 0 | 8.9 | 10.5 | 11.7 | 1.46 | 1.42 |
| lampmid6_bathtile | lamp | orange | 8 | 7 | 0 | 1.4 | 45.8 | 111.3 | 1.57 | 0.50 |
| lampmid6_bathtile | lamp | blue | 7 | 6 | 0 | 4.9 | 6.0 | 6.3 | 1.64 | 1.52 |
| lampwarm6_bathtile | lamp | orange | 8 | 7 | 0 | 4.2 | 51.8 | 120.6 | 1.29 | 0.39 |
| lampwarm6_bathtile | lamp | blue | 7 | 6 | 0 | 1.6 | 3.7 | 4.4 | 1.28 | 1.26 |
| window_black | window | orange | 15 | 6 | 5 | 2.0 | 86.7 | 170.2 | 1.20 | 0.34 |
| window_black | window | blue | 11 | 7 | 1 | 1.1 | 3.7 | 5.1 | 1.12 | 0.96 |
| lampcool6_glass | mixed | orange | 8 | 7 | 0 | 8.1 | 67.4 | 154.9 | 2.62 | 0.72 |
| lampcool6_glass | mixed | blue | 7 | 4 | 0 | 1.5 | 1.9 | 1.9 | 2.76 | 2.74 |
| lampmid3_glass | mixed | orange | 8 | 7 | 0 | 7.1 | 65.6 | 150.8 | 2.57 | 0.71 |
| lampmid3_glass | mixed | blue | 7 | 4 | 0 | 1.1 | 2.5 | 2.8 | 2.77 | 2.73 |
| lampmid6_glass | mixed | orange | 8 | 7 | 0 | 6.1 | 66.9 | 156.8 | 2.56 | 0.69 |
| lampmid6_glass | mixed | blue | 7 | 4 | 0 | 0.8 | 2.3 | 2.9 | 2.75 | 2.71 |
| lampwarm6_glass | mixed | orange | 8 | 7 | 0 | 4.4 | 74.2 | 177.9 | 2.38 | 0.70 |
| lampwarm6_glass | mixed | blue | 7 | 4 | 0 | 2.5 | 4.1 | 4.8 | 2.58 | 2.50 |
| window_glass | window | orange | 8 | 7 | 0 | 7.1 | 74.8 | 170.7 | 2.69 | 0.69 |
| window_glass | window | blue | 7 | 4 | 0 | 2.8 | 4.8 | 5.4 | 2.67 | 2.55 |
| lampcool6_ottoman | lamp | orange | 8 | 6 | 0 | 1.2 | 88.4 | 173.2 | 1.85 | 0.98 |
| lampcool6_ottoman | lamp | blue | 7 | 5 | 0 | 7.4 | 9.8 | 10.8 | 2.11 | 1.75 |
| lampmid3_ottoman | lamp | orange | 8 | 1 | 6 | 177.0 | 177.0 | 177.0 | 0.46 | 0.46 |
| lampmid3_ottoman | lamp | blue | 7 | 0 | 7 | - | - | - | - | - |
| lampmid6_ottoman | lamp | orange | 8 | 6 | 0 | 5.8 | 90.5 | 173.1 | 1.62 | 0.81 |
| lampmid6_ottoman | lamp | blue | 7 | 5 | 0 | 13.6 | 14.1 | 14.3 | 1.71 | 1.53 |
| lampwarm6_ottoman | lamp | orange | 8 | 6 | 0 | 7.7 | 90.7 | 172.4 | 1.35 | 0.71 |
| lampwarm6_ottoman | lamp | blue | 7 | 3 | 2 | 14.5 | 16.0 | 16.4 | 1.35 | 1.16 |
| window_light | window | orange | 16 | 10 | 0 | 5.6 | 137.0 | 177.6 | 2.87 | 0.39 |
| window_light | window | blue | 13 | 11 | 0 | 0.6 | 1.6 | 2.2 | 2.97 | 2.76 |
| lampcool1_wood | lamp (b1) | orange | 10 | 0 | 10 | - | - | - | - | - |
| lampcool1_wood | lamp (b1) | blue | 11 | 0 | 11 | - | - | - | - | - |
| lampcool3_wood | lamp | orange | 10 | 6 | 0 | 5.0 | 6.9 | 7.6 | 1.25 | 1.11 |
| lampcool3_wood | lamp | blue | 11 | 9 | 0 | 11.4 | 20.6 | 49.3 | 1.27 | 0.44 |
| lampcool6_wood | lamp | orange | 10 | 6 | 0 | 5.0 | 6.4 | 6.6 | 1.56 | 1.45 |
| lampcool6_wood | lamp | blue | 11 | 9 | 0 | 8.3 | 42.9 | 174.0 | 1.43 | 0.87 |
| lampmid1_wood | lamp (b1) | orange | 10 | 0 | 10 | - | - | - | - | - |
| lampmid1_wood | lamp (b1) | blue | 11 | 0 | 11 | - | - | - | - | - |
| lampmid3_wood | lamp | orange | 10 | 6 | 0 | 5.0 | 6.1 | 6.1 | 1.07 | 1.01 |
| lampmid3_wood | lamp | blue | 11 | 8 | 1 | 10.0 | 11.7 | 12.4 | 1.05 | 0.85 |
| lampmid6_wood | lamp | orange | 10 | 6 | 0 | 4.2 | 6.4 | 7.0 | 1.38 | 1.25 |
| lampmid6_wood | lamp | blue | 11 | 9 | 0 | 8.5 | 41.3 | 159.5 | 1.33 | 0.74 |
| lampwarm1_wood | lamp (b1) | orange | 10 | 0 | 10 | - | - | - | - | - |
| lampwarm1_wood | lamp (b1) | blue | 11 | 0 | 11 | - | - | - | - | - |
| lampwarm3_wood | lamp | orange | 10 | 6 | 0 | 6.5 | 7.0 | 7.1 | 1.16 | 1.07 |
| lampwarm3_wood | lamp | blue | 11 | 8 | 1 | 12.2 | 14.4 | 14.6 | 1.13 | 0.86 |
| lampwarm6_wood | lamp | orange | 10 | 6 | 0 | 2.9 | 5.4 | 5.9 | 1.26 | 1.11 |
| lampwarm6_wood | lamp | blue | 11 | 9 | 0 | 7.7 | 44.0 | 171.6 | 1.24 | 0.74 |
| overheaddim_palewood | overhead | orange | 9 | 7 | 1 | 6.1 | 76.3 | 177.5 | 2.54 | 0.98 |
| overheaddim_palewood | overhead | blue | 6 | 4 | 1 | 0.7 | 0.9 | 1.0 | 2.62 | 2.36 |

### Boxed barrels pooled (clean, readable)

| group | n | median | 90th pct | 95th pct | max |
|---|---|---|---|---|---|
| all, brightness 1 out | 331 | 5.2 | 13.9 | 143.5 | 179.7 |
| all, with brightness 1 (report only) | 331 | 5.2 | 13.9 | 143.5 | 179.7 |
| lamp-lit (lamp, mixed), brightness 1 out | 227 | 6.3 | 14.4 | 146.4 | 177.9 |
| lamp-lit, with brightness 1 (report only) | 227 | 6.3 | 14.4 | 146.4 | 177.9 |
| window | 62 | 2.2 | 7.1 | 126.4 | 177.6 |
| overhead | 42 | 3.1 | 7.7 | 65.0 | 179.7 |
| lamp-lit, brightness 1 out, orange only | 117 | 5.8 | 115.0 | 159.7 | 177.9 |
| lamp-lit, brightness 1 out, blue only | 110 | 7.7 | 13.6 | 14.6 | 174.0 |

### The traps (named by looking at their crops; each object once per frame, its strongest candidate)

| object | frame | candidate color | strength | today's guards | angle error | length | a | b |
|---|---|---|---|---|---|---|---|---|
| Vaseline tin | lampmid6_bathtile_clutter_01 | blue | 0.69 | orange_min | 21.1 | 0.76 | 0.73 | -0.20 |
| Vaseline tin | lampwarm6_bathtile_clutter_01 | blue | 0.78 | extent_top | 23.6 | 0.83 | 0.79 | -0.25 |
| Vaseline tin | lampwarm6_bathtile_neg_02 | blue | 0.68 | extent_top | 24.9 | 0.79 | 0.75 | -0.26 |
| Vaseline tin | lampwarm6_bathtile_occl_02 | blue | 0.80 | pass | 26.9 | 0.73 | 0.68 | -0.26 |
| blue tin (barcode) | lampcool6_glass_clutter_01 | orange | 1.05 | orange_min | 4.9 | 1.00 | -0.99 | 0.11 |
| blue tin (barcode) | lampcool6_glass_neg_02 | orange | 1.06 | orange_min|extent_bottom | 5.4 | 1.01 | -1.00 | 0.12 |
| blue tin (barcode) | lampmid3_glass_clutter_01 | orange | 0.90 | orange_min | 13.9 | 0.86 | -0.82 | 0.23 |
| blue tin (barcode) | lampmid3_glass_neg_02 | orange | 0.96 | orange_min|extent_bottom | 11.3 | 0.91 | -0.89 | 0.20 |
| blue tin (barcode) | lampmid6_glass_clutter_01 | orange | 0.85 | orange_min | 14.2 | 0.83 | -0.79 | 0.22 |
| blue tin (barcode) | lampmid6_glass_neg_02 | orange | 0.88 | orange_min|extent_bottom | 13.1 | 0.85 | -0.82 | 0.21 |
| blue tin (barcode) | lampwarm6_glass_clutter_01 | orange | 0.72 | orange_min | 19.7 | 0.74 | -0.69 | 0.27 |
| blue tin (barcode) | lampwarm6_glass_neg_02 | orange | 0.70 | orange_min|extent_bottom | 20.2 | 0.72 | -0.67 | 0.27 |
| blue tin (barcode) | window_glass_clutter_01 | orange | 1.13 | orange_min|extent_top|extent_bottom | 5.7 | 1.05 | -1.04 | 0.13 |
| blue tin (barcode) | window_glass_neg_02 | orange | 1.20 | orange_min|extent_bottom | 5.2 | 1.16 | -1.15 | 0.14 |
| blue tube | window_glass_occlx_16 | blue | 1.29 | extent_top | 1.9 | 1.57 | 1.57 | 0.10 |
| cardboard edge (logged box) | lampwarm3_wood_occl_01 | orange | 0.75 | pass | 13.1 | 0.88 | -0.85 | 0.22 |
| cream tin, blue lid | overheaddim_palewood_neg_02 | orange | 1.61 | orange_min|extent_bottom | 19.9 | 1.39 | -1.30 | 0.51 |
| cream tin, blue lid | window_abpwhite_occlx_15 | blue | 0.95 | extent_top | 7.3 | 0.84 | 0.84 | -0.02 |
| flat blue tin | lampcool6_glass_occl_02 | orange | 0.78 | orange_min | 6.1 | 1.43 | -1.41 | 0.19 |
| flat blue tin | lampmid3_glass_occl_02 | orange | 0.92 | orange_min|extent_bottom | 0.0 | 1.86 | -1.86 | 0.05 |
| flat blue tin | lampmid6_glass_occl_02 | orange | 0.94 | orange_min | 0.6 | 1.64 | -1.64 | 0.06 |
| flat blue tin | lampwarm6_glass_occl_02 | orange | 0.85 | orange_min|extent_bottom | 2.6 | 1.34 | -1.34 | 0.10 |
| flat blue tin | window_glass_occl_02 | orange | 0.58 | orange_min|extent_bottom | 5.3 | 1.57 | -1.56 | 0.19 |
| flat blue tin | window_glass_occlx_16 | blue | 1.37 | orange_min | 26.3 | 1.86 | 1.74 | -0.65 |
| pill blister pack | both_abpgray_neg_02 | blue | 1.14 | pass | 6.7 | 0.98 | 0.96 | 0.21 |
| pill blister pack | overheaddim_palewood_neg_02 | blue | 0.86 | extent_bottom | 4.4 | 0.75 | 0.75 | 0.02 |
| red cube toy | lampcool6_bathtile_clutter_01 | blue | 0.79 | pass | 0.4 | 0.92 | 0.91 | 0.10 |
| red cube toy | lampcool6_bathtile_neg_02 | blue | 0.78 | pass | 0.4 | 0.88 | 0.88 | 0.09 |
| red cube toy | lampmid3_bathtile_clutter_01 | blue | 0.62 | pass | 3.1 | 0.69 | 0.68 | 0.11 |
| red jar (teal label, gold lid) | lampcool6_bathtile_clutter_01 | orange | 0.84 | pass | 12.9 | 0.70 | -0.67 | 0.17 |
| red jar (teal label, gold lid) | lampcool6_bathtile_neg_02 | orange | 0.91 | orange_min | 7.2 | 0.74 | -0.74 | -0.07 |
| red jar (teal label, gold lid) | lampcool6_bathtile_occl_02 | orange | 0.90 | orange_min | 8.1 | 0.72 | -0.72 | -0.08 |
| red jar (teal label, gold lid) | lampcool6_glass_clutter_01 | orange | 0.60 | orange_min | 11.9 | 0.61 | -0.60 | -0.11 |
| red jar (teal label, gold lid) | lampcool6_glass_neg_02 | orange | 1.09 | orange_min | 12.0 | 0.94 | -0.93 | -0.17 |
| red jar (teal label, gold lid) | lampcool6_glass_occl_02 | blue | 1.07 | pass | 1.8 | 1.17 | 1.16 | 0.15 |
| red jar (teal label, gold lid) | lampmid3_bathtile_clutter_01 | orange | 1.15 | pass | 10.4 | 1.11 | -1.09 | 0.23 |
| red jar (teal label, gold lid) | lampmid3_bathtile_neg_02 | orange | 1.09 | extent_bottom | 10.5 | 1.14 | -1.11 | 0.24 |
| red jar (teal label, gold lid) | lampmid3_bathtile_occl_02 | orange | 1.00 | pass | 6.2 | 1.04 | -1.03 | 0.14 |
| red jar (teal label, gold lid) | lampmid3_glass_clutter_01 | orange | 0.65 | pass | 12.6 | 0.66 | -0.65 | -0.13 |
| red jar (teal label, gold lid) | lampmid3_glass_neg_02 | orange | 0.92 | orange_min | 9.4 | 0.83 | -0.82 | -0.11 |
| red jar (teal label, gold lid) | lampmid3_glass_occl_02 | orange | 1.00 | orange_min | 10.1 | 0.91 | -0.90 | -0.13 |
| red jar (teal label, gold lid) | lampmid6_bathtile_clutter_01 | orange | 0.79 | pass | 19.6 | 0.74 | -0.69 | 0.27 |
| red jar (teal label, gold lid) | lampmid6_bathtile_neg_02 | orange | 0.78 | pass | 6.2 | 0.62 | -0.61 | -0.05 |
| red jar (teal label, gold lid) | lampmid6_bathtile_occl_02 | orange | 0.81 | pass | 2.3 | 0.68 | -0.68 | -0.01 |
| red jar (teal label, gold lid) | lampmid6_glass_clutter_01 | orange | 0.68 | pass | 4.6 | 0.74 | -0.73 | -0.04 |
| red jar (teal label, gold lid) | lampmid6_glass_neg_02 | orange | 0.96 | orange_min | 8.8 | 0.85 | -0.85 | -0.11 |
| red jar (teal label, gold lid) | lampmid6_glass_occl_02 | orange | 1.00 | orange_min | 10.5 | 0.89 | -0.88 | -0.14 |
| red jar (teal label, gold lid) | lampwarm6_bathtile_neg_02 | orange | 0.73 | pass | 4.9 | 0.60 | -0.60 | -0.04 |
| red jar (teal label, gold lid) | lampwarm6_bathtile_occl_02 | orange | 0.71 | pass | 1.5 | 0.62 | -0.62 | 0.00 |
| red jar (teal label, gold lid) | lampwarm6_glass_clutter_01 | orange | 0.73 | pass | 3.6 | 0.82 | -0.82 | -0.03 |
| red jar (teal label, gold lid) | lampwarm6_glass_neg_02 | orange | 0.93 | pass | 4.0 | 0.95 | -0.95 | -0.04 |
| red jar (teal label, gold lid) | lampwarm6_glass_occl_02 | blue | 0.97 | pass | 4.3 | 1.08 | 1.07 | 0.19 |
| red jar (teal label, gold lid) | window_glass_neg_02 | orange | 1.08 | orange_min | 16.0 | 1.04 | -1.00 | -0.26 |
| red jar (teal label, gold lid) | window_glass_occl_02 | orange | 1.24 | orange_min | 18.5 | 1.30 | -1.25 | -0.38 |
| red jar (teal label, gold lid) | window_glass_occlx_16 | orange | 1.26 | orange_min | 19.0 | 1.34 | -1.28 | -0.40 |
| red-and-white package | campus_light_neg_04 | blue | 0.73 | pass | 23.1 | 0.75 | 0.66 | 0.36 |
| red-and-white package | campus_light_neg_05 | blue | 0.71 | orange_min | 24.1 | 0.63 | 0.55 | 0.31 |

### Stage 11 candidates (floor 0.6) on clean empty frames: 3; brightness 1 frames marked (b1)

| frame | color | strength | today's guards | angle error | length | below S? |
|---|---|---|---|---|---|---|
| campus_light_neg_05 | blue | 1.12 | extent_top | 9.0 | 1.43 | yes |
| campus_light_neg_04 | blue | 0.73 | pass | 23.1 | 0.75 | no |
| campus_light_neg_05 | blue | 0.71 | orange_min | 24.1 | 0.63 | no |

### Stage 11 candidates (floor 0.6) on cluttered empty frames: 49; brightness 1 frames marked (b1)

| frame | color | strength | today's guards | angle error | length | below S? |
|---|---|---|---|---|---|---|
| overheaddim_palewood_neg_02 | orange | 1.61 | orange_min|extent_bottom | 19.9 | 1.39 | no |
| overheaddim_palewood_neg_02 | blue | 1.43 | orange_min|extent_top | 18.3 | 1.38 | no |
| window_glass_occlx_16 | blue | 1.37 | orange_min | 26.3 | 1.86 | no |
| window_glass_occlx_16 | blue | 1.29 | extent_top | 1.9 | 1.57 | yes |
| window_glass_occlx_16 | orange | 1.26 | orange_min | 19.0 | 1.34 | no |
| window_glass_neg_02 | orange | 1.20 | orange_min|extent_bottom | 5.2 | 1.16 | yes |
| both_abpgray_neg_02 | blue | 1.14 | pass | 6.7 | 0.98 | yes |
| window_glass_occlx_16 | blue | 1.10 | pass | 20.6 | 0.94 | no |
| lampmid3_bathtile_neg_02 | orange | 1.09 | extent_bottom | 10.5 | 1.14 | yes |
| lampcool6_glass_neg_02 | orange | 1.09 | orange_min | 12.0 | 0.94 | yes |
| window_glass_neg_02 | orange | 1.08 | orange_min | 16.0 | 1.04 | no |
| lampcool6_glass_neg_02 | orange | 1.06 | orange_min|extent_bottom | 5.4 | 1.01 | yes |
| lampmid3_glass_neg_02 | orange | 0.96 | orange_min|extent_bottom | 11.3 | 0.91 | yes |
| lampmid6_glass_neg_02 | orange | 0.96 | orange_min | 8.8 | 0.85 | yes |
| window_abpwhite_occlx_15 | blue | 0.95 | extent_top | 7.3 | 0.84 | yes |
| window_abpwhite_occlx_15 | blue | 0.94 | pass | 9.6 | 0.86 | yes |
| lampwarm6_glass_neg_02 | orange | 0.93 | pass | 4.0 | 0.95 | yes |
| both_abpgray_neg_02 | blue | 0.93 | pass | 16.4 | 0.93 | no |
| lampmid3_glass_neg_02 | orange | 0.92 | orange_min | 9.4 | 0.83 | yes |
| lampcool6_wood_neg_02 | blue | 0.91 | extent_top | 25.1 | 0.95 | no |
| lampcool6_bathtile_neg_02 | orange | 0.91 | orange_min | 7.2 | 0.74 | yes |
| both_abpgray_neg_02 | orange | 0.91 | orange_min|extent_bottom | 0.5 | 1.05 | yes |
| lampmid6_glass_neg_02 | orange | 0.88 | orange_min|extent_bottom | 13.1 | 0.85 | yes |
| overheaddim_palewood_neg_02 | blue | 0.86 | extent_bottom | 4.4 | 0.75 | yes |
| lampwarm6_glass_neg_02 | blue | 0.86 | pass | 1.3 | 1.15 | yes |
| lampmid3_glass_neg_02 | orange | 0.84 | pass | 2.9 | 0.89 | yes |
| lampcool6_bathtile_neg_02 | orange | 0.81 | pass | 12.8 | 0.91 | yes |
| lampmid6_bathtile_neg_02 | orange | 0.78 | pass | 6.2 | 0.62 | yes |
| lampcool6_bathtile_neg_02 | blue | 0.78 | pass | 0.4 | 0.88 | yes |
| lampmid3_bathtile_neg_02 | orange | 0.78 | pass | 19.7 | 0.68 | no |
| lampwarm6_wood_neg_02 | orange | 0.76 | extent_top | 16.1 | 0.85 | no |
| window_glass_occlx_16 | blue | 0.76 | orange_min | 16.3 | 0.67 | no |
| lampmid6_glass_neg_02 | orange | 0.74 | pass | 9.2 | 0.80 | yes |
| lampwarm6_bathtile_neg_02 | orange | 0.73 | pass | 4.9 | 0.60 | yes |
| lampcool3_wood_neg_02 | blue | 0.72 | pass | 21.6 | 0.67 | no |
| lampwarm1_wood_neg_02 (b1) | blue | 0.70 | pass | 27.0 | 0.92 | no |
| lampwarm6_ottoman_neg_02 | blue | 0.70 | pass | 16.5 | 0.76 | no |
| lampcool6_glass_neg_02 | orange | 0.70 | pass | 5.1 | 0.67 | yes |
| lampmid6_ottoman_neg_02 | blue | 0.70 | pass | 14.1 | 0.69 | yes |
| lampwarm6_glass_neg_02 | orange | 0.70 | orange_min|extent_bottom | 20.2 | 0.72 | no |
| lampwarm3_wood_neg_02 | orange | 0.70 | pass | 14.1 | 0.88 | yes |
| lampwarm6_wood_neg_02 | orange | 0.69 | pass | 20.3 | 0.70 | no |
| lampwarm6_bathtile_neg_02 | blue | 0.68 | extent_top | 24.9 | 0.79 | no |
| lampmid3_ottoman_neg_02 | blue | 0.65 | pass | 8.2 | 0.67 | yes |
| lampmid6_wood_neg_02 | blue | 0.64 | pass | 21.1 | 0.63 | no |
| window_abpwhite_occlx_15 | blue | 0.62 | orange_min | 2.5 | 0.56 | yes |
| lampwarm6_bathtile_neg_02 | blue | 0.61 | extent_top | 24.6 | 0.54 | no |
| lampwarm6_ottoman_neg_02 | blue | 0.59 | pass | 20.7 | 0.55 | no |
| lampwarm3_wood_neg_02 | orange | 0.56 | pass | 18.6 | 0.71 | no |

### Every stage 11 candidate at the floor 0.6, by kind (readable ones; brightness 1 out)

| kind | strength | n | angle error median | 90th pct | share below S | length median |
|---|---|---|---|---|---|---|
| on a barrel | strong (1.15 and up) | 352 | 5.0 | 10.7 | 0.97 | 1.98 |
| on a barrel | weak (0.6 to 1.15) | 42 | 5.2 | 12.9 | 0.93 | 1.10 |
| wrong a barrel | strong (1.15 and up) | 11 | 5.1 | 20.3 | 0.64 | 1.10 |
| wrong a barrel | weak (0.6 to 1.15) | 10 | 20.3 | 21.9 | 0.30 | 0.81 |
| off a barrel | strong (1.15 and up) | 9 | 18.5 | 21.2 | 0.33 | 1.34 |
| off a barrel | weak (0.6 to 1.15) | 116 | 11.4 | 24.3 | 0.62 | 0.82 |

### Rank 1's stop condition (PREREG: stop if S >= G)

- S = 90th percentile of the angle error of clean readable boxed barrels at lamp-lit conditions, brightness 1 out: **14.4 deg**.
- G = median angle error of the named traps (57 objects-in-frames): **8.8 deg**.
- **FIRED: rank 1 stops.**
- The package (`campus_light_neg_04`): angle error 23.1 deg, outside S.

### For information: part 1's numbers fitted on all places (in-sample): T = 13.6 deg, L = 0.535

Nothing below was run through the detector: it counts candidates, not boxes. "Today's guards" = `orange_min`, `extent_top`, `extent_bottom` as `contrast.measure` reads them.

| candidates (brightness 1 out) | n | pass the direction and length test | ... and today's guards too |
|---|---|---|---|
| strong, on a barrel | 352 | 335 | 329 |
| strong, off a barrel or wrong color | 20 | 10 | 2 |
| weak, on a barrel | 42 | 39 | 31 |
| weak, off a barrel or wrong color | 126 | 70 | 40 |
| weak, off, on a clean empty frame | 3 | 1 | 0 |
| weak, off, on a cluttered empty frame | 42 | 24 | 12 |

Weak candidates off a barrel (or on one of the other color) that pass the direction and length test AND today's guards: what the rule would paint (in-sample, for information):

| frame | kind | color | strength | angle error | length | object (if named) |
|---|---|---|---|---|---|---|
| both_abpgray_clutter_01 | off | orange | 1.10 | 11.6 | 0.89 |  |
| both_abpgray_neg_02 | off | blue | 1.14 | 6.7 | 0.98 | pill blister pack |
| both_abpgray_occl_02 | off | blue | 0.96 | 1.2 | 0.79 |  |
| both_abpgray_occl_02 | off | blue | 0.73 | 8.7 | 0.61 |  |
| campus_light_clutter_02 | off | blue | 0.93 | 3.6 | 0.86 |  |
| campus_light_held_01 | off | blue | 0.73 | 2.1 | 0.90 |  |
| lampcool6_bathtile_clutter_01 | off | blue | 0.79 | 0.4 | 0.92 | red cube toy |
| lampcool6_bathtile_clutter_01 | off | orange | 0.84 | 12.9 | 0.70 | red jar (teal label, gold lid) |
| lampcool6_bathtile_clutter_01 | off | orange | 0.78 | 8.1 | 0.71 | red jar (teal label, gold lid) |
| lampcool6_bathtile_neg_02 | off | blue | 0.78 | 0.4 | 0.88 | red cube toy |
| lampcool6_bathtile_neg_02 | off | orange | 0.81 | 12.8 | 0.91 | red jar (teal label, gold lid) |
| lampcool6_bathtile_occl_02 | off | orange | 0.78 | 10.7 | 0.84 | red jar (teal label, gold lid) |
| lampcool6_glass_neg_02 | off | orange | 0.70 | 5.1 | 0.67 | red jar (teal label, gold lid) |
| lampcool6_glass_occl_02 | off | blue | 1.07 | 1.8 | 1.17 | red jar (teal label, gold lid) |
| lampmid3_bathtile_clutter_01 | off | blue | 0.62 | 3.1 | 0.69 | red cube toy |
| lampmid3_bathtile_occl_02 | off | orange | 1.00 | 6.2 | 1.04 | red jar (teal label, gold lid) |
| lampmid3_bathtile_occl_02 | off | orange | 0.74 | 13.4 | 0.61 | red jar (teal label, gold lid) |
| lampmid3_glass_clutter_01 | off | orange | 0.65 | 12.6 | 0.66 | red jar (teal label, gold lid) |
| lampmid3_glass_neg_02 | off | orange | 0.84 | 2.9 | 0.89 | red jar (teal label, gold lid) |
| lampmid3_ottoman_neg_02 | off | blue | 0.65 | 8.2 | 0.67 |  |
| lampmid6_bathtile_neg_02 | off | orange | 0.78 | 6.2 | 0.62 | red jar (teal label, gold lid) |
| lampmid6_bathtile_occl_02 | off | orange | 0.81 | 2.3 | 0.68 | red jar (teal label, gold lid) |
| lampmid6_glass_clutter_01 | off | orange | 0.68 | 4.6 | 0.74 | red jar (teal label, gold lid) |
| lampmid6_glass_neg_02 | off | orange | 0.74 | 9.2 | 0.80 | red jar (teal label, gold lid) |
| lampmid6_glass_occl_02 | off | orange | 0.64 | 6.4 | 0.84 | red jar (teal label, gold lid) |
| lampwarm3_wood_occl_01 | off | orange | 0.75 | 13.1 | 0.88 | cardboard edge (logged box) |
| lampwarm3_wood_occl_01 | off | orange | 0.67 | 10.6 | 0.78 |  |
| lampwarm6_bathtile_neg_02 | off | orange | 0.73 | 4.9 | 0.60 | red jar (teal label, gold lid) |
| lampwarm6_bathtile_occl_02 | off | orange | 0.71 | 1.5 | 0.62 | red jar (teal label, gold lid) |
| lampwarm6_bathtile_touch_01 | off | orange | 0.56 | 8.7 | 0.69 |  |
| lampwarm6_glass_clutter_01 | off | orange | 0.73 | 3.6 | 0.82 | red jar (teal label, gold lid) |
| lampwarm6_glass_neg_02 | off | orange | 0.93 | 4.0 | 0.95 | red jar (teal label, gold lid) |
| lampwarm6_glass_neg_02 | off | blue | 0.86 | 1.3 | 1.15 | red jar (teal label, gold lid) |
| lampwarm6_glass_occl_02 | off | blue | 0.97 | 4.3 | 1.08 | red jar (teal label, gold lid) |
| lampwarm6_glass_occl_02 | off | orange | 0.74 | 6.6 | 0.87 | red jar (teal label, gold lid) |
| lampwarm6_wood_occl_01 | off | orange | 0.57 | 12.6 | 0.83 |  |
| overheaddim_palewood_occl_02 | off | blue | 0.71 | 6.2 | 0.55 |  |
| window_abpwhite_occlx_08 | wrong | blue | 0.98 | 4.1 | 1.51 |  |
| window_abpwhite_occlx_11 | wrong | blue | 1.12 | 9.7 | 0.81 |  |
| window_abpwhite_occlx_15 | off | blue | 0.94 | 9.6 | 0.86 | cream tin, blue lid |

## Rank 3: the light's line in the plane (x = log R/G, y = log B/G)

Means per condition: paints from clean readable boxed barrels (log of band means), the table from each frame's median R, G, B in rows 240-479 outside the label boxes.

| condition | place | light | orange paint (x, y) | n | blue paint (x, y) | n | table (x, y) | frames |
|---|---|---|---|---|---|---|---|---|
| both_abpgray | abp_gray | mixed | +1.954, -0.296 | 11 | -1.032, +0.946 | 11 | +0.396, +0.101 | 8 |
| window_abpwhite | abp_white | window | +0.912, -0.732 | 17 | -1.370, +0.778 | 17 | +0.026, -0.063 | 17 |
| campus_light | campus_study | overhead | +0.833, -0.664 | 31 | -0.668, +0.463 | 31 | -0.045, -0.019 | 21 |
| lampcool6_bathtile | home_bathtile | lamp | +0.828, -1.101 | 13 | -0.795, +0.210 | 13 | -0.022, -0.379 | 7 |
| lampmid3_bathtile | home_bathtile | lamp | +0.819, -1.098 | 13 | -0.002, -0.048 | 13 | +0.167, -0.629 | 7 |
| lampmid6_bathtile | home_bathtile | lamp | +0.922, -1.061 | 13 | -0.124, -0.011 | 13 | +0.183, -0.713 | 7 |
| lampwarm6_bathtile | home_bathtile | lamp | +1.015, -1.005 | 13 | +0.103, -0.237 | 13 | +0.291, -1.228 | 7 |
| window_black | home_black | window | +0.221, -0.497 | 13 | -0.545, +0.164 | 13 | +0.003, +0.000 | 10 |
| lampcool6_glass | home_glass | mixed | +0.914, -0.718 | 11 | -1.093, +0.667 | 11 | -0.142, +0.076 | 7 |
| lampmid3_glass | home_glass | mixed | +0.962, -0.708 | 11 | -1.015, +0.687 | 11 | -0.040, +0.085 | 7 |
| lampmid6_glass | home_glass | mixed | +0.975, -0.835 | 11 | -0.934, +0.640 | 11 | -0.006, +0.018 | 7 |
| lampwarm6_glass | home_glass | mixed | +1.007, -0.864 | 11 | -0.721, +0.611 | 11 | +0.073, -0.025 | 7 |
| window_glass | home_glass | window | +0.963, -0.618 | 11 | -1.071, +0.725 | 11 | -0.093, +0.155 | 8 |
| lampcool6_ottoman | home_ottoman | lamp | +0.452, -0.988 | 11 | -0.690, +0.275 | 11 | +0.000, -0.006 | 7 |
| lampmid3_ottoman | home_ottoman | lamp | +0.415, -0.475 | 1 | +0.558, -0.825 | 1 | +0.021, -0.034 | 3 |
| lampmid6_ottoman | home_ottoman | lamp | +0.525, -1.112 | 11 | -0.268, +0.159 | 11 | +0.017, -0.034 | 7 |
| lampwarm6_ottoman | home_ottoman | lamp | +0.553, -1.096 | 9 | -0.005, -0.081 | 9 | +0.042, -0.055 | 7 |
| window_light | home_white | window | +1.007, -0.856 | 21 | -1.127, +0.705 | 21 | -0.020, -0.111 | 16 |
| lampcool1_wood | home_wooddesk | lamp (b1) | - | 0 | - | 0 | +0.000, +0.000 | 5 |
| lampcool3_wood | home_wooddesk | lamp | +0.535, -0.834 | 15 | -0.142, +0.127 | 15 | +0.177, -0.616 | 10 |
| lampcool6_wood | home_wooddesk | lamp | +0.582, -0.921 | 15 | -0.249, +0.199 | 15 | +0.184, -0.730 | 10 |
| lampmid1_wood | home_wooddesk | lamp (b1) | - | 0 | - | 0 | +0.000, +0.000 | 7 |
| lampmid3_wood | home_wooddesk | lamp | +0.577, -0.801 | 14 | -0.039, +0.055 | 14 | +0.274, -0.710 | 10 |
| lampmid6_wood | home_wooddesk | lamp | +0.708, -0.925 | 15 | -0.022, +0.076 | 15 | +0.332, -1.101 | 10 |
| lampwarm1_wood | home_wooddesk | lamp (b1) | - | 0 | - | 0 | +0.000, -0.011 | 7 |
| lampwarm3_wood | home_wooddesk | lamp | +0.606, -0.958 | 14 | -0.003, -0.020 | 14 | +0.341, -1.006 | 10 |
| lampwarm6_wood | home_wooddesk | lamp | +0.779, -0.972 | 15 | +0.093, -0.077 | 15 | +0.423, -1.217 | 10 |
| overheaddim_palewood | uc_palewood | overhead | +1.037, -0.761 | 11 | -0.854, +0.647 | 11 | +0.365, -0.251 | 7 |

### (a) The line, fitted on 69 centred condition means (brightness 1 out): direction (+0.820, -0.572), -34.9 deg in the plane

| what | share of its movement along the line | points |
|---|---|---|
| all surfaces pooled (the fit) | 0.818 | 69 |
| orange paint, pooled over places | 0.432 | 25 |
| blue paint, pooled over places | 0.969 | 25 |
| tables (each centred on its place), pooled over places | 0.672 | 19 |
| orange paint at home_bathtile (lampcool6_bathtile, lampmid3_bathtile, lampmid6_bathtile, lampwarm6_bathtile); size of its movement (RMS from the place mean) 0.089 | 0.239 | 4 |
| orange paint at home_glass (lampcool6_glass, lampmid3_glass, lampmid6_glass, lampwarm6_glass, window_glass); size of its movement (RMS from the place mean) 0.095 | 0.523 | 5 |
| orange paint at home_ottoman (lampcool6_ottoman, lampmid3_ottoman, lampmid6_ottoman, lampwarm6_ottoman); size of its movement (RMS from the place mean) 0.266 | 0.504 | 4 |
| orange paint at home_wooddesk (lampcool3_wood, lampcool6_wood, lampmid3_wood, lampmid6_wood, lampwarm3_wood, lampwarm6_wood); size of its movement (RMS from the place mean) 0.106 | 0.856 | 6 |
| blue paint at home_bathtile (lampcool6_bathtile, lampmid3_bathtile, lampmid6_bathtile, lampwarm6_bathtile); size of its movement (RMS from the place mean) 0.384 | 0.943 | 4 |
| blue paint at home_glass (lampcool6_glass, lampmid3_glass, lampmid6_glass, lampwarm6_glass, window_glass); size of its movement (RMS from the place mean) 0.140 | 0.853 | 5 |
| blue paint at home_ottoman (lampcool6_ottoman, lampmid3_ottoman, lampmid6_ottoman, lampwarm6_ottoman); size of its movement (RMS from the place mean) 0.623 | 0.957 | 4 |
| blue paint at home_wooddesk (lampcool3_wood, lampcool6_wood, lampmid3_wood, lampmid6_wood, lampwarm3_wood, lampwarm6_wood); size of its movement (RMS from the place mean) 0.142 | 0.974 | 6 |
| table at home_bathtile | 0.647 | 4 |
| table at home_glass | 0.892 | 5 |
| table at home_ottoman | 0.928 | 4 |
| table at home_wooddesk | 0.672 | 6 |
| brightness 1 points (report only; centred with the in-scope means) | 0.635 | 3 |

Movement of the paints, in plane units (standard deviation of the condition means, brightness 1 out):

- orange paint: along the line 0.253, across it 0.290
- blue paint: along the line 0.631, across it 0.112

### (b) The line against the orange-to-blue direction

- Home daylight (`window_light`): blue paint minus orange paint is 2.643 long; its angle to the line is **1.3 deg** (the report guessed 13).
- Per condition (brightness 1 out): median 10.2 deg, range 0.3 to 32.9.

### (c) The coordinate ACROSS the line: orange paint against the wood table

Per wood-desk condition: pixels as (log (R+8)/(G+8), log (B+8)/(G+8)) (the offset of `contrast.features`), projected on the normal of the line. Error = the smaller balanced error of the best single threshold (0 = apart, 0.5 = no separation). For comparison the same along the line, and the plain hue-like angle is not used. Means: orange paint and table, across.

| condition | orange pixels | wood pixels | error across | error along | orange mean across | wood mean across |
|---|---|---|---|---|---|---|
| lampcool3_wood | 3055 | 15000 | 0.426 | 0.090 | -0.332 | -0.371 |
| lampcool6_wood | 3055 | 15000 | 0.346 | 0.057 | -0.363 | -0.464 |
| lampmid3_wood | 2905 | 15000 | 0.340 | 0.112 | -0.285 | -0.388 |
| lampmid6_wood | 3055 | 15000 | 0.169 | 0.104 | -0.290 | -0.610 |
| lampwarm3_wood | 2905 | 15000 | 0.271 | 0.196 | -0.367 | -0.537 |
| lampwarm6_wood | 3055 | 15000 | 0.086 | 0.106 | -0.273 | -0.665 |

### Rank 3's stop condition (PREREG: stop if pooled share < 0.80, or orange or blue paint share < 0.70)

- pooled 0.818; orange paint 0.432; blue paint 0.969.
- **FIRED: rank 3 stops.**

