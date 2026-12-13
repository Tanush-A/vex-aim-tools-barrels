# The pick among the candidate rules with one place left out, N10S1, noise cal

Criterion: loses at most 5 % of the distinct barrels only stage 12 finds; then the most stray boxes that come and go removed.

| place left out | pick on the other places | there: barrels kept | there: strays removed | on the place left out: barrels kept | strays removed |
|---|---|---:|---:|---:|---:|
| none (all places) | fill3 | 38 of 39 | 13 of 29 | | |
| home_bathtile | fill3 | 38 of 39 | 7 of 18 | 0 of 0 | 6 of 11 |
| home_black | fill3 | 21 of 22 | 13 of 29 | 17 of 17 | 0 of 0 |
| home_glass | fill3 | 38 of 39 | 10 of 18 | 0 of 0 | 3 of 11 |
| home_ottoman | fill3 | 30 of 30 | 10 of 26 | 8 of 9 | 3 of 3 |
| home_wooddesk | fill3 | 26 of 27 | 12 of 25 | 12 of 12 | 1 of 4 |
| uc_palewood | fill3 | 37 of 38 | 13 of 29 | 1 of 1 | 0 of 0 |

Every rule on all places (barrels kept of the version's; stray boxes that come and go removed):

| rule | barrels kept | strays removed | by place: barrels kept / strays removed |
|---|---:|---:|---|
| none `{}` | 39 of 39 | 0 of 29 | home_bathtile 0 of 0 / 0 of 11; home_black 17 of 17 / 0 of 0; home_glass 0 of 0 / 0 of 11; home_ottoman 9 of 9 / 0 of 3; home_wooddesk 12 of 12 / 0 of 4; uc_palewood 1 of 1 / 0 of 0 |
| c05 `{"core": 0.5}` | 24 of 39 | 20 of 29 | home_bathtile 0 of 0 / 8 of 11; home_black 16 of 17 / 0 of 0; home_glass 0 of 0 / 6 of 11; home_ottoman 2 of 9 / 3 of 3; home_wooddesk 6 of 12 / 3 of 4; uc_palewood 0 of 1 / 0 of 0 |
| c10 `{"core": 1.0}` | 5 of 39 | 24 of 29 | home_bathtile 0 of 0 / 11 of 11; home_black 5 of 17 / 0 of 0; home_glass 0 of 0 / 6 of 11; home_ottoman 0 of 9 / 3 of 3; home_wooddesk 0 of 12 / 4 of 4; uc_palewood 0 of 1 / 0 of 0 |
| u05 `{"core": 0.5, "of": "union"}` | 32 of 39 | 16 of 29 | home_bathtile 0 of 0 / 7 of 11; home_black 16 of 17 / 0 of 0; home_glass 0 of 0 / 4 of 11; home_ottoman 5 of 9 / 3 of 3; home_wooddesk 11 of 12 / 2 of 4; uc_palewood 0 of 1 / 0 of 0 |
| u10 `{"core": 1.0, "of": "union"}` | 13 of 39 | 18 of 29 | home_bathtile 0 of 0 / 9 of 11; home_black 7 of 17 / 0 of 0; home_glass 0 of 0 / 3 of 11; home_ottoman 2 of 9 / 3 of 3; home_wooddesk 4 of 12 / 3 of 4; uc_palewood 0 of 1 / 0 of 0 |
| s0 `{"floor_w": 16}` | 24 of 39 | 17 of 29 | home_bathtile 0 of 0 / 9 of 11; home_black 16 of 17 / 0 of 0; home_glass 0 of 0 / 1 of 11; home_ottoman 3 of 9 / 3 of 3; home_wooddesk 5 of 12 / 4 of 4; uc_palewood 0 of 1 / 0 of 0 |
| s0u `{"floor_w": 16, "of": "union"}` | 32 of 39 | 13 of 29 | home_bathtile 0 of 0 / 8 of 11; home_black 16 of 17 / 0 of 0; home_glass 0 of 0 / 0 of 11; home_ottoman 4 of 9 / 2 of 3; home_wooddesk 11 of 12 / 3 of 4; uc_palewood 1 of 1 / 0 of 0 |
| s0c05 `{"floor_w": 16, "core": 0.5}` | 22 of 39 | 18 of 29 | home_bathtile 0 of 0 / 9 of 11; home_black 16 of 17 / 0 of 0; home_glass 0 of 0 / 2 of 11; home_ottoman 1 of 9 / 3 of 3; home_wooddesk 5 of 12 / 4 of 4; uc_palewood 0 of 1 / 0 of 0 |
| fit `{"fit": [1.2, 1.15]}` | 38 of 39 | 0 of 29 | home_bathtile 0 of 0 / 0 of 11; home_black 17 of 17 / 0 of 0; home_glass 0 of 0 / -1 of 11; home_ottoman 8 of 9 / 0 of 3; home_wooddesk 12 of 12 / 1 of 4; uc_palewood 1 of 1 / 0 of 0 |
| c05fit `{"core": 0.5, "fit": [1.2, 1.15]}` | 24 of 39 | 23 of 29 | home_bathtile 0 of 0 / 8 of 11; home_black 16 of 17 / 0 of 0; home_glass 0 of 0 / 9 of 11; home_ottoman 2 of 9 / 3 of 3; home_wooddesk 6 of 12 / 3 of 4; uc_palewood 0 of 1 / 0 of 0 |
| s0fit `{"floor_w": 16, "fit": [1.2, 1.15]}` | 25 of 39 | 21 of 29 | home_bathtile 0 of 0 / 9 of 11; home_black 16 of 17 / 0 of 0; home_glass 0 of 0 / 5 of 11; home_ottoman 3 of 9 / 3 of 3; home_wooddesk 6 of 12 / 4 of 4; uc_palewood 0 of 1 / 0 of 0 |
| s0c05fit `{"floor_w": 16, "core": 0.5, "fit": [1.2, 1.15]}` | 23 of 39 | 22 of 29 | home_bathtile 0 of 0 / 9 of 11; home_black 16 of 17 / 0 of 0; home_glass 0 of 0 / 6 of 11; home_ottoman 1 of 9 / 3 of 3; home_wooddesk 6 of 12 / 4 of 4; uc_palewood 0 of 1 / 0 of 0 |
| fill3 `{"fill": 0.3}` | 38 of 39 | 13 of 29 | home_bathtile 0 of 0 / 6 of 11; home_black 17 of 17 / 0 of 0; home_glass 0 of 0 / 3 of 11; home_ottoman 8 of 9 / 3 of 3; home_wooddesk 12 of 12 / 1 of 4; uc_palewood 1 of 1 / 0 of 0 |
| fill5 `{"fill": 0.5}` | 21 of 39 | 25 of 29 | home_bathtile 0 of 0 / 11 of 11; home_black 13 of 17 / 0 of 0; home_glass 0 of 0 / 8 of 11; home_ottoman 2 of 9 / 3 of 3; home_wooddesk 5 of 12 / 3 of 4; uc_palewood 1 of 1 / 0 of 0 |
| t35 `{"table": 0.35}` | 34 of 39 | 1 of 29 | home_bathtile 0 of 0 / 0 of 11; home_black 17 of 17 / 0 of 0; home_glass 0 of 0 / 0 of 11; home_ottoman 9 of 9 / 0 of 3; home_wooddesk 8 of 12 / 1 of 4; uc_palewood 0 of 1 / 0 of 0 |
| t50 `{"table": 0.5}` | 20 of 39 | 10 of 29 | home_bathtile 0 of 0 / 1 of 11; home_black 17 of 17 / 0 of 0; home_glass 0 of 0 / 2 of 11; home_ottoman 3 of 9 / 3 of 3; home_wooddesk 0 of 12 / 4 of 4; uc_palewood 0 of 1 / 0 of 0 |
