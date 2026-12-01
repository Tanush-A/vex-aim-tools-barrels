# Noise floor with the stripe by contrast (2026-12-01, git 30ae402)

`python barrels/experiments/2026-12-01_noise_contrast/run.py` (plan: `PREREG.md`). 261 train frames, all ordinary since 2026-12-01: 219 placements at 10 places. Today's default: found 168.1, boxes not on their barrel 3.0.

## How far found (over the ordinary conditions) moves, per set: largest fall / largest rise

| set | neighbours | found: fall / rise | boxes not on a barrel: fall / rise |
|---|---:|---|---|
| A color, one step | 14 | -1.33 / +2.11 | -1.59 / +1.75 |
| D contrast, one step | 20 | -1.08 / +2.08 | +0.00 / +4.00 |
| E photo re-shot (noise) | 6 | +0.16 / +5.33 | +1.18 / +3.14 |
| C check: joint moves + 4 noise seeds | 16 | -4.75 / +5.69 | +0.49 / +6.16 |

**Rule 2:** 11 of 16 check neighbours broke the A+D+E margins (check01, check02, check03, check04, check05, check08, check09, check10, check11, photo9, photo10): **margins widened with set C**.

## The margins

- Pass rule, found over the ordinary conditions: better above **+5.70**, worse below **-4.75** placements.
- Pass rule, boxes not on their barrel: worse above **+6.17**, better below -1.60.
- Boxes on empty frames with clutter: +3.60; clean: 0 (the hard line of 2026-11-26, kept although check05, check10 put a box on a clean empty frame: a deviation from PREREG rule 1, decided after the first run).
- Each place (drop in found larger than): home_white 1.00, campus_study 1.00, abp_gray 1.00, home_wooddesk 1.00, home_bathtile 1.00, home_glass 1.00, home_ottoman 1.00, uc_palewood 1.00, abp_white 1.00, home_black 1.00.
- Never-regress, each protected set (found drop / boxes rise): HOME 1.00 / 1.00, CAMPUS 1.00 / 1.00, GLASS 1.00 / 2.00, PALEWOOD 1.00 / 2.00, ABPWHITE 1.00 / 1.00, BATHROOM 1.00 / 1.00, OTTOMAN 1.00 / 1.00, ABPGRAY 1.00 / 3.00, BLACK 1.00 / 1.00, WOODDESK 1.00 / 1.00.

## Every neighbour (neighbour minus today, ordinary conditions together)

| set | neighbour | found | boxes not on a barrel | clean empty | worst place | pass rule | never-regress |
|---|---|---:|---:|---:|---|---|---|
| A | orange_h_lo-1 | +0.00 | +0.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| A | orange_h_lo+1 | -1.20 | -0.20 | +0 | abp_gray -1.00 | NO CLEAR DIFFERENCE | pass |
| A | orange_h_hi-1 | -1.33 | -1.59 | +0 | home_white -1.00 | NO CLEAR DIFFERENCE | pass |
| A | orange_h_hi+1 | +0.44 | +1.75 | +0 | home_bathtile -0.50 | NO CLEAR DIFFERENCE | pass |
| A | orange_s_lo-3 | +2.05 | +1.36 | +0 | uc_palewood -1.00 | NO CLEAR DIFFERENCE | pass |
| A | orange_s_lo+3 | +0.00 | +0.89 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| A | blue_h_lo-1 | +2.11 | +0.80 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| A | blue_h_lo+1 | +1.00 | -0.31 | +0 | campus_study -1.00 | NO CLEAR DIFFERENCE | pass |
| A | blue_h_hi-1 | -1.00 | +0.00 | +0 | abp_gray -1.00 | NO CLEAR DIFFERENCE | pass |
| A | blue_h_hi+1 | +0.00 | +0.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| A | blue_s_lo-3 | +0.80 | +0.00 | +0 | home_glass -0.20 | NO CLEAR DIFFERENCE | pass |
| A | blue_s_lo+3 | +0.25 | -0.20 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| A | v_min-2 | +0.00 | +0.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| A | v_min+2 | +0.00 | +0.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.margin-0.05 | +0.00 | +0.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.margin+0.05 | +0.00 | +0.20 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.width_share-0.05 | +0.00 | +0.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.width_share+0.05 | +0.00 | +0.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.window-0.05 | +2.08 | +2.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.window+0.05 | -1.08 | +0.00 | +0 | home_ottoman -0.50 | NO CLEAR DIFFERENCE | pass |
| D | c.strength_min-0.05 | +0.58 | +4.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.strength_min+0.05 | -1.08 | +0.00 | +0 | home_ottoman -0.50 | NO CLEAR DIFFERENCE | pass |
| D | c.orange_min-0.05 | +2.00 | +0.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.orange_min+0.05 | +0.00 | +0.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.extent-0.025 | +0.11 | +0.11 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.extent+0.025 | -0.33 | +0.00 | +0 | home_wooddesk -0.33 | NO CLEAR DIFFERENCE | pass |
| D | c.match-0.05 | +0.00 | +0.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.match+0.05 | +0.00 | +0.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.distinct-0.05 | +1.00 | +0.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.distinct+0.05 | +0.25 | +0.20 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.v_min-2 | -0.25 | +0.00 | +0 | home_ottoman -0.25 | NO CLEAR DIFFERENCE | pass |
| D | c.v_min+2 | -0.25 | +0.00 | +0 | home_ottoman -0.25 | NO CLEAR DIFFERENCE | pass |
| D | c.offset-1 | +0.47 | +2.00 | +0 | home_white +0.00 | NO CLEAR DIFFERENCE | pass |
| D | c.offset+1 | -0.72 | +0.00 | +0 | home_bathtile -0.25 | NO CLEAR DIFFERENCE | pass |
| E | photo1 | +4.72 | +1.23 | +0 | campus_study -1.00 | NO CLEAR DIFFERENCE | pass |
| E | photo2 | +3.72 | +2.99 | +0 | home_white -1.00 | NO CLEAR DIFFERENCE | pass |
| E | photo3 | +4.36 | +1.18 | +0 | campus_study -1.00 | NO CLEAR DIFFERENCE | pass |
| E | photo4 | +4.19 | +2.43 | +0 | home_bathtile -1.00 | NO CLEAR DIFFERENCE | pass |
| E | photo5 | +0.16 | +1.97 | +0 | campus_study -1.00 | NO CLEAR DIFFERENCE | pass |
| E | photo6 | +5.33 | +3.14 | +0 | home_bathtile -0.50 | NO CLEAR DIFFERENCE | pass |
| C | check01 | +5.41 | +4.66 | +0 | home_white -1.00 | NO CLEAR DIFFERENCE | pass |
| C | check02 | -2.22 | +3.49 | +0 | home_white -1.00 | NO CLEAR DIFFERENCE | pass |
| C | check03 | +5.38 | +2.69 | +0 | abp_gray -1.00 | NO CLEAR DIFFERENCE | pass |
| C | check04 | +0.03 | +4.29 | +0 | home_white -1.00 | NO CLEAR DIFFERENCE | pass |
| C | check05 | +5.16 | +6.16 | +1 | campus_study -1.00 | FAIL | FAIL: clean empty frames +1 |
| C | check06 | -0.09 | +2.14 | +0 | campus_study -1.00 | NO CLEAR DIFFERENCE | pass |
| C | check07 | +1.33 | +3.49 | +0 | home_white -1.00 | NO CLEAR DIFFERENCE | pass |
| C | check08 | -2.17 | +0.49 | +0 | home_white -1.00 | NO CLEAR DIFFERENCE | pass |
| C | check09 | -4.75 | +1.41 | +0 | home_white -1.00 | NO CLEAR DIFFERENCE | pass |
| C | check10 | +3.41 | +2.47 | +1 | abp_gray -1.00 | FAIL | FAIL: clean empty frames +1 |
| C | check11 | +1.64 | +3.41 | +0 | home_white -1.00 | NO CLEAR DIFFERENCE | pass |
| C | check12 | +2.56 | +2.35 | +0 | home_bathtile -0.50 | NO CLEAR DIFFERENCE | pass |
| C | photo7 | +3.72 | +2.88 | +0 | abp_gray -1.00 | NO CLEAR DIFFERENCE | pass |
| C | photo8 | +2.57 | +2.76 | +0 | home_bathtile -0.50 | NO CLEAR DIFFERENCE | pass |
| C | photo9 | +4.72 | +4.27 | +0 | uc_palewood -1.00 | NO CLEAR DIFFERENCE | pass |
| C | photo10 | +5.69 | +2.77 | +0 | home_bathtile -0.25 | NO CLEAR DIFFERENCE | pass |
