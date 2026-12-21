# What stage 12 alone would add under each rule: No-correction, noise cal, flicker replay (231 train frames)

Stage 12 alone is run again from the stored masks and boxes (whatif.py); what runs after stage 12 in the version is not. Not a judged run.

| rule | barrels only stage 12 finds | kept of the version's | at the black table (kept) | their found runs | stage 12's stray boxes that come and go | removed | the version's strays that come and go (bright / dim) | of them stage 12's | found, sum over frames: clean / mean of 10 re-shots | the same at the black table |
|---|---:|---:|---:|---:|---:|---:|---|---:|---|---|
| none `{}` | 20 | 20 of 20 | 14 of 14 | 123 | 19 | 0 | 43 (10 / 33) | 19 (4 / 15) | 410 / 408.4 | 18 / 18.4 |
| background 2 (the rule, pre-registered) `{"background": 2.0}` | 17 | 16 of 20 | 13 of 14 | 93 | 13 | 6 | 37 (10 / 27) | 13 (4 / 9) | 409 / 405.9 | 17 / 17.2 |
| background 1 `{"background": 1.0}` | 18 | 18 of 20 | 14 of 14 | 113 | 7 | 12 | 31 (8 / 23) | 7 (2 / 5) | 410 / 407.2 | 18 / 17.8 |
| background 1.5 `{"background": 1.5}` | 19 | 18 of 20 | 14 of 14 | 107 | 9 | 10 | 33 (9 / 24) | 9 (3 / 6) | 410 / 406.9 | 18 / 17.6 |
| background 3 `{"background": 3.0}` | 15 | 14 of 20 | 11 of 14 | 81 | 9 | 10 | 35 (10 / 25) | 9 (3 / 6) | 408 / 405.0 | 17 / 16.2 |
| background 4 `{"background": 4.0}` | 14 | 13 of 20 | 10 of 14 | 73 | 10 | 9 | 35 (10 / 25) | 10 (4 / 6) | 408 / 404.9 | 17 / 16.2 |
| both tests 1 `{"both": 1.0}` | 17 | 17 of 20 | 13 of 14 | 110 | 11 | 8 | 35 (11 / 24) | 11 (5 / 6) | 410 / 407.2 | 18 / 17.8 |
| both tests 2 `{"both": 2.0}` | 16 | 15 of 20 | 12 of 14 | 89 | 12 | 7 | 36 (10 / 26) | 12 (4 / 8) | 408 / 405.9 | 17 / 17.2 |
| the limit alone 2 `{"limit": 2.0}` | 19 | 19 of 20 | 13 of 14 | 118 | 21 | -2 | 45 (12 / 33) | 21 (6 / 15) | 410 / 408.2 | 18 / 18.4 |
| the limit alone 4 `{"limit": 4.0}` | 17 | 17 of 20 | 13 of 14 | 112 | 19 | 0 | 43 (8 / 35) | 19 (2 / 17) | 410 / 408.0 | 18 / 18.4 |
| within 12 units of the barrel's color `{"within": 12.0}` | 18 | 18 of 20 | 13 of 14 | 73 | 13 | 6 | 37 (10 / 27) | 12 (3 / 9) | 406 / 404.4 | 15 / 15.1 |
| control, no noise model: a fixed distance of 0.8 x the limit `{"ratio": 0.8}` | 19 | 19 of 20 | 13 of 14 | 119 | 20 | -1 | 44 (11 / 33) | 20 (5 / 15) | 410 / 408.3 | 18 / 18.4 |

- none: barrels by place {'home_wooddesk': 1, 'home_ottoman': 4, 'uc_palewood': 1, 'home_black': 14}; stage 12's strays by place {'home_bathtile': 16, 'home_glass': 4}; the version's strays that come and go by place {'abp_gray': 4, 'home_bathtile': 22, 'home_glass': 10, 'home_wooddesk': 2, 'home_ottoman': 1, 'uc_palewood': 4}
- background 2 (the rule, pre-registered): barrels by place {'home_wooddesk': 1, 'home_ottoman': 2, 'home_bathtile': 1, 'home_black': 13}; stage 12's strays by place {'home_bathtile': 5, 'home_glass': 4, 'home_wooddesk': 4}; the version's strays that come and go by place {'abp_gray': 4, 'home_bathtile': 12, 'home_glass': 10, 'home_wooddesk': 6, 'home_ottoman': 1, 'uc_palewood': 4}
  - barrels lost against none (frame|label index, runs it was found in): [('lampmid3_ottoman_clutter_01|2', 9), ('lampmid3_ottoman_clutter_01|3', 2), ('overheaddim_palewood_edge_01|0', 3), ('window_black_occl_03|1', 10)]
  - barrels new against none: [('lampmid3_bathtile_clutter_01|1', 1)]
- background 1: barrels by place {'home_wooddesk': 1, 'home_ottoman': 3, 'home_black': 14}; stage 12's strays by place {'home_wooddesk': 1, 'home_bathtile': 4, 'home_glass': 2}; the version's strays that come and go by place {'abp_gray': 4, 'home_wooddesk': 3, 'home_bathtile': 11, 'home_glass': 8, 'home_ottoman': 1, 'uc_palewood': 4}
  - barrels lost against none (frame|label index, runs it was found in): [('lampmid3_ottoman_clutter_01|3', 2), ('overheaddim_palewood_edge_01|0', 3)]
- background 1.5: barrels by place {'home_wooddesk': 1, 'home_ottoman': 3, 'home_bathtile': 1, 'home_black': 14}; stage 12's strays by place {'home_bathtile': 4, 'home_glass': 3, 'home_wooddesk': 2}; the version's strays that come and go by place {'abp_gray': 4, 'home_bathtile': 11, 'home_glass': 9, 'home_wooddesk': 4, 'home_ottoman': 1, 'uc_palewood': 4}
  - barrels lost against none (frame|label index, runs it was found in): [('lampmid3_ottoman_clutter_01|3', 2), ('overheaddim_palewood_edge_01|0', 3)]
  - barrels new against none: [('lampmid3_bathtile_clutter_01|1', 1)]
- background 3: barrels by place {'home_wooddesk': 1, 'home_ottoman': 2, 'home_bathtile': 1, 'home_black': 11}; stage 12's strays by place {'home_bathtile': 3, 'home_glass': 3, 'home_wooddesk': 3}; the version's strays that come and go by place {'abp_gray': 4, 'home_bathtile': 11, 'home_glass': 10, 'home_wooddesk': 5, 'home_ottoman': 1, 'uc_palewood': 4}
  - barrels lost against none (frame|label index, runs it was found in): [('lampmid3_ottoman_clutter_01|2', 9), ('lampmid3_ottoman_clutter_01|3', 2), ('overheaddim_palewood_edge_01|0', 3), ('window_black_held_01|1', 3), ('window_black_occl_02|1', 3), ('window_black_occl_03|1', 10)]
  - barrels new against none: [('lampmid3_bathtile_clutter_01|1', 1)]
- background 4: barrels by place {'home_wooddesk': 1, 'home_ottoman': 2, 'home_bathtile': 1, 'home_black': 10}; stage 12's strays by place {'home_glass': 4, 'home_bathtile': 1, 'home_wooddesk': 5}; the version's strays that come and go by place {'abp_gray': 4, 'home_bathtile': 9, 'home_glass': 10, 'home_wooddesk': 7, 'home_ottoman': 1, 'uc_palewood': 4}
  - barrels lost against none (frame|label index, runs it was found in): [('lampmid3_ottoman_clutter_01|2', 9), ('lampmid3_ottoman_clutter_01|3', 2), ('overheaddim_palewood_edge_01|0', 3), ('window_black_held_01|1', 3), ('window_black_occl_02|1', 3), ('window_black_occl_03|1', 10), ('window_black_occl_04|0', 11)]
  - barrels new against none: [('lampmid3_bathtile_clutter_01|1', 1)]
- both tests 1: barrels by place {'home_wooddesk': 1, 'home_ottoman': 3, 'home_black': 13}; stage 12's strays by place {'home_wooddesk': 2, 'home_bathtile': 4, 'home_glass': 5}; the version's strays that come and go by place {'abp_gray': 4, 'home_wooddesk': 4, 'home_bathtile': 11, 'home_glass': 11, 'home_ottoman': 1, 'uc_palewood': 4}
  - barrels lost against none (frame|label index, runs it was found in): [('lampmid3_ottoman_clutter_01|3', 2), ('overheaddim_palewood_edge_01|0', 3), ('window_black_held_01|1', 3)]
- both tests 2: barrels by place {'home_wooddesk': 1, 'home_ottoman': 2, 'home_bathtile': 1, 'home_black': 12}; stage 12's strays by place {'home_bathtile': 5, 'home_glass': 4, 'home_wooddesk': 3}; the version's strays that come and go by place {'abp_gray': 4, 'home_bathtile': 12, 'home_glass': 10, 'home_wooddesk': 5, 'home_ottoman': 1, 'uc_palewood': 4}
  - barrels lost against none (frame|label index, runs it was found in): [('lampmid3_ottoman_clutter_01|2', 9), ('lampmid3_ottoman_clutter_01|3', 2), ('overheaddim_palewood_edge_01|0', 3), ('window_black_held_01|1', 3), ('window_black_occl_03|1', 10)]
  - barrels new against none: [('lampmid3_bathtile_clutter_01|1', 1)]
- the limit alone 2: barrels by place {'home_wooddesk': 1, 'home_ottoman': 4, 'uc_palewood': 1, 'home_black': 13}; stage 12's strays by place {'home_bathtile': 14, 'home_glass': 6, 'home_wooddesk': 2}; the version's strays that come and go by place {'abp_gray': 4, 'home_bathtile': 20, 'home_glass': 12, 'home_wooddesk': 4, 'home_ottoman': 1, 'uc_palewood': 4}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_held_01|1', 3)]
- the limit alone 4: barrels by place {'home_wooddesk': 1, 'home_ottoman': 3, 'home_black': 13}; stage 12's strays by place {'home_wooddesk': 6, 'home_bathtile': 12, 'home_glass': 2}; the version's strays that come and go by place {'abp_gray': 4, 'home_wooddesk': 8, 'home_bathtile': 18, 'home_glass': 8, 'home_ottoman': 1, 'uc_palewood': 4}
  - barrels lost against none (frame|label index, runs it was found in): [('lampmid3_ottoman_clutter_01|3', 2), ('overheaddim_palewood_edge_01|0', 3), ('window_black_held_01|1', 3)]
- within 12 units of the barrel's color: barrels by place {'home_ottoman': 4, 'uc_palewood': 1, 'home_black': 13}; stage 12's strays by place {'home_bathtile': 9, 'home_glass': 4}; the version's strays that come and go by place {'abp_gray': 4, 'home_bathtile': 16, 'home_glass': 10, 'home_wooddesk': 2, 'home_ottoman': 1, 'uc_palewood': 4}
  - barrels lost against none (frame|label index, runs it was found in): [('lampcool3_wood_occl_02|0', 11), ('window_black_held_01|1', 3)]
- control, no noise model: a fixed distance of 0.8 x the limit: barrels by place {'home_wooddesk': 1, 'home_ottoman': 4, 'uc_palewood': 1, 'home_black': 13}; stage 12's strays by place {'home_bathtile': 16, 'home_glass': 5}; the version's strays that come and go by place {'abp_gray': 4, 'home_bathtile': 22, 'home_glass': 11, 'home_wooddesk': 2, 'home_ottoman': 1, 'uc_palewood': 4}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_held_01|1', 3)]
