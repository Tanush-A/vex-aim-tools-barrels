# Stray boxes that come and go, C1s_shape beside C1s and today, noise cal (gated train frames, 11 runs each)

today 36, C1s 54, C1s_shape 42.

| place | today | C1s | C1s_shape | frames where C1s_shape has fewer | frames where it has more |
|---|---:|---:|---:|---:|---:|
| abp_gray | 5 | 4 | 4 | 0 | 0 |
| abp_white | 0 | 0 | 0 | 0 | 0 |
| campus_study | 0 | 0 | 0 | 0 | 0 |
| home_bathtile | 6 | 27 | 22 | 4 | 0 |
| home_black | 0 | 0 | 0 | 0 | 0 |
| home_glass | 11 | 12 | 10 | 1 | 1 |
| home_ottoman | 2 | 1 | 1 | 0 | 0 |
| home_white | 1 | 0 | 0 | 0 | 0 |
| home_wooddesk | 7 | 6 | 1 | 3 | 0 |
| uc_palewood | 4 | 4 | 4 | 0 | 0 |

Frames that differ (C1s -> C1s_shape):

- 4A8B_lampmid3_bathtile_edge_01 (home_bathtile): 6 -> 5
- 4A8B_lampmid3_bathtile_touch_01 (home_bathtile): 6 -> 4
- 4A8B_lampmid6_glass_occl_02 (home_glass): 1 -> 2
- 4A8B_lampwarm6_bathtile_edge_01 (home_bathtile): 1 -> 0
- 4A8B_lampwarm6_bathtile_touch_01 (home_bathtile): 1 -> 0
- 4A8B_lampwarm6_wood_cluster_01 (home_wooddesk): 2 -> 0
- 4A8B_lampwarm6_wood_core_01 (home_wooddesk): 1 -> 0
- 4A8B_lampwarm6_wood_occl_02 (home_wooddesk): 2 -> 0
- 4A8B_window_glass_occlx_16 (home_glass): 7 -> 4

By the step that drew them (bright / dim scenes):

| step | C1s | C1s_shape |
|---|---|---|
| stage 12 (alone or with another step) | 31 (6 / 25) | 19 (4 / 15) |
| stage 11 (contrast, frame edge) | 9 (1 / 8) | 9 (1 / 8) |
| stages 1-10 | 11 (5 / 6) | 11 (5 / 6) |
| body proposer | 3 (0 / 3) | 3 (0 / 3) |
| all | 54 (12 / 42) | 42 (10 / 32) |
