# Flicker on still frames in `report.py --gate` (2026-12-09): the plan, written before any margin is measured

**Asked by:** Tanush, `docs/TODO.md` R2 (2026-12-09): "Put a flicker measure on still frames into --gate, so every
future detector has to pass it." Dave (2026-12-04): the detector is off while the robot moves, so flicker is judged on
still frames only. Branch `wip/exp-flicker-gate` (from `wip/versions`). Train frames only. No test frame is opened.
Dave's frames are not read. Nothing is fitted. Nothing is merged.

## 1. The measure (`src/barrels/flicker.py`)

The yardstick of `experiments/2026-12-03_flicker/metric.py`, moved into main code and cleaned up.

**The runs.** Every ordinary train frame (261) is played as 11 frames: the photo, then the photo re-shot 10 times with
camera-like noise (one gain from 0.97 to 1.03 for the frame, Gaussian noise of sigma 2 per channel, seeds 1 to 10; the
same noise as the noise floor of 2026-12-01). The scene never changes, so every difference between the runs is flicker.
11 runs are kept unless the gate takes over 5 minutes for a 300 ms detector on 4 processes; then fewer, said so.

**Raw** (the detector alone, all 11 runs), per true barrel:

| word | meaning |
|---|---|
| ever found | found (strict rule) in at least one run |
| steady | found in every run |
| flickering | found in some runs and not in others |
| edge move | over the runs with a box of its color on the barrel, some edge of that box moves by more than 10 % of the true height |
| stray box that comes and goes | a box on no barrel (same color and one on the other = the same stray box) that is in some runs and not in all |

**Shown** (the same runs fed in order to `tracker.Tracker` with its default numbers; runs 1 to 3 warm it up, runs 4 to
11 are read), per true barrel: its shown box goes on or off; its shown box jumps (an edge moves over 10 % of the true
height from one run to the next).

**The six gated numbers.**

| # | number | worse when |
|---|---|---|
| 1 | steady barrels (count) | lower |
| 2 | flickering / ever found (share) | higher |
| 3 | barrels with an edge move / barrels with a box in 2 runs or more (share) | higher |
| 4 | stray boxes that come and go (count) | higher |
| 5 | barrels whose shown box goes on or off / barrels ever shown (share) | higher |
| 6 | barrels whose shown box jumps / barrels shown twice in a row (share) | higher |

Shares, so that a detector that finds more barrels is not punished for it. Number 1, so that a detector cannot pass by
losing its shaky barrels.

**Three changes from the old yardstick, decided now** (the old numbers stay printed for information):
(a) an edge move is counted over barrels with a box *on* them in 2 runs or more (old: *found* in 2 or more), so a
detector cannot hide a jumping box by failing the strict rule with it;
(b) the shown numbers are shares of barrels (old: counts of changes and of jumps);
(c) a stray box is counted once per run it is in (old: once per box).

**Which frames decide.** Lamp brightness 1 is out of scope for now (Tanush 2026-12-09). The three conditions
`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood` (30 frames) are run and printed and do not decide. The clause
decides on the other 231 frames. The numbers over all 261 are printed beside them. Reason: a detector that starts to
find a brightness-1 barrel now and then would raise the flickering share at a place we do not ask it to work at.

**The detector that is run.** The candidate arm as `pipeline.detect_frame` runs it, with the color model file as it is
on every frame (what the robot runs). No hints. The tracker with its default numbers.

## 2. The margins (`margins.py` in this folder)

As the gate's own margins (`experiments/2026-12-01_noise_contrast`): **a margin is the largest change, in the bad
direction, that a change which means nothing produced, never less than one barrel** (1 for a count; for a share, one
barrel's share of today's denominator). Rounded up (a share to 0.01 of a point).

**Changes that mean nothing** (each is run as a full 11-run replay and compared with today on seeds 1 to 10):

| set | what | how many |
|---|---|---|
| S | today's detector, other seeds: 11..20, 21..30, 31..40 | 3 |
| A | the color model, one number one step (as 2026-12-01) | 14 |
| D | the contrast stage, one of its ten deciding numbers one step (as 2026-12-01) | 20 |
| C, check only | 12 joint moves of the A and D numbers (the `check01..12` of 2026-12-01), and seeds 41..50, 51..60 | 14 |

Set E of 2026-12-01 (the photo re-shot) is what the runs themselves are here; its place is taken by set S.

- **Rule 1.** Each of the six margins = the largest change in the bad direction among S, A and D on the gated frames,
  never less than one barrel.
- **Rule 2.** If more than 2 of the 14 check neighbours fail the clause under the rule-1 margins, the margins are taken
  from S, A, D and C together, and the summary says so.
- **Rule 3.** Before anything: the detector rebuilt from the default numbers must give exactly the records of
  `pipeline.detect_frame` on every frame, and the new code must give the old yardstick's 60 flickering of 391 ever
  found for today on all 261 frames.

The margins are measured on today's detector only. No margin is changed after a candidate has been run.

**Stored** in `results/baseline/flicker_margins.json` (a file of its own: `margins.json` is rewritten whole by the
noise floor script, and `gate.load_margins` keeps reading old files unchanged). Today's flicker run is stored in
`results/baseline/flicker.json`, one frame per line, by `report.py --save-baseline`.

### Amendment 1 (2026-12-09, before any margin was measured): fewer neighbours, for time

Measured first, and only this: what a replay costs, in CPU seconds (the laptop is shared with other jobs today, so wall
time says little). Today's detector: 1.2 CPU s a frame (11 runs), 308 CPU s for the 261 frames, 1.3 minutes on 4 free
cores. R1 (about 260 ms a frame): 3.2 CPU s a frame, 831 CPU s, 3.5 minutes on 4 free cores. Under 5 minutes, so **11
runs are kept**.

The plan above is 53 replays, about 16 000 CPU s: over an hour on 4 free cores, about four hours on the shared laptop
today. So today's margins come from a **reduced plan**, fixed now:

| set | what | how many |
|---|---|---|
| S | today's detector, other seeds: 11..20, 21..30, 31..40 (as above) | 3 |
| J | the joint moves `check01..08` of 2026-12-01: each moves several of the 24 color and contrast numbers one step at once | 8 |
| C, check only | the joint moves `check09..12`, and seeds 41..50, 51..60 | 6 |

Why joint moves stand in for A and D: on 2026-12-01 they moved the counts more than any one-step neighbour (found
-4.75 / +5.69 against -1.33 / +2.11) and were taken into the margins of the gate. Margins from them should be at least
as wide as margins from single steps. That errs on the side of passing, and it is a judgment.

- **Rule 1** as above, over S and J. **Rule 2:** if more than 1 of the 6 check neighbours fails under those margins,
  the margins are taken from S, J and C together. **Rule 3** as above; the rebuilt default is compared with
  `pipeline.detect_frame` on every fourth frame (66 frames).
- The first plan stays runnable: `margins.py --plan full`. If it is run later and gives a wider margin for a number,
  the wider margin is taken.

## 3. The clause

`report.py --gate` **fails** when, on the gated frames, any of the six numbers is worse than the stored baseline by
more than its margin; or when the two runs cannot be compared (other frames, labels, seeds or noise). Everything else
the gate does stays as it is, with identical results for today's detector. `--no-flicker` skips the clause for a quick
run; the output then says NOT CHECKED. `--save-baseline` also stores the flicker run, and refuses a run that is worse
in any flicker number, even inside its margin, unless `--force`.

## 4. Validation (after the margins are stored; measuring only)

1. Today against its own stored run: PASS with every number the same (by construction).
2. `R1`, `S3F`, `N10S1` (`experiments/versions`), each as a still detector: every number, margin and verdict reported
   as it comes out. Known beforehand from the old yardstick (2026-12-03, 2026-12-04): S3F 39 flickering of 393, N10S1
   about 68 of 442, today 60 of 391. No margin, measure or frame choice is changed after seeing them.
3. The time of the gate with the clause, for today (about 110 ms a frame) and for a version of about 350 ms a frame.

## 5. What the measure cannot see (known before the run)

- The noise is made up: a gain and Gaussian noise. No change of exposure or white balance by the camera, no lamp
  flicker, no compression, no blur.
- The scene and the camera are still. Nothing about a moving barrel or a moving robot.
- A wrong box that never moves is not flicker. A barrel that is never found is not flicker.
- A second box or a wrong-color box on a barrel that comes and goes is not in the stray count.
- "Flickering" rests on the strict rule: a box that is there in every run and crosses the bottom-edge tolerance counts
  as flickering. The count of barrels whose box itself comes and goes is printed beside it.
- A share can rise because newly found barrels are shakier than the old ones, with every old barrel as steady as before.
  The list of barrels that were steady and are not any more is printed so a person can tell.
- The shown numbers depend on the order of the seeds and on the tracker's default numbers.
- `--gate` runs a still detector: no hints, no tracker hold. A live setup is measured with the same functions and a
  detector that takes hints (`flicker.measure(..., hints=True, track=...)`), not by `--gate`.
- 261 train frames at 10 places, and the margins come from today's detector.
