# M4: what the occluder-edge rule said on every stripe it was asked about

Made by `experiments/2026-12-20_m4_hidden/rule_look.py` (diagnostics after the judged run). An end is cut when one of its two bands
has at least 0.6 of its rows on a straight line, leaning at most 0.5 px a row, crossed by barrel color in at most 0.1 of the barrel's
rows, and within max(3 px, 0.15 W) of the seen part. The rule places a box only when exactly one end is cut.

## `No-correction+occluder-edge` (15 frames)

| frame | stripe | left end: above; below | right end: above; below | cut (left, right) | the box it places |
|---|---|---|---|---|---|
| `lampcool6_glass_occl_02` | orange [563, 131, 572, 156] thin | rows on the line 0.86, lean -0.18, crossed 0.79, gap -2.3 px; rows on the line 0.29, lean +0.00, crossed 0.00, gap 7.0 px | rows on the line 0.81, lean -0.18, crossed 0.76, gap -2.2 px; no line (21 rows) | (False, False) | none |
| `lampcool6_glass_occl_02` | blue [560, 123, 570, 130] | no line (15 rows); rows on the line 0.47, lean +0.32, crossed 0.00, gap 11.6 px | rows on the line 0.67, lean -0.17, crossed 0.43, gap 1.3 px; rows on the line 0.07, lean +0.00, crossed 1.00, gap -2.0 px | (False, False) | none |
| `lampcool6_ottoman_occl_02` | orange [233, 158, 246, 169] thin | rows on the line 0.27, lean -0.15, crossed 0.38, gap -2.1 px; no line (26 rows) | rows on the line 0.92, lean -0.00, crossed 0.08, gap 24.0 px; rows on the line 1.00, lean +0.09, crossed 0.00, gap 0.7 px | (False, True) | strict on a found barrel |
| `lampcool6_wood_touch_02` | orange [206, 159, 224, 168] | rows on the line 0.96, lean +0.09, crossed 0.47, gap -2.4 px; no line (26 rows) | rows on the line 1.00, lean +0.02, crossed 0.62, gap 1.2 px; no line (26 rows) | (False, False) | none |
| `lampmid3_glass_occl_02` | orange [561, 144, 577, 156] | rows on the line 0.68, lean -0.03, crossed 0.61, gap -1.3 px; rows on the line 0.46, lean -0.16, crossed 0.00, gap 10.7 px | rows on the line 0.46, lean -0.47, crossed 0.68, gap -2.8 px; no line (22 rows) | (False, False) | none |
| `lampmid3_glass_occl_02` | orange [560, 132, 576, 140] | rows on the line 0.67, lean -0.09, crossed 0.42, gap -2.1 px; rows on the line 0.67, lean -0.67, crossed 0.75, gap -2.0 px | rows on the line 0.72, lean -0.32, crossed 0.39, gap -2.1 px; no line (18 rows) | (False, False) | none |
| `lampmid3_ottoman_clutter_01` | orange [377, 185, 396, 206] thin | no line (34 rows); no line (34 rows) | no line (34 rows); no line (34 rows) | (False, False) | none |
| `lampmid6_wood_cluster_01` | orange [120, 155, 144, 173] | no line (26 rows); no line (26 rows) | no line (26 rows); no line (26 rows) | (False, False) | none |
| `lampmid6_wood_cluster_01` | orange [272, 150, 320, 164] | no line (24 rows); no line (24 rows) | rows on the line 1.00, lean -0.05, crossed 1.00, gap -2.5 px; no line (24 rows) | (False, False) | none |
| `lampmid6_wood_cluster_01` | orange [224, 149, 272, 181] | rows on the line 1.00, lean +0.07, crossed 1.00, gap -2.4 px; no line (28 rows) | no line (28 rows); no line (28 rows) | (False, False) | none |
| `lampwarm6_glass_neg_02` | orange [587, 136, 598, 160] thin | rows on the line 0.59, lean -0.06, crossed 0.30, gap 5.9 px; no line (22 rows) | rows on the line 0.00, lean -0.06, crossed 0.70, gap -2.3 px; no line (22 rows) | (False, False) | none |
| `lampwarm6_glass_occl_02` | orange [584, 136, 598, 160] thin | rows on the line 0.86, lean -0.13, crossed 0.21, gap 17.8 px; no line (22 rows) | rows on the line 0.18, lean +0.16, crossed 0.79, gap -1.5 px; no line (22 rows) | (False, False) | none |
| `overheaddim_palewood_close_01` | orange [295, 417, 328, 478] thin | rows on the line 0.04, lean +0.88, crossed 1.00, gap -2.5 px; no line | no line (102 rows); no line | (False, False) | none |
| `overheaddim_palewood_occl_02` | orange [368, 135, 384, 144] | rows on the line 1.00, lean -0.19, crossed 0.00, gap 16.6 px; rows on the line 0.37, lean +0.10, crossed 0.00, gap 2.0 px | no line (19 rows); no line (19 rows) | (False, False) | none |
| `window_abpwhite_occlx_02` | orange [127, 142, 139, 153] thin | rows on the line 1.00, lean +0.16, crossed 0.00, gap -0.7 px; rows on the line 1.00, lean +0.14, crossed 0.00, gap -0.6 px | no line (22 rows); rows on the line 1.00, lean +0.14, crossed 1.00, gap -2.3 px | (True, False) | gain |
| `window_abpwhite_occlx_03` | orange [104, 143, 118, 154] | rows on the line 1.00, lean +0.16, crossed 0.83, gap -2.4 px; no line (22 rows) | rows on the line 1.00, lean +0.16, crossed 0.27, gap -2.2 px; rows on the line 0.36, lean +0.50, crossed 0.96, gap -2.2 px | (False, False) | none |
| `window_black_occl_02` | blue [276, 212, 291, 234] thin | rows on the line 0.28, lean +0.45, crossed 0.96, gap -2.2 px; no line (43 rows) | rows on the line 0.47, lean -0.21, crossed 0.17, gap 20.3 px; no line (43 rows) | (False, False) | none |
| `window_black_occl_03` | blue [276, 211, 294, 234] thin | rows on the line 0.16, lean +0.88, crossed 0.30, gap 34.5 px; no line (43 rows) | rows on the line 0.74, lean +0.22, crossed 0.67, gap -0.4 px; no line (43 rows) | (False, False) | none |
| `window_light_occl_01` | blue [418, 135, 427, 144] thin | no line (19 rows); rows on the line 1.00, lean +0.05, crossed 1.00, gap -0.5 px | no line (19 rows); rows on the line 1.00, lean +0.05, crossed 0.90, gap -2.4 px | (False, False) | none |

Boxes placed, by kind: gain 1, none 17, strict on a found barrel 1.

## `No-correction+occluder-edge-slack` (15 frames)

| frame | stripe | left end: above; below | right end: above; below | cut (left, right) | the box it places |
|---|---|---|---|---|---|
| `lampcool6_glass_occl_02` | orange [563, 131, 572, 156] thin | rows on the line 0.86, lean -0.18, crossed 0.76, gap -2.3 px; rows on the line 0.29, lean +0.00, crossed 0.00, gap 7.0 px | rows on the line 0.81, lean -0.18, crossed 0.72, gap -2.2 px; no line (21 rows) | (False, False) | none |
| `lampcool6_glass_occl_02` | blue [560, 123, 570, 130] | no line (15 rows); rows on the line 0.47, lean +0.32, crossed 0.00, gap 11.6 px | rows on the line 0.67, lean -0.17, crossed 0.43, gap 1.3 px; rows on the line 0.07, lean +0.00, crossed 0.94, gap -2.0 px | (False, False) | none |
| `lampcool6_ottoman_occl_02` | orange [233, 158, 246, 169] thin | rows on the line 0.27, lean -0.15, crossed 0.16, gap -2.1 px; no line (26 rows) | rows on the line 0.92, lean -0.00, crossed 0.08, gap 24.0 px; rows on the line 1.00, lean +0.09, crossed 0.00, gap 0.7 px | (False, True) | strict on a found barrel |
| `lampcool6_wood_touch_02` | orange [206, 159, 224, 168] | rows on the line 0.96, lean +0.09, crossed 0.47, gap -2.4 px; no line (26 rows) | rows on the line 1.00, lean +0.02, crossed 0.62, gap 1.2 px; no line (26 rows) | (False, False) | none |
| `lampmid3_glass_occl_02` | orange [561, 144, 577, 156] | rows on the line 0.68, lean -0.03, crossed 0.58, gap -1.3 px; rows on the line 0.46, lean -0.16, crossed 0.00, gap 10.7 px | rows on the line 0.46, lean -0.47, crossed 0.65, gap -2.8 px; no line (22 rows) | (False, False) | none |
| `lampmid3_glass_occl_02` | orange [560, 132, 576, 140] | rows on the line 0.67, lean -0.09, crossed 0.42, gap -2.1 px; rows on the line 0.67, lean -0.67, crossed 0.70, gap -2.0 px | rows on the line 0.72, lean -0.32, crossed 0.31, gap -2.1 px; no line (18 rows) | (False, False) | none |
| `lampmid3_ottoman_clutter_01` | orange [377, 185, 396, 206] thin | no line (34 rows); no line (34 rows) | no line (34 rows); no line (34 rows) | (False, False) | none |
| `lampmid6_wood_cluster_01` | orange [120, 155, 144, 173] | no line (26 rows); no line (26 rows) | no line (26 rows); no line (26 rows) | (False, False) | none |
| `lampmid6_wood_cluster_01` | orange [272, 150, 320, 164] | no line (24 rows); no line (24 rows) | rows on the line 1.00, lean -0.05, crossed 1.00, gap -2.5 px; no line (24 rows) | (False, False) | none |
| `lampmid6_wood_cluster_01` | orange [224, 149, 272, 181] | rows on the line 1.00, lean +0.07, crossed 1.00, gap -2.4 px; no line (28 rows) | no line (28 rows); no line (28 rows) | (False, False) | none |
| `lampwarm6_glass_neg_02` | orange [587, 136, 598, 160] thin | rows on the line 0.59, lean -0.06, crossed 0.27, gap 5.9 px; no line (22 rows) | rows on the line 0.00, lean -0.06, crossed 0.70, gap -2.3 px; no line (22 rows) | (False, False) | none |
| `lampwarm6_glass_occl_02` | orange [584, 136, 598, 160] thin | rows on the line 0.86, lean -0.13, crossed 0.21, gap 17.8 px; no line (22 rows) | rows on the line 0.18, lean +0.16, crossed 0.79, gap -1.5 px; no line (22 rows) | (False, False) | none |
| `overheaddim_palewood_close_01` | orange [295, 417, 328, 478] thin | rows on the line 0.04, lean +0.88, crossed 1.00, gap -2.5 px; no line | no line (102 rows); no line | (False, False) | none |
| `overheaddim_palewood_occl_02` | orange [368, 135, 384, 144] | rows on the line 1.00, lean -0.19, crossed 0.00, gap 16.6 px; rows on the line 0.37, lean +0.10, crossed 0.00, gap 2.0 px | no line (19 rows); no line (19 rows) | (False, False) | none |
| `window_abpwhite_occlx_02` | orange [127, 142, 139, 153] thin | rows on the line 1.00, lean +0.16, crossed 0.00, gap -0.7 px; rows on the line 1.00, lean +0.14, crossed 0.00, gap -0.6 px | no line (22 rows); rows on the line 1.00, lean +0.14, crossed 1.00, gap -2.3 px | (True, False) | gain |
| `window_abpwhite_occlx_03` | orange [104, 143, 118, 154] | rows on the line 1.00, lean +0.16, crossed 0.83, gap -2.4 px; no line (22 rows) | rows on the line 1.00, lean +0.16, crossed 0.00, gap -2.2 px; rows on the line 0.36, lean +0.50, crossed 0.96, gap -2.2 px | (False, True) | gain |
| `window_black_occl_02` | blue [276, 212, 291, 234] thin | rows on the line 0.28, lean +0.45, crossed 0.96, gap -2.2 px; no line (43 rows) | rows on the line 0.47, lean -0.21, crossed 0.15, gap 20.3 px; no line (43 rows) | (False, False) | none |
| `window_black_occl_03` | blue [276, 211, 294, 234] thin | rows on the line 0.16, lean +0.88, crossed 0.30, gap 34.5 px; no line (43 rows) | rows on the line 0.74, lean +0.22, crossed 0.67, gap -0.4 px; no line (43 rows) | (False, False) | none |
| `window_light_occl_01` | blue [418, 135, 427, 144] thin | no line (19 rows); rows on the line 1.00, lean +0.05, crossed 1.00, gap -0.5 px | no line (19 rows); rows on the line 1.00, lean +0.05, crossed 0.74, gap -2.4 px | (False, False) | none |

Boxes placed, by kind: gain 2, none 16, strict on a found barrel 1.

