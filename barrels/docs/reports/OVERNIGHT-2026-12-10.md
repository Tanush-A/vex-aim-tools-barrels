# Overnight report, 2026-12-09 to 2026-12-10: the logic block R1 to R6

**The short version.** The best version is C1s. It finds 184.8 of 219 barrels on the train frames, against 168.1 today and 177.7 for R1. It passes every check on the judge's old photo noise. We then built a noise model from the real camera. Under it, C1s still passes the count checks. It fails the flicker clause on one number: stray boxes that come and go, mostly in dim scenes. That dim part of the model rests on only 13 recorded frames. So the next step is a short still recording under a lamp, not a test look.

Rules kept: train frames only, no test frame opened, brightness 1 out, no learned part, Dave's frames not used. Every experiment is on its own branch, merged into `wip/versions`, where each judged version runs by name. Nothing is merged into `barrels`. Details and tables: `EXPERIMENTS.md`, entries of 2026-12-09 and 2026-12-10.

## What worked

| R | piece | result on the train frames |
|---|---|---|
| R1 | the liked package without correction | 177.7 of 219, +9.6 over today, PASS |
| R2 | flicker in `--gate` | built; six numbers on still frames with stored margins; today passes |
| R2 | why noise flickers the mask | 72 % of flipping pixels sit at two hue limits, orange 13 and blue 103, on lamp-lit paint |
| R2 | median of the last 3 frames plus sticky pixels | R1's flickering barrels 45 to 28, no seed fails |
| R2, R6 shape 1 | guarded mean of four frames | a quarter to a third fewer flickering barrels on every version; boxes still switch on and off as often |
| R3 | a stripe marks where a touching barrel ends | small gain at touching frames, nothing lost |
| R5 | add-only correction, R1A | 183.4, +5.7 over R1, PASS, but more stray boxes |
| R6 color 2 | the barrel body against the table beside it | +6.7 on R1, nothing lost, clean PASS; seeds no clear difference |
| combined | C1s: R1, the body proposer, the touching boundary, the still camera | 184.8, six seeds PASS, count gate PASS, flicker clause PASS on the old noise |
| R6 shape 1 | camera noise audit and a calibrated model | the old noise has the right size and the wrong structure |

R6 in plain words:

- **Color 1, the three-channel stripe ratio, and color 3, the light's line:** stopped at the measuring step. Orange paint does not move along one line between lamps, so no single lamp model fits.
- **Color 2, body against the table:** the one color idea that works. It is inside C1 and C1s.
- **Color 4, weighted evidence for dim light:** stopped. Real color edges, not noise, compete with dim stripes.
- **Color 5, a contrast glare cannot fake:** stopped. It separates worse than today's ratio.
- **Shape 1, burst audit and averaging:** done. Real noise is blotchy in space and much stronger in dim scenes. The simulator's was neither. Averaging helps, but less than the median of three.
- **Shape 2, outline support, and shape 3, the surround:** stopped at the measuring step. They would remove 13 % of half-hidden barrels and 8 to 11 % of barrels in a row.
- **Shape 4 and 5:** wait on you, as planned.

**The noise finding changes how to read every flicker number.** Under the calibrated noise, today itself flickers almost twice as much. The count margins barely move, so no pass-rule or count-gate verdict changes. Two flicker verdicts change:

| version | flicker clause, old noise | flicker clause, calibrated noise |
|---|---|---|
| C1s | PASS | FAIL on stray boxes: 54 against today's 36, margin 11 |
| N10S1_live | PASS | FAIL on stray boxes: 84 against 36 |

C1s is still far steadier than today on every barrel number under the calibrated noise. Flickering barrels are 12.6 % against 26.9 %. Shown boxes switching on and off is 4.9 % against 8.1 %. 42 of its 54 stray boxes are in dim scenes, 27 of them at the bathroom tile. In bright scenes it has 12 stray boxes, the same as today.

What did not work: the half pass for half-hidden barrels, R4, gave no clear difference on any base. Robust box edges failed the noise seeds. No light rule was found for correction. R3 part a was dropped.

## What I recommend, and the decisions I need from you

**Recommend:**

1. Keep C1s as the lead candidate. It finds the most of any version that passes the count checks under both noises, and it is the steadiest.
2. Before the test look, record 30 to 60 still frames each at the lamp-lit wood desk and the bathroom tile with `tm rec`. About 15 minutes. That settles whether the dim-scene noise is right, which decides C1s's flicker verdict.
3. The next logic step is C1s's stray boxes in dim scenes.
4. Do not adopt R1A, the half pass or frame averaging now.

**Decisions:**

- **The lamp recording:** yes or no.
- **Which noise the gate uses.** I suggest reporting both. Where they disagree only on flicker, prefer the calibrated one once the lamp recording confirms it.
- **Stray boxes in the flicker gate:** keep them as a count, or make them a share? Should the gate count raw boxes or the boxes the tracker shows? This one number flips every flicker verdict.
- **The test look for C1s:** the draft plan is `experiments/2026-12-10_test_look/PLAN-DRAFT.md`. It is not run. I suggest running it after the lamp recording.
- **Walkthroughs owed** before anything reaches `barrels`: the flicker gate and the calibrated noise, both eval code, then C1s itself.
- **Brightness 1** still counts as ordinary in `data/conditions.json`. That is an eval decision for you.
- **Add-only correction:** add it to C1s later, or drop it? It gains about 6 barrels and adds stray boxes.

Housekeeping: runs were slow because OpenCV gave every worker 11 threads at a load near 300. Future runs should use at most 3 heavy jobs and one OpenCV thread per worker. The gallery has tabs for today, R1, C1, R1A, S3F and N10S1. It cannot show C1s yet, because C1s remembers frames. R8, speed, is untouched.

## Added later on 2026-12-10

- **Why C1s fails the flicker clause:** stage 12 makes 31 of its 54 stray boxes under the camera-matched noise. In each noisy picture it paints different specks on the dark cabinet at the bathroom tile, and the detector joins them into barrel-sized boxes. It is noise, not a scene object.
- **One fix, C1s_bx:** a stage-12 box stays only if a box of its color was there in the two frames before. It passes the flicker clause under both noises and keeps every clean box. It loses 1 to 2 black-table barrels per noisy picture compared with C1s, because those finds come and go with the noise just like the strays. So it fails the rule that no seed may fail against C1s. New decision: C1s, C1s_bx, or a stage 12 that measures color distance in noise units. The lamp recording at the bathroom tile and the black table would settle it.
- **Speed, R8 measuring step:** C1s takes 298 ms a frame, today 79. That is about 3 frames a second. The plainest first speed-up is to compute stage 11's response once per picture; today it is computed 4 times.
- **Gallery:** it now has a C1s tab and paints the body proposer, the touching boundary and the add-only correction.
