# C1 and C1s: the surviving pieces combined (result, 2026-12-10)

Plan: `PREREG.md` (80d56d0, before the run). `check.py C1 C1s --base today`, then `--base R1`. Train frames only.
Noise seeds and flicker use the judge's simulated noise; the burst audit found its structure wrong, and a
camera-matched re-check of C1 and C1s runs on `wip/exp-noise-calib`.

## Against today (219 placements)

| version | clean | seeds 1–6 | boxes off a barrel, clean | count gate | flicker clause | clean-empty boxes |
|---|---|---|---|---|---|---|
| C1 | PASS 168.08 → 184.81 (+16.73; 41 / 1) | 6 PASS, +7.40 to +13.01 | 3.02 → 3.72 | PASS | FAIL (stray boxes that come and go 38 against 22) | 0 |
| C1s | PASS 168.08 → 184.81 (+16.73; 41 / 1) | 6 PASS, +11.56 to +15.93 | 3.02 → 3.72 | PASS | **PASS** | 0 |

The one lost barrel is R1's own (a blue barrel cut by the frame edge on the gray table). By place: black table 5 → 17
of 26, ottoman 8.0 → 10.0, wood desk 8.78 → 10.56, bathroom 13.5 → 14.25, glass 14.8 → 15.0; normal light unchanged.

## Against R1

| version | clean | seeds 1–6 |
|---|---|---|
| C1 | PASS +7.14 (18 / 0: black table 5, ottoman 5, wood desk 8) | 1 PASS, 5 NO CLEAR DIFFERENCE, all up (+1.31 to +5.89) |
| C1s | PASS +7.14 (the same 18 / 0) | 4 PASS, 2 NO CLEAR DIFFERENCE (+3.53 to +10.86) |

## Flicker on still frames (brightness 1 left out; 11 runs a photo)

| version | steady barrels | flickering / ever found | edge moves > 10 % | stray boxes that come and go (raw / shown) | shown on/off | shown jumps |
|---|---|---|---|---|---|---|
| today | 331 | 60 / 391 (15.4 %) | 107 of 399 | 22 / 9 | 11 of 390 | 45 of 388 |
| R1 | 361 | 45 / 406 (11.1 %) | 75 of 413 | 38 / 16 | 13 of 406 | 25 of 405 |
| C1 | 375 | 43 / 418 (10.3 %) | 76 of 426 | 38 / 16 | 11 of 416 | 24 of 414 |
| C1s | 390 | 27 / 417 (6.5 %) | 55 of 427 | 26 / 10 | 18 of 425 | 27 of 424 |

## Verdict against the plan

C1 and C1s meet every clause against today. Against R1 nothing is lost and no seed fails. C1s is the first version
that also passes the flicker clause of the gate: flickering barrels fall from 60 to 27 and steady barrels rise from
331 to 390. Inside the margin it is worse on two numbers: stray boxes that come and go (26 against 22) and shown
on/off (18 against 11).

Cautions. (1) C1s's noise seeds read the median of three independently noised copies; with the real camera's noise
(blotchy in space, nearly independent in time) the median should still help, but by how much is what the calibrated
re-check measures. (2) Under noise C1s puts more boxes off a barrel than today (seed 6: 6.16 → 9.41, inside +6.17;
cluttered-empty seed 5: 0.4 → 2.6). (3) There is no real still recording under a lamp, where flicker lives.
(4) The body proposer's color mask (`color_mask`) does not use the sticky memory; it reads each frame fresh.
(5) Main-code pieces in C1s: stage 12 and the frame-edge rule (R1), `bodytable.propose`, the cutout boundary in
`find_stripes`, the median and the sticky color step. Each needs the walkthrough before any merge.
