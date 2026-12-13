# The pick among the candidate rules with one place left out, C1s, noise cal

Criterion: loses at most 5 % of the distinct barrels only stage 12 finds; then the most stray boxes that come and go removed.

| place left out | pick on the other places | there: barrels kept | there: strays removed | on the place left out: barrels kept | strays removed |
|---|---|---:|---:|---:|---:|
| none (all places) | fit | 20 of 21 | 12 of 31 | | |
| home_bathtile | fit | 19 of 19 | 7 of 11 | 1 of 2 | 5 of 20 |
| home_black | fill5 | 8 of 8 | 24 of 31 | 9 of 13 | 0 of 0 |
| home_glass | fit | 20 of 21 | 10 of 25 | 0 of 0 | 2 of 6 |
| home_ottoman | none | 17 of 17 | 0 of 31 | 4 of 4 | 0 of 0 |
| home_wooddesk | fit | 19 of 20 | 7 of 26 | 1 of 1 | 5 of 5 |
| uc_palewood | fit | 19 of 20 | 12 of 31 | 1 of 1 | 0 of 0 |

Every rule on all places (barrels kept of the version's; stray boxes that come and go removed):

| rule | barrels kept | strays removed | by place: barrels kept / strays removed |
|---|---:|---:|---|
| none `{}` | 21 of 21 | 0 of 31 | home_bathtile 2 of 2 / 0 of 20; home_black 13 of 13 / 0 of 0; home_glass 0 of 0 / 0 of 6; home_ottoman 4 of 4 / 0 of 0; home_wooddesk 1 of 1 / 0 of 5; uc_palewood 1 of 1 / 0 of 0 |
| c05 `{"core": 0.5}` | 17 of 21 | 14 of 31 | home_bathtile 2 of 2 / 12 of 20; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 3 of 6; home_ottoman 2 of 4 / 0 of 0; home_wooddesk 1 of 1 / -1 of 5; uc_palewood 0 of 1 / 0 of 0 |
| c10 `{"core": 1.0}` | 8 of 21 | 18 of 31 | home_bathtile 1 of 2 / 17 of 20; home_black 6 of 13 / 0 of 0; home_glass 0 of 0 / 2 of 6; home_ottoman 1 of 4 / 0 of 0; home_wooddesk 0 of 1 / -1 of 5; uc_palewood 0 of 1 / 0 of 0 |
| u05 `{"core": 0.5, "of": "union"}` | 17 of 21 | 11 of 31 | home_bathtile 2 of 2 / 11 of 20; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 0 of 6; home_ottoman 2 of 4 / 0 of 0; home_wooddesk 1 of 1 / 0 of 5; uc_palewood 0 of 1 / 0 of 0 |
| u10 `{"core": 1.0, "of": "union"}` | 12 of 21 | 15 of 31 | home_bathtile 2 of 2 / 15 of 20; home_black 9 of 13 / 0 of 0; home_glass 0 of 0 / 0 of 6; home_ottoman 1 of 4 / 0 of 0; home_wooddesk 0 of 1 / 0 of 5; uc_palewood 0 of 1 / 0 of 0 |
| s0 `{"floor_w": 16}` | 17 of 21 | 19 of 31 | home_bathtile 2 of 2 / 17 of 20; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 3 of 6; home_ottoman 2 of 4 / 0 of 0; home_wooddesk 1 of 1 / -1 of 5; uc_palewood 0 of 1 / 0 of 0 |
| s0u `{"floor_w": 16, "of": "union"}` | 18 of 21 | 13 of 31 | home_bathtile 2 of 2 / 13 of 20; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 0 of 6; home_ottoman 3 of 4 / 0 of 0; home_wooddesk 1 of 1 / 0 of 5; uc_palewood 0 of 1 / 0 of 0 |
| s0c05 `{"floor_w": 16, "core": 0.5}` | 17 of 21 | 19 of 31 | home_bathtile 2 of 2 / 17 of 20; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 3 of 6; home_ottoman 2 of 4 / 0 of 0; home_wooddesk 1 of 1 / -1 of 5; uc_palewood 0 of 1 / 0 of 0 |
| fit `{"fit": [1.2, 1.15]}` | 20 of 21 | 12 of 31 | home_bathtile 1 of 2 / 5 of 20; home_black 13 of 13 / 0 of 0; home_glass 0 of 0 / 2 of 6; home_ottoman 4 of 4 / 0 of 0; home_wooddesk 1 of 1 / 5 of 5; uc_palewood 1 of 1 / 0 of 0 |
| c05fit `{"core": 0.5, "fit": [1.2, 1.15]}` | 16 of 21 | 28 of 31 | home_bathtile 1 of 2 / 18 of 20; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 5 of 6; home_ottoman 2 of 4 / 0 of 0; home_wooddesk 1 of 1 / 5 of 5; uc_palewood 0 of 1 / 0 of 0 |
| s0fit `{"floor_w": 16, "fit": [1.2, 1.15]}` | 16 of 21 | 29 of 31 | home_bathtile 1 of 2 / 19 of 20; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 5 of 6; home_ottoman 2 of 4 / 0 of 0; home_wooddesk 1 of 1 / 5 of 5; uc_palewood 0 of 1 / 0 of 0 |
| s0c05fit `{"floor_w": 16, "core": 0.5, "fit": [1.2, 1.15]}` | 16 of 21 | 29 of 31 | home_bathtile 1 of 2 / 19 of 20; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 5 of 6; home_ottoman 2 of 4 / 0 of 0; home_wooddesk 1 of 1 / 5 of 5; uc_palewood 0 of 1 / 0 of 0 |
| fill3 `{"fill": 0.3}` | 19 of 21 | 18 of 31 | home_bathtile 2 of 2 / 17 of 20; home_black 11 of 13 / 0 of 0; home_glass 0 of 0 / 1 of 6; home_ottoman 4 of 4 / 0 of 0; home_wooddesk 1 of 1 / 0 of 5; uc_palewood 1 of 1 / 0 of 0 |
| fill5 `{"fill": 0.5}` | 17 of 21 | 24 of 31 | home_bathtile 2 of 2 / 18 of 20; home_black 9 of 13 / 0 of 0; home_glass 0 of 0 / 4 of 6; home_ottoman 4 of 4 / 0 of 0; home_wooddesk 1 of 1 / 2 of 5; uc_palewood 1 of 1 / 0 of 0 |
| t35 `{"table": 0.35}` | 19 of 21 | 0 of 31 | home_bathtile 2 of 2 / 0 of 20; home_black 13 of 13 / 0 of 0; home_glass 0 of 0 / 0 of 6; home_ottoman 3 of 4 / 0 of 0; home_wooddesk 1 of 1 / 0 of 5; uc_palewood 0 of 1 / 0 of 0 |
| t50 `{"table": 0.5}` | 16 of 21 | 5 of 31 | home_bathtile 2 of 2 / 0 of 20; home_black 13 of 13 / 0 of 0; home_glass 0 of 0 / 0 of 6; home_ottoman 1 of 4 / 0 of 0; home_wooddesk 0 of 1 / 5 of 5; uc_palewood 0 of 1 / 0 of 0 |
