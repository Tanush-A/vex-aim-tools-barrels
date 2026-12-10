# R6 part 0: the measuring tables, variant `fixed` (made by `measure13.py tables`; definitions in PREREG.md)

Variant `fixed`: a barrel whose box touches the frame's top or bottom is not clean (a close-up cut by the frame; its predicted bands sit on the wrong rows). This was decided AFTER the `prereg` tables showed it: see MEASURE.md.

261 train frames, 537 boxed barrels (309 clean and readable), 557 stage 11 candidates at the floor 0.6. (b1) = brightness 1, out of every fitted or stop number.

## Rank 1: the stripe as a three-channel ratio

Daylight reference (home white, `window_light`, clean readable barrels): orange -176.5 deg (n 8), blue 5.7 deg (n 11). The two differ by 177.7 deg (180 = exactly opposite). Angle error = the angle to the reference of the thing's own color (0 to 180 deg). Length = |v| in log units.

### Boxed barrels per condition (clean = not occluded, not at the frame's side, readable, predicted box matches)

| condition | light | color | boxed | clean | not readable | angle error median | 90th pct | max | length median | 5th pct |
|---|---|---|---|---|---|---|---|---|---|---|
| both_abpgray | mixed | orange | 7 | 5 | 0 | 10.4 | 11.3 | 11.5 | 3.45 | 3.00 |
| both_abpgray | mixed | blue | 9 | 5 | 0 | 8.9 | 9.5 | 9.8 | 3.54 | 3.51 |
| window_abpwhite | window | orange | 15 | 3 | 5 | 0.6 | 1.3 | 1.5 | 2.77 | 2.53 |
| window_abpwhite | window | blue | 17 | 14 | 0 | 1.4 | 2.6 | 3.3 | 2.71 | 2.48 |
| campus_light | overhead | orange | 17 | 17 | 0 | 2.7 | 29.0 | 175.3 | 1.94 | 0.60 |
| campus_light | overhead | blue | 18 | 14 | 0 | 2.1 | 4.7 | 5.9 | 2.20 | 1.64 |
| lampcool6_bathtile | lamp | orange | 8 | 6 | 0 | 1.9 | 4.3 | 5.3 | 2.25 | 1.84 |
| lampcool6_bathtile | lamp | blue | 7 | 6 | 0 | 1.8 | 3.6 | 3.9 | 2.25 | 2.19 |
| lampmid3_bathtile | lamp | orange | 8 | 6 | 0 | 7.7 | 10.2 | 11.7 | 1.45 | 1.26 |
| lampmid3_bathtile | lamp | blue | 7 | 6 | 0 | 8.9 | 10.5 | 11.7 | 1.46 | 1.42 |
| lampmid6_bathtile | lamp | orange | 8 | 6 | 0 | 3.8 | 5.0 | 6.1 | 1.60 | 1.49 |
| lampmid6_bathtile | lamp | blue | 7 | 6 | 0 | 4.9 | 6.0 | 6.3 | 1.64 | 1.52 |
| lampwarm6_bathtile | lamp | orange | 8 | 6 | 0 | 0.9 | 2.4 | 2.7 | 1.30 | 1.16 |
| lampwarm6_bathtile | lamp | blue | 7 | 6 | 0 | 1.6 | 3.7 | 4.4 | 1.28 | 1.26 |
| window_black | window | orange | 15 | 5 | 5 | 4.4 | 7.2 | 8.1 | 1.23 | 1.03 |
| window_black | window | blue | 11 | 7 | 1 | 1.1 | 3.7 | 5.1 | 1.12 | 0.96 |
| lampcool6_glass | mixed | orange | 8 | 6 | 0 | 3.3 | 4.1 | 4.1 | 2.68 | 2.22 |
| lampcool6_glass | mixed | blue | 7 | 4 | 0 | 1.5 | 1.9 | 1.9 | 2.76 | 2.74 |
| lampmid3_glass | mixed | orange | 8 | 6 | 0 | 2.3 | 3.4 | 3.8 | 2.62 | 2.21 |
| lampmid3_glass | mixed | blue | 7 | 4 | 0 | 1.1 | 2.5 | 2.8 | 2.77 | 2.73 |
| lampmid6_glass | mixed | orange | 8 | 6 | 0 | 1.6 | 4.0 | 5.9 | 2.62 | 2.19 |
| lampmid6_glass | mixed | blue | 7 | 4 | 0 | 0.8 | 2.3 | 2.9 | 2.75 | 2.71 |
| lampwarm6_glass | mixed | orange | 8 | 6 | 0 | 1.2 | 3.8 | 5.8 | 2.47 | 2.10 |
| lampwarm6_glass | mixed | blue | 7 | 4 | 0 | 2.5 | 4.1 | 4.8 | 2.58 | 2.50 |
| window_glass | window | orange | 8 | 6 | 0 | 2.2 | 4.1 | 5.8 | 2.71 | 2.17 |
| window_glass | window | blue | 7 | 4 | 0 | 2.8 | 4.8 | 5.4 | 2.67 | 2.55 |
| lampcool6_ottoman | lamp | orange | 8 | 5 | 0 | 4.8 | 7.3 | 8.6 | 1.97 | 1.67 |
| lampcool6_ottoman | lamp | blue | 7 | 5 | 0 | 7.4 | 9.8 | 10.8 | 2.11 | 1.75 |
| lampmid3_ottoman | lamp | orange | 8 | 0 | 6 | - | - | - | - | - |
| lampmid3_ottoman | lamp | blue | 7 | 0 | 7 | - | - | - | - | - |
| lampmid6_ottoman | lamp | orange | 8 | 5 | 0 | 10.8 | 12.1 | 12.9 | 1.69 | 1.49 |
| lampmid6_ottoman | lamp | blue | 7 | 5 | 0 | 13.6 | 14.1 | 14.3 | 1.71 | 1.53 |
| lampwarm6_ottoman | lamp | orange | 8 | 5 | 0 | 12.3 | 13.6 | 13.9 | 1.35 | 1.19 |
| lampwarm6_ottoman | lamp | blue | 7 | 3 | 2 | 14.5 | 16.0 | 16.4 | 1.35 | 1.16 |
| window_light | window | orange | 16 | 8 | 0 | 1.0 | 2.6 | 3.8 | 3.00 | 2.44 |
| window_light | window | blue | 13 | 11 | 0 | 0.6 | 1.6 | 2.2 | 2.97 | 2.76 |
| lampcool1_wood | lamp (b1) | orange | 10 | 0 | 10 | - | - | - | - | - |
| lampcool1_wood | lamp (b1) | blue | 11 | 0 | 11 | - | - | - | - | - |
| lampcool3_wood | lamp | orange | 10 | 6 | 0 | 9.9 | 11.9 | 12.6 | 1.25 | 1.11 |
| lampcool3_wood | lamp | blue | 11 | 8 | 0 | 11.0 | 13.0 | 13.4 | 1.27 | 1.02 |
| lampcool6_wood | lamp | orange | 10 | 6 | 0 | 10.0 | 11.4 | 11.6 | 1.56 | 1.45 |
| lampcool6_wood | lamp | blue | 11 | 8 | 0 | 8.0 | 9.6 | 10.1 | 1.48 | 1.28 |
| lampmid1_wood | lamp (b1) | orange | 10 | 0 | 10 | - | - | - | - | - |
| lampmid1_wood | lamp (b1) | blue | 11 | 0 | 11 | - | - | - | - | - |
| lampmid3_wood | lamp | orange | 10 | 6 | 0 | 9.9 | 11.1 | 11.1 | 1.07 | 1.01 |
| lampmid3_wood | lamp | blue | 11 | 8 | 1 | 10.0 | 11.7 | 12.4 | 1.05 | 0.85 |
| lampmid6_wood | lamp | orange | 10 | 6 | 0 | 9.2 | 11.4 | 11.9 | 1.38 | 1.25 |
| lampmid6_wood | lamp | blue | 11 | 8 | 0 | 8.4 | 9.7 | 11.8 | 1.38 | 1.16 |
| lampwarm1_wood | lamp (b1) | orange | 10 | 0 | 10 | - | - | - | - | - |
| lampwarm1_wood | lamp (b1) | blue | 11 | 0 | 11 | - | - | - | - | - |
| lampwarm3_wood | lamp | orange | 10 | 6 | 0 | 11.5 | 12.0 | 12.1 | 1.16 | 1.07 |
| lampwarm3_wood | lamp | blue | 11 | 8 | 1 | 12.2 | 14.4 | 14.6 | 1.13 | 0.86 |
| lampwarm6_wood | lamp | orange | 10 | 6 | 0 | 7.9 | 10.3 | 10.8 | 1.26 | 1.11 |
| lampwarm6_wood | lamp | blue | 11 | 8 | 0 | 7.2 | 11.8 | 12.2 | 1.25 | 1.11 |
| overheaddim_palewood | overhead | orange | 9 | 6 | 1 | 1.6 | 3.2 | 3.8 | 2.57 | 2.42 |
| overheaddim_palewood | overhead | blue | 6 | 4 | 1 | 0.7 | 0.9 | 1.0 | 2.62 | 2.36 |

### Boxed barrels pooled (clean, readable)

| group | n | median | 90th pct | 95th pct | max |
|---|---|---|---|---|---|
| all, brightness 1 out | 309 | 4.4 | 11.7 | 12.9 | 175.3 |
| all, with brightness 1 (report only) | 309 | 4.4 | 11.7 | 12.9 | 175.3 |
| lamp-lit (lamp, mixed), brightness 1 out | 210 | 7.5 | 12.2 | 13.4 | 16.4 |
| lamp-lit, with brightness 1 (report only) | 210 | 7.5 | 12.2 | 13.4 | 16.4 |
| window | 58 | 1.4 | 4.3 | 5.4 | 8.1 |
| overhead | 41 | 2.0 | 6.0 | 6.4 | 175.3 |
| lamp-lit, brightness 1 out, orange only | 104 | 7.4 | 11.6 | 12.1 | 13.9 |
| lamp-lit, brightness 1 out, blue only | 106 | 7.6 | 13.0 | 14.1 | 16.4 |

### The traps (named by looking at their crops; each object once per frame, its strongest candidate)

| object | frame | candidate color | strength | today's guards | angle error | length | a | b |
|---|---|---|---|---|---|---|---|---|
| Vaseline tin | lampmid6_bathtile_clutter_01 | blue | 0.69 | orange_min | 21.1 | 0.76 | 0.73 | -0.20 |
| Vaseline tin | lampwarm6_bathtile_clutter_01 | blue | 0.78 | extent_top | 23.6 | 0.83 | 0.79 | -0.25 |
| Vaseline tin | lampwarm6_bathtile_neg_02 | blue | 0.68 | extent_top | 24.9 | 0.79 | 0.75 | -0.26 |
| Vaseline tin | lampwarm6_bathtile_occl_02 | blue | 0.80 | pass | 26.9 | 0.73 | 0.68 | -0.26 |
| blue tin (barcode) | lampcool6_glass_clutter_01 | orange | 1.05 | orange_min | 9.9 | 1.00 | -0.99 | 0.11 |
| blue tin (barcode) | lampcool6_glass_neg_02 | orange | 1.06 | orange_min|extent_bottom | 10.4 | 1.01 | -1.00 | 0.12 |
| blue tin (barcode) | lampmid3_glass_clutter_01 | orange | 0.90 | orange_min | 18.9 | 0.86 | -0.82 | 0.23 |
| blue tin (barcode) | lampmid3_glass_neg_02 | orange | 0.96 | orange_min|extent_bottom | 16.3 | 0.91 | -0.89 | 0.20 |
| blue tin (barcode) | lampmid6_glass_clutter_01 | orange | 0.85 | orange_min | 19.2 | 0.83 | -0.79 | 0.22 |
| blue tin (barcode) | lampmid6_glass_neg_02 | orange | 0.88 | orange_min|extent_bottom | 18.1 | 0.85 | -0.82 | 0.21 |
| blue tin (barcode) | lampwarm6_glass_clutter_01 | orange | 0.72 | orange_min | 24.7 | 0.74 | -0.69 | 0.27 |
| blue tin (barcode) | lampwarm6_glass_neg_02 | orange | 0.70 | orange_min|extent_bottom | 25.2 | 0.72 | -0.67 | 0.27 |
| blue tin (barcode) | window_glass_clutter_01 | orange | 1.13 | orange_min|extent_top|extent_bottom | 10.7 | 1.05 | -1.04 | 0.13 |
| blue tin (barcode) | window_glass_neg_02 | orange | 1.20 | orange_min|extent_bottom | 10.2 | 1.16 | -1.15 | 0.14 |
| blue tube | window_glass_occlx_16 | blue | 1.29 | extent_top | 1.9 | 1.57 | 1.57 | 0.10 |
| cardboard edge (logged box) | lampwarm3_wood_occl_01 | orange | 0.75 | pass | 18.1 | 0.88 | -0.85 | 0.22 |
| cream tin, blue lid | overheaddim_palewood_neg_02 | orange | 1.61 | orange_min|extent_bottom | 24.9 | 1.39 | -1.30 | 0.51 |
| cream tin, blue lid | window_abpwhite_occlx_15 | blue | 0.95 | extent_top | 7.3 | 0.84 | 0.84 | -0.02 |
| flat blue tin | lampcool6_glass_occl_02 | orange | 0.78 | orange_min | 11.1 | 1.43 | -1.41 | 0.19 |
| flat blue tin | lampmid3_glass_occl_02 | orange | 0.92 | orange_min|extent_bottom | 5.0 | 1.86 | -1.86 | 0.05 |
| flat blue tin | lampmid6_glass_occl_02 | orange | 0.94 | orange_min | 5.6 | 1.64 | -1.64 | 0.06 |
| flat blue tin | lampwarm6_glass_occl_02 | orange | 0.85 | orange_min|extent_bottom | 7.6 | 1.34 | -1.34 | 0.10 |
| flat blue tin | window_glass_occl_02 | orange | 0.58 | orange_min|extent_bottom | 10.3 | 1.57 | -1.56 | 0.19 |
| flat blue tin | window_glass_occlx_16 | blue | 1.37 | orange_min | 26.3 | 1.86 | 1.74 | -0.65 |
| pill blister pack | both_abpgray_neg_02 | blue | 1.14 | pass | 6.7 | 0.98 | 0.96 | 0.21 |
| pill blister pack | overheaddim_palewood_neg_02 | blue | 0.86 | extent_bottom | 4.4 | 0.75 | 0.75 | 0.02 |
| red cube toy | lampcool6_bathtile_clutter_01 | blue | 0.79 | pass | 0.4 | 0.92 | 0.91 | 0.10 |
| red cube toy | lampcool6_bathtile_neg_02 | blue | 0.78 | pass | 0.4 | 0.88 | 0.88 | 0.09 |
| red cube toy | lampmid3_bathtile_clutter_01 | blue | 0.62 | pass | 3.1 | 0.69 | 0.68 | 0.11 |
| red jar (teal label, gold lid) | lampcool6_bathtile_clutter_01 | orange | 0.84 | pass | 17.8 | 0.70 | -0.67 | 0.17 |
| red jar (teal label, gold lid) | lampcool6_bathtile_neg_02 | orange | 0.91 | orange_min | 2.2 | 0.74 | -0.74 | -0.07 |
| red jar (teal label, gold lid) | lampcool6_bathtile_occl_02 | orange | 0.90 | orange_min | 3.1 | 0.72 | -0.72 | -0.08 |
| red jar (teal label, gold lid) | lampcool6_glass_clutter_01 | orange | 0.60 | orange_min | 6.9 | 0.61 | -0.60 | -0.11 |
| red jar (teal label, gold lid) | lampcool6_glass_neg_02 | orange | 1.09 | orange_min | 7.0 | 0.94 | -0.93 | -0.17 |
| red jar (teal label, gold lid) | lampcool6_glass_occl_02 | blue | 1.07 | pass | 1.8 | 1.17 | 1.16 | 0.15 |
| red jar (teal label, gold lid) | lampmid3_bathtile_clutter_01 | orange | 1.15 | pass | 15.4 | 1.11 | -1.09 | 0.23 |
| red jar (teal label, gold lid) | lampmid3_bathtile_neg_02 | orange | 1.09 | extent_bottom | 15.5 | 1.14 | -1.11 | 0.24 |
| red jar (teal label, gold lid) | lampmid3_bathtile_occl_02 | orange | 1.00 | pass | 11.1 | 1.04 | -1.03 | 0.14 |
| red jar (teal label, gold lid) | lampmid3_glass_clutter_01 | orange | 0.65 | pass | 7.6 | 0.66 | -0.65 | -0.13 |
| red jar (teal label, gold lid) | lampmid3_glass_neg_02 | orange | 0.92 | orange_min | 4.5 | 0.83 | -0.82 | -0.11 |
| red jar (teal label, gold lid) | lampmid3_glass_occl_02 | orange | 1.00 | orange_min | 5.1 | 0.91 | -0.90 | -0.13 |
| red jar (teal label, gold lid) | lampmid6_bathtile_clutter_01 | orange | 0.79 | pass | 24.5 | 0.74 | -0.69 | 0.27 |
| red jar (teal label, gold lid) | lampmid6_bathtile_neg_02 | orange | 0.78 | pass | 1.2 | 0.62 | -0.61 | -0.05 |
| red jar (teal label, gold lid) | lampmid6_bathtile_occl_02 | orange | 0.81 | pass | 2.7 | 0.68 | -0.68 | -0.01 |
| red jar (teal label, gold lid) | lampmid6_glass_clutter_01 | orange | 0.68 | pass | 0.4 | 0.74 | -0.73 | -0.04 |
| red jar (teal label, gold lid) | lampmid6_glass_neg_02 | orange | 0.96 | orange_min | 3.8 | 0.85 | -0.85 | -0.11 |
| red jar (teal label, gold lid) | lampmid6_glass_occl_02 | orange | 1.00 | orange_min | 5.5 | 0.89 | -0.88 | -0.14 |
| red jar (teal label, gold lid) | lampwarm6_bathtile_neg_02 | orange | 0.73 | pass | 0.1 | 0.60 | -0.60 | -0.04 |
| red jar (teal label, gold lid) | lampwarm6_bathtile_occl_02 | orange | 0.71 | pass | 3.5 | 0.62 | -0.62 | 0.00 |
| red jar (teal label, gold lid) | lampwarm6_glass_clutter_01 | orange | 0.73 | pass | 1.4 | 0.82 | -0.82 | -0.03 |
| red jar (teal label, gold lid) | lampwarm6_glass_neg_02 | orange | 0.93 | pass | 0.9 | 0.95 | -0.95 | -0.04 |
| red jar (teal label, gold lid) | lampwarm6_glass_occl_02 | blue | 0.97 | pass | 4.3 | 1.08 | 1.07 | 0.19 |
| red jar (teal label, gold lid) | window_glass_neg_02 | orange | 1.08 | orange_min | 11.0 | 1.04 | -1.00 | -0.26 |
| red jar (teal label, gold lid) | window_glass_occl_02 | orange | 1.24 | orange_min | 13.5 | 1.30 | -1.25 | -0.38 |
| red jar (teal label, gold lid) | window_glass_occlx_16 | orange | 1.26 | orange_min | 14.0 | 1.34 | -1.28 | -0.40 |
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
| overheaddim_palewood_neg_02 | orange | 1.61 | orange_min|extent_bottom | 24.9 | 1.39 | no |
| overheaddim_palewood_neg_02 | blue | 1.43 | orange_min|extent_top | 18.3 | 1.38 | no |
| window_glass_occlx_16 | blue | 1.37 | orange_min | 26.3 | 1.86 | no |
| window_glass_occlx_16 | blue | 1.29 | extent_top | 1.9 | 1.57 | yes |
| window_glass_occlx_16 | orange | 1.26 | orange_min | 14.0 | 1.34 | no |
| window_glass_neg_02 | orange | 1.20 | orange_min|extent_bottom | 10.2 | 1.16 | yes |
| both_abpgray_neg_02 | blue | 1.14 | pass | 6.7 | 0.98 | yes |
| window_glass_occlx_16 | blue | 1.10 | pass | 20.6 | 0.94 | no |
| lampmid3_bathtile_neg_02 | orange | 1.09 | extent_bottom | 15.5 | 1.14 | no |
| lampcool6_glass_neg_02 | orange | 1.09 | orange_min | 7.0 | 0.94 | yes |
| window_glass_neg_02 | orange | 1.08 | orange_min | 11.0 | 1.04 | yes |
| lampcool6_glass_neg_02 | orange | 1.06 | orange_min|extent_bottom | 10.4 | 1.01 | yes |
| lampmid3_glass_neg_02 | orange | 0.96 | orange_min|extent_bottom | 16.3 | 0.91 | no |
| lampmid6_glass_neg_02 | orange | 0.96 | orange_min | 3.8 | 0.85 | yes |
| window_abpwhite_occlx_15 | blue | 0.95 | extent_top | 7.3 | 0.84 | yes |
| window_abpwhite_occlx_15 | blue | 0.94 | pass | 9.6 | 0.86 | yes |
| lampwarm6_glass_neg_02 | orange | 0.93 | pass | 0.9 | 0.95 | yes |
| both_abpgray_neg_02 | blue | 0.93 | pass | 16.4 | 0.93 | no |
| lampmid3_glass_neg_02 | orange | 0.92 | orange_min | 4.5 | 0.83 | yes |
| lampcool6_wood_neg_02 | blue | 0.91 | extent_top | 25.1 | 0.95 | no |
| lampcool6_bathtile_neg_02 | orange | 0.91 | orange_min | 2.2 | 0.74 | yes |
| both_abpgray_neg_02 | orange | 0.91 | orange_min|extent_bottom | 4.5 | 1.05 | yes |
| lampmid6_glass_neg_02 | orange | 0.88 | orange_min|extent_bottom | 18.1 | 0.85 | no |
| overheaddim_palewood_neg_02 | blue | 0.86 | extent_bottom | 4.4 | 0.75 | yes |
| lampwarm6_glass_neg_02 | blue | 0.86 | pass | 1.3 | 1.15 | yes |
| lampmid3_glass_neg_02 | orange | 0.84 | pass | 2.1 | 0.89 | yes |
| lampcool6_bathtile_neg_02 | orange | 0.81 | pass | 17.8 | 0.91 | no |
| lampmid6_bathtile_neg_02 | orange | 0.78 | pass | 1.2 | 0.62 | yes |
| lampcool6_bathtile_neg_02 | blue | 0.78 | pass | 0.4 | 0.88 | yes |
| lampmid3_bathtile_neg_02 | orange | 0.78 | pass | 24.7 | 0.68 | no |
| lampwarm6_wood_neg_02 | orange | 0.76 | extent_top | 21.1 | 0.85 | no |
| window_glass_occlx_16 | blue | 0.76 | orange_min | 16.3 | 0.67 | no |
| lampmid6_glass_neg_02 | orange | 0.74 | pass | 4.2 | 0.80 | yes |
| lampwarm6_bathtile_neg_02 | orange | 0.73 | pass | 0.1 | 0.60 | yes |
| lampcool3_wood_neg_02 | blue | 0.72 | pass | 21.6 | 0.67 | no |
| lampwarm1_wood_neg_02 (b1) | blue | 0.70 | pass | 27.0 | 0.92 | no |
| lampwarm6_ottoman_neg_02 | blue | 0.70 | pass | 16.5 | 0.76 | no |
| lampcool6_glass_neg_02 | orange | 0.70 | pass | 0.1 | 0.67 | yes |
| lampmid6_ottoman_neg_02 | blue | 0.70 | pass | 14.1 | 0.69 | no |
| lampwarm6_glass_neg_02 | orange | 0.70 | orange_min|extent_bottom | 25.2 | 0.72 | no |
| lampwarm3_wood_neg_02 | orange | 0.70 | pass | 19.1 | 0.88 | no |
| lampwarm6_wood_neg_02 | orange | 0.69 | pass | 25.3 | 0.70 | no |
| lampwarm6_bathtile_neg_02 | blue | 0.68 | extent_top | 24.9 | 0.79 | no |
| lampmid3_ottoman_neg_02 | blue | 0.65 | pass | 8.2 | 0.67 | yes |
| lampmid6_wood_neg_02 | blue | 0.64 | pass | 21.1 | 0.63 | no |
| window_abpwhite_occlx_15 | blue | 0.62 | orange_min | 2.5 | 0.56 | yes |
| lampwarm6_bathtile_neg_02 | blue | 0.61 | extent_top | 24.6 | 0.54 | no |
| lampwarm6_ottoman_neg_02 | blue | 0.59 | pass | 20.7 | 0.55 | no |
| lampwarm3_wood_neg_02 | orange | 0.56 | pass | 23.5 | 0.71 | no |

### Every stage 11 candidate at the floor 0.6, by kind (readable ones; brightness 1 out)

| kind | strength | n | angle error median | 90th pct | share below S | length median |
|---|---|---|---|---|---|---|
| on a barrel | strong (1.15 and up) | 352 | 4.0 | 11.8 | 0.92 | 1.98 |
| on a barrel | weak (0.6 to 1.15) | 42 | 8.4 | 14.4 | 0.71 | 1.10 |
| wrong a barrel | strong (1.15 and up) | 11 | 9.6 | 15.3 | 0.64 | 1.10 |
| wrong a barrel | weak (0.6 to 1.15) | 10 | 20.3 | 21.9 | 0.30 | 0.81 |
| off a barrel | strong (1.15 and up) | 9 | 15.4 | 25.2 | 0.22 | 1.34 |
| off a barrel | weak (0.6 to 1.15) | 116 | 13.4 | 24.7 | 0.49 | 0.82 |

### Rank 1's stop condition (PREREG: stop if S >= G)

- S = 90th percentile of the angle error of clean readable boxed barrels at lamp-lit conditions, brightness 1 out: **12.2 deg**.
- G = median angle error of the named traps (57 objects-in-frames): **9.9 deg**.
- **FIRED: rank 1 stops.**
- The package (`campus_light_neg_04`): angle error 23.1 deg, outside S.

### For information: part 1's numbers fitted on all places (in-sample): T = 14.0 deg, L = 0.535

Nothing below was run through the detector: it counts candidates, not boxes. "Today's guards" = `orange_min`, `extent_top`, `extent_bottom` as `contrast.measure` reads them.

| candidates (brightness 1 out) | n | pass the direction and length test | ... and today's guards too |
|---|---|---|---|
| strong, on a barrel | 352 | 337 | 331 |
| strong, off a barrel or wrong color | 20 | 12 | 1 |
| weak, on a barrel | 42 | 37 | 29 |
| weak, off a barrel or wrong color | 126 | 62 | 33 |
| weak, off, on a clean empty frame | 3 | 1 | 0 |
| weak, off, on a cluttered empty frame | 42 | 21 | 11 |

Weak candidates off a barrel (or on one of the other color) that pass the direction and length test AND today's guards: what the rule would paint (in-sample, for information):

| frame | kind | color | strength | angle error | length | object (if named) |
|---|---|---|---|---|---|---|
| both_abpgray_clutter_01 | off | orange | 1.10 | 6.6 | 0.89 |  |
| both_abpgray_neg_02 | off | blue | 1.14 | 6.7 | 0.98 | pill blister pack |
| both_abpgray_occl_02 | off | blue | 0.96 | 1.2 | 0.79 |  |
| both_abpgray_occl_02 | off | blue | 0.73 | 8.7 | 0.61 |  |
| campus_light_clutter_02 | off | blue | 0.93 | 3.6 | 0.86 |  |
| campus_light_held_01 | off | blue | 0.73 | 2.1 | 0.90 |  |
| lampcool6_bathtile_clutter_01 | off | blue | 0.79 | 0.4 | 0.92 | red cube toy |
| lampcool6_bathtile_clutter_01 | off | orange | 0.78 | 13.1 | 0.71 | red jar (teal label, gold lid) |
| lampcool6_bathtile_neg_02 | off | blue | 0.78 | 0.4 | 0.88 | red cube toy |
| lampcool6_glass_neg_02 | off | orange | 0.70 | 0.1 | 0.67 | red jar (teal label, gold lid) |
| lampcool6_glass_occl_02 | off | blue | 1.07 | 1.8 | 1.17 | red jar (teal label, gold lid) |
| lampmid3_bathtile_clutter_01 | off | blue | 0.62 | 3.1 | 0.69 | red cube toy |
| lampmid3_bathtile_occl_02 | off | orange | 1.00 | 11.1 | 1.04 | red jar (teal label, gold lid) |
| lampmid3_glass_clutter_01 | off | orange | 0.65 | 7.6 | 0.66 | red jar (teal label, gold lid) |
| lampmid3_glass_neg_02 | off | orange | 0.84 | 2.1 | 0.89 | red jar (teal label, gold lid) |
| lampmid3_ottoman_neg_02 | off | blue | 0.65 | 8.2 | 0.67 |  |
| lampmid6_bathtile_neg_02 | off | orange | 0.78 | 1.2 | 0.62 | red jar (teal label, gold lid) |
| lampmid6_bathtile_occl_02 | off | orange | 0.81 | 2.7 | 0.68 | red jar (teal label, gold lid) |
| lampmid6_glass_clutter_01 | off | orange | 0.68 | 0.4 | 0.74 | red jar (teal label, gold lid) |
| lampmid6_glass_neg_02 | off | orange | 0.74 | 4.2 | 0.80 | red jar (teal label, gold lid) |
| lampmid6_glass_occl_02 | off | orange | 0.64 | 1.4 | 0.84 | red jar (teal label, gold lid) |
| lampwarm6_bathtile_neg_02 | off | orange | 0.73 | 0.1 | 0.60 | red jar (teal label, gold lid) |
| lampwarm6_bathtile_occl_02 | off | orange | 0.71 | 3.5 | 0.62 | red jar (teal label, gold lid) |
| lampwarm6_bathtile_touch_01 | off | orange | 0.56 | 13.7 | 0.69 |  |
| lampwarm6_glass_clutter_01 | off | orange | 0.73 | 1.4 | 0.82 | red jar (teal label, gold lid) |
| lampwarm6_glass_neg_02 | off | orange | 0.93 | 0.9 | 0.95 | red jar (teal label, gold lid) |
| lampwarm6_glass_neg_02 | off | blue | 0.86 | 1.3 | 1.15 | red jar (teal label, gold lid) |
| lampwarm6_glass_occl_02 | off | blue | 0.97 | 4.3 | 1.08 | red jar (teal label, gold lid) |
| lampwarm6_glass_occl_02 | off | orange | 0.74 | 1.6 | 0.87 | red jar (teal label, gold lid) |
| overheaddim_palewood_occl_02 | off | blue | 0.71 | 6.2 | 0.55 |  |
| window_abpwhite_occlx_08 | wrong | blue | 0.98 | 4.1 | 1.51 |  |
| window_abpwhite_occlx_11 | wrong | blue | 1.12 | 9.7 | 0.81 |  |
| window_abpwhite_occlx_15 | off | blue | 0.94 | 9.6 | 0.86 | cream tin, blue lid |

## Rank 3: the light's line in the plane (x = log R/G, y = log B/G)

Means per condition: paints from clean readable boxed barrels (log of band means), the table from each frame's median R, G, B in rows 240-479 outside the label boxes.

| condition | place | light | orange paint (x, y) | n | blue paint (x, y) | n | table (x, y) | frames |
|---|---|---|---|---|---|---|---|---|
| both_abpgray | abp_gray | mixed | +2.026, -0.248 | 10 | -1.289, +1.107 | 10 | +0.396, +0.101 | 8 |
| window_abpwhite | abp_white | window | +0.912, -0.732 | 17 | -1.370, +0.778 | 17 | +0.026, -0.063 | 17 |
| campus_light | campus_study | overhead | +0.833, -0.664 | 31 | -0.668, +0.463 | 31 | -0.045, -0.019 | 21 |
| lampcool6_bathtile | home_bathtile | lamp | +0.833, -1.107 | 12 | -0.933, +0.319 | 12 | -0.022, -0.379 | 7 |
| lampmid3_bathtile | home_bathtile | lamp | +0.825, -1.097 | 12 | -0.071, +0.038 | 12 | +0.167, -0.629 | 7 |
| lampmid6_bathtile | home_bathtile | lamp | +0.920, -1.062 | 12 | -0.222, +0.070 | 12 | +0.183, -0.713 | 7 |
| lampwarm6_bathtile | home_bathtile | lamp | +1.018, -1.003 | 12 | +0.021, -0.175 | 12 | +0.291, -1.228 | 7 |
| window_black | home_black | window | +0.194, -0.477 | 12 | -0.640, +0.249 | 12 | +0.003, +0.000 | 10 |
| lampcool6_glass | home_glass | mixed | +0.917, -0.723 | 10 | -1.300, +0.800 | 10 | -0.142, +0.076 | 7 |
| lampmid3_glass | home_glass | mixed | +0.966, -0.718 | 10 | -1.218, +0.816 | 10 | -0.040, +0.085 | 7 |
| lampmid6_glass | home_glass | mixed | +0.981, -0.849 | 10 | -1.127, +0.773 | 10 | -0.006, +0.018 | 7 |
| lampwarm6_glass | home_glass | mixed | +1.011, -0.876 | 10 | -0.897, +0.754 | 10 | +0.073, -0.025 | 7 |
| window_glass | home_glass | window | +0.962, -0.615 | 10 | -1.285, +0.867 | 10 | -0.093, +0.155 | 8 |
| lampcool6_ottoman | home_ottoman | lamp | +0.474, -1.055 | 10 | -0.803, +0.409 | 10 | +0.000, -0.006 | 7 |
| lampmid3_ottoman | home_ottoman | lamp | - | 0 | - | 0 | +0.021, -0.034 | 3 |
| lampmid6_ottoman | home_ottoman | lamp | +0.549, -1.178 | 10 | -0.340, +0.274 | 10 | +0.017, -0.034 | 7 |
| lampwarm6_ottoman | home_ottoman | lamp | +0.580, -1.159 | 8 | -0.068, +0.043 | 8 | +0.042, -0.055 | 7 |
| window_light | home_white | window | +1.039, -0.888 | 19 | -1.336, +0.880 | 19 | -0.020, -0.111 | 16 |
| lampcool1_wood | home_wooddesk | lamp (b1) | - | 0 | - | 0 | +0.000, +0.000 | 5 |
| lampcool3_wood | home_wooddesk | lamp | +0.588, -0.913 | 14 | -0.141, +0.115 | 14 | +0.177, -0.616 | 10 |
| lampcool6_wood | home_wooddesk | lamp | +0.684, -1.027 | 14 | -0.261, +0.192 | 14 | +0.184, -0.730 | 10 |
| lampmid1_wood | home_wooddesk | lamp (b1) | - | 0 | - | 0 | +0.000, +0.000 | 7 |
| lampmid3_wood | home_wooddesk | lamp | +0.577, -0.801 | 14 | -0.039, +0.055 | 14 | +0.274, -0.710 | 10 |
| lampmid6_wood | home_wooddesk | lamp | +0.781, -1.020 | 14 | -0.044, +0.065 | 14 | +0.332, -1.101 | 10 |
| lampwarm1_wood | home_wooddesk | lamp (b1) | - | 0 | - | 0 | +0.000, -0.011 | 7 |
| lampwarm3_wood | home_wooddesk | lamp | +0.606, -0.958 | 14 | -0.003, -0.020 | 14 | +0.341, -1.006 | 10 |
| lampwarm6_wood | home_wooddesk | lamp | +0.837, -1.050 | 14 | +0.069, -0.077 | 14 | +0.423, -1.217 | 10 |
| overheaddim_palewood | uc_palewood | overhead | +1.062, -0.803 | 10 | -1.034, +0.774 | 10 | +0.365, -0.251 | 7 |

### (a) The line, fitted on 67 centred condition means (brightness 1 out): direction (+0.853, -0.522), -31.4 deg in the plane

| what | share of its movement along the line | points |
|---|---|---|
| all surfaces pooled (the fit) | 0.804 | 67 |
| orange paint, pooled over places | 0.389 | 24 |
| blue paint, pooled over places | 0.977 | 24 |
| tables (each centred on its place), pooled over places | 0.618 | 19 |
| orange paint at home_bathtile (lampcool6_bathtile, lampmid3_bathtile, lampmid6_bathtile, lampwarm6_bathtile); size of its movement (RMS from the place mean) 0.088 | 0.271 | 4 |
| orange paint at home_glass (lampcool6_glass, lampmid3_glass, lampmid6_glass, lampwarm6_glass, window_glass); size of its movement (RMS from the place mean) 0.100 | 0.475 | 5 |
| orange paint at home_ottoman (lampcool6_ottoman, lampmid6_ottoman, lampwarm6_ottoman); size of its movement (RMS from the place mean) 0.070 | 0.853 | 3 |
| orange paint at home_wooddesk (lampcool3_wood, lampcool6_wood, lampmid3_wood, lampmid6_wood, lampwarm3_wood, lampwarm6_wood); size of its movement (RMS from the place mean) 0.131 | 0.892 | 6 |
| blue paint at home_bathtile (lampcool6_bathtile, lampmid3_bathtile, lampmid6_bathtile, lampwarm6_bathtile); size of its movement (RMS from the place mean) 0.414 | 0.963 | 4 |
| blue paint at home_glass (lampcool6_glass, lampmid3_glass, lampmid6_glass, lampwarm6_glass, window_glass); size of its movement (RMS from the place mean) 0.153 | 0.868 | 5 |
| blue paint at home_ottoman (lampcool6_ottoman, lampmid6_ottoman, lampwarm6_ottoman); size of its movement (RMS from the place mean) 0.339 | 0.977 | 3 |
| blue paint at home_wooddesk (lampcool3_wood, lampcool6_wood, lampmid3_wood, lampmid6_wood, lampwarm3_wood, lampwarm6_wood); size of its movement (RMS from the place mean) 0.137 | 0.967 | 6 |
| table at home_bathtile | 0.590 | 4 |
| table at home_glass | 0.883 | 5 |
| table at home_ottoman | 0.895 | 4 |
| table at home_wooddesk | 0.617 | 6 |
| brightness 1 points (report only; centred with the in-scope means) | 0.576 | 3 |

Movement of the paints, in plane units (standard deviation of the condition means, brightness 1 out):

- orange paint: along the line 0.246, across it 0.308
- blue paint: along the line 0.635, across it 0.098

### (b) The line against the orange-to-blue direction

- Home daylight (`window_light`): blue paint minus orange paint is 2.961 long; its angle to the line is **5.2 deg** (the report guessed 13).
- Per condition (brightness 1 out): median 9.4 deg, range 2.0 to 30.2.

### (c) The coordinate ACROSS the line: orange paint against the wood table

Per wood-desk condition: pixels as (log (R+8)/(G+8), log (B+8)/(G+8)) (the offset of `contrast.features`), projected on the normal of the line. Error = the smaller balanced error of the best single threshold (0 = apart, 0.5 = no separation). For comparison the same along the line, and the plain hue-like angle is not used. Means: orange paint and table, across.

| condition | orange pixels | wood pixels | error across | error along | orange mean across | wood mean across |
|---|---|---|---|---|---|---|
| lampcool3_wood | 2905 | 15000 | 0.451 | 0.060 | -0.409 | -0.398 |
| lampcool6_wood | 2905 | 15000 | 0.402 | 0.030 | -0.445 | -0.495 |
| lampmid3_wood | 2905 | 15000 | 0.367 | 0.099 | -0.337 | -0.423 |
| lampmid6_wood | 2905 | 15000 | 0.190 | 0.067 | -0.378 | -0.657 |
| lampwarm3_wood | 2905 | 15000 | 0.293 | 0.168 | -0.425 | -0.582 |
| lampwarm6_wood | 2905 | 15000 | 0.094 | 0.066 | -0.361 | -0.721 |

### Rank 3's stop condition (PREREG: stop if pooled share < 0.80, or orange or blue paint share < 0.70)

- pooled 0.804; orange paint 0.389; blue paint 0.977.
- **FIRED: rank 3 stops.**

