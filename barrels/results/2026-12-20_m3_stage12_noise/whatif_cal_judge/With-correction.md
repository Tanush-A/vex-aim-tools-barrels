# What stage 12 alone would add under each rule: With-correction, noise cal, judge replay (42 train frames)

Stage 12 alone is run again from the stored masks and boxes (whatif.py); what runs after stage 12 in the version is not. Not a judged run.

| rule | barrels only stage 12 finds | kept of the version's | at the black table (kept) | found at the black table: clean / the six copies | boxes on empty frames: clean / the six copies | on clean empty frames |
|---|---:|---:|---:|---|---|---|
| none `{}` | 17 | 17 of 17 | 17 of 17 | 22 / 23 20 20 22 24 23 | 2 / 6 6 6 8 6 6 | 0 / 0 0 0 0 0 0 |
| background 2 (the rule, pre-registered) `{"background": 2.0}` | 16 | 16 of 17 | 16 of 17 | 20 / 21 15 16 20 21 21 | 2 / 4 7 5 7 7 6 | 0 / 0 0 0 0 0 0 |
| background 1 `{"background": 1.0}` | 17 | 17 of 17 | 17 of 17 | 20 / 21 20 18 21 22 21 | 2 / 4 6 5 8 6 5 | 0 / 0 0 0 0 0 0 |
| background 1.5 `{"background": 1.5}` | 16 | 16 of 17 | 16 of 17 | 20 / 21 19 18 19 21 21 | 2 / 4 6 5 8 7 6 | 0 / 0 0 0 0 0 0 |
| background 3 `{"background": 3.0}` | 14 | 14 of 17 | 14 of 17 | 19 / 19 16 16 20 20 19 | 2 / 4 6 5 5 6 5 | 0 / 0 0 0 0 0 0 |
| background 4 `{"background": 4.0}` | 13 | 13 of 17 | 13 of 17 | 16 / 18 15 15 19 20 18 | 2 / 4 6 5 6 6 5 | 0 / 0 0 0 0 0 0 |
| both tests 1 `{"both": 1.0}` | 17 | 17 of 17 | 17 of 17 | 20 / 20 19 18 22 22 21 | 2 / 4 6 5 7 6 5 | 0 / 0 0 0 0 0 0 |
| both tests 2 `{"both": 2.0}` | 15 | 15 of 17 | 15 of 17 | 18 / 20 15 16 20 21 20 | 2 / 4 6 5 5 6 5 | 0 / 0 0 0 0 0 0 |
| the limit alone 2 `{"limit": 2.0}` | 16 | 16 of 17 | 16 of 17 | 21 / 22 19 20 22 24 23 | 2 / 5 6 5 5 6 6 | 0 / 0 0 0 0 0 0 |
| the limit alone 4 `{"limit": 4.0}` | 15 | 15 of 17 | 15 of 17 | 21 / 22 19 20 22 24 23 | 2 / 4 6 5 5 6 5 | 0 / 0 0 0 0 0 0 |
| within 12 units of the barrel's color `{"within": 12.0}` | 9 | 9 of 17 | 9 of 17 | 16 / 17 12 14 16 16 18 | 2 / 5 6 5 8 6 6 | 0 / 0 0 0 0 0 0 |
| control, no noise model: a fixed distance of 0.8 x the limit `{"ratio": 0.8}` | 15 | 15 of 17 | 15 of 17 | 21 / 22 19 20 22 24 23 | 2 / 6 6 5 7 6 7 | 0 / 0 0 0 0 0 0 |

- none: barrels by place {'home_black': 17}; stage 12's strays by place {'home_glass': 5}; the version's strays that come and go by place {'abp_gray': 2, 'home_bathtile': 1, 'home_glass': 10, 'home_wooddesk': 1}
- background 2 (the rule, pre-registered): barrels by place {'home_black': 16}; stage 12's strays by place {'home_glass': 6}; the version's strays that come and go by place {'abp_gray': 2, 'home_bathtile': 1, 'home_glass': 12, 'home_wooddesk': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_occl_03|1', 7)]
- background 1: barrels by place {'home_black': 17}; stage 12's strays by place {'home_glass': 4}; the version's strays that come and go by place {'abp_gray': 2, 'home_bathtile': 1, 'home_glass': 10, 'home_wooddesk': 1}
- background 1.5: barrels by place {'home_black': 16}; stage 12's strays by place {'home_glass': 6}; the version's strays that come and go by place {'abp_gray': 2, 'home_bathtile': 1, 'home_glass': 12, 'home_wooddesk': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_occl_03|1', 7)]
- background 3: barrels by place {'home_black': 14}; stage 12's strays by place {'home_glass': 1}; the version's strays that come and go by place {'abp_gray': 2, 'home_bathtile': 1, 'home_glass': 7, 'home_wooddesk': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_close_02|0', 7), ('window_black_held_01|0', 1), ('window_black_occl_03|1', 7)]
- background 4: barrels by place {'home_black': 13}; stage 12's strays by place {'home_glass': 2}; the version's strays that come and go by place {'abp_gray': 2, 'home_bathtile': 1, 'home_glass': 8, 'home_wooddesk': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_close_02|0', 7), ('window_black_held_01|0', 1), ('window_black_occl_02|1', 7), ('window_black_occl_03|1', 7)]
- both tests 1: barrels by place {'home_black': 17}; stage 12's strays by place {'home_glass': 3}; the version's strays that come and go by place {'abp_gray': 2, 'home_bathtile': 1, 'home_glass': 9, 'home_wooddesk': 1}
- both tests 2: barrels by place {'home_black': 15}; stage 12's strays by place {'home_glass': 1}; the version's strays that come and go by place {'abp_gray': 2, 'home_bathtile': 1, 'home_glass': 7, 'home_wooddesk': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_held_01|0', 1), ('window_black_occl_03|1', 7)]
- the limit alone 2: barrels by place {'home_black': 16}; stage 12's strays by place {'home_glass': 3}; the version's strays that come and go by place {'abp_gray': 2, 'home_bathtile': 1, 'home_glass': 9, 'home_wooddesk': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_held_01|0', 1)]
- the limit alone 4: barrels by place {'home_black': 15}; stage 12's strays by place {'home_glass': 1}; the version's strays that come and go by place {'abp_gray': 2, 'home_bathtile': 1, 'home_glass': 7, 'home_wooddesk': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_held_01|0', 1), ('window_black_held_01|1', 6)]
- within 12 units of the barrel's color: barrels by place {'home_black': 9}; stage 12's strays by place {'home_glass': 5}; the version's strays that come and go by place {'abp_gray': 2, 'home_bathtile': 1, 'home_glass': 10, 'home_wooddesk': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_close_02|0', 7), ('window_black_close_02|1', 7), ('window_black_held_01|0', 1), ('window_black_held_01|1', 6), ('window_black_occl_02|1', 7), ('window_black_occl_03|1', 7), ('window_black_touch_02|0', 3), ('window_black_touch_02|1', 3)]
- control, no noise model: a fixed distance of 0.8 x the limit: barrels by place {'home_black': 15}; stage 12's strays by place {'home_glass': 6}; the version's strays that come and go by place {'abp_gray': 2, 'home_bathtile': 1, 'home_glass': 11, 'home_wooddesk': 1}
  - barrels lost against none (frame|label index, runs it was found in): [('window_black_held_01|0', 1), ('window_black_held_01|1', 6)]
