# L-a: the add-only overlap rule, stage 1 (the clean photos), 2026-12-13

Made by `experiments/2026-12-12_la_overlap/compare.py` from the runs of `run.sh stage1`. Plan, pass rule and the staging: `PREREG.md` (amendments 1 and 2). Found is out of 219 placements. **Only the clean photos were judged.** The noise seeds, the count gate, the flicker clause and everything under the calibrated noise are "not run": dropped by the coordinator's compute triage, not by a result. The rows of the bases in the second table are their stored runs, for reference (old = the judge's photo noise, cal = the camera-matched noise).

- Rule off, `C1s`: boxes equal to the stored `results/versions/C1s/boxes.json` on 261 of 261 frames.
- Rule off, `N10S1`: boxes equal to the stored `results/versions/N10S1/boxes.json` on 261 of 261 frames.

### Stage 1: the clean photos, each version against its own base

| version | base | found, of 219 | found, base -> version | gained / lost | boxes off a barrel | boxes on clean empty frames | cluttered-empty boxes | the judge against its base | enters the combined finalist (the coordinator's rule) |
|---|---|---|---|---|---|---|---|---|---|
| **today_ov** | today | 168.41 | 168.08 -> 168.41 (+0.33) | 3 / 0 | 3.02 -> 3.02 | 0 | 0.0 -> 0.0 | NO CLEAR DIFFERENCE | NO: found up by 0.5 or more |
| **C1s_ov** | C1s | 186.25 | 184.81 -> 186.25 (+1.44) | 5 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 | NO CLEAR DIFFERENCE | yes |
| **N10S1_ov** | N10S1 | 190.17 | 189.17 -> 190.17 (+1.00) | 1 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 | NO CLEAR DIFFERENCE | yes |

### Every check, and what was not run

| version | noise | found (clean) | seeds PASS of 6 vs today | count gate | flicker clause | boxes off a barrel (clean) | boxes off a barrel, seeds (min to max) | stray boxes that come and go |
|---|---|---|---|---|---|---|---|---|
| today | clean | 168.08 | | | | 3.02 | | |
| **today_ov** | old | 168.41 | not run | not run | not run | 3.02 | not run | not run |
| **today_ov** | cal | 168.41 | not run | not run | not run | 3.02 | not run | not run |
| C1s | old | 184.81 | 6 | PASS | PASS | 3.72 | 5.98 to 9.41 | 26 |
| **C1s_ov** | old | 186.25 | not run | not run | not run | 3.72 | not run | not run |
| C1s | cal | 184.81 | 4 | PASS | FAIL (stray boxes that come and go) | 3.72 | 9.58 to 12.76 | 54 |
| **C1s_ov** | cal | 186.25 | not run | not run | not run | 3.72 | not run | not run |
| N10S1 | old | 189.17 | 6 | PASS |  | 2.72 | 4.0 to 7.41 |  |
| **N10S1_ov** | old | 190.17 | not run | not run | not run | 2.72 | not run | not run |
| N10S1 | cal | 189.17 | 6 | PASS | FAIL (stray boxes that come and go) | 2.72 | 5.2 to 8.32 | 75 |
| **N10S1_ov** | cal | 190.17 | not run | not run | not run | 2.72 | not run | not run |

## today_ov (base today)

**Stage 1, clean photos.** Against today: NO CLEAR DIFFERENCE, found 168.08 -> 168.41 (+0.33), gained / lost 3 / 0, boxes off a barrel 3.02 -> 3.02, boxes on clean empty frames 0, cluttered-empty boxes 0.0 -> 0.0.

By place, against its base: home_wooddesk 8.78 -> 9.11.

Per frame, all 261 judged frames, against today: strict hits +3, boxes off a barrel +0; frames whose boxes differ at all: 3. The census's barrels found: 3 of 4 (not found: `4A8B_lampcool6_wood_occl_02` blue). The train example's blue barrel: found.

Better: `4A8B_lampcool3_wood_occl_04`: blue #1 missed -> found; `4A8B_lampcool6_wood_cluster_01`: blue #2 missed -> found; `4A8B_lampcool6_wood_occl_04`: blue #1 missed -> found.

Worse: nothing.

Clause 1 (nothing lost, more barrels gained than new boxes off a barrel, no box on a clean empty frame): yes. Clause 2 (the train example): yes. Clause 4, clean half (verdict against today not below today's, NO CLEAR DIFFERENCE): yes. A real gain against today (the test for stage 2): yes.

**old noise: not run** (seeds, count gate, flicker clause).

**cal noise: not run** (seeds, count gate, flicker clause).

## C1s_ov (base C1s)

**Stage 1, clean photos.** Against today: PASS, found 168.08 -> 186.25 (+18.17), gained / lost 46 / 1, boxes off a barrel 3.02 -> 3.72, boxes on clean empty frames 0, cluttered-empty boxes 0.0 -> 0.0. Against C1s: NO CLEAR DIFFERENCE, found 184.81 -> 186.25 (+1.44), gained / lost 5 / 0, boxes off a barrel 3.72 -> 3.72, cluttered-empty boxes 0.0 -> 0.0.

By place, against its base: home_wooddesk 10.56 -> 11.0; home_black 17.0 -> 18.0.

Per frame, all 261 judged frames, against C1s: strict hits +5, boxes off a barrel +0; frames whose boxes differ at all: 5. The census's barrels found: 5 of 5. The train example's blue barrel: found.

Better: `4A8B_lampcool3_wood_occl_04`: blue #1 missed -> found; `4A8B_lampcool6_wood_cluster_01`: blue #2 missed -> found; `4A8B_lampcool6_wood_occl_02`: blue #1 missed -> found; `4A8B_lampcool6_wood_occl_04`: blue #1 missed -> found; `4A8B_window_black_occl_04`: orange #0 missed -> found.

Worse: nothing.

Clause 1 (nothing lost, more barrels gained than new boxes off a barrel, no box on a clean empty frame): yes. Clause 2 (the train example): yes. Clause 4, clean half (verdict against today not below C1s's, PASS): yes. A real gain against C1s (the test for stage 2): yes.

**old noise: not run** (seeds, count gate, flicker clause).

**cal noise: not run** (seeds, count gate, flicker clause).

## N10S1_ov (base N10S1)

**Stage 1, clean photos.** Against today: PASS, found 168.08 -> 190.17 (+22.09), gained / lost 58 / 6, boxes off a barrel 3.02 -> 2.72, boxes on clean empty frames 0, cluttered-empty boxes 0.0 -> 0.45. Against N10S1: NO CLEAR DIFFERENCE, found 189.17 -> 190.17 (+1.00), gained / lost 1 / 0, boxes off a barrel 2.72 -> 2.72, cluttered-empty boxes 0.45 -> 0.45.

By place, against its base: home_black 21.0 -> 22.0.

Per frame, all 261 judged frames, against N10S1: strict hits +1, boxes off a barrel +0; frames whose boxes differ at all: 1. The census's barrels found: 1 of 1. The train example's blue barrel: found.

Better: `4A8B_window_black_occl_04`: orange #0 missed -> found.

Worse: nothing.

Clause 1 (nothing lost, more barrels gained than new boxes off a barrel, no box on a clean empty frame): yes. Clause 2 (the train example): yes. Clause 4, clean half (verdict against today not below N10S1's, PASS): yes. A real gain against N10S1 (the test for stage 2): yes.

**old noise: not run** (seeds, count gate, flicker clause).

**cal noise: not run** (seeds, count gate, flicker clause).

