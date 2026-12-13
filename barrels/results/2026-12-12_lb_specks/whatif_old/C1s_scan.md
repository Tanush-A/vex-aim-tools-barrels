# What stage 12 alone would add under each rule, C1s, noise old (25 gated train frames, only those with a stage 12 box in some run, 11 runs each)

Stage 12 alone is run again from the stored masks and boxes (whatif.py); what runs after stage 12 in the version is not. Not a judged run.

| rule | barrels only stage 12 finds (distinct) | kept of the version's | their found runs | on the clean photo | stray boxes of stage 12 (distinct) | that come and go | stray boxes, all runs | on the clean photo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| none `{}` | 20 | 20 of 20 | 115 | 7 | 15 | 14 | 62 | 4 |
| c05 `{"core": 0.5}` | 16 | 16 of 20 | 90 | 7 | 5 | 4 | 22 | 1 |
| c10 `{"core": 1.0}` | 5 | 5 of 20 | 21 | 1 | 4 | 3 | 20 | 1 |
| u05 `{"core": 0.5, "of": "union"}` | 17 | 17 of 20 | 98 | 7 | 9 | 8 | 27 | 3 |
| u10 `{"core": 1.0, "of": "union"}` | 10 | 10 of 20 | 44 | 4 | 6 | 5 | 23 | 2 |
| s0 `{"floor_w": 16}` | 17 | 17 of 20 | 90 | 7 | 4 | 3 | 20 | 1 |
| s0u `{"floor_w": 16, "of": "union"}` | 18 | 18 of 20 | 99 | 7 | 7 | 6 | 24 | 3 |
| s0c05 `{"floor_w": 16, "core": 0.5}` | 16 | 16 of 20 | 89 | 7 | 4 | 3 | 20 | 1 |
| fit `{"fit": [1.2, 1.15]}` | 20 | 20 of 20 | 115 | 7 | 10 | 9 | 43 | 3 |
| c05fit `{"core": 0.5, "fit": [1.2, 1.15]}` | 16 | 16 of 20 | 90 | 7 | 1 | 0 | 11 | 1 |
| s0fit `{"floor_w": 16, "fit": [1.2, 1.15]}` | 17 | 17 of 20 | 90 | 7 | 1 | 0 | 11 | 1 |
| s0c05fit `{"floor_w": 16, "core": 0.5, "fit": [1.2, 1.15]}` | 16 | 16 of 20 | 89 | 7 | 1 | 0 | 11 | 1 |
| fill3 `{"fill": 0.3}` | 18 | 18 of 20 | 90 | 7 | 7 | 6 | 24 | 2 |
| fill5 `{"fill": 0.5}` | 15 | 15 of 20 | 69 | 6 | 3 | 3 | 10 | 0 |
| t35 `{"table": 0.35}` | 18 | 18 of 20 | 108 | 6 | 15 | 14 | 61 | 4 |
| t50 `{"table": 0.5}` | 15 | 15 of 20 | 82 | 5 | 12 | 11 | 58 | 4 |

- none: barrels by place {'home_wooddesk': 2, 'home_ottoman': 3, 'home_bathtile': 1, 'uc_palewood': 1, 'home_black': 13}; strays by place {'home_bathtile': 11, 'home_glass': 2, 'home_wooddesk': 2}
- c05: barrels by place {'home_wooddesk': 2, 'home_bathtile': 1, 'home_ottoman': 1, 'home_black': 12}; strays by place {'home_bathtile': 3, 'home_wooddesk': 2}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampcool6_ottoman_clutter_01|3', 1), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_overheaddim_palewood_edge_01|0', 1), ('4A8B_window_black_held_01|1', 5)]
- c10: barrels by place {'home_bathtile': 1, 'home_ottoman': 1, 'home_black': 3}; strays by place {'home_bathtile': 2, 'home_wooddesk': 2}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampcool3_wood_occl_02|0', 9), ('4A8B_lampcool6_ottoman_clutter_01|3', 1), ('4A8B_lampcool6_wood_clutter_01|1', 8), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_overheaddim_palewood_edge_01|0', 1), ('4A8B_window_black_cluster_01|0', 6), ('4A8B_window_black_cluster_01|1', 6), ('4A8B_window_black_clutter_02|0', 6), ('4A8B_window_black_far_01|0', 11), ('4A8B_window_black_far_01|1', 3), ('4A8B_window_black_far_01|3', 4), ('4A8B_window_black_held_01|1', 5), ('4A8B_window_black_occl_02|1', 9), ('4A8B_window_black_occl_03|1', 10), ('4A8B_window_black_touch_02|1', 1)]
- u05: barrels by place {'home_wooddesk': 2, 'home_ottoman': 2, 'home_bathtile': 1, 'home_black': 12}; strays by place {'home_bathtile': 6, 'home_glass': 1, 'home_wooddesk': 2}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_overheaddim_palewood_edge_01|0', 1), ('4A8B_window_black_held_01|1', 5)]
- u10: barrels by place {'home_wooddesk': 1, 'home_bathtile': 1, 'home_ottoman': 1, 'home_black': 7}; strays by place {'home_bathtile': 3, 'home_glass': 1, 'home_wooddesk': 2}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampcool3_wood_occl_02|0', 9), ('4A8B_lampcool6_ottoman_clutter_01|3', 1), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_overheaddim_palewood_edge_01|0', 1), ('4A8B_window_black_cluster_01|1', 6), ('4A8B_window_black_far_01|0', 11), ('4A8B_window_black_held_01|1', 5), ('4A8B_window_black_occl_02|1', 9), ('4A8B_window_black_occl_03|1', 10), ('4A8B_window_black_touch_02|1', 1)]
- s0: barrels by place {'home_wooddesk': 2, 'home_ottoman': 2, 'home_bathtile': 1, 'home_black': 12}; strays by place {'home_bathtile': 2, 'home_wooddesk': 2}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_overheaddim_palewood_edge_01|0', 1), ('4A8B_window_black_held_01|1', 5)]
- s0u: barrels by place {'home_wooddesk': 2, 'home_ottoman': 3, 'home_bathtile': 1, 'home_black': 12}; strays by place {'home_bathtile': 4, 'home_glass': 1, 'home_wooddesk': 2}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_overheaddim_palewood_edge_01|0', 1), ('4A8B_window_black_held_01|1', 5)]
- s0c05: barrels by place {'home_wooddesk': 2, 'home_bathtile': 1, 'home_ottoman': 1, 'home_black': 12}; strays by place {'home_bathtile': 2, 'home_wooddesk': 2}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampcool6_ottoman_clutter_01|3', 1), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_overheaddim_palewood_edge_01|0', 1), ('4A8B_window_black_held_01|1', 5)]
- fit: barrels by place {'home_wooddesk': 2, 'home_ottoman': 3, 'home_bathtile': 1, 'uc_palewood': 1, 'home_black': 13}; strays by place {'home_bathtile': 8, 'home_glass': 2}
- c05fit: barrels by place {'home_wooddesk': 2, 'home_bathtile': 1, 'home_ottoman': 1, 'home_black': 12}; strays by place {'home_bathtile': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampcool6_ottoman_clutter_01|3', 1), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_overheaddim_palewood_edge_01|0', 1), ('4A8B_window_black_held_01|1', 5)]
- s0fit: barrels by place {'home_wooddesk': 2, 'home_ottoman': 2, 'home_bathtile': 1, 'home_black': 12}; strays by place {'home_bathtile': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_overheaddim_palewood_edge_01|0', 1), ('4A8B_window_black_held_01|1', 5)]
- s0c05fit: barrels by place {'home_wooddesk': 2, 'home_bathtile': 1, 'home_ottoman': 1, 'home_black': 12}; strays by place {'home_bathtile': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampcool6_ottoman_clutter_01|3', 1), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_overheaddim_palewood_edge_01|0', 1), ('4A8B_window_black_held_01|1', 5)]
- fill3: barrels by place {'home_wooddesk': 2, 'home_ottoman': 3, 'home_bathtile': 1, 'uc_palewood': 1, 'home_black': 11}; strays by place {'home_bathtile': 4, 'home_glass': 1, 'home_wooddesk': 2}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_window_black_occl_02|1', 9), ('4A8B_window_black_occl_03|1', 10)]
- fill5: barrels by place {'home_wooddesk': 2, 'home_ottoman': 2, 'home_bathtile': 1, 'uc_palewood': 1, 'home_black': 9}; strays by place {'home_bathtile': 2, 'home_wooddesk': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampcool6_ottoman_clutter_01|3', 1), ('4A8B_window_black_clutter_02|2', 5), ('4A8B_window_black_held_01|1', 5), ('4A8B_window_black_occl_02|1', 9), ('4A8B_window_black_occl_03|1', 10)]
- t35: barrels by place {'home_wooddesk': 2, 'home_ottoman': 2, 'home_bathtile': 1, 'home_black': 13}; strays by place {'home_bathtile': 11, 'home_glass': 2, 'home_wooddesk': 2}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampwarm6_ottoman_core_01|1', 6), ('4A8B_overheaddim_palewood_edge_01|0', 1)]
- t50: barrels by place {'home_ottoman': 1, 'home_bathtile': 1, 'home_black': 13}; strays by place {'home_bathtile': 11, 'home_glass': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampcool3_wood_occl_02|0', 9), ('4A8B_lampcool6_wood_clutter_01|1', 8), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_lampwarm6_ottoman_core_01|1', 6), ('4A8B_overheaddim_palewood_edge_01|0', 1)]

## Option 2, measuring: the table's color against the barrel colors stage 12 reads (distance to the nearer one, as a share of d)

| place | frames x runs with stage 12 | two colors referenced | table read | nearest share: 10 / 50 / 90 % | barrels only stage 12 finds, box-runs | of them table within 0.35 / 0.5 | stray boxes of stage 12, box-runs | of them table within 0.35 / 0.5 |
|---|---:|---:|---:|---|---:|---|---:|---|
| home_bathtile | 77 | 77 | 77 | 0.53 / 0.55 / 0.64 | 1 | 0 / 0 | 57 | 0 / 0 |
| home_black | 74 | 58 | 58 | 0.73 / 0.78 / 0.96 | 80 | 0 / 0 | 0 | 0 / 0 |
| home_glass | 21 | 21 | 21 | 0.42 / 0.51 / 0.51 | 0 | 0 / 0 | 2 | 0 / 1 |
| home_ottoman | 33 | 33 | 33 | 0.29 / 0.47 / 0.56 | 16 | 6 / 15 | 0 | 0 / 0 |
| home_wooddesk | 44 | 44 | 44 | 0.36 / 0.41 / 0.44 | 17 | 0 / 17 | 3 | 1 / 3 |
| uc_palewood | 22 | 22 | 22 | 0.14 / 0.26 / 0.26 | 1 | 1 / 1 | 0 | 0 / 0 |
| all | 271 | 255 | 255 | 0.29 / 0.53 / 0.80 | 115 | 7 / 33 | 62 | 1 / 4 |
