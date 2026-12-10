# The rule for todayA: the add pass only when cast >= t

Base today. Score = found - stray boxes (placements; boxes per arrangement), mean of the clean run and six noise seeds. t = never is the base alone; t = 1 is todayA as it is.

## In-sample sweep (every train frame; the number this picks is IN-SAMPLE)

| t | frames with the add pass (clean) | found, clean | stray, clean | found, noise mean | stray, noise mean | score | boxes on clean empty frames, 7 runs | cluttered-empty, mean |
|---|---|---|---|---|---|---|---|---|
| 1 **picked** | 261 of 261 | 173.33 | 3.69 | 175.72 | 7.33 | 168.57 | 0 | 1.52 |
| 1.05 | 188 of 261 | 170.22 | 3.69 | 174.72 | 7.25 | 167.34 | 0 | 1.52 |
| 1.1 | 137 of 261 | 170.22 | 3.69 | 174.45 | 7.18 | 167.16 | 0 | 1.49 |
| 1.15 | 114 of 261 | 170.22 | 3.49 | 174.24 | 5.65 | 168.32 | 0 | 0.49 |
| 1.2 | 102 of 261 | 170.22 | 3.49 | 174.24 | 5.48 | 168.47 | 0 | 0.49 |
| 1.25 | 86 of 261 | 169.74 | 3.24 | 173.82 | 5.40 | 168.15 | 0 | 0.46 |
| 1.3 | 79 of 261 | 169.74 | 3.24 | 173.82 | 5.40 | 168.15 | 0 | 0.46 |
| 1.4 | 65 of 261 | 169.38 | 3.24 | 173.52 | 5.40 | 167.84 | 0 | 0.46 |
| 1.5 | 47 of 261 | 168.94 | 3.24 | 173.06 | 5.40 | 167.38 | 0 | 0.46 |
| never | 0 of 261 | 168.08 | 3.02 | 171.83 | 5.17 | 166.43 | 0 | 0.46 |

Fitted with brightness 1 left out, the pick is t = 1.2 (scores: 1: 173.11, 1.05: 172.00, 1.1: 171.95, 1.15: 173.12, 1.2: 173.26, 1.25: 172.85, 1.3: 172.85, 1.4: 172.49, 1.5: 171.81, never: 170.74).

## Leave one place out: the t picked without each place

| held-out place | frames | t picked on the other places | the runner-up's score gap |
|---|---|---|---|
| abp_gray | 8 | 1 | 0.39 |
| abp_white | 17 | 1 | 0.53 |
| campus_study | 21 | 1 | 0.10 |
| home_bathtile | 28 | 1 | 0.10 |
| home_black | 10 | 1.2 | 0.14 |
| home_glass | 36 | 1 | 0.93 |
| home_ottoman | 28 | 1.2 | 0.14 |
| home_white | 16 | 1 | 0.10 |
| home_wooddesk | 90 | 1.2 | 0.14 |
| uc_palewood | 7 | 1 | 0.10 |

## Held out, per run (each frame with the t picked without its place); the judged verdict is tools/judge.py's on the clean run

| run | today: found, stray | todayA (always): found, stray | the rule, held out: found, stray | the rule, in-sample t = 1: found, stray |
|---|---|---|---|---|
| clean | 168.08, 3.02 | 173.33, 3.69 | 170.22, 3.69 | 173.33, 3.69 |
| noise seed 1 | 172.79, 4.24 | 176.16, 5.09 | 174.93, 5.09 | 176.16, 5.09 |
| noise seed 2 | 171.80, 6.01 | 174.52, 9.77 | 173.80, 9.77 | 174.52, 9.77 |
| noise seed 3 | 172.43, 4.19 | 176.88, 5.59 | 174.68, 5.59 | 176.88, 5.59 |
| noise seed 4 | 172.27, 5.44 | 175.97, 8.79 | 174.63, 8.54 | 175.97, 8.79 |
| noise seed 5 | 168.24, 4.98 | 172.96, 6.23 | 171.60, 6.23 | 172.96, 6.23 |
| noise seed 6 | 173.41, 6.16 | 177.86, 8.51 | 175.77, 8.26 | 177.86, 8.51 |
| **mean of the six seeds** | 171.83, 5.17 | 175.72, 7.33 | 174.24, 7.25 | 175.72, 7.33 |

Boxes on clean empty frames over the 7 runs: base 0, always 0, lopo 0, insample 0.

Held out, the rule keeps 41 % of the add pass's found gain on the clean run (+2.14 of +5.25) and 62 % as the mean of the seeds (+2.41 of +3.90); stray boxes: always 3.69 clean / 7.33 seeds, the rule 3.69 / 7.25, the base 3.02 / 5.17.

