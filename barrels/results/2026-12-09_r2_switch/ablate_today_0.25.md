# Which robust measure does what: base `today`, q = 0.25 (a diagnosis on the clean train frames, per frame, not the pass rule)

| measures switched on | found, per frame | gained | lost | boxes off a barrel | on clean empty frames | found, brightness 1 left out |
|---|---|---|---|---|---|---|
| none (the base) | 362 | 0 | 0 | 13 | 0 | 362 |
| rows only | 362 | 4 | 4 | 15 | 0 | 362 |
| | | lampcool6_wood_core_01, lampmid3_wood_touch_02, lampmid6_wood_touch_02, lampwarm3_wood_touch_02 | both_abpgray_edge_01, lampmid6_wood_clutter_01, lampwarm6_wood_touch_02, overheaddim_palewood_core_01 | | | |
| columns only | 362 | 1 | 1 | 13 | 0 | 362 |
| | | lampmid6_ottoman_touch_01 | window_black_occl_04 | | | |
| piece box only | 362 | 1 | 1 | 12 | 0 | 362 |
| | | lampwarm6_ottoman_core_01 | lampmid3_ottoman_close_01 | | | |
| cap box only | 361 | 0 | 1 | 13 | 0 | 361 |
| | |  | window_light_occl_02 | | | |
| rows + columns | 362 | 5 | 5 | 16 | 0 | 362 |
| | | lampcool6_wood_core_01, lampmid3_wood_touch_02, lampmid6_ottoman_touch_01, lampmid6_wood_touch_02, lampwarm3_wood_touch_02 | both_abpgray_edge_01, lampmid6_wood_clutter_01, lampwarm6_wood_touch_02, overheaddim_palewood_core_01, window_black_occl_04 | | | |
| all four | 361 | 6 | 7 | 15 | 0 | 361 |
| | | lampcool6_wood_core_01, lampmid3_wood_touch_02, lampmid6_ottoman_touch_01, lampmid6_wood_touch_02, lampwarm3_wood_touch_02, lampwarm6_ottoman_core_01 | both_abpgray_edge_01, lampmid3_ottoman_close_01, lampmid6_wood_clutter_01, lampwarm6_wood_touch_02, overheaddim_palewood_core_01, window_black_occl_04, window_light_occl_02 | | | |
