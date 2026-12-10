# The margins of the flicker clause (2026-12-09, git fddb412, plan reduced, photo noise cal)

`python barrels/experiments/2026-12-09_flicker_gate/margins.py --plan reduced` (plan: `PREREG.md`). 261 train frames, each played as 11 frames. The clause decides on 231 frames (not gated: lampcool1_wood, lampmid1_wood, lampwarm1_wood). Rule 3 held: the rebuilt default gave `pipeline.detect_frame`'s records on 66 frames.

## Today (`pipeline.detect_frame`, seeds 1..10)

| | gated frames | every train frame |
|---|---|---|
| raw: barrels found in every run (steady) | 297 | 297 |
| raw: barrels that flicker (found in some runs, not all), of those ever found | 26.85 % (109 of 406) | 26.85 % (109 of 406) |
| raw: barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs | 43.32 % (175 of 404) | 43.32 % (175 of 404) |
| raw: boxes on no barrel that come and go | 36 | 36 |
| shown: barrels whose shown box goes on or off, of those ever shown | 8.06 % (32 of 397) | 8.06 % (32 of 397) |
| shown: barrels whose shown box jumps over 10 %, of those shown twice in a row | 15.60 % (61 of 391) | 15.60 % (61 of 391) |
| for information: found per run, mean (per frame) | 363.1 | 363.1 |
| for information: barrels whose box itself comes and goes | 77 | 77 |
| for information: flips | 278 | 278 |
| for information: distinct stray boxes | 38 | 38 |
| for information: shown on/off changes | 56 | 56 |
| for information: shown jumps | 118 | 118 |
| for information: stray boxes ever shown | 13 | 13 |
| for information: boxes on clean empty frames, all runs | 0 | 0 |

## How far each number moves in the bad direction, per set (gated frames; a share in points; the largest of the set)

| set | neighbours | steady barrels | flickering share | edge moves | stray boxes that come and go | shown on/off | shown jumps |
|---|---:|---:|---:|---:|---:|---:|---:|
| S today's detector, other seeds | 3 | +6 | +1.12 | -0.70 | +2 | +0.80 | +2.23 |
| J joint moves check01..08 | 8 | +0 | -0.87 | +1.60 | +9 | +0.32 | +1.82 |
| C check only: joint moves, 2 seed sets | 6 | +1 | +1.13 | +1.34 | +11 | +0.84 | +2.18 |

**Rule 2:** 3 of 6 check neighbours fail under the S+J margins (check09: shown on/off; check10: stray boxes that come and go; seeds41-50: flickering share), more than the 1 allowed: **margins widened with set C**.

## The margins (a number fails when it is worse than the baseline by more than this)

| number | margin, gated frames (the clause) | from S+J alone | one barrel (the floor) | every train frame (information) |
|---|---:|---:|---:|---:|
| raw: barrels found in every run (steady) | **6** | 6 | 1 | 6 |
| raw: barrels that flicker (found in some runs, not all), of those ever found | **1.14 points** | 1.13 points | 0.25 points | 1.14 points |
| raw: barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs | **1.60 points** | 1.60 points | 0.25 points | 1.60 points |
| raw: boxes on no barrel that come and go | **11** | 9 | 1 | 11 |
| shown: barrels whose shown box goes on or off, of those ever shown | **0.85 points** | 0.81 points | 0.25 points | 0.85 points |
| shown: barrels whose shown box jumps over 10 %, of those shown twice in a row | **2.23 points** | 2.23 points | 0.26 points | 2.23 points |

## Every neighbour (neighbour minus today in the bad direction, gated frames; + = worse; a share in points)

| set | neighbour | steady barrels | flickering share | edge moves | stray boxes that come and go | shown on/off | shown jumps | under the final margins |
|---|---|---:|---:|---:|---:|---:|---:|---|
| S | seeds11-20 | +6 | +1.12 | -1.22 | +1 | +0.80 | +1.66 | pass |
| S | seeds21-30 | +0 | -0.36 | -1.90 | -3 | -0.48 | +0.77 | pass |
| S | seeds31-40 | -4 | -1.91 | -0.70 | +2 | +0.08 | +2.23 | pass |
| J | check01 | -5 | -0.87 | +1.56 | +4 | -0.39 | -0.70 | pass |
| J | check02 | -5 | -3.69 | -0.24 | -6 | -0.83 | -0.90 | pass |
| J | check03 | -7 | -1.17 | -0.39 | +4 | -1.33 | +1.61 | pass |
| J | check04 | -9 | -3.73 | +1.60 | +1 | +0.32 | +0.04 | pass |
| J | check05 | -12 | -3.33 | +0.51 | +9 | -2.11 | +1.82 | pass |
| J | check06 | +0 | -1.28 | -3.37 | +3 | -0.59 | +0.11 | pass |
| J | check07 | -6 | -2.60 | +1.60 | -2 | -0.21 | -1.61 | pass |
| J | check08 | -7 | -3.81 | +1.04 | -10 | -0.13 | +1.07 | pass |
| C | check09 | -1 | -1.53 | -0.78 | -1 | +0.84 | -0.44 | pass |
| C | check10 | -1 | -0.07 | -0.56 | +11 | -0.83 | +1.87 | pass |
| C | check11 | -9 | -2.40 | +1.34 | +1 | +0.19 | -0.59 | pass |
| C | check12 | -2 | -0.86 | -4.54 | +1 | -0.64 | -2.06 | pass |
| C | seeds41-50 | +1 | +1.13 | -0.91 | +3 | -1.41 | +2.18 | pass |
| C | seeds51-60 | +0 | -0.36 | -2.30 | +5 | +0.78 | -0.08 | pass |
