# What stage 12 alone would add under each rule: No-correction, noise cal, judge replay (42 train frames)

Stage 12 alone is run again from the stored masks and boxes (whatif.py); what runs after stage 12 in the version is not. Not a judged run.

| rule | barrels only stage 12 finds | kept of the version's | at the black table (kept) | found at the black table: clean / the six copies | boxes on empty frames: clean / the six copies | on clean empty frames |
|---|---:|---:|---:|---|---|---|
| none `{}` | 15 | 15 of 15 | 15 of 15 | 18 / 22 18 20 19 20 23 | 0 / 3 4 5 1 4 4 | 0 / 0 0 0 0 0 0 |
| background 2 (the rule, pre-registered) `{"background": 2.0}` | 13 | 13 of 15 | 13 of 15 | 17 / 21 16 18 17 19 21 | 0 / 3 4 4 1 4 5 | 0 / 0 0 0 0 0 0 |
| background 1 `{"background": 1.0}` | 15 | 15 of 15 | 15 of 15 | 18 / 22 18 19 19 20 22 | 0 / 3 4 5 1 4 4 | 0 / 0 0 0 0 0 0 |
| background 1.5 `{"background": 1.5}` | 15 | 15 of 15 | 15 of 15 | 18 / 21 17 19 17 20 22 | 0 / 3 4 6 1 4 5 | 0 / 0 0 0 0 0 0 |
| background 3 `{"background": 3.0}` | 12 | 12 of 15 | 12 of 15 | 17 / 20 15 17 17 18 19 | 0 / 3 5 4 1 4 5 | 0 / 0 0 0 0 0 0 |
| background 4 `{"background": 4.0}` | 12 | 12 of 15 | 12 of 15 | 17 / 20 15 17 17 18 19 | 0 / 3 5 5 2 4 5 | 0 / 0 0 0 0 0 0 |
| both tests 1 `{"both": 1.0}` | 14 | 14 of 15 | 14 of 15 | 18 / 22 17 19 19 20 22 | 0 / 3 5 7 1 5 4 | 0 / 0 0 0 0 0 0 |
| both tests 2 `{"both": 2.0}` | 12 | 12 of 15 | 12 of 15 | 17 / 21 15 18 17 19 21 | 0 / 3 4 5 1 4 4 | 0 / 0 0 0 0 0 0 |
| the limit alone 2 `{"limit": 2.0}` | 14 | 14 of 15 | 14 of 15 | 18 / 22 17 20 19 20 23 | 0 / 3 4 6 1 4 4 | 0 / 0 0 0 0 0 0 |
| the limit alone 4 `{"limit": 4.0}` | 14 | 14 of 15 | 14 of 15 | 18 / 22 17 20 19 20 23 | 0 / 3 4 4 1 4 4 | 0 / 0 0 0 0 0 0 |
| within 12 units of the barrel's color `{"within": 12.0}` | 11 | 11 of 15 | 11 of 15 | 15 / 21 13 16 15 16 19 | 0 / 3 4 4 1 4 4 | 0 / 0 0 0 0 0 0 |
| control, no noise model: a fixed distance of 0.8 x the limit `{"ratio": 0.8}` | 14 | 14 of 15 | 14 of 15 | 18 / 22 17 20 19 20 23 | 0 / 3 4 5 1 4 4 | 0 / 0 0 0 0 0 0 |

- none: barrels by place {'home_black': 15}; stage 12's strays by place {'home_glass': 1}; the version's strays that come and go by place {'abp_gray': 2, 'home_glass': 4, 'uc_palewood': 1}
- background 2 (the rule, pre-registered): barrels by place {'home_black': 13}; stage 12's strays by place {'home_glass': 1}; the version's strays that come and go by place {'abp_gray': 2, 'home_glass': 4, 'uc_palewood': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_close_02|1', 1), ('window_black_occl_03|1', 6)]
- background 1: barrels by place {'home_black': 15}; stage 12's strays by place {'home_glass': 1}; the version's strays that come and go by place {'abp_gray': 2, 'home_glass': 4, 'uc_palewood': 1}
- background 1.5: barrels by place {'home_black': 15}; stage 12's strays by place {'home_glass': 3}; the version's strays that come and go by place {'abp_gray': 2, 'home_glass': 6, 'uc_palewood': 1}
- background 3: barrels by place {'home_black': 12}; stage 12's strays by place {'home_glass': 1}; the version's strays that come and go by place {'abp_gray': 2, 'home_glass': 4, 'uc_palewood': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_close_02|1', 1), ('window_black_held_01|1', 1), ('window_black_occl_03|1', 6)]
- background 4: barrels by place {'home_black': 12}; stage 12's strays by place {'home_glass': 1}; the version's strays that come and go by place {'abp_gray': 2, 'home_glass': 4, 'uc_palewood': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_close_02|1', 1), ('window_black_held_01|1', 1), ('window_black_occl_03|1', 6)]
- both tests 1: barrels by place {'home_black': 14}; stage 12's strays by place {'home_glass': 4}; the version's strays that come and go by place {'abp_gray': 2, 'home_glass': 7, 'uc_palewood': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_held_01|1', 1)]
- both tests 2: barrels by place {'home_black': 12}; stage 12's strays by place {'home_glass': 1}; the version's strays that come and go by place {'abp_gray': 2, 'home_glass': 4, 'uc_palewood': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_close_02|1', 1), ('window_black_held_01|1', 1), ('window_black_occl_03|1', 6)]
- the limit alone 2: barrels by place {'home_black': 14}; stage 12's strays by place {'home_glass': 2}; the version's strays that come and go by place {'abp_gray': 2, 'home_glass': 5, 'uc_palewood': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_held_01|1', 1)]
- the limit alone 4: barrels by place {'home_black': 14}; stage 12's strays by place {}; the version's strays that come and go by place {'abp_gray': 2, 'home_glass': 3, 'uc_palewood': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_held_01|1', 1)]
- within 12 units of the barrel's color: barrels by place {'home_black': 11}; stage 12's strays by place {}; the version's strays that come and go by place {'abp_gray': 2, 'home_glass': 3, 'uc_palewood': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_close_02|1', 1), ('window_black_clutter_02|0', 3), ('window_black_held_01|1', 1), ('window_black_touch_02|1', 2)]
- control, no noise model: a fixed distance of 0.8 x the limit: barrels by place {'home_black': 14}; stage 12's strays by place {'home_glass': 1}; the version's strays that come and go by place {'abp_gray': 2, 'home_glass': 4, 'uc_palewood': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_held_01|1', 1)]
