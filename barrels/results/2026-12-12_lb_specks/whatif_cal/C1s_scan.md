# What stage 12 alone would add under each rule, C1s, noise cal (27 gated train frames, only those with a stage 12 box in some run, 11 runs each)

Stage 12 alone is run again from the stored masks and boxes (whatif.py); what runs after stage 12 in the version is not. Not a judged run.

| rule | barrels only stage 12 finds (distinct) | kept of the version's | their found runs | on the clean photo | stray boxes of stage 12 (distinct) | that come and go | stray boxes, all runs | on the clean photo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| none `{}` | 21 | 21 of 21 | 113 | 7 | 32 | 31 | 113 | 4 |
| c05 `{"core": 0.5}` | 17 | 17 of 21 | 87 | 7 | 17 | 17 | 41 | 1 |
| c10 `{"core": 1.0}` | 8 | 8 of 21 | 24 | 1 | 13 | 13 | 29 | 1 |
| u05 `{"core": 0.5, "of": "union"}` | 17 | 17 of 21 | 92 | 7 | 20 | 20 | 49 | 3 |
| u10 `{"core": 1.0, "of": "union"}` | 12 | 12 of 21 | 50 | 4 | 16 | 16 | 35 | 2 |
| s0 `{"floor_w": 16}` | 17 | 17 of 21 | 81 | 7 | 12 | 12 | 31 | 1 |
| s0u `{"floor_w": 16, "of": "union"}` | 18 | 18 of 21 | 91 | 7 | 18 | 18 | 45 | 3 |
| s0c05 `{"floor_w": 16, "core": 0.5}` | 17 | 17 of 21 | 80 | 7 | 12 | 12 | 31 | 1 |
| fit `{"fit": [1.2, 1.15]}` | 20 | 20 of 21 | 114 | 7 | 20 | 19 | 54 | 3 |
| c05fit `{"core": 0.5, "fit": [1.2, 1.15]}` | 16 | 16 of 21 | 89 | 7 | 3 | 3 | 11 | 1 |
| s0fit `{"floor_w": 16, "fit": [1.2, 1.15]}` | 16 | 16 of 21 | 81 | 7 | 2 | 2 | 9 | 1 |
| s0c05fit `{"floor_w": 16, "core": 0.5, "fit": [1.2, 1.15]}` | 16 | 16 of 21 | 80 | 7 | 2 | 2 | 9 | 1 |
| fill3 `{"fill": 0.3}` | 19 | 19 of 21 | 98 | 7 | 14 | 13 | 41 | 2 |
| fill5 `{"fill": 0.5}` | 17 | 17 of 21 | 80 | 6 | 7 | 7 | 19 | 0 |
| t35 `{"table": 0.35}` | 19 | 19 of 21 | 107 | 6 | 32 | 31 | 110 | 4 |
| t50 `{"table": 0.5}` | 16 | 16 of 21 | 87 | 5 | 27 | 26 | 99 | 4 |

- none: barrels by place {'home_wooddesk': 1, 'home_ottoman': 4, 'home_bathtile': 2, 'uc_palewood': 1, 'home_black': 13}; strays by place {'home_bathtile': 21, 'home_glass': 6, 'home_wooddesk': 5}
- c05: barrels by place {'home_wooddesk': 1, 'home_ottoman': 2, 'home_bathtile': 2, 'home_black': 12}; strays by place {'home_bathtile': 8, 'home_wooddesk': 6, 'home_glass': 3}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_lampmid3_ottoman_clutter_01|3', 2), ('4A8B_overheaddim_palewood_edge_01|0', 3), ('4A8B_window_black_held_01|1', 3)]
- c10: barrels by place {'home_bathtile': 1, 'home_ottoman': 1, 'home_black': 6}; strays by place {'home_bathtile': 3, 'home_glass': 4, 'home_wooddesk': 6}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampcool3_wood_occl_02|0', 9), ('4A8B_lampcool6_ottoman_clutter_01|1', 4), ('4A8B_lampmid3_bathtile_clutter_01|1', 1), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_lampmid3_ottoman_clutter_01|3', 2), ('4A8B_overheaddim_palewood_edge_01|0', 3), ('4A8B_window_black_far_01|0', 11), ('4A8B_window_black_far_01|1', 2), ('4A8B_window_black_far_01|3', 2), ('4A8B_window_black_held_01|1', 3), ('4A8B_window_black_occl_02|1', 3), ('4A8B_window_black_occl_03|1', 10), ('4A8B_window_black_touch_02|1', 5)]
- u05: barrels by place {'home_wooddesk': 1, 'home_ottoman': 2, 'home_bathtile': 2, 'home_black': 12}; strays by place {'home_bathtile': 9, 'home_glass': 6, 'home_wooddesk': 5}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_lampmid3_ottoman_clutter_01|3', 2), ('4A8B_overheaddim_palewood_edge_01|0', 3), ('4A8B_window_black_held_01|1', 3)]
- u10: barrels by place {'home_bathtile': 2, 'home_ottoman': 1, 'home_black': 9}; strays by place {'home_bathtile': 5, 'home_glass': 6, 'home_wooddesk': 5}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampcool3_wood_occl_02|0', 9), ('4A8B_lampcool6_ottoman_clutter_01|1', 4), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_lampmid3_ottoman_clutter_01|3', 2), ('4A8B_overheaddim_palewood_edge_01|0', 3), ('4A8B_window_black_far_01|0', 11), ('4A8B_window_black_held_01|1', 3), ('4A8B_window_black_occl_02|1', 3), ('4A8B_window_black_occl_03|1', 10)]
- s0: barrels by place {'home_wooddesk': 1, 'home_ottoman': 2, 'home_bathtile': 2, 'home_black': 12}; strays by place {'home_bathtile': 3, 'home_wooddesk': 6, 'home_glass': 3}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_lampmid3_ottoman_clutter_01|3', 2), ('4A8B_overheaddim_palewood_edge_01|0', 3), ('4A8B_window_black_held_01|1', 3)]
- s0u: barrels by place {'home_wooddesk': 1, 'home_ottoman': 3, 'home_bathtile': 2, 'home_black': 12}; strays by place {'home_bathtile': 7, 'home_glass': 6, 'home_wooddesk': 5}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampmid3_ottoman_clutter_01|3', 2), ('4A8B_overheaddim_palewood_edge_01|0', 3), ('4A8B_window_black_held_01|1', 3)]
- s0c05: barrels by place {'home_wooddesk': 1, 'home_ottoman': 2, 'home_bathtile': 2, 'home_black': 12}; strays by place {'home_bathtile': 3, 'home_wooddesk': 6, 'home_glass': 3}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_lampmid3_ottoman_clutter_01|3', 2), ('4A8B_overheaddim_palewood_edge_01|0', 3), ('4A8B_window_black_held_01|1', 3)]
- fit: barrels by place {'home_wooddesk': 1, 'home_ottoman': 4, 'home_bathtile': 1, 'uc_palewood': 1, 'home_black': 13}; strays by place {'home_bathtile': 16, 'home_glass': 4}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampmid3_bathtile_clutter_01|1', 1)]
- c05fit: barrels by place {'home_wooddesk': 1, 'home_ottoman': 2, 'home_bathtile': 1, 'home_black': 12}; strays by place {'home_bathtile': 2, 'home_glass': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampmid3_bathtile_clutter_01|1', 1), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_lampmid3_ottoman_clutter_01|3', 2), ('4A8B_overheaddim_palewood_edge_01|0', 3), ('4A8B_window_black_held_01|1', 3)]
- s0fit: barrels by place {'home_wooddesk': 1, 'home_ottoman': 2, 'home_bathtile': 1, 'home_black': 12}; strays by place {'home_bathtile': 1, 'home_glass': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampmid3_bathtile_clutter_01|1', 1), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_lampmid3_ottoman_clutter_01|3', 2), ('4A8B_overheaddim_palewood_edge_01|0', 3), ('4A8B_window_black_held_01|1', 3)]
- s0c05fit: barrels by place {'home_wooddesk': 1, 'home_ottoman': 2, 'home_bathtile': 1, 'home_black': 12}; strays by place {'home_bathtile': 1, 'home_glass': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampmid3_bathtile_clutter_01|1', 1), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_lampmid3_ottoman_clutter_01|3', 2), ('4A8B_overheaddim_palewood_edge_01|0', 3), ('4A8B_window_black_held_01|1', 3)]
- fill3: barrels by place {'home_wooddesk': 1, 'home_ottoman': 4, 'home_bathtile': 2, 'uc_palewood': 1, 'home_black': 11}; strays by place {'home_bathtile': 4, 'home_glass': 5, 'home_wooddesk': 5}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_window_black_occl_02|1', 3), ('4A8B_window_black_occl_03|1', 10)]
- fill5: barrels by place {'home_wooddesk': 1, 'home_ottoman': 4, 'home_bathtile': 2, 'uc_palewood': 1, 'home_black': 9}; strays by place {'home_bathtile': 2, 'home_wooddesk': 3, 'home_glass': 2}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_window_black_clutter_02|2', 5), ('4A8B_window_black_held_01|1', 3), ('4A8B_window_black_occl_02|1', 3), ('4A8B_window_black_occl_03|1', 10)]
- t35: barrels by place {'home_wooddesk': 1, 'home_ottoman': 3, 'home_bathtile': 2, 'home_black': 13}; strays by place {'home_bathtile': 21, 'home_glass': 6, 'home_wooddesk': 5}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampwarm6_ottoman_core_01|1', 3), ('4A8B_overheaddim_palewood_edge_01|0', 3)]
- t50: barrels by place {'home_ottoman': 1, 'home_bathtile': 2, 'home_black': 13}; strays by place {'home_bathtile': 21, 'home_glass': 6}
  - barrels lost against none (frame|label index, runs it was found in): [('4A8B_lampcool3_wood_occl_02|0', 9), ('4A8B_lampmid3_ottoman_clutter_01|2', 9), ('4A8B_lampmid3_ottoman_clutter_01|3', 2), ('4A8B_lampwarm6_ottoman_core_01|1', 3), ('4A8B_overheaddim_palewood_edge_01|0', 3)]

## Option 2, measuring: the table's color against the barrel colors stage 12 reads (distance to the nearer one, as a share of d)

| place | frames x runs with stage 12 | two colors referenced | table read | nearest share: 10 / 50 / 90 % | barrels only stage 12 finds, box-runs | of them table within 0.35 / 0.5 | stray boxes of stage 12, box-runs | of them table within 0.35 / 0.5 |
|---|---:|---:|---:|---|---:|---|---:|---|
| home_bathtile | 88 | 88 | 88 | 0.53 / 0.55 / 0.64 | 3 | 0 / 0 | 87 | 0 / 0 |
| home_black | 68 | 54 | 54 | 0.73 / 0.77 / 0.94 | 80 | 0 / 0 | 0 | 0 / 0 |
| home_glass | 16 | 14 | 14 | 0.50 / 0.51 / 0.59 | 0 | 0 / 0 | 12 | 0 / 0 |
| home_ottoman | 33 | 33 | 33 | 0.28 / 0.46 / 0.57 | 18 | 3 / 14 | 0 | 0 / 0 |
| home_wooddesk | 55 | 55 | 55 | 0.37 / 0.41 / 0.44 | 9 | 0 / 9 | 14 | 3 / 14 |
| uc_palewood | 22 | 22 | 19 | 0.13 / 0.26 / 0.28 | 3 | 3 / 3 | 0 | 0 / 0 |
| all | 282 | 266 | 263 | 0.29 / 0.53 / 0.78 | 113 | 6 / 26 | 113 | 3 / 14 |
