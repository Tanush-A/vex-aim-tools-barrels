# Dave's two frames, read-out (looking only: no labels, no score, nothing set from them)

## robot_snap0

### today

Boxes: [['orange', [211, 248, 439, 480], 'det1']]. Traced run equal to the version's boxes: True. Pixels by step (orange, blue): [['fixed', 22650, 0]]. Stage 12: {'ran': False}.

**the orange barrel, a close-up cut by the frame bottom** (by eye [212, 226, 438, 480]; stripe rows [388, 433])

| mask after | body share | stripe share |
|---|---|---|
| fixed | 0.4 | 0.0 |
| contrast | 0.4 | 0.0 |

| pass on the mask of | body | stripe | the log's reason on it | every entry on it | boxes made on it |
|---|---|---|---|---|---|
| fixed | 0.4 | 0.0 | piece/width | cap/width; piece/width | kept orange [211, 248, 439, 480] |

Stage 11 at this barrel: no candidate (best strength 0.00 (share passing), best share 0.00). Its candidates inside: none. Other steps: nothing. Final boxes on it: [['orange', [211, 248, 439, 480], 'det1']].

### C1s

Boxes: [['orange', [211, 248, 439, 480], 'det1']]. Traced run equal to the version's boxes: True. Pixels by step (orange, blue): [['fixed', 22650, 0], ['stage12', 88, 0]]. Stage 12: {'ran': True, 'refs': [1], 'd': 1.004, 'n_bg': 28, 'flood': {1: 0.0003}, 'painted': 88, 'refused': [], 'consistent': True}.

**the orange barrel, a close-up cut by the frame bottom** (by eye [212, 226, 438, 480]; stripe rows [388, 433])

| mask after | body share | stripe share |
|---|---|---|
| fixed | 0.4 | 0.0 |
| contrast | 0.4 | 0.0 |
| stage12 | 0.4 | 0.0 |

| pass on the mask of | body | stripe | the log's reason on it | every entry on it | boxes made on it |
|---|---|---|---|---|---|
| fixed | 0.4 | 0.0 | piece/width | cap/width; piece/width | kept orange [211, 248, 439, 480] |
| stage12 | 0.4 | 0.0 | piece/width | cap/width; piece/width | dropped orange [211, 248, 439, 480] add-only: already there |

Stage 11 at this barrel: no candidate (best strength 0.00 (share passing), best share 0.00). Its candidates inside: none. Other steps: {'stage12': "references ['orange'], painted 88 px, flood {1: 0.0003}"}. Final boxes on it: [['orange', [211, 248, 439, 480], 'det1']].

### N10S1

Boxes: [['orange', [211, 248, 438, 480], 'det1']]. Traced run equal to the version's boxes: True. Pixels by step (orange, blue): [['fixed', 20873, 0], ['corrected', 0, 5], ['sized', 6073, 83], ['stage12', 95, 0]]. Stage 12: {'ran': True, 'refs': [1], 'd': 1.001, 'n_bg': 28, 'flood': {1: 0.0004}, 'painted': 105, 'refused': [], 'consistent': True}.

**the orange barrel, a close-up cut by the frame bottom** (by eye [212, 226, 438, 480]; stripe rows [388, 433])

| mask after | body share | stripe share |
|---|---|---|
| fixed | 0.4 | 0.0 |
| corrected | 0.32 | 0.0 |
| sized | 0.51 | 0.0 |
| contrast | 0.51 | 0.0 |
| stage12 | 0.51 | 0.0 |

| pass on the mask of | body | stripe | the log's reason on it | every entry on it | boxes made on it |
|---|---|---|---|---|---|
| sized | 0.51 | 0.0 | piece/width | cap/width; piece/width | kept orange [211, 248, 438, 480] |
| stage12 | 0.51 | 0.0 | piece/width | cap/width; piece/width | dropped orange [211, 248, 438, 480] add-only: already there |

Stage 11 at this barrel: no candidate (best strength 0.00 (share passing), best share 0.00). Its candidates inside: none. Other steps: {'stage12': "references ['orange'], painted 105 px, flood {1: 0.0004}"}. Final boxes on it: [['orange', [211, 248, 438, 480], 'det1']].

## robot_snap2

### today

Boxes: [['orange', [30, 269, 205, 480], 'det1']]. Traced run equal to the version's boxes: True. Pixels by step (orange, blue): [['fixed', 66808, 0]]. Stage 12: {'ran': False}.

**the blue barrel, left** (by eye [18, 198, 205, 395]; stripe rows [322, 362])

| mask after | body share | stripe share |
|---|---|---|
| fixed | 0.0 | 0.39 |
| contrast | 0.0 | 0.39 |

| pass on the mask of | body | stripe | the log's reason on it | every entry on it | boxes made on it |
|---|---|---|---|---|---|
| fixed | 0.0 | 0.39 | piece/width | piece/width | kept orange [30, 269, 205, 480] |

Stage 11 at this barrel: refused: found_already (strength 1.21). Its candidates inside: [{'color': 'blue', 'x': 98, 'row': 328, 'strength': 1.21, 'reasons': ['found_already'], 'painted': 0, 'orange_part': None, 'off': {}}]. Other steps: nothing. Final boxes on it: [['orange', [30, 269, 205, 480], 'det1']].

**the orange barrel, right** (by eye [228, 200, 410, 415]; stripe rows [338, 381])

| mask after | body share | stripe share |
|---|---|---|
| fixed | 0.48 | 0.0 |
| contrast | 0.48 | 0.0 |

| pass on the mask of | body | stripe | the log's reason on it | every entry on it | boxes made on it |
|---|---|---|---|---|---|
| fixed | 0.48 | 0.0 | piece/width | cap/width; piece/width | - |

Stage 11 at this barrel: no candidate (best strength 0.48 (share passing), best share 0.54). Its candidates inside: none. Other steps: nothing. Final boxes on it: none.

### C1s

Boxes: [['orange', [30, 269, 205, 480], 'det1']]. Traced run equal to the version's boxes: True. Pixels by step (orange, blue): [['fixed', 66808, 0], ['stage12', 2051, 0]]. Stage 12: {'ran': True, 'refs': [1], 'd': 0.837, 'n_bg': 30, 'flood': {1: 0.0075}, 'painted': 2051, 'refused': [], 'consistent': True}.

**the blue barrel, left** (by eye [18, 198, 205, 395]; stripe rows [322, 362])

| mask after | body share | stripe share |
|---|---|---|
| fixed | 0.0 | 0.39 |
| contrast | 0.0 | 0.39 |
| stage12 | 0.0 | 0.39 |

| pass on the mask of | body | stripe | the log's reason on it | every entry on it | boxes made on it |
|---|---|---|---|---|---|
| fixed | 0.0 | 0.39 | piece/width | piece/width | kept orange [30, 269, 205, 480] |
| stage12 | 0.0 | 0.39 | piece/width | piece/width | dropped orange [30, 269, 205, 480] add-only: already there |

Stage 11 at this barrel: refused: found_already (strength 1.21). Its candidates inside: [{'color': 'blue', 'x': 98, 'row': 328, 'strength': 1.21, 'reasons': ['found_already'], 'painted': 0, 'orange_part': None, 'off': {}}]. Other steps: {'stage12': "references ['orange'], painted 2051 px, flood {1: 0.0075}"}. Final boxes on it: [['orange', [30, 269, 205, 480], 'det1']].

**the orange barrel, right** (by eye [228, 200, 410, 415]; stripe rows [338, 381])

| mask after | body share | stripe share |
|---|---|---|
| fixed | 0.48 | 0.0 |
| contrast | 0.48 | 0.0 |
| stage12 | 0.48 | 0.0 |

| pass on the mask of | body | stripe | the log's reason on it | every entry on it | boxes made on it |
|---|---|---|---|---|---|
| fixed | 0.48 | 0.0 | piece/width | cap/width; piece/width | - |
| stage12 | 0.48 | 0.0 | piece/width | cap/width; piece/width | - |

Stage 11 at this barrel: no candidate (best strength 0.48 (share passing), best share 0.54). Its candidates inside: none. Other steps: {'stage12': "references ['orange'], painted 2051 px, flood {1: 0.0075}"}. Final boxes on it: none.

### N10S1

Boxes: [['blue', [0, 197, 200, 382], 'contrast']]. Traced run equal to the version's boxes: True. Pixels by step (orange, blue): [['fixed', 14854, 0], ['corrected', 0, 4453], ['sized', 1, 82], ['contrast', 285, 23710]]. Stage 12: {'ran': True, 'refs': [1, 2], 'd': 1.024, 'n_bg': 11, 'flood': {1: 0.0464, 2: 0.3433}, 'painted': 0, 'refused': []}.

**the blue barrel, left** (by eye [18, 198, 205, 395]; stripe rows [322, 362])

| mask after | body share | stripe share |
|---|---|---|
| fixed | 0.0 | 0.39 |
| corrected | 0.15 | 0.2 |
| sized | 0.15 | 0.2 |
| contrast | 0.74 | 0.36 |

| pass on the mask of | body | stripe | the log's reason on it | every entry on it | boxes made on it |
|---|---|---|---|---|---|
| sized | 0.15 | 0.2 | stripe/area | cap/narrow; cap/width; cap/width (read as the other color); half/far_edge; half/width; half/width (read as the other color); piece/covered; piece/width; stripe/area; stripe/area (read as the other color); stripe/height (read as the other color); stripe/width; stripe/width (read as the other color) | dropped orange [33, 273, 202, 480] yield: a box of stages 1-10 gave way to stage 11's |
| contrast | 0.74 | 0.36 | barrel/kept | barrel/kept; cap/width (read as the other color); half/width (read as the other color); piece/covered; piece/width; stripe/area (read as the other color); stripe/height (read as the other color); stripe/width (read as the other color) | added blue [0, 197, 200, 382] |

Stage 11 at this barrel: painted (strength 1.21, 25698 px). Its candidates inside: [{'color': 'blue', 'x': 98, 'row': 328, 'strength': 1.21, 'reasons': [], 'painted': 25698, 'orange_part': 1.37, 'off': {'left': None, 'right': 0.36, 'above': 0.63, 'below': 0.18}}]. Other steps: {'stage12': "references ['orange', 'blue'], painted 0 px, flood {1: 0.0464, 2: 0.3433}"}. Final boxes on it: [['blue', [0, 197, 200, 382], 'contrast']].

**the orange barrel, right** (by eye [228, 200, 410, 415]; stripe rows [338, 381])

| mask after | body share | stripe share |
|---|---|---|
| fixed | 0.48 | 0.0 |
| corrected | 0.24 | 0.0 |
| sized | 0.24 | 0.0 |
| contrast | 0.24 | 0.0 |

| pass on the mask of | body | stripe | the log's reason on it | every entry on it | boxes made on it |
|---|---|---|---|---|---|
| sized | 0.24 | 0.0 | piece/width | cap/not_hidden; cap/width; piece/stripeless; piece/width | - |
| contrast | 0.24 | 0.0 | piece/width | cap/not_hidden; cap/width; piece/stripeless; piece/width | - |

Stage 11 at this barrel: no candidate (best strength 0.48 (share passing), best share 0.54). Its candidates inside: none. Other steps: {'stage12': "references ['orange', 'blue'], painted 0 px, flood {1: 0.0464, 2: 0.3433}"}. Final boxes on it: none.

