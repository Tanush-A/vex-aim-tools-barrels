# The pick among the candidate rules with one place left out, C1s, noise old

Criterion: loses at most 5 % of the distinct barrels only stage 12 finds; then the most stray boxes that come and go removed.

| place left out | pick on the other places | there: barrels kept | there: strays removed | on the place left out: barrels kept | strays removed |
|---|---|---:|---:|---:|---:|
| none (all places) | fit | 20 of 20 | 5 of 14 | | |
| home_bathtile | fit | 19 of 19 | 2 of 4 | 1 of 1 | 3 of 10 |
| home_black | fill3 | 7 of 7 | 8 of 14 | 11 of 13 | 0 of 0 |
| home_glass | fit | 20 of 20 | 5 of 12 | 0 of 0 | 0 of 2 |
| home_ottoman | fit | 17 of 17 | 5 of 14 | 3 of 3 | 0 of 0 |
| home_wooddesk | fit | 18 of 18 | 3 of 12 | 2 of 2 | 2 of 2 |
| uc_palewood | fit | 19 of 19 | 5 of 14 | 1 of 1 | 0 of 0 |

Every rule on all places (barrels kept of the version's; stray boxes that come and go removed):

| rule | barrels kept | strays removed | by place: barrels kept / strays removed |
|---|---:|---:|---|
| none `{}` | 20 of 20 | 0 of 14 | home_bathtile 1 of 1 / 0 of 10; home_black 13 of 13 / 0 of 0; home_glass 0 of 0 / 0 of 2; home_ottoman 3 of 3 / 0 of 0; home_wooddesk 2 of 2 / 0 of 2; uc_palewood 1 of 1 / 0 of 0 |
| c05 `{"core": 0.5}` | 16 of 20 | 10 of 14 | home_bathtile 1 of 1 / 8 of 10; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 2 of 2; home_ottoman 1 of 3 / 0 of 0; home_wooddesk 2 of 2 / 0 of 2; uc_palewood 0 of 1 / 0 of 0 |
| c10 `{"core": 1.0}` | 5 of 20 | 11 of 14 | home_bathtile 1 of 1 / 9 of 10; home_black 3 of 13 / 0 of 0; home_glass 0 of 0 / 2 of 2; home_ottoman 1 of 3 / 0 of 0; home_wooddesk 0 of 2 / 0 of 2; uc_palewood 0 of 1 / 0 of 0 |
| u05 `{"core": 0.5, "of": "union"}` | 17 of 20 | 6 of 14 | home_bathtile 1 of 1 / 5 of 10; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 1 of 2; home_ottoman 2 of 3 / 0 of 0; home_wooddesk 2 of 2 / 0 of 2; uc_palewood 0 of 1 / 0 of 0 |
| u10 `{"core": 1.0, "of": "union"}` | 10 of 20 | 9 of 14 | home_bathtile 1 of 1 / 8 of 10; home_black 7 of 13 / 0 of 0; home_glass 0 of 0 / 1 of 2; home_ottoman 1 of 3 / 0 of 0; home_wooddesk 1 of 2 / 0 of 2; uc_palewood 0 of 1 / 0 of 0 |
| s0 `{"floor_w": 16}` | 17 of 20 | 11 of 14 | home_bathtile 1 of 1 / 9 of 10; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 2 of 2; home_ottoman 2 of 3 / 0 of 0; home_wooddesk 2 of 2 / 0 of 2; uc_palewood 0 of 1 / 0 of 0 |
| s0u `{"floor_w": 16, "of": "union"}` | 18 of 20 | 8 of 14 | home_bathtile 1 of 1 / 7 of 10; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 1 of 2; home_ottoman 3 of 3 / 0 of 0; home_wooddesk 2 of 2 / 0 of 2; uc_palewood 0 of 1 / 0 of 0 |
| s0c05 `{"floor_w": 16, "core": 0.5}` | 16 of 20 | 11 of 14 | home_bathtile 1 of 1 / 9 of 10; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 2 of 2; home_ottoman 1 of 3 / 0 of 0; home_wooddesk 2 of 2 / 0 of 2; uc_palewood 0 of 1 / 0 of 0 |
| fit `{"fit": [1.2, 1.15]}` | 20 of 20 | 5 of 14 | home_bathtile 1 of 1 / 3 of 10; home_black 13 of 13 / 0 of 0; home_glass 0 of 0 / 0 of 2; home_ottoman 3 of 3 / 0 of 0; home_wooddesk 2 of 2 / 2 of 2; uc_palewood 1 of 1 / 0 of 0 |
| c05fit `{"core": 0.5, "fit": [1.2, 1.15]}` | 16 of 20 | 14 of 14 | home_bathtile 1 of 1 / 10 of 10; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 2 of 2; home_ottoman 1 of 3 / 0 of 0; home_wooddesk 2 of 2 / 2 of 2; uc_palewood 0 of 1 / 0 of 0 |
| s0fit `{"floor_w": 16, "fit": [1.2, 1.15]}` | 17 of 20 | 14 of 14 | home_bathtile 1 of 1 / 10 of 10; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 2 of 2; home_ottoman 2 of 3 / 0 of 0; home_wooddesk 2 of 2 / 2 of 2; uc_palewood 0 of 1 / 0 of 0 |
| s0c05fit `{"floor_w": 16, "core": 0.5, "fit": [1.2, 1.15]}` | 16 of 20 | 14 of 14 | home_bathtile 1 of 1 / 10 of 10; home_black 12 of 13 / 0 of 0; home_glass 0 of 0 / 2 of 2; home_ottoman 1 of 3 / 0 of 0; home_wooddesk 2 of 2 / 2 of 2; uc_palewood 0 of 1 / 0 of 0 |
| fill3 `{"fill": 0.3}` | 18 of 20 | 8 of 14 | home_bathtile 1 of 1 / 7 of 10; home_black 11 of 13 / 0 of 0; home_glass 0 of 0 / 1 of 2; home_ottoman 3 of 3 / 0 of 0; home_wooddesk 2 of 2 / 0 of 2; uc_palewood 1 of 1 / 0 of 0 |
| fill5 `{"fill": 0.5}` | 15 of 20 | 11 of 14 | home_bathtile 1 of 1 / 8 of 10; home_black 9 of 13 / 0 of 0; home_glass 0 of 0 / 2 of 2; home_ottoman 2 of 3 / 0 of 0; home_wooddesk 2 of 2 / 1 of 2; uc_palewood 1 of 1 / 0 of 0 |
| t35 `{"table": 0.35}` | 18 of 20 | 0 of 14 | home_bathtile 1 of 1 / 0 of 10; home_black 13 of 13 / 0 of 0; home_glass 0 of 0 / 0 of 2; home_ottoman 2 of 3 / 0 of 0; home_wooddesk 2 of 2 / 0 of 2; uc_palewood 0 of 1 / 0 of 0 |
| t50 `{"table": 0.5}` | 15 of 20 | 3 of 14 | home_bathtile 1 of 1 / 0 of 10; home_black 13 of 13 / 0 of 0; home_glass 0 of 0 / 1 of 2; home_ottoman 1 of 3 / 0 of 0; home_wooddesk 0 of 2 / 2 of 2; uc_palewood 0 of 1 / 0 of 0 |
