# The rule for R1A: the add pass only when cast >= t

Base R1. Score = found - stray boxes (placements; boxes per arrangement), mean of the clean run and six noise seeds. t = never is the base alone; t = 1 is R1A as it is.

## In-sample sweep (every train frame; the number this picks is IN-SAMPLE)

| t | frames with the add pass (clean) | found, clean | stray, clean | found, noise mean | stray, noise mean | score | boxes on clean empty frames, 7 runs | cluttered-empty, mean |
|---|---|---|---|---|---|---|---|---|
| 1 **picked** | 261 of 261 | 183.39 | 5.09 | 183.32 | 8.88 | 174.99 | 0 | 1.69 |
| 1.05 | 188 of 261 | 179.28 | 5.09 | 181.31 | 8.76 | 172.79 | 0 | 1.69 |
| 1.1 | 137 of 261 | 179.28 | 5.09 | 181.19 | 8.69 | 172.73 | 0 | 1.66 |
| 1.15 | 114 of 261 | 179.28 | 4.69 | 181.10 | 7.16 | 174.03 | 0 | 0.66 |
| 1.2 | 102 of 261 | 179.28 | 4.69 | 181.10 | 6.99 | 174.18 | 0 | 0.66 |
| 1.25 | 86 of 261 | 178.81 | 4.44 | 180.69 | 6.78 | 173.97 | 0 | 0.63 |
| 1.3 | 79 of 261 | 178.81 | 4.44 | 180.35 | 6.78 | 173.68 | 0 | 0.63 |
| 1.4 | 65 of 261 | 178.69 | 4.44 | 180.13 | 6.77 | 173.49 | 0 | 0.63 |
| 1.5 | 47 of 261 | 178.14 | 4.44 | 179.42 | 6.77 | 172.80 | 0 | 0.63 |
| never | 0 of 261 | 177.67 | 3.72 | 178.72 | 6.21 | 172.72 | 0 | 0.63 |

Fitted with brightness 1 left out, the pick is t = 1 (scores: 1: 180.00, 1.05: 177.92, 1.1: 177.98, 1.15: 179.28, 1.2: 179.42, 1.25: 179.13, 1.3: 178.84, 1.4: 178.55, 1.5: 177.54, never: 177.30).

## Leave one place out: the t picked without each place

| held-out place | frames | t picked on the other places | the runner-up's score gap |
|---|---|---|---|
| abp_gray | 8 | 1 | 1.10 |
| abp_white | 17 | 1 | 1.25 |
| campus_study | 21 | 1 | 0.82 |
| home_bathtile | 28 | 1 | 0.82 |
| home_black | 10 | 1.2 | 0.14 |
| home_glass | 36 | 1 | 1.70 |
| home_ottoman | 28 | 1 | 0.78 |
| home_white | 16 | 1 | 0.82 |
| home_wooddesk | 90 | 1 | 0.58 |
| uc_palewood | 7 | 1 | 0.82 |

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

