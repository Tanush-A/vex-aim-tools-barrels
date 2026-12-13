# Candidate rules at the level of clumps, C1s, noise old (every run of every gated train frame; no detector run)

Boxes stage 12 added: 115 on barrels only stage 12 finds, 62 stray (box-runs).

| rule | barrels only stage 12 finds: main clump kept | their stage 12 pixels kept | stray boxes: main clump removed | their clumps removed | their stage 12 pixels removed |
|---|---:|---:|---:|---:|---:|
| c05 `{"core": 0.5}` | 105 of 115 (91 %) | 88 % | 18 of 62 (29 %) | 356 of 407 (87 %) | 18 % |
| c10 `{"core": 1.0}` | 37 of 115 (32 %) | 36 % | 39 of 62 (63 %) | 383 of 407 (94 %) | 27 % |
| u05 `{"core": 0.5, "of": "union"}` | 114 of 115 (99 %) | 97 % | 2 of 62 (3 %) | 216 of 407 (53 %) | 7 % |
| u10 `{"core": 1.0, "of": "union"}` | 65 of 115 (57 %) | 68 % | 27 of 62 (44 %) | 255 of 407 (63 %) | 17 % |
| s0 `{"floor_w": 16}` | 106 of 115 (92 %) | 91 % | 38 of 62 (61 %) | 382 of 407 (94 %) | 26 % |
| s0u `{"floor_w": 16, "of": "union"}` | 114 of 115 (99 %) | 97 % | 25 of 62 (40 %) | 249 of 407 (61 %) | 16 % |
| s0c05 `{"floor_w": 16, "core": 0.5}` | 104 of 115 (90 %) | 88 % | 38 of 62 (61 %) | 382 of 407 (94 %) | 26 % |
| fit `{"fit": [1.2, 1.15]}` | 112 of 115 (97 %) | 98 % | 18 of 62 (29 %) | 25 of 407 (6 %) | 21 % |
| c05fit `{"core": 0.5, "fit": [1.2, 1.15]}` | 102 of 115 (89 %) | 86 % | 33 of 62 (53 %) | 374 of 407 (92 %) | 39 % |
| s0fit `{"floor_w": 16, "fit": [1.2, 1.15]}` | 103 of 115 (90 %) | 89 % | 50 of 62 (81 %) | 395 of 407 (97 %) | 46 % |
| s0c05fit `{"floor_w": 16, "core": 0.5, "fit": [1.2, 1.15]}` | 101 of 115 (88 %) | 86 % | 50 of 62 (81 %) | 395 of 407 (97 %) | 46 % |
