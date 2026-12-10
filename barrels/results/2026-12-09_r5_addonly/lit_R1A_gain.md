# The rule for R1A: the add pass only when gain >= t

Base R1. Score = found - stray boxes (placements; boxes per arrangement), mean of the clean run and six noise seeds. t = never is the base alone; t = 1 is R1A as it is.

## In-sample sweep (every train frame; the number this picks is IN-SAMPLE)

| t | frames with the add pass (clean) | found, clean | stray, clean | found, noise mean | stray, noise mean | score | boxes on clean empty frames, 7 runs | cluttered-empty, mean |
|---|---|---|---|---|---|---|---|---|
| 1 **picked** | 261 of 261 | 183.39 | 5.09 | 183.32 | 8.88 | 174.99 | 0 | 1.69 |
| 1.05 | 67 of 261 | 178.25 | 3.97 | 179.46 | 6.35 | 173.28 | 0 | 0.63 |
| 1.1 | 57 of 261 | 178.00 | 3.72 | 179.35 | 6.27 | 173.25 | 0 | 0.63 |
| 1.2 | 46 of 261 | 177.89 | 3.72 | 179.12 | 6.21 | 173.09 | 0 | 0.63 |
| 1.3 | 43 of 261 | 177.78 | 3.72 | 179.11 | 6.21 | 173.06 | 0 | 0.63 |
| 1.5 | 42 of 261 | 177.78 | 3.72 | 179.11 | 6.21 | 173.06 | 0 | 0.63 |
| 2 | 36 of 261 | 177.78 | 3.72 | 179.11 | 6.21 | 173.06 | 0 | 0.63 |
| 3 | 32 of 261 | 177.78 | 3.72 | 179.02 | 6.21 | 172.99 | 0 | 0.63 |
| never | 0 of 261 | 177.67 | 3.72 | 178.72 | 6.21 | 172.72 | 0 | 0.63 |

Fitted with brightness 1 left out, the pick is t = 1 (scores: 1: 180.00, 1.05: 177.77, 1.1: 177.71, 1.2: 177.46, 1.3: 177.41, 1.5: 177.41, 2: 177.41, 3: 177.34, never: 177.30).

## Leave one place out: the t picked without each place

| held-out place | frames | t picked on the other places | the runner-up's score gap |
|---|---|---|---|
| abp_gray | 8 | 1 | 2.00 |
| abp_white | 17 | 1 | 2.15 |
| campus_study | 21 | 1 | 1.72 |
| home_bathtile | 28 | 1 | 2.04 |
| home_black | 10 | 1.05 | 0.03 |
| home_glass | 36 | 1 | 2.60 |
| home_ottoman | 28 | 1 | 1.68 |
| home_white | 16 | 1 | 1.72 |
| home_wooddesk | 90 | 1 | 0.61 |
| uc_palewood | 7 | 1 | 1.29 |

## Held out, per run (each frame with the t picked without its place); the judged verdict is tools/judge.py's on the clean run

| run | R1: found, stray | R1A (always): found, stray | the rule, held out: found, stray | the rule, in-sample t = 1: found, stray |
|---|---|---|---|---|
| clean | 177.67, 3.72 | 183.39, 5.09 | 179.39, 5.09 | 183.39, 5.09 |
| noise seed 1 | 178.89, 4.94 | 184.94, 6.49 | 181.94, 6.49 | 184.94, 6.49 |
| noise seed 2 | 177.56, 7.37 | 180.25, 11.74 | 180.25, 11.74 | 180.25, 11.74 |
| noise seed 3 | 183.03, 5.14 | 186.11, 7.72 | 186.11, 7.72 | 186.11, 7.72 |
| noise seed 4 | 179.53, 6.76 | 183.69, 10.11 | 181.69, 10.11 | 183.69, 10.11 |
| noise seed 5 | 173.31, 5.23 | 180.72, 7.23 | 176.72, 7.23 | 180.72, 7.23 |
| noise seed 6 | 180.03, 7.82 | 184.19, 9.97 | 182.19, 9.97 | 184.19, 9.97 |
| **mean of the six seeds** | 178.72, 6.21 | 183.32, 8.88 | 181.49, 8.88 | 183.32, 8.88 |

Boxes on clean empty frames over the 7 runs: base 0, always 0, lopo 0, insample 0.

Held out, the rule keeps 30 % of the add pass's found gain on the clean run (+1.72 of +5.72) and 60 % as the mean of the seeds (+2.76 of +4.60); stray boxes: always 5.09 clean / 8.88 seeds, the rule 5.09 / 8.88, the base 3.72 / 6.21.

