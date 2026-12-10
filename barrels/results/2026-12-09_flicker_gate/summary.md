# The margins of the flicker clause (2026-12-09, git 07c61a3, plan reduced)

`python barrels/experiments/2026-12-09_flicker_gate/margins.py --plan reduced` (plan: `PREREG.md`). 261 train frames, each played as 11 frames. The clause decides on 231 frames (not gated: lampcool1_wood, lampmid1_wood, lampwarm1_wood). Rule 3 held: the rebuilt default gave `pipeline.detect_frame`'s records on 66 frames.

## Today (`pipeline.detect_frame`, seeds 1..10)

| | gated frames | every train frame |
|---|---|---|
| raw: barrels found in every run (steady) | 331 | 331 |
| raw: barrels that flicker (found in some runs, not all), of those ever found | 15.35 % (60 of 391) | 15.35 % (60 of 391) |
| raw: barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs | 26.82 % (107 of 399) | 26.82 % (107 of 399) |
| raw: boxes on no barrel that come and go | 22 | 22 |
| shown: barrels whose shown box goes on or off, of those ever shown | 2.82 % (11 of 390) | 2.82 % (11 of 390) |
| shown: barrels whose shown box jumps over 10 %, of those shown twice in a row | 11.60 % (45 of 388) | 11.60 % (45 of 388) |
| for information: found per run, mean (per frame) | 367.9 | 367.9 |
| for information: barrels whose box itself comes and goes | 34 | 34 |
| for information: flips | 151 | 151 |
| for information: distinct stray boxes | 26 | 26 |
| for information: shown on/off changes | 17 | 17 |
| for information: shown jumps | 89 | 89 |
| for information: stray boxes ever shown | 14 | 14 |
| for information: boxes on clean empty frames, all runs | 0 | 0 |

## How far each number moves in the bad direction, per set (gated frames; a share in points; the largest of the set)

| set | neighbours | steady barrels | flickering share | edge moves | stray boxes that come and go | shown on/off | shown jumps |
|---|---:|---:|---:|---:|---:|---:|---:|
| S today's detector, other seeds | 3 | +0 | -0.22 | +0.43 | -1 | +1.49 | -0.03 |
| J joint moves check01..08 | 8 | +4 | +0.39 | +2.25 | +6 | +1.38 | -0.40 |
| C check only: joint moves, 2 seed sets | 6 | +6 | +2.58 | +0.34 | +2 | +2.24 | +0.14 |

**Rule 2:** 4 of 6 check neighbours fail under the S+J margins (check09: steady barrels; check10: steady barrels, flickering share; seeds41-50: flickering share; seeds51-60: flickering share, shown on/off), more than the 1 allowed: **margins widened with set C**.

## The margins (a number fails when it is worse than the baseline by more than this)

| number | margin, gated frames (the clause) | from S+J alone | one barrel (the floor) | every train frame (information) |
|---|---:|---:|---:|---:|
| raw: barrels found in every run (steady) | **6** | 4 | 1 | 6 |
| raw: barrels that flicker (found in some runs, not all), of those ever found | **2.59 points** | 0.40 points | 0.26 points | 2.59 points |
| raw: barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs | **2.25 points** | 2.25 points | 0.25 points | 2.25 points |
| raw: boxes on no barrel that come and go | **6** | 6 | 1 | 6 |
| shown: barrels whose shown box goes on or off, of those ever shown | **2.25 points** | 1.50 points | 0.26 points | 2.25 points |
| shown: barrels whose shown box jumps over 10 %, of those shown twice in a row | **0.26 points** | 0.26 points | 0.26 points | 0.26 points |

## Every neighbour (neighbour minus today in the bad direction, gated frames; + = worse; a share in points)

| set | neighbour | steady barrels | flickering share | edge moves | stray boxes that come and go | shown on/off | shown jumps | under the final margins |
|---|---|---:|---:|---:|---:|---:|---:|---|
| S | seeds11-20 | +0 | -0.22 | -1.57 | -4 | +0.25 | -0.03 | pass |
| S | seeds21-30 | -5 | -0.84 | +0.12 | -1 | +0.24 | -0.32 | pass |
| S | seeds31-40 | -2 | -0.29 | +0.43 | -5 | +1.49 | -1.37 | pass |
| J | check01 | -1 | +0.39 | -0.45 | +2 | +0.97 | -0.40 | pass |
| J | check02 | +0 | -2.91 | -1.10 | -6 | +1.38 | -0.78 | pass |
| J | check03 | -6 | -0.45 | +0.39 | +1 | +0.20 | -0.74 | pass |
| J | check04 | -5 | -3.30 | +0.11 | +2 | +0.81 | -2.20 | pass |
| J | check05 | -4 | -0.16 | +2.25 | +6 | +0.45 | -1.17 | pass |
| J | check06 | +0 | -2.22 | -1.04 | -5 | +0.57 | -1.10 | pass |
| J | check07 | +4 | -0.95 | -1.69 | -5 | +0.80 | -1.18 | pass |
| J | check08 | +3 | -2.58 | -0.38 | -10 | +0.34 | -1.57 | pass |
| C | check09 | +6 | -1.78 | -1.10 | -2 | +0.65 | -0.87 | pass |
| C | check10 | +6 | +2.58 | +0.34 | +2 | +0.22 | -0.57 | pass |
| C | check11 | -5 | -1.72 | -1.32 | -1 | +0.98 | +0.14 | pass |
| C | check12 | -6 | -2.88 | -3.74 | -5 | +1.07 | -0.34 | pass |
| C | seeds41-50 | +2 | +0.51 | -0.07 | -6 | +0.99 | -0.29 | pass |
| C | seeds51-60 | +3 | +0.77 | -1.07 | +1 | +2.24 | -1.85 | pass |
