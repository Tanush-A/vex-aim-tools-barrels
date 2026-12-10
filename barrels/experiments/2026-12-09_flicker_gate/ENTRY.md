# ENTRY: flicker on still frames in `report.py --gate` (2026-12-09)

Branch `wip/exp-flicker-gate` (from `wip/versions`). Asked by Tanush (TODO R2): "Put a flicker measure on still frames
into --gate, so every future detector has to pass it." Plan: `PREREG.md` (committed before any margin was measured;
amendment 1, also before, cut the margin plan for time). Train frames only. No test frame. No new data. Nothing
fitted. Nothing merged. This is main eval code: it needs a walkthrough and Tanush's "understood" before it merges.

## What was built

| file | what |
|---|---|
| `src/barrels/flicker.py` | the measure (moved out of `experiments/2026-12-03_flicker/metric.py`, cleaned up), the stored run, the margins, the clause |
| `src/barrels/gate.py` | `FlickerClause`, `all_passed`; `format_gate(..., flicker=...)` prints the clause and puts it in the RESULT line. Nothing else changed |
| `tools/report.py` | `--gate` runs the clause after the counts; `--save-baseline` also stores the flicker run; `--no-flicker` skips it (the output says NOT CHECKED); `--jobs N` (default 4) |
| `results/baseline/flicker.json` | today's flicker run, one frame per line (written by `--save-baseline`) |
| `results/baseline/flicker_margins.json` | the six margins (written by `margins.py --write`) |
| `experiments/versions/check.py` | now measures flicker with `barrels.flicker` and adds the clause to its gate; output keys of the old table kept where they still mean the same |
| this folder | `PREREG.md`, `margins.py` (the margins), `validate.py` (the table below) |
| `tests/test_flicker.py` | 27 tests: the measure on hand-made box sequences, the file, the margins, the clause, the gate text, the command |

`pipeline.detect_frame` is untouched. The counts part of the gate gives exactly what it gave before: the stored
`baseline.json` was re-made by `--save-baseline` and only its header changed (git, date, the switches of the
experiment branch at 0), so it was left as it was. Old `margins.json` files load as before (`gate.load_margins` is
unchanged; the flicker margins live in a file of their own).

## The measure, in short

Every ordinary train frame (261) is played as 11 frames: the photo, then the photo "re-shot" 10 times with camera-like
noise. The scene never changes, so every difference between the 11 runs is flicker. Six numbers are gated:

| # | number | kind | worse when |
|---|---|---|---|
| 1 | barrels found in every run (steady) | raw | lower |
| 2 | barrels found in some runs and not others, of those ever found | raw, share | higher |
| 3 | barrels whose box edges move over 10 % of the height, of those with a box on them in 2+ runs | raw, share | higher |
| 4 | boxes on no barrel that come and go | raw, count | higher |
| 5 | barrels whose shown box goes on or off, of those ever shown | shown (tracker, runs 4 to 11), share | higher |
| 6 | barrels whose shown box jumps over 10 % of the height, of those shown twice in a row | shown, share | higher |

Shares, so finding more barrels is not punished. Number 1, so losing the shaky barrels is not a way to pass.

**The noise** (the margins rest on it; another agent is checking it against the recordings): per frame one gain drawn
uniformly from 0.97 to 1.03, times every pixel, plus Gaussian noise of sigma 2 per channel, rounded and clipped to
0..255; random generator `numpy.random.default_rng([seed, zlib.crc32(frame name)])`. The baseline and every candidate
use seeds 1..10. The margins used seeds 11..20, 21..30, 31..40, 41..50, 51..60, and the 12 joint moves `check01..12` of
`experiments/2026-12-01_noise_contrast` (random seed 20261201), all on seeds 1..10. The same noise as the noise floor
of 2026-12-01. If the real camera noise turns out different, the margins (and the baseline) must be measured again.

**Which frames decide.** Lamp brightness 1 (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`, 30 frames) is out of
scope for now; it is run and printed and does not decide. For today it makes no difference: today never finds a
barrel there in any run, so every number is the same with and without those frames.

**Three changes from the old yardstick** (decided in the plan): an edge move is counted over barrels with a box *on*
them (old: *found*), so a box cannot hide its jumps by failing the strict rule; the shown numbers are shares of barrels
(old: counts of changes); a stray box counts the runs it is in. Today on the old numbers: 60 flickering of 391 (same),
flips 151 (same), shown jumps 89 (same count), edge moves 26.8 % (old 26.5 %, the first change).

## The margins (`results/2026-12-09_flicker_gate/summary.md`)

Measured as the gate's own margins were: the largest change in the bad direction that a change which means nothing
produced, never less than one barrel. The changes: today on three other seed sets (S), 8 joint moves of the color
and contrast numbers (J), and as a check 4 more joint moves and 2 more seed sets (C). **Rule 2 fired:** 4 of the 6
check neighbours failed under the S+J margins (only 1 allowed), so the margins come from S, J and C together.

| number | today (gated frames) | margin | where the margin came from |
|---|---|---|---|
| steady barrels | 331 | 6 barrels | check09, check10 (joint moves) |
| flickering share | 15.35 % (60 of 391) | 2.59 points | check10 |
| edge moves | 26.82 % (107 of 399) | 2.25 points | check05 |
| stray boxes that come and go | 22 | 6 boxes | check05 |
| shown on or off | 2.82 % (11 of 390) | 2.25 points | seeds 51..60 |
| shown jumps | 11.60 % (45 of 388) | 0.26 points = one barrel (the floor) | no neighbour moved it by more than 0.14 points |

The run: 17 neighbours x 261 frames x 11 runs, 58 minutes on 4 processes on a shared laptop. Rule 3 held: the
detector rebuilt from its numbers gave exactly `pipeline.detect_frame`'s records (66 frames), and today is 60 of 391.

## Validation (`results/2026-12-09_flicker_gate/validation.md`)

Today: `report.py --gate` PASS, every flicker number the same as the stored run (`gate_today.md`). The versions:
`check.py R1 S3F N10S1 --skip judge` (each version replaces `pipeline.detect_frame` in this process for the counts; its
flicker run is compared with today's stored run by `flicker.compare`, the call `--gate` makes). Gated frames (231).

| number | today | margin | R1 | S3F | N10S1 |
|---|---|---|---|---|---|
| steady barrels | 331 | 6 | 361, better | 362, better | 373, better |
| flickering share | 15.3 % (60 of 391) | 2.59 points | 11.1 % (45 of 406), better | 14.8 % (63 of 425), better | 13.9 % (60 of 433), better |
| edge moves | 26.8 % (107 of 399) | 2.25 points | 18.2 % (75 of 413), better | 28.0 % (120 of 429), worse inside the margin | 23.1 % (101 of 438), better |
| stray boxes that come and go | 22 | 6 | **38, WORSE** | **32, WORSE** | **32, WORSE** |
| shown on or off | 2.8 % (11 of 390) | 2.25 points | 3.2 % (13 of 406), worse inside | 2.6 % (11 of 420), better | 4.2 % (18 of 432), worse inside |
| shown jumps | 11.6 % (45 of 388) | 0.26 points | 6.2 % (25 of 405), better | 10.8 % (45 of 418), better | 7.5 % (32 of 425), better |
| **the flicker clause** | PASS | | **FAIL** | **FAIL** | **FAIL** |
| the counts of the gate | PASS | | PASS | PASS | PASS |

What this says.

- **All three versions now fail the gate, on one number only: stray boxes that come and go.** Every barrel number is
  better or inside its margin. The counts part of the gate passes all three (it counts boxes not on their barrel once
  per arrangement on the photo itself, margin 1 to 3 per set; the flicker clause sees the boxes that appear in some of
  the 11 shots only).
- R1's extra strays are mostly at the bathroom tile (19 against 8; `lampmid3_bathtile_edge_01` alone +4) and the
  glass table. S3F and N10S1: the wood desk clutter frames (+2 each) and single ones at many places. R1 draws more
  boxes off a barrel on the photo too (21.3 per run against 16.7, summed over frames).
- R1 is the calmest version on the barrels: shown jumps 45 to 25 barrels, edge moves 26.8 % to 18.2 %, flickering
  15.3 % to 11.1 %. N10S1's shown on/off rises 11 to 18 barrels (inside its margin of about 9).
- The strays number is a count, not a share (the plan). A detector that reaches into more of the picture (stage 12,
  corrected colors) draws more boxes near its thresholds, and some of those come and go. Whether that should count as
  a share of something, or the margin stays at 6, is a question for Tanush; it was not changed after seeing these
  numbers (that would be fitting the gate to the candidates).
- Agreement with the old yardstick: today 60 of 391 (the same); N10S1 on every train frame 67 flickering of 441 ever
  found, exactly the old "candidate, raw" of `2026-12-04_color/ENTRY.md`. A correction to `PREREG.md` section 4: the
  "39 of 393" it gives for S3F was a different arm in that table (F1b + F2 + hold, no stack); there was no old S3F
  number on this yardstick.

`R1_live` and `N10S1_live` were not run here (time); `check.py R1_live N10S1_live --skip judge` measures them the same
way, with hints and the tracker hold.

## Time

Measured in CPU seconds (the laptop was shared with other agents all afternoon, load 150 to 450, so wall time says
little): the replay costs 1.2 CPU s a frame for today (308 CPU s for 261 frames: 1.3 minutes on 4 free cores) and
3.2 CPU s a frame for R1 (831 CPU s: 3.5 minutes). So 11 runs were kept. On the shared laptop: today's whole
`--gate` took 292 s wall, of which the flicker replay 168 s. `--no-flicker` gives the counts alone in about 2 minutes.

## A live setup (hints and a tracker hold)

`--gate` runs a still detector: `pipeline.detect_frame` with no hints, the tracker with its default numbers. A live
setup (`N10S1_live`, `R1_live`: hints from the boxes shown on the frame before, and a tracker hold of 3) is not what
`--gate` runs. It is measured with the same code: `flicker.measure(make_detect, stems, hints=True,
track=TrackConfig(hold=3))` calls `detect(frame, hints=boxes)` with the boxes the tracker showed on the frame before,
and `flicker.compare` compares it with the stored still run (it allows another tracker and says so in a note).
`check.py` does that already for a version whose spec has `hints` or `track`. To put it in `--gate` itself: when the
live hook (`worldmap_bridge.on_image(..., hints=())`) becomes the default, give `report.Arm` the hints switch and the
tracker numbers, and let `ArmDetect` pass hints; the stored baseline should then be re-saved with the live setup of
today, so like is compared with like.

## What the measure cannot see

- The noise is made up: a gain and Gaussian noise. No change of exposure or white balance by the camera, no lamp
  flicker, no compression, no blur.
- The scene and the camera are still: nothing about a moving barrel or a moving robot (by design: the detector is off
  while the robot moves).
- A wrong box that never moves is not flicker; a barrel that is never found is not flicker (the rest of the gate
  covers those).
- A second box or a wrong-color box on a barrel that comes and goes is not in the stray count.
- "Flickering" rests on the strict rule: a box that is there in every run and crosses the bottom-edge tolerance
  counts. Of today's 60, 34 have a box that itself comes and goes; the rest keep a box that passes the strict rule in
  some runs only. Both numbers are printed.
- A share can rise because newly found barrels are shakier, with every old barrel as steady as before. The clause then
  fails; the list of barrels that were steady and are not any more (printed) tells a person which case it is.
- The shown numbers depend on the order of the seeds and on the tracker's numbers.
- 261 train frames at 10 places; the margins come from today's detector.

## Chosen by judgment

- The six numbers, the 10 % edge threshold (the old yardstick's), the warm-up of 3 runs (the tracker shows after 3).
- Gating the shares rather than counts, plus steady as a count.
- Joint moves instead of single one-step moves for the margins (amendment 1, for time). They moved the counts more
  than single steps on 2026-12-01, so they should give margins at least as wide. The full plan can still be run
  (`margins.py --plan full`, about four hours on a shared laptop); a wider margin it finds would be taken.
- Margins measured on the gated frames only (with and without brightness 1 they are the same today).
- The flicker margins in a file of their own (`flicker_margins.json`), not in `margins.json`, which the noise floor
  script rewrites whole.
- `--save-baseline` refuses a run that is worse in any flicker number, even inside its margin, unless `--force`, as
  for the counts.
- The flicker replay uses the color model file as it is on the home frames too (what the robot runs), not the
  leave-one-scene-out re-fit of the counts.

## Draft for `docs/EVAL.md` (section 6, a new clause; for the navigator, not edited here)

> **Flicker on still frames (2026-12-09).** `--gate` also plays every ordinary train frame as 11 frames (the photo,
> then the photo re-shot 10 times with camera-like noise: one gain from 0.97 to 1.03, Gaussian noise of sigma 2,
> seeds 1 to 10) and feeds them in order to the live tracker. The scene never changes, so every difference is flicker.
> Six numbers are compared with the stored flicker run (`results/baseline/flicker.json`): barrels found in every run
> (may not drop); the share of barrels found in some runs only, of those ever found; the share of barrels whose box
> edges move over 10 % of the height; boxes on no barrel that come and go; and from the tracker, from run 4 on, the
> share of barrels whose shown box goes on or off, and the share whose shown box jumps over 10 %. **The gate fails**
> when any of them is worse than the stored run by more than its margin (`results/baseline/flicker_margins.json`:
> steady 6, flickering 2.59 points, edge moves 2.25 points, strays 6, shown on/off 2.25 points, shown jumps 0.26
> points), or when the two runs are not the same measurement. Margins: the largest change that a change which means
> nothing produced (today on other seeds, joint moves of the color and contrast numbers), never less than one barrel
> (`experiments/2026-12-09_flicker_gate`). Lamp brightness 1 is run and printed and does not decide (out of scope
> since 2026-12-09). `--no-flicker` skips the clause for a quick run and says NOT CHECKED; `--save-baseline` stores
> the flicker run too. A live setup (hints, tracker hold) is measured with the same code but is not what `--gate` runs.

And in "Now", item 5: "**Never regress:** `python barrels/tools/report.py --gate` on ten protected sets, one per place,
and flicker on still frames (six numbers, each with a measured margin)."

## Walkthrough for Tanush (plain English)

**What is measured.** Take one photo. Pretend the camera took it 11 times in a row while nothing moved: the photo
itself, then 10 copies with a little made-up camera noise (each copy a touch brighter or darker overall, plus grain).
Run the detector on all 11. If the detector were perfectly stable it would draw the same boxes 11 times. Every
difference is flicker. We do this for all 261 train frames, so about 2 900 detector runs.

Then we count, per true barrel: was it found in all 11 runs (steady), in some but not all (flickering), or never? Did
its box edges move a lot between runs? Did some box on nothing appear in some runs and not others? And we feed the 11
runs to the same tracker the live view uses (show a barrel after 3 of the last 4 frames) and count what you would
actually see on the screen: a box that goes on and off, or a box that jumps.

**Why shares.** A detector that finds 20 more barrels, some of them shaky, should not fail just for finding them. So
flicker is "of the barrels you ever found, how many flicker". But a detector could also look calmer by giving up its
shaky barrels; so the number of steady barrels may not drop either.

**Why these margins.** Even today's detector does not give exactly the same numbers twice if you change the noise
seeds or nudge a color threshold by one step. Those changes mean nothing, so a candidate must not be failed for moving
the numbers by that much. We ran today with three other seed sets and with 12 small joint nudges of the color and
contrast numbers, plus two more seed sets, and took the biggest bad move of each number as its margin, never less than
one barrel. The jump margin is exactly one barrel: nothing that means nothing ever made the shown jumps worse, so a
detector that makes two more barrels jump fails.

**What a FAIL means.** The candidate's boxes are less stable than today's on still scenes by more than noise or a
one-step nudge explains. The output says which number, by how much, and lists every barrel that was steady today and
is not any more. It does not say the candidate is worse at finding barrels (the rest of the gate and the judge say
that), and a fail on the share alone, with no steady barrel lost, can mean the new barrels it finds are the shaky ones.
