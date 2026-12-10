# ENTRY (draft) — R2: averaging frames on a stopped robot (2026-12-09 to 12-10)

Branch `wip/exp-r2-average` (from `wip/versions` 1200a9e). Plan: `PREREG.md` (part A before the audit, 76c7304;
part B before the judged run, 9d14bcc). Train frames and the six existing recordings only; no test frame; no new
data; nothing learned. Brightness 1 is never used to pick a number (tables with and without it). Averaging changes
the picture, so under the 2026-12-02 rule it is image correction: a candidate, off by default, nothing adopted.

Tanush's request (R2): "also try averaging a few frames before the color step ... Measure how much of the flicker it
removes on its own and together with the gradual switches." Widened the same day to the research report's rank 1
(`docs/reports/RESEARCH-2026-12-09-shape.md` §6, §7): a burst audit of the real camera first, then a guarded mean of
four frames, with a decision-only arm (the mean of stage 11's channel).

## 0. In short

- **The real camera's noise**: about the simulator's size (2.1 against 2.0 levels), but in JPEG-block blobs
  (neighbour correlation 0.82, not 0), a little slow in time (+0.20), and the whole-frame brightness wobbles 2.5 x
  less than the simulator says (0.69 % against 1.73 %), in a sawtooth. A mean of 4 real frames keeps 0.61 of the
  noise, not 0.5. No stop condition fired.
- **On simulated still frames with noise shaped like the camera's**, the guarded mean of 4 frames removes 25-33 % of
  the flickering barrels on every base (today 60 → 43, R1 45 → 30, R1_live 38 → 26, N10S1_live 24 → 18), with
  found unchanged except R1_live (-2.6, over the 2.0 limit) and no box on an empty frame. With the two gradual
  switches (edge blend, side blend) on top of today: 60 → 31 (-48 %); each alone about -28 %.
- **On the real recordings nothing flickers to begin with** (easy daylight scenes): no barrel comes and goes on a
  still stretch with any version, before or after. The real clips cannot confirm the gain (S4: a stop by the report's
  rule).
- **What it removes**: barrels whose reading sits near a threshold and flips with pixel noise (23 of today's 60).
  **What it leaves**: hard switches in the box logic (edge and side rules) and stage 11's thresholds (37), and the
  misses that are left now come in runs, so the tracker's 3-of-4 vote hides them less well: shown on/off does not
  fall (today 34 → 34; the live versions 12-14 → 19).
- **The decision-only arm** (stage 11 reads the mean of its channel): no effect (-0 to -4 %).
- Cost 2 ms a frame; delay 3 frames (about 0.25-0.5 s) after the robot stops.

## 1. The burst audit: does the judge's simulated noise match the real camera?

`audit.py`, `audit_supp.py` → `results/2026-12-09_r2_average/audit/{audit.md, supp.md}`. Nine still stretches
(154 frames) found by a fixed rule: `r1_static` (54), three in `r3`, three in `r4` between the hand passes, 7 frames
of the black-table clip, 6 of the wood clip (the black and wood clips are hand-held or moving almost everywhere else;
`r2_pan` has none).

| | real camera | the judge's simulator (gain ±3 %, sigma 2.0) |
|---|---|---|
| pixel noise after the frame's own gain is removed | 2.14 levels (1.3-1.7 on the bright table, 3-6 in mid and dark tones and on the darker clips) | 2.02, the same everywhere |
| whole-frame gain from frame to frame (sd) | 0.69 % | 1.73 % (2.5 x too much) |
| how the exposure moves | a sawtooth: creeps up 0.1 level a frame, snaps back 1.4-3.3 levels (`r1_static`) | random each frame |
| correlation with the neighbouring pixel (h / v) | 0.82 / 0.76 (0.48 at 4 px, 0.28 at 8 px) | 0 |
| ... inside an 8 x 8 JPEG block / across its border | 0.87 / 0.37-0.56 | 0 |
| correlation with the next recorded frame (bias-corrected) | +0.20 | 0 |
| noise left in a mean of 4 frames (independent: 0.5) | 0.61 | 0.50 |
| repeated frames | none (0 identical, 0 with the same frame_count) | |
| frame rate | recorded 5-6 a second; the camera 6-10 a second | |

**In plain words.** The real noise is about as large as the simulator's but it comes in blobs the size of a JPEG
block, not as independent pixels, and it changes a little more slowly than frame to frame. The whole picture's
brightness wobbles less than the simulator says, but in a sawtooth. So a mean of four real frames removes about 39 %
of the noise, not 50 %.

**Stop conditions** (numbers fixed before the audit): none fired. S1 repeats 0 % (limit 10 %); S2 temporal 0.22
(limit 0.5) and 4-frame ratio 0.62 (limit 0.75); S3 the exposure settles in 5 of 6 long stretches; the static clip's
channel means range 2.5 % (limit 3 %).

**Detector flicker on the real still stretches.** With today, no barrel comes and goes on any truly still stretch.
The only four clusters that do are a barrel being pushed in `r3` (seen by eye; my still rule let slow motion
through). The simulator also predicts 0 on those frames. So the recordings cannot test flicker: they are easy
daylight scenes where nothing flickers.

**For the judge's margins** (+5.70 / -4.75 found, +6.17 boxes off a barrel; they rest on this simulator): two errors
pull opposite ways. Independent pixel noise averages away inside a stripe or band mean much faster than blocky noise
does, so the simulator probably understates how much a real re-shot photo moves a band reading; its whole-frame gain
is 2.5 x too large, which overstates everything that follows brightness. Which way the margins would move is not
measured here. `yard.py`'s "real" noise model (below) is a first calibrated simulator that could re-derive them.

## 2. What was built

- `src/barrels/frameavg.py` (new; nothing that runs by default imports it): `FrameAverager` keeps the last k frames
  of a still scene and returns the per-pixel mean of R, G, B (as floats, rounded once to 8 bits; hue is never
  averaged). The first frame of a scene is used alone, then 2, 3, 4. **Guard**: a channel mean moving more than
  2.32 levels, or an 80 x 80 region's range above 10.40 levels, empties the buffer and the new frame is used alone
  (both limits from formulas fixed before the audit). Mode `logratio`: no pixel changed, the mean of stage 11's
  channel instead. Cost: about 2 ms a frame for k = 4 (running sum; shared machine).
- `experiments/2026-12-09_r2_average/avgwrap.py`: the spec key `"avg"` (read in `arms.make`), so any version gets
  averaging: `"avg": 4` (guarded, the main arm), `{"k": 4, "guard": false}`, `{"k": 4, "mode": "logratio"}`.
  `versions.make` forwards `reset()`; `check.py` resets before each still photo and warns that its own flicker run
  (which starts with the clean photo) flatters an average.
- Versions registered (`experiments/versions/specs/`): `today_avg4`, `today_lr4`, `today_avg2`, `today_avg8`,
  `today_avg4ng`, `R1_avg4`, `R1_lr4`, `R1_live_avg4`, `R1_live_lr4`, `N10S1_live_avg4`, `N10S1_live_lr4`,
  `today_blends`, `today_blends_avg4`.
- Tests: `tests/test_frameavg.py` (6); the suite passes (1016).

## 3. Design points

1. **Fairness.** Every train frame is its own still scene: 7 warm-up noisy frames (not counted), then 10 counted
   noisy frames; no clean frame anywhere; every arm sees exactly the same frames; the tracker runs through all 17.
   The warm-up is reported apart.
2. **Real noise.** The audit above, and a noise model built from it ("real": gain ±1.2 %, sd 2.0, blurred to a
   neighbour correlation of 0.79, each frame 0.27 x the last one's noise plus fresh noise: a mean of 4 keeps 0.60).
   It is the main model. Its limits: real correlation falls off more slowly with distance, real noise is larger in
   dark tones, and the sawtooth is not modelled.
3. **The clean judge and the gate are unchanged by construction**: the first frame of a scene is used alone.
   Checked cheaply instead of a full run (`check_avg.py`): boxes identical to the base on 20 train frames for
   today, R1 and N10S1_live, both arms, fresh and reused with reset; and on all 261 clean train frames
   (`clean_found.py`): today 168.08 of 219, today_avg4 and today_lr4 168.08 with boxes identical on every frame.
   The default path has no new code.
4. **Cost and delay.** About 2 ms a frame. The averaged answer needs 3 more frames after the stop: at the camera
   rates seen in the clips (6-10 a second) about 0.3-0.5 s; with the laptop pipeline at about 12 a second for today,
   0.25 s. During that time the user sees the one-, two- and three-frame means (warm-up table below).

## 4. Flicker on still frames (the "real" noise model)

`yard.py ... --noise real` → `results/2026-12-09_r2_average/yard/real.md`. Brightness 1 left out (every train frame:
the same for all but N10S1_live, shown in brackets). "Flickering" = found in some and not all of the 10 counted
frames, of the barrels found at least once. "Found" = mean per counted frame (frame-barrels, of 537 labelled).

| version | flickering / ever found | change | edge moves > 10 % | shown on/off | shown jumps | found | off a barrel | clean-empty |
|---|---|---|---|---|---|---|---|---|
| today | 60 / 389 | | 110 | 34 | 93 | 367.8 | 15.4 | 0 |
| today_avg4 (guarded) | 43 / 384 | **-28 %** | 80 | 34 | 96 | 366.4 | 14.7 | 0 |
| today_avg4ng (no guard) | 43 / 384 | -28 % | 78 | 32 | 94 | 366.2 | 14.3 | 0 |
| today_avg2 | 55 / 388 | -8 % | 97 | 31 | 114 | 366.9 | 16.5 | 0 |
| today_avg8 | 34 / 382 | -43 % | 61 | 27 | 75 | 366.6 | 13.2 | 0 |
| today_lr4 (stage 11 channel only) | 58 / 389 | -3 % | 111 | 32 | 91 | 368.2 | 14.9 | 0 |
| R1 | 45 / 406 | | 84 | 40 | 67 | 386.9 | 18.9 | 0 |
| R1_avg4 | 30 / 398 | **-33 %** | 52 | 33 | 59 | 387.1 | 17.0 | 0 |
| R1_lr4 | 44 / 406 | -2 % | 84 | 37 | 62 | 387.0 | 18.4 | 0 |
| R1_live | 38 / 406 | | 84 | 14 | 73 | 391.5 | 19.0 | 0 |
| R1_live_avg4 | 26 / 398 | **-32 %** | 53 | 19 | 65 | **388.9 (-2.6)** | 17.5 | 0 |
| R1_live_lr4 | 38 / 406 | 0 % | 85 | 14 | 67 | 391.6 | 18.5 | 0 |
| N10S1_live | 24 / 429 (28 / 434) | | 59 | 12 | 55 | 418.1 | 18.9 | 0 |
| N10S1_live_avg4 | 18 / 426 (19 / 428) | **-25 %** | 40 | 19 | 45 | 418.5 | 19.6 | 0 |
| N10S1_live_lr4 | 23 / 429 | -4 % | 58 | 11 | 55 | 418.2 | 17.7 | 0 |

Guard resets: 169 in 4437 frames for every k = 4 arm (about 4 %; the gain wobble of the model); the guarded and
unguarded means give the same flicker.

**Verdicts by the pre-registered words** (flicker down at least 25 %; found not down more than 2.0; boxes off a
barrel not up more than 1.0; no clean-empty box): today_avg4 **helps**; R1_avg4 **helps**; N10S1_live_avg4 **helps**
(exactly 25 %); R1_live_avg4 cuts flicker 32 % but **fails "no harm"** on found (-2.6 against a limit of 2.0). The
mean of stage 11's channel alone (lr4) has **no effect** on any base. avg2: no effect; avg8 removes more (-43 %).

**Warm-up** (found per frame index 1-7 after the stop, today → today_avg4): 374, 364, 368, 369 → 374, 364, 363, 363.
The first frames are single or two-frame means, so the user sees today's flicker for the first 3 frames; nothing is
shown before frame 3 anyway (the tracker's 3 of 4).

## 5. With the gradual switches

The R2 switches branch (`wip/exp-r2-switch`, caefc94) recommends adopting nothing new and keeping the two existing
gradual switches, the edge blend (0.25) and the side blend (0.1). R1 and N10S1 already contain both, so R1_avg4 and
N10S1_live_avg4 above are averaging together with the gradual switches. The cleanest split, today + the two blends
only (`today_blends`, `today_blends_avg4`; `yard/real_blends.md`), real noise, brightness 1 left out:

| | flickering / ever found | edge moves > 10 % | shown on/off | shown jumps | found | off a barrel |
|---|---|---|---|---|---|---|
| today | 60 / 389 | 110 | 34 | 93 | 367.8 | 15.4 |
| today + mean of 4 | 43 / 384 (-28 %) | 80 | 34 | 96 | 366.4 | 14.7 |
| today + the two blends | 44 / 392 (-27 %) | 76 | 40 | 61 | 374.3 | 15.2 |
| today + the two blends + mean of 4 | **31 / 388 (-48 %)** | **51** | 38 | **57** | 374.7 | 14.8 |

Each removes about a quarter of the flickering barrels and together about half: they mostly remove different
flicker. The blends take out the box jumps (shown jumps 93 → 61); the mean takes out barrels that come and go
because of pixel noise; neither takes out shown on/off.

## 6. The judge's own noise model and half of it

`yard/full.md` (gain ±3 %, sigma 2.0, independent) and `yard/half.md` (gain ±1.5 %, sigma 1.0: what a perfect mean
of four independent frames would give; one frame per arm). Brightness 1 left out (every train frame differs only
for N10S1_live: 36 / 445 one frame, 29 / 435 averaged, 21 / 430 at half noise).

| base | one frame, full | guarded mean of 4, full | no guard, full | one frame, half noise |
|---|---|---|---|---|
| today: flickering / ever found | 55 / 391 | 47 / 387 (-15 %) | 36 / 382 (-35 %) | 36 / 383 (-35 %) |
| today: shown on/off, jumps | 22, 113 | 27, 103 | 29, 77 | 24, 74 |
| today: found, off a barrel | 368.5, 17.1 | 367.4, 16.6 | 366.6, 16.4 | 365.6, 16.2 |
| R1: flickering | 41 / 405 | 34 / 401 (-17 %) | | 30 / 399 (-27 %) |
| R1_live: flickering; shown on/off | 39 / 405; 9 | 32 / 404 (-18 %); 8 | | 19 / 399 (-51 %); 10 |
| N10S1_live: flickering; found | 29 / 437; 421.2 | 28 / 432 (-3 %); **418.6 (-2.6)** | | 19 / 427 (-34 %); 416.3 |

- With the judge's noise the guard resets on 1630 of 4437 frames (37 %): the simulated whole-frame gain wobbles
  2.5 x more than the real camera's, and the guard (set on real frames) reads that as a scene change. So the guarded
  mean is mostly a single frame here (-15 to -18 %, N10S1_live -3 % and found -2.6). Without the guard the mean of
  4 gives -35 % on today, exactly what the half-noise model gives (36 and 36): the wrapper does what the arithmetic
  says.
- Half noise is the best case for averaging (independent noise, halved): -27 % to -51 % flicker. With the real
  model's blocky, slower noise the gain is smaller (-25 % to -33 %), as the audit predicted (0.61 of the noise kept,
  not 0.5).
- The coordinator's "noise seeds at half sigma" check is therefore a ceiling, not the expected gain.

## 7. The recordings (real frames)

Every arm on every still stretch, counted from the 4th frame: on the truly still stretches (`r1_static`, the three
`r4` stretches, black, wood) **no arm has any barrel that comes and goes, and no shown on/off change**, before or
after averaging. S4 (the real clips must show a fall of at least 3 and 30 %) **cannot be met: there is nothing to
remove on real still frames we own.** By the report's rule this is a stop: the real clips do not confirm the
simulation. Averaging adds nothing bad there either. On the `r3` stretches (a barrel being pushed) averaging changes
nothing countable (come and go 4 → 4; shown jumps 6 → 5); the guard resets 16 times there.

## 8. What averaging removes and what it leaves (today, `cause.py`, `runs.py`)

Of the 60 barrels that flicker with today, averaging **removes 23** (17 become always found, 6 never found), **leaves
37**, and makes **6 new** flickerers (5 of them were always found). Found/not-found changes over the counted frames:
176 → 105 (-40 %).

- **Removed** (23): 15 had a box in every frame that crossed the scoring tolerance ("moves"), 8 lost the box in some
  frames ("gone"); 16 of the 23 drawn by stage 11. Examples: `4A8B_overheaddim_palewood_close_01` (a close-up whose
  box vanished in 4 of 10 frames: always found when averaged), `4A8B_lampcool6_glass_clutter_01` (left edge jumping
  18 % of the height: steady), `4A8B_lampwarm6_ottoman_clutter_01`, `4A8B_lampcool3_wood_touch_02` (stage 11 boxes
  that crossed the tolerance now and then). This is the flicker of pixels near a threshold: a little less noise and
  the reading stays on one side.
- **Left** (37): 18 "moves" (the edge that moves most: bottom 8 of 18, the seen/predicted switch of the edge rule;
  the sides 7, the side rules), 19 "gone". By the stage that draws the box: stage 11 for 24 of
  the 37 (a candidate near its strength or orange-part threshold), stages 1-10 for 13. These are hard switches in the box logic and in stage 11, where a tiny change of the
  mask flips a rule: averaging makes the input steadier but does not move a barrel that sits right on a rule's
  threshold off it. Examples: `4A8B_campus_light_cluster_02` (touching barrels: the left edge jumps 22 % between
  side rules), `4A8B_lampcool3_wood_occl_04` (occluded: top and bottom move 16-17 %, the edge rule),
  `4A8B_lampcool6_ottoman_occl_02` and `4A8B_lampmid3_wood_clutter_01` (stage 11 near its thresholds).
- **A side effect that matters for the tracker.** The averaged answers are not independent: two consecutive means
  share 3 of their 4 frames. The barrels that still flicker now miss in longer runs (longest run of misses 2.6 → 3.3
  frames), and the tracker's 3-of-4 vote can bridge a single miss but not a run. That is why "shown on/off" does
  not fall with averaging (today 34 → 34) and rises in the live versions (R1_live 14 → 19, N10S1_live 12 → 19):
  averaging and the tracker's vote do the same job; together they do not add up.
- **N10S1_live** (the widest color step, the tracker hold): of 24 flickering barrels averaging removes 7 (4 now
  always found, 3 never found: `4A8B_window_black_occl_02`, `4A8B_lampwarm6_ottoman_edge_01`,
  `4A8B_overheaddim_palewood_occl_02`), leaves 17 and makes 1 new. The 17 left are mostly drawn by stages 1-10 on
  the color patches (10) and under lamp light (`4A8B_lampcool3_wood_core_01`, `4A8B_lampwarm3_wood_core_01`: a box on
  the barrel in every frame that moves less than 3 % of its height, but sits right on the scoring tolerance, so the
  score flips while the user would see a steady box: flicker of the yardstick, not of the screen). Their longest run
  of misses stays 3.2 frames. Such score-only flicker (a box on the barrel in every frame, no edge moving 5 % of
  the height) is 5 of N10S1_live's 24 flickering barrels (4 of 18 averaged), and none of today's 60.
- **The color-threshold share does not separate the groups**: the share of a barrel's colored pixels within 2 hue
  or 10 saturation of a threshold is 0.69 for both removed and left (under lamp light most barrel pixels are near a
  threshold), so it cannot predict which barrels averaging fixes.

## 9. Cautions

- The real-clip evidence is empty: the recordings are daylight and room scenes where nothing flickers. All the
  gains are on simulated noise, with a model built from the same recordings. A 30-frame burst at the robot under a
  lamp, on the train places, is what would settle it (a data decision).
- The recordings run 5-6 frames a second, so they cannot show lamp bands from mains flicker between consecutive
  camera frames; the live rate may differ from the recorded one.
- The train frames are single photos: found per placement cannot be judged on real bursts.
- The guard limits came from formulas fixed in advance, but on few stretches; the region limit (10.4 levels) is
  loose and did not catch a slowly pushed barrel.
- Averaging cannot remove the slow exposure sawtooth; a step of the sawtooth over 2.32 levels resets the buffer.
- N10S1_live_avg4 passes "helps" by exactly the limit (25 %); R1_live_avg4 fails "no harm" by 0.6 frame-barrels.
- Main code: `frameavg.py` is new main-code-shaped code and would need a walkthrough and Tanush's "understood"
  before any adoption; nothing in the default path changed.

## 10. How to run

From `barrels/` (in the main checkout the editable install finds the package):

    python experiments/2026-12-09_r2_average/audit.py --jobs 3          # the burst audit (+ audit_supp.py)
    python experiments/2026-12-09_r2_average/check_avg.py               # clean identity, the noise model, cost, the guard
    python experiments/2026-12-09_r2_average/clean_found.py             # today 168.08; averaging versions identical on clean frames
    python experiments/2026-12-09_r2_average/yard.py today today_avg4 --noise real --jobs 3   # flicker, fair (also --noise full | half)
    python experiments/2026-12-09_r2_average/cause.py today today_avg4 --noise real --jobs 3  # removed / left / new
    python experiments/2026-12-09_r2_average/runs.py today today_avg4 real

**Averaging on top of any other version, one command** (no spec file needed; `+avgK` builds it on the fly):

    python experiments/2026-12-09_r2_average/yard.py VERSION VERSION+avg4 --noise real --jobs 3

To register it as a version for `check.py` and the rest: `python experiments/2026-12-09_r2_average/register.py
VERSION` (writes `VERSION_avg4` and `VERSION_lr4`), or add `"avg": 4` to any spec. `check.py` judges an averaging
version correctly on still photos (it resets the buffer), but its flicker part starts with the clean photo and
flatters an average; use `yard.py` for flicker.
