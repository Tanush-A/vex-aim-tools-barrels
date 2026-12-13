# Candidate rules at the level of clumps, N10S1, noise cal (every run of every gated train frame; no detector run)

Boxes stage 12 added: 161 on barrels only stage 12 finds, 55 stray (box-runs).

| rule | barrels only stage 12 finds: main clump kept | their stage 12 pixels kept | stray boxes: main clump removed | their clumps removed | their stage 12 pixels removed |
|---|---:|---:|---:|---:|---:|
| c05 `{"core": 0.5}` | 116 of 161 (72 %) | 74 % | 19 of 55 (35 %) | 1189 of 1235 (96 %) | 45 % |
| c10 `{"core": 1.0}` | 23 of 161 (14 %) | 14 % | 46 of 55 (84 %) | 1225 of 1235 (99 %) | 85 % |
| u05 `{"core": 0.5, "of": "union"}` | 141 of 161 (88 %) | 89 % | 9 of 55 (16 %) | 555 of 1235 (45 %) | 18 % |
| u10 `{"core": 1.0, "of": "union"}` | 60 of 161 (37 %) | 39 % | 23 of 55 (42 %) | 717 of 1235 (58 %) | 36 % |
| s0 `{"floor_w": 16}` | 117 of 161 (73 %) | 80 % | 22 of 55 (40 %) | 1195 of 1235 (97 %) | 44 % |
| s0u `{"floor_w": 16, "of": "union"}` | 149 of 161 (93 %) | 93 % | 13 of 55 (24 %) | 546 of 1235 (44 %) | 18 % |
| s0c05 `{"floor_w": 16, "core": 0.5}` | 107 of 161 (66 %) | 73 % | 24 of 55 (44 %) | 1199 of 1235 (97 %) | 46 % |
| fit `{"fit": [1.2, 1.15]}` | 160 of 161 (99 %) | 99 % | 10 of 55 (18 %) | 10 of 1235 (1 %) | 19 % |
| c05fit `{"core": 0.5, "fit": [1.2, 1.15]}` | 115 of 161 (71 %) | 73 % | 29 of 55 (53 %) | 1199 of 1235 (97 %) | 64 % |
| s0fit `{"floor_w": 16, "fit": [1.2, 1.15]}` | 116 of 161 (72 %) | 80 % | 32 of 55 (58 %) | 1205 of 1235 (98 %) | 63 % |
| s0c05fit `{"floor_w": 16, "core": 0.5, "fit": [1.2, 1.15]}` | 106 of 161 (66 %) | 72 % | 34 of 55 (62 %) | 1209 of 1235 (98 %) | 66 % |
