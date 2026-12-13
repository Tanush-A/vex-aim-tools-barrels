# Candidate rules at the level of clumps, C1s, noise cal (every run of every gated train frame; no detector run)

Boxes stage 12 added: 113 on barrels only stage 12 finds, 113 stray (box-runs).

| rule | barrels only stage 12 finds: main clump kept | their stage 12 pixels kept | stray boxes: main clump removed | their clumps removed | their stage 12 pixels removed |
|---|---:|---:|---:|---:|---:|
| c05 `{"core": 0.5}` | 102 of 113 (90 %) | 87 % | 30 of 113 (27 %) | 772 of 888 (87 %) | 26 % |
| c10 `{"core": 1.0}` | 31 of 113 (27 %) | 26 % | 77 of 113 (68 %) | 849 of 888 (96 %) | 53 % |
| u05 `{"core": 0.5, "of": "union"}` | 111 of 113 (98 %) | 97 % | 12 of 113 (11 %) | 504 of 888 (57 %) | 14 % |
| u10 `{"core": 1.0, "of": "union"}` | 66 of 113 (58 %) | 69 % | 64 of 113 (57 %) | 619 of 888 (70 %) | 41 % |
| s0 `{"floor_w": 16}` | 98 of 113 (87 %) | 91 % | 67 of 113 (59 %) | 839 of 888 (94 %) | 37 % |
| s0u `{"floor_w": 16, "of": "union"}` | 106 of 113 (94 %) | 97 % | 41 of 113 (36 %) | 577 of 888 (65 %) | 23 % |
| s0c05 `{"floor_w": 16, "core": 0.5}` | 94 of 113 (83 %) | 86 % | 68 of 113 (60 %) | 840 of 888 (95 %) | 38 % |
| fit `{"fit": [1.2, 1.15]}` | 112 of 113 (99 %) | 100 % | 57 of 113 (50 %) | 69 of 888 (8 %) | 40 % |
| c05fit `{"core": 0.5, "fit": [1.2, 1.15]}` | 101 of 113 (89 %) | 86 % | 83 of 113 (73 %) | 836 of 888 (94 %) | 65 % |
| s0fit `{"floor_w": 16, "fit": [1.2, 1.15]}` | 97 of 113 (86 %) | 91 % | 97 of 113 (86 %) | 872 of 888 (98 %) | 70 % |
| s0c05fit `{"floor_w": 16, "core": 0.5, "fit": [1.2, 1.15]}` | 93 of 113 (82 %) | 86 % | 98 of 113 (87 %) | 873 of 888 (98 %) | 71 % |
