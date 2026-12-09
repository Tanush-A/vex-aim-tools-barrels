# Step 1: what there is to remove (clean train photos, no learning)

Counts are per frame (a barrel shot under 3 lights counts 3 times). 'True boxes' = found or found with the box off.
'On nothing' boxes are what a shape verifier can remove; a second box or a wrong-color box sits on a barrel.

## Brightness 1 out (in scope)

### today

| place | frames | barrels (label boxes) | true boxes | on nothing | second box | wrong color | boxes on empty frames |
|---|---|---|---|---|---|---|---|
| abp_gray | 8 | 16 | 16 | 0 | 0 | 0 | 0 |
| abp_white | 17 | 32 | 28 | 0 | 0 | 0 | 0 |
| campus_study | 21 | 35 | 35 | 0 | 0 | 0 | 0 |
| home_bathtile | 28 | 60 | 54 | 0 | 1 | 1 | 0 |
| home_black | 10 | 26 | 7 | 0 | 0 | 0 | 0 |
| home_glass | 36 | 75 | 75 | 3 | 0 | 0 | 0 |
| home_ottoman | 28 | 60 | 34 | 1 | 0 | 0 | 0 |
| home_white | 16 | 29 | 28 | 0 | 0 | 0 | 0 |
| home_wooddesk | 60 | 126 | 89 | 1 | 0 | 5 | 0 |
| uc_palewood | 7 | 15 | 13 | 1 | 0 | 0 | 0 |
| ALL | 231 | 474 | 379 | 6 | 1 | 6 | 0 |

### today_H0

| place | frames | barrels (label boxes) | true boxes | on nothing | second box | wrong color | boxes on empty frames |
|---|---|---|---|---|---|---|---|
| abp_gray | 8 | 16 | 16 | 1 | 0 | 0 | 1 |
| abp_white | 17 | 32 | 28 | 0 | 0 | 0 | 0 |
| campus_study | 21 | 35 | 35 | 0 | 0 | 0 | 0 |
| home_bathtile | 28 | 60 | 60 | 0 | 1 | 1 | 0 |
| home_black | 10 | 26 | 9 | 0 | 0 | 0 | 0 |
| home_glass | 36 | 75 | 75 | 8 | 0 | 0 | 3 |
| home_ottoman | 28 | 60 | 40 | 1 | 0 | 0 | 0 |
| home_white | 16 | 29 | 28 | 0 | 0 | 0 | 0 |
| home_wooddesk | 60 | 126 | 97 | 1 | 0 | 5 | 0 |
| uc_palewood | 7 | 15 | 13 | 1 | 0 | 0 | 0 |
| ALL | 231 | 474 | 401 | 12 | 1 | 6 | 4 |

### N10S1

| place | frames | barrels (label boxes) | true boxes | on nothing | second box | wrong color | boxes on empty frames |
|---|---|---|---|---|---|---|---|
| abp_gray | 8 | 16 | 16 | 0 | 0 | 0 | 0 |
| abp_white | 17 | 32 | 28 | 0 | 0 | 0 | 0 |
| campus_study | 21 | 35 | 35 | 0 | 0 | 0 | 0 |
| home_bathtile | 28 | 60 | 58 | 4 | 0 | 0 | 1 |
| home_black | 10 | 26 | 23 | 0 | 0 | 0 | 0 |
| home_glass | 36 | 75 | 75 | 5 | 0 | 0 | 1 |
| home_ottoman | 28 | 60 | 38 | 0 | 2 | 0 | 0 |
| home_white | 16 | 29 | 28 | 0 | 0 | 0 | 0 |
| home_wooddesk | 60 | 126 | 108 | 1 | 0 | 1 | 0 |
| uc_palewood | 7 | 15 | 13 | 0 | 0 | 0 | 0 |
| ALL | 231 | 474 | 422 | 10 | 2 | 1 | 2 |

### N10S1_H0

| place | frames | barrels (label boxes) | true boxes | on nothing | second box | wrong color | boxes on empty frames |
|---|---|---|---|---|---|---|---|
| abp_gray | 8 | 16 | 16 | 1 | 0 | 0 | 1 |
| abp_white | 17 | 32 | 28 | 0 | 0 | 0 | 0 |
| campus_study | 21 | 35 | 35 | 0 | 0 | 0 | 0 |
| home_bathtile | 28 | 60 | 60 | 4 | 0 | 0 | 1 |
| home_black | 10 | 26 | 23 | 0 | 0 | 0 | 0 |
| home_glass | 36 | 75 | 75 | 10 | 0 | 0 | 4 |
| home_ottoman | 28 | 60 | 42 | 0 | 2 | 0 | 0 |
| home_white | 16 | 29 | 28 | 0 | 0 | 0 | 0 |
| home_wooddesk | 60 | 126 | 111 | 1 | 0 | 1 | 0 |
| uc_palewood | 7 | 15 | 13 | 0 | 0 | 0 | 0 |
| ALL | 231 | 474 | 431 | 16 | 2 | 1 | 6 |

## All 261 ordinary train frames

### today

| place | frames | barrels (label boxes) | true boxes | on nothing | second box | wrong color | boxes on empty frames |
|---|---|---|---|---|---|---|---|
| abp_gray | 8 | 16 | 16 | 0 | 0 | 0 | 0 |
| abp_white | 17 | 32 | 28 | 0 | 0 | 0 | 0 |
| campus_study | 21 | 35 | 35 | 0 | 0 | 0 | 0 |
| home_bathtile | 28 | 60 | 54 | 0 | 1 | 1 | 0 |
| home_black | 10 | 26 | 7 | 0 | 0 | 0 | 0 |
| home_glass | 36 | 75 | 75 | 3 | 0 | 0 | 0 |
| home_ottoman | 28 | 60 | 34 | 1 | 0 | 0 | 0 |
| home_white | 16 | 29 | 28 | 0 | 0 | 0 | 0 |
| home_wooddesk | 90 | 189 | 89 | 1 | 0 | 5 | 0 |
| uc_palewood | 7 | 15 | 13 | 1 | 0 | 0 | 0 |
| ALL | 261 | 537 | 379 | 6 | 1 | 6 | 0 |

### today_H0

| place | frames | barrels (label boxes) | true boxes | on nothing | second box | wrong color | boxes on empty frames |
|---|---|---|---|---|---|---|---|
| abp_gray | 8 | 16 | 16 | 1 | 0 | 0 | 1 |
| abp_white | 17 | 32 | 28 | 0 | 0 | 0 | 0 |
| campus_study | 21 | 35 | 35 | 0 | 0 | 0 | 0 |
| home_bathtile | 28 | 60 | 60 | 0 | 1 | 1 | 0 |
| home_black | 10 | 26 | 9 | 0 | 0 | 0 | 0 |
| home_glass | 36 | 75 | 75 | 8 | 0 | 0 | 3 |
| home_ottoman | 28 | 60 | 40 | 1 | 0 | 0 | 0 |
| home_white | 16 | 29 | 28 | 0 | 0 | 0 | 0 |
| home_wooddesk | 90 | 189 | 97 | 1 | 0 | 5 | 0 |
| uc_palewood | 7 | 15 | 13 | 1 | 0 | 0 | 0 |
| ALL | 261 | 537 | 401 | 12 | 1 | 6 | 4 |

### N10S1

| place | frames | barrels (label boxes) | true boxes | on nothing | second box | wrong color | boxes on empty frames |
|---|---|---|---|---|---|---|---|
| abp_gray | 8 | 16 | 16 | 0 | 0 | 0 | 0 |
| abp_white | 17 | 32 | 28 | 0 | 0 | 0 | 0 |
| campus_study | 21 | 35 | 35 | 0 | 0 | 0 | 0 |
| home_bathtile | 28 | 60 | 58 | 4 | 0 | 0 | 1 |
| home_black | 10 | 26 | 23 | 0 | 0 | 0 | 0 |
| home_glass | 36 | 75 | 75 | 5 | 0 | 0 | 1 |
| home_ottoman | 28 | 60 | 38 | 0 | 2 | 0 | 0 |
| home_white | 16 | 29 | 28 | 0 | 0 | 0 | 0 |
| home_wooddesk | 90 | 189 | 109 | 1 | 0 | 1 | 0 |
| uc_palewood | 7 | 15 | 13 | 0 | 0 | 0 | 0 |
| ALL | 261 | 537 | 423 | 10 | 2 | 1 | 2 |

### N10S1_H0

| place | frames | barrels (label boxes) | true boxes | on nothing | second box | wrong color | boxes on empty frames |
|---|---|---|---|---|---|---|---|
| abp_gray | 8 | 16 | 16 | 1 | 0 | 0 | 1 |
| abp_white | 17 | 32 | 28 | 0 | 0 | 0 | 0 |
| campus_study | 21 | 35 | 35 | 0 | 0 | 0 | 0 |
| home_bathtile | 28 | 60 | 60 | 4 | 0 | 0 | 1 |
| home_black | 10 | 26 | 23 | 0 | 0 | 0 | 0 |
| home_glass | 36 | 75 | 75 | 10 | 0 | 0 | 4 |
| home_ottoman | 28 | 60 | 42 | 0 | 2 | 0 | 0 |
| home_white | 16 | 29 | 28 | 0 | 0 | 0 | 0 |
| home_wooddesk | 90 | 189 | 112 | 1 | 0 | 1 | 0 |
| uc_palewood | 7 | 15 | 13 | 0 | 0 | 0 | 0 |
| ALL | 261 | 537 | 432 | 16 | 2 | 1 | 6 |
