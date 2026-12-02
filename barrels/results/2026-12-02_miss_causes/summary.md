# Why the barrels at the hard-light places are missed (2026-12-02)

Train frames only; today's `detect_frame`. Per frame (not placements). Script: `experiments/2026-12-02_miss_causes/run.py`.

| place | true barrels (per frame) | found | box off | missed |
|---|---|---|---|---|
| black table | 26 | 5 | 2 | 19 |
| wood desk (lamp) | 189 | 79 | 10 | 100 |
| ottoman | 60 | 32 | 2 | 26 |
| bathroom | 60 | 54 | 0 | 6 |

## black table

| frame | color | height px | body share | stripe share | stages 1-10 | stage 11 | note |
|---|---|---|---|---|---|---|---|
| window_black_close_02 | orange | 75 | 0.04 | 0.48 | color step: body color lost | too weak | best strength 1.00 (share passing), best share 0.85 |
| window_black_close_02 | blue | 59 | 0.22 | 0.01 | color step: stripe color lost | too weak | best strength 0.96 (share passing), best share 0.84 |
| window_black_cluster_01 | blue | 60 | 0.16 | 0.0 | color step: stripe color lost | too weak | best strength 1.10 (share passing), best share 0.89 |
| window_black_cluster_01 | orange | 54 | 0.06 | 0.16 | color step: body color lost | too weak | best strength 0.62 (share passing), best share 0.51 |
| window_black_cluster_01 | orange | 71 | 0.06 | 0.17 | color step: body color lost | too weak | best strength 1.08 (share passing), best share 0.63 |
| window_black_cluster_01 | blue | 74 | 0.21 | 0.02 | color step: stripe color lost | too weak | best strength 1.11 (share passing), best share 1.00 |
| window_black_clutter_02 | blue | 77 | 0.21 | 0.01 | color step: stripe color lost | refused: orange_min | strength 1.50; candidate |
| window_black_clutter_02 | orange | 32 | 0.01 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.07 |
| window_black_clutter_02 | orange | 103 | 0.1 | 0.21 | stages 1-10: barrel/kept | box off (found, fails strict) |  |
| window_black_far_01 | blue | 45 | 0.11 | 0.0 | color step: stripe color lost | too weak | best strength 0.97 (share passing), best share 0.89 |
| window_black_far_01 | orange | 45 | 0.06 | 0.25 | color step: body color lost | too weak | best strength 0.86 (share passing), best share 0.73 |
| window_black_far_01 | orange | 44 | 0.06 | 0.39 | color step: body color lost | box off (found, fails strict) |  |
| window_black_far_01 | blue | 50 | 0.24 | 0.05 | color step: stripe color lost | refused: orange_min | strength 1.37; candidate |
| window_black_held_01 | orange | 76 | 0.05 | 0.44 | color step: body color lost | too weak | best strength 0.97 (share passing), best share 0.82 |
| window_black_held_01 | blue | 62 | 0.17 | 0.0 | color step: stripe color lost | too weak | best strength 0.92 (share passing), best share 0.78 |
| window_black_occl_02 | blue | 117 | 0.13 | 0.05 | color step: stripe color lost | too weak | best strength 1.01 (share passing), best share 0.63 |
| window_black_occl_02 | orange | 56 | 0.01 | 0.08 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.23 |
| window_black_occl_03 | blue | 118 | 0.16 | 0.06 | color step: stripe color lost | too weak | best strength 1.03 (share passing), best share 0.63 |
| window_black_occl_03 | orange | 57 | 0.0 | 0.07 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| window_black_occl_04 | orange | 64 | 0.0 | 0.46 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.35 |
| window_black_touch_02 | orange | 83 | 0.12 | 0.34 | stages 1-10: stripe/width | refused: found_already | strength 1.46; candidate |

## wood desk (lamp)

| frame | color | height px | body share | stripe share | stages 1-10 | stage 11 | note |
|---|---|---|---|---|---|---|---|
| lampcool1_wood_close_01 | blue | 241 | 0.01 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_cluster_01 | blue | 51 | 0.0 | 0.19 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.19 |
| lampcool1_wood_cluster_01 | orange | 65 | 0.14 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.09 |
| lampcool1_wood_cluster_01 | blue | 57 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_cluster_01 | orange | 58 | 0.22 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_clutter_01 | orange | 105 | 0.1 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_clutter_01 | orange | 48 | 0.21 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.03 |
| lampcool1_wood_clutter_01 | blue | 35 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_clutter_01 | blue | 61 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_core_01 | orange | 141 | 0.05 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_core_01 | blue | 65 | 0.0 | 0.15 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_core_01 | orange | 62 | 0.22 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_core_01 | blue | 35 | 0.0 | 0.24 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_held_01 | blue | 145 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_occl_01 | blue | 45 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_occl_02 | orange | 45 | 0.22 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.11 |
| lampcool1_wood_occl_02 | blue | 96 | 0.0 | 0.09 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_occl_04 | orange | 58 | 0.24 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_occl_04 | blue | 93 | 0.0 | 0.19 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool1_wood_touch_02 | orange | 67 | 0.22 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.13 |
| lampcool1_wood_touch_02 | orange | 65 | 0.26 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.13 |
| lampcool3_wood_clutter_01 | blue | 35 | 0.09 | 0.46 | color step: body color lost | too weak | best strength 1.15 (share passing), best share 1.00 |
| lampcool3_wood_core_01 | orange | 141 | 0.18 | 0.0 | color step: stripe color lost | too weak | best strength 0.88 (share passing), best share 0.71 |
| lampcool3_wood_held_01 | blue | 145 | 0.13 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool3_wood_occl_01 | blue | 45 | 0.1 | 0.33 | stages 1-10: barrel/slice_not_full | refused: extent_top (wrong color) | strength 1.36; orange candidate |
| lampcool3_wood_occl_02 | orange | 45 | 0.05 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.32 |
| lampcool3_wood_occl_04 | blue | 93 | 0.11 | 0.5 | stages 1-10: barrel/kept | painted, box on an existing box | strength 1.62 |
| lampcool6_wood_cluster_01 | blue | 57 | 0.12 | 0.62 | stages 1-10: stripe/area | refused: found_already | strength 1.53; candidate |
| lampcool6_wood_clutter_01 | orange | 48 | 0.34 | 0.05 | color step: stripe color lost | refused: extent_top | strength 1.71; candidate |
| lampcool6_wood_core_01 | orange | 141 | 0.23 | 0.16 | stages 1-10: stripe/height | box off (found, fails strict) |  |
| lampcool6_wood_held_01 | blue | 145 | 0.02 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampcool6_wood_occl_01 | blue | 45 | 0.16 | 0.41 | stages 1-10: barrel/slice_not_full | refused: extent_top (wrong color) | strength 1.69; orange candidate |
| lampcool6_wood_occl_02 | blue | 96 | 0.21 | 0.53 | stages 1-10: barrel/kept | refused: found_already | strength 1.82; candidate |
| lampcool6_wood_occl_04 | orange | 56 | 0.07 | 0.18 | color step: body color lost | box off (found, fails strict) |  |
| lampcool6_wood_occl_04 | blue | 93 | 0.16 | 0.55 | stages 1-10: barrel/kept | refused: found_already | strength 1.80; candidate |
| lampcool6_wood_touch_02 | orange | 67 | 0.41 | 0.07 | color step: stripe color lost | refused: found_already | strength 1.86; candidate |
| lampcool6_wood_touch_02 | orange | 65 | 0.41 | 0.04 | color step: stripe color lost | box off (found, fails strict) |  |
| lampmid1_wood_close_01 | blue | 241 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_cluster_01 | blue | 51 | 0.0 | 0.22 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.14 |
| lampmid1_wood_cluster_01 | orange | 65 | 0.26 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.02 |
| lampmid1_wood_cluster_01 | blue | 57 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_cluster_01 | orange | 58 | 0.31 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.05 |
| lampmid1_wood_clutter_01 | orange | 105 | 0.13 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_clutter_01 | orange | 48 | 0.26 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_clutter_01 | blue | 35 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_clutter_01 | blue | 61 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_core_01 | orange | 141 | 0.08 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_core_01 | blue | 65 | 0.0 | 0.21 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.04 |
| lampmid1_wood_core_01 | orange | 62 | 0.28 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_core_01 | blue | 35 | 0.0 | 0.31 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_held_01 | blue | 145 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_occl_01 | blue | 45 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.05 |
| lampmid1_wood_occl_02 | orange | 45 | 0.24 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.15 |
| lampmid1_wood_occl_02 | blue | 96 | 0.0 | 0.09 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_occl_04 | orange | 58 | 0.22 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_occl_04 | blue | 93 | 0.0 | 0.13 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid1_wood_touch_02 | orange | 67 | 0.27 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.11 |
| lampmid1_wood_touch_02 | orange | 65 | 0.29 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.11 |
| lampmid3_wood_clutter_01 | orange | 48 | 0.36 | 0.0 | color step: stripe color lost | too weak | best strength 1.15 (share passing), best share 1.00 |
| lampmid3_wood_clutter_01 | blue | 35 | 0.0 | 0.5 | color step: body color lost | too weak | best strength 0.98 (share passing), best share 1.00 |
| lampmid3_wood_clutter_01 | blue | 61 | 0.0 | 0.37 | color step: body color lost | too weak | best strength 1.04 (share passing), best share 1.00 |
| lampmid3_wood_core_01 | orange | 141 | 0.19 | 0.0 | color step: stripe color lost | too weak | best strength 0.86 (share passing), best share 0.72 |
| lampmid3_wood_core_01 | blue | 35 | 0.0 | 0.38 | color step: body color lost | too weak | best strength 1.12 (share passing), best share 0.97 |
| lampmid3_wood_held_01 | blue | 145 | 0.03 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid3_wood_occl_01 | blue | 45 | 0.0 | 0.36 | color step: body color lost | refused: extent_top (wrong color) | strength 1.16; orange candidate |
| lampmid3_wood_occl_04 | orange | 58 | 0.08 | 0.01 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.14 |
| lampmid3_wood_touch_02 | orange | 67 | 0.4 | 0.0 | color step: stripe color lost | box off (found, fails strict) |  |
| lampmid6_wood_core_01 | orange | 141 | 0.43 | 0.0 | color step: stripe color lost | too weak | best strength 1.10 (share passing), best share 0.75 |
| lampmid6_wood_held_01 | blue | 145 | 0.01 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid6_wood_occl_01 | blue | 45 | 0.0 | 0.75 | color step: body color lost | refused: extent_top (wrong color) | strength 1.43; orange candidate |
| lampmid6_wood_occl_04 | orange | 58 | 0.12 | 0.02 | color step: stripe color lost | box off (found, fails strict) |  |
| lampmid6_wood_touch_02 | orange | 67 | 0.54 | 0.0 | color step: stripe color lost | box off (found, fails strict) |  |
| lampwarm1_wood_close_01 | blue | 241 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampwarm1_wood_cluster_01 | blue | 51 | 0.0 | 0.23 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.26 |
| lampwarm1_wood_cluster_01 | orange | 65 | 0.29 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.02 |
| lampwarm1_wood_cluster_01 | blue | 57 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampwarm1_wood_cluster_01 | orange | 58 | 0.35 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.07 |
| lampwarm1_wood_clutter_01 | orange | 105 | 0.15 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampwarm1_wood_clutter_01 | orange | 48 | 0.28 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampwarm1_wood_clutter_01 | blue | 35 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampwarm1_wood_clutter_01 | blue | 61 | 0.0 | 0.05 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampwarm1_wood_core_01 | orange | 141 | 0.09 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampwarm1_wood_core_01 | blue | 65 | 0.0 | 0.15 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.15 |
| lampwarm1_wood_core_01 | orange | 62 | 0.26 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.02 |
| lampwarm1_wood_core_01 | blue | 35 | 0.0 | 0.3 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.21 |
| lampwarm1_wood_held_01 | blue | 145 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampwarm1_wood_occl_01 | blue | 45 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.03 |
| lampwarm1_wood_occl_02 | orange | 45 | 0.21 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.11 |
| lampwarm1_wood_occl_02 | blue | 96 | 0.0 | 0.12 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampwarm1_wood_occl_04 | orange | 58 | 0.26 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampwarm1_wood_occl_04 | blue | 93 | 0.0 | 0.18 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.03 |
| lampwarm1_wood_touch_02 | orange | 67 | 0.36 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.18 |
| lampwarm1_wood_touch_02 | orange | 65 | 0.34 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.15 |
| lampwarm3_wood_cluster_01 | orange | 65 | 0.34 | 0.0 | color step: stripe color lost | refused: extent_bottom | strength 1.36; candidate |
| lampwarm3_wood_clutter_01 | blue | 35 | 0.0 | 0.62 | color step: body color lost | too weak | best strength 1.08 (share passing), best share 0.97 |
| lampwarm3_wood_clutter_01 | blue | 61 | 0.0 | 0.4 | color step: body color lost | too weak | best strength 1.02 (share passing), best share 1.00 |
| lampwarm3_wood_core_01 | orange | 141 | 0.11 | 0.0 | color step: stripe color lost | too weak | best strength 0.96 (share passing), best share 0.75 |
| lampwarm3_wood_held_01 | blue | 145 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampwarm3_wood_occl_01 | blue | 45 | 0.0 | 0.57 | color step: body color lost | refused: extent_top (wrong color) | strength 1.16; orange candidate |
| lampwarm3_wood_occl_02 | orange | 45 | 0.14 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.41 |
| lampwarm3_wood_occl_04 | orange | 58 | 0.08 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.16 |
| lampwarm3_wood_touch_02 | orange | 65 | 0.41 | 0.0 | color step: stripe color lost | box off (found, fails strict) |  |
| lampwarm6_wood_close_01 | blue | 241 | 0.3 | 0.01 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.03 |
| lampwarm6_wood_cluster_01 | orange | 58 | 0.58 | 0.0 | color step: stripe color lost | box off (found, fails strict) |  |
| lampwarm6_wood_clutter_01 | orange | 48 | 0.52 | 0.0 | color step: stripe color lost | refused: extent_bottom | strength 1.38; candidate |
| lampwarm6_wood_core_01 | orange | 141 | 0.47 | 0.0 | color step: stripe color lost | too weak | best strength 0.90 (share passing), best share 0.74 |
| lampwarm6_wood_held_01 | blue | 145 | 0.0 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampwarm6_wood_occl_01 | blue | 45 | 0.0 | 0.87 | color step: body color lost | refused: extent_top (wrong color) | strength 1.29; orange candidate |
| lampwarm6_wood_occl_02 | orange | 45 | 0.4 | 0.0 | color step: stripe color lost | box off (found, fails strict) |  |
| lampwarm6_wood_occl_04 | orange | 58 | 0.17 | 0.0 | color step: stripe color lost | box off (found, fails strict) |  |

## ottoman

| frame | color | height px | body share | stripe share | stages 1-10 | stage 11 | note |
|---|---|---|---|---|---|---|---|
| lampcool6_ottoman_close_01 | orange | 248 | 0.07 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.18 |
| lampcool6_ottoman_occl_02 | orange | 67 | 0.11 | 0.2 | stages 1-10: barrel/outline_unknown | too weak | best strength 1.15 (share passing), best share 0.62 |
| lampcool6_ottoman_touch_01 | blue | 69 | 0.33 | 0.16 | stages 1-10: stripe/area | painted, box on an existing box | strength 1.70 |
| lampmid3_ottoman_clutter_01 | blue | 95 | 0.17 | 0.2 | stages 1-10: half/thicker_than_body | box off (found, fails strict) |  |
| lampmid3_ottoman_clutter_01 | blue | 47 | 0.05 | 0.21 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.06 |
| lampmid3_ottoman_clutter_01 | orange | 95 | 0.21 | 0.01 | color step: stripe color lost | too weak | best strength 0.66 (share passing), best share 0.60 |
| lampmid3_ottoman_clutter_01 | orange | 73 | 0.24 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.43 |
| lampmid3_ottoman_core_01 | blue | 75 | 0.0 | 0.42 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.02 |
| lampmid3_ottoman_core_01 | orange | 145 | 0.28 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.18 |
| lampmid3_ottoman_core_01 | blue | 47 | 0.0 | 0.28 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid3_ottoman_core_01 | orange | 64 | 0.14 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.32 |
| lampmid3_ottoman_edge_01 | blue | 88 | 0.0 | 0.45 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid3_ottoman_edge_01 | orange | 92 | 0.16 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.10 |
| lampmid3_ottoman_occl_02 | orange | 67 | 0.21 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.28 |
| lampmid3_ottoman_touch_01 | blue | 69 | 0.0 | 0.29 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid3_ottoman_touch_01 | blue | 69 | 0.0 | 0.23 | color step: body color lost | no candidate | best strength 0.00 (share passing), best share 0.00 |
| lampmid3_ottoman_touch_01 | orange | 71 | 0.12 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.04 |
| lampmid6_ottoman_close_01 | orange | 248 | 0.1 | 0.0 | color step: body and stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.06 |
| lampmid6_ottoman_clutter_01 | blue | 47 | 0.15 | 0.25 | stages 1-10: stripe/height | too weak | best strength 0.89 (share passing), best share 0.57 |
| lampmid6_ottoman_edge_01 | blue | 88 | 0.13 | 0.04 | color step: stripe color lost | box off (found, fails strict) |  |
| lampmid6_ottoman_occl_02 | orange | 67 | 0.19 | 0.09 | color step: stripe color lost | too weak | best strength 1.09 (share passing), best share 0.60 |
| lampmid6_ottoman_touch_01 | blue | 69 | 0.22 | 0.22 | stages 1-10: stripe/area | painted, box on an existing box | strength 1.37 |
| lampwarm6_ottoman_close_01 | orange | 248 | 0.12 | 0.0 | color step: stripe color lost | no candidate | best strength 0.00 (share passing), best share 0.07 |
| lampwarm6_ottoman_clutter_01 | blue | 47 | 0.0 | 0.29 | color step: body color lost | too weak | best strength 0.65 (share passing), best share 0.57 |
| lampwarm6_ottoman_core_01 | orange | 145 | 0.24 | 0.0 | color step: stripe color lost | refused: found_already | strength 1.65; candidate |
| lampwarm6_ottoman_occl_02 | orange | 67 | 0.24 | 0.0 | color step: stripe color lost | too weak | best strength 0.95 (share passing), best share 0.64 |
| lampwarm6_ottoman_touch_01 | blue | 69 | 0.0 | 0.34 | color step: body color lost | too weak | best strength 0.98 (share passing), best share 0.67 |
| lampwarm6_ottoman_touch_01 | blue | 69 | 0.0 | 0.29 | color step: body color lost | too weak | best strength 1.04 (share passing), best share 0.76 |

## bathroom

| frame | color | height px | body share | stripe share | stages 1-10 | stage 11 | note |
|---|---|---|---|---|---|---|---|
| lampmid3_bathtile_edge_01 | blue | 69 | 0.0 | 0.8 | color step: body color lost | too weak | best strength 0.98 (share passing), best share 0.64 |
| lampmid3_bathtile_occl_02 | orange | 30 | 0.39 | 0.0 | color step: stripe color lost | too weak | best strength 0.90 (share passing), best share 0.64 |
| lampmid6_bathtile_edge_01 | blue | 69 | 0.0 | 0.86 | color step: body color lost | too weak | best strength 1.09 (share passing), best share 0.64 |
| lampmid6_bathtile_occl_02 | orange | 30 | 0.47 | 0.0 | color step: stripe color lost | too weak | best strength 1.02 (share passing), best share 0.67 |
| lampwarm6_bathtile_edge_01 | blue | 69 | 0.0 | 0.88 | color step: body color lost | too weak | best strength 0.87 (share passing), best share 0.62 |
| lampwarm6_bathtile_occl_02 | orange | 30 | 0.57 | 0.0 | color step: stripe color lost | too weak | best strength 0.82 (share passing), best share 0.74 |

## Grouped by cause (all four places)

| stages 1-10 | stage 11 | misses | black | wood | ottoman | bath |
|---|---|---|---|---|---|---|
| color step | no candidate | 93 | 4 | 74 | 15 | 0 |
| color step | too weak | 36 | 12 | 12 | 6 | 6 |
| color step | refused | 11 | 2 | 8 | 1 | 0 |
| color step | box off (found, fails strict) | 11 | 1 | 9 | 1 | 0 |
| stages 1-10 | refused | 6 | 1 | 5 | 0 | 0 |
| stages 1-10 | box off (found, fails strict) | 3 | 1 | 1 | 1 | 0 |
| stages 1-10 | painted, box on an existing box | 3 | 0 | 1 | 2 | 0 |
| stages 1-10 | too weak | 2 | 0 | 0 | 2 | 0 |

## Detailed reasons

| stages 1-10 reason | n |
|---|---|
| color step: stripe color lost | 71 |
| color step: body color lost | 43 |
| color step: body and stripe color lost | 37 |
| stages 1-10: barrel/kept | 4 |
| stages 1-10: stripe/area | 3 |
| stages 1-10: barrel/slice_not_full | 2 |
| stages 1-10: stripe/height | 2 |
| stages 1-10: barrel/outline_unknown | 1 |
| stages 1-10: half/thicker_than_body | 1 |
| stages 1-10: stripe/width | 1 |

| stage 11 reason | n |
|---|---|
| no candidate | 93 |
| too weak | 38 |
| box off (found, fails strict) | 14 |
| refused: extent_top (wrong color) | 6 |
| refused: found_already | 6 |
| painted, box on an existing box | 3 |
| refused: extent_bottom | 2 |
| refused: orange_min | 2 |
| refused: extent_top | 1 |

## The misses in six groups (each miss in exactly one, first group that fits; `misses.csv`, column `group`)

| group | misses | black | wood | ottoman | bath |
|---|---|---|---|---|---|
| 1 orange barrel: body painted, the blue stripe lost by the color step (dark or brown under the lamp); stage 11 no candidate (36) or too weak (12) | 53 | 0 | 38 | 12 | 3 |
| 2 too dark to read: under half the box above brightness 25 (stage 11's floor); all but one at the brightness-1 lamp or lampmid3 ottoman | 42 | 1 | 36 | 5 | 0 |
| 3 a contrast signal at the barrel, strength 0.6 to 1.15, under the 1.15 needed | 26 | 12 | 6 | 5 | 3 |
| 4 a contrast candidate refused (extent, orange_min) or blocked (a box already there, a re-run box on an existing box) | 15 | 3 | 10 | 2 | 0 |
| 5 readable, no contrast signal: a barrel held in the hand (6, off the table), close-ups (2), hidden (7) | 15 | 3 | 10 | 2 | 0 |
| 6 a box on the barrel that fails the strict rule | 14 | 2 | 10 | 2 | 0 |
| **all** | **165** | 18 | 110 | 28 | 6 |

(Per frame; the black table's 21 non-found barrels split 19 missed + 2 off, etc.)
