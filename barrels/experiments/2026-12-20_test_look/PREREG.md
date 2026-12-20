# The planned look at the test frames, 2026-12-20, written before any test frame is opened

Written 2026-12-20 by Claude Code (logic chat) on branch `wip/exp-test-look-3`, committed and pushed before the run.
Tanush, 2026-12-20: "First the test look" on No-correction and With-correction, with Current and the vendor beside them
(DECISIONS 2026-12-19, TODO "T"). The model is the look of 2026-11-27 (`experiments/2026-11-27_test_look/PREREG.md`).
This file replaces the draft of 2026-12-10, which named an older candidate (C1) and was never run.

## What is scored, chosen now

One configuration each, by its plain name (`experiments/versions/specs/`, aliases added 2026-12-20):

- **Current**: today's detector, `pipeline.detect_frame`: the fixed colors, the ten-stage detector, the stripe by
  contrast. In this tree it finds 168.08 of 219 on the train frames, as the default of `barrels` does.
- **No-correction** = C2 (`specs/C2.json`, unchanged since 7f736d1e, 2026-12-13): no picture correction; frame-edge
  rule, stage 12, edge and side blends, horizon clip, body against the table, touching boundary, still camera (median
  of 3, sticky pixels), the overlap rule (`det.x_overlap`), the one-sided stripe (`contrast.x_oneside_cut`), stage 12's
  clump-size rule (`s12_solid`).
- **With-correction** = N2 (`specs/N2.json`, unchanged since 7f736d1e): picture correction K, wider colors in
  barrel-sized patches, close-up yield, two-color close-up, and on top the body proposer, touching boundary, still
  camera, the overlap rule and the one-sided stripe.
- **The vendor**: the robot's own detector, its boxes as saved with each frame (`data/vendor/<stem>_vendor.json`), on
  every test frame with a usable vendor file, scored by the same rule against the same hand boxes. By file name that
  is 31 of the 78 frames (bathroom tile 8, glass 10, ottoman 8, ABP gray 2, pale wood 2, ABP white 1). Where there is
  no vendor file nothing is assumed.

**Frames:** every frame of the test split in `data/splits.json`: 78 frames, the same as the looks of 2026-11-25 and
2026-11-27. Nine of them are brightness 1 at the wood desk (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`): out
of scope, left out of every headline number and reported apart. 69 frames are in scope.

**The photo and its noise copies.** Each version reads the photo itself. A test frame is one photo, so the still
camera has one frame and changes nothing there. Each version also reads six re-shot copies of the photo (seeds 1 to
6) under each of the two noise models: the judge's ("old") and the camera-matched one ("cal",
`src/barrels/camnoise.py`), played exactly as `experiments/versions/check.py` plays a noise seed: a version with the
still camera reads three re-shot copies as one picture. The vendor has no noise copies.

**Code:** `experiments/2026-12-20_test_look/run.py` (one run, no argument but `--jobs`), then `tables.py`, which reads
only the numbers. `run.py --rehearse` was run on every fourth train frame before this file was committed, to check the
code; it opened no test frame. One line was added after that rehearsal started: the raw boxes of every run are saved
(`boxes.json`) before any scoring, so that a slip in the scoring cannot cost a second run on the test frames; that
version was rehearsed on six train frames and gave the same numbers. The code is the commit that adds this file;
`numbers.json` records the hash it ran at.

## Numbers

- **The strict v2 rule** (`docs/EVAL.md`): a box counts for a barrel of its color with overlap at least 0.5 and the
  bottom edge within a tenth of the height. Per barrel: found; on the barrel but too far off to count (a box of its
  color sits on it and fails the rule); missed (`counting.classify_frame`).
- **Per placement** (each physical barrel once, by the share of its lights in which it is found) and per frame.
- **Boxes off a barrel** (wrong color, a second box, on nothing) and **boxes on empty frames**, clean and cluttered.
- **Headline:** the 69 frames in scope, for the three versions; and the frames with a vendor file, the vendor beside
  the three. Brightness 1 is in no headline.
- **Per place, normal and harsh light apart.** Normal light is the five conditions the gallery calls normal:
  `window_light`, `campus_light`, `window_abpwhite`, `both_abpgray`, `window_glass`. Everything else in scope is harsh
  light (lamps, dim, glare). Per group: found, missed, too far off, boxes off a barrel, boxes on empty frames; for the
  photo, and under each noise model as the mean of the six copies with the lowest and highest copy. Boxes on clean
  empty frames under noise: the worst copy.
- **How tight the boxes are**, on the photo, per true barrel in view:
  - *right on*: the strict rule holds, the overlap is at least 0.8 and the bottom edge is within 5 % of the barrel's
    height (never less than 2 px);
  - *counts, slightly off*: the strict rule holds, but not that;
  - *on the barrel, too far off to count*: a box of its color sits on it (half of the smaller box inside the other) and
    fails the strict rule;
  - *wrong color*: no box of its color sits on it, a box of the other color does (and is not another barrel's box);
  - *missed*: none of these.

## What is reported

`results/2026-12-20_test_look/`: `boxes.json` (raw boxes of every run), `numbers.json`, `frames.json` (every frame's boxes and states, no pictures),
`tables.md`, and `summary.md`: the tables, then a plain-English reading that says where each candidate is worse than
Current or than the vendor, and how the test numbers compare with the train numbers.

## What the look decides (written now)

- A candidate is **not worse than Current on the test frames** when, on the photo, in scope: found is not lower by
  more than 4.75 placements; no place is lower by more than 1.00; boxes off a barrel are not higher by more than 6.17;
  and it puts no box on a clean empty frame. These margins were measured on the train frames (219 placements); the
  test set is smaller, so they are generous here, and the raw differences are printed beside them.
- Whether a candidate beats the vendor is reported, not required.
- The noise copies are reported and decide nothing here (DECISIONS 2026-12-19: a failing noise copy does not block).
- Which candidate goes on to the walkthrough is Tanush's decision.

## Rules

- The test frames are opened only by `run.py`, to run the three versions. No picture of a test frame is looked at,
  written or shown, before or after the numbers. The gallery holds no test frame.
- **One run.** If the run stops on a bug in `run.py` itself, only that bug is fixed, the fix is rehearsed on train
  frames, and the summary says so. If the detectors have run and only the scoring fails, the scoring is redone from
  `boxes.json` without opening a frame. No version is changed.
- **Nothing is changed afterwards because of these numbers**: no threshold, no rule, no spec. A problem that shows is
  reported as found on the test set; a fix needs train-frame evidence.
- The result is published as it comes, including where it is worse.

## What was seen before (honesty)

- This is the third look at the same 78 frames (2026-11-25, 2026-11-27). The numbers of those looks are known: home 9
  of 9, campus 22 of 24, on the vendor's frames ours 18 against the vendor's 23 of 32. The pictures were never viewed.
- Nothing in either candidate was chosen on the test frames: every piece was judged on the train frames only
  (2026-12-02 to 2026-12-13). One slip, 2026-12-13: a smoke script named a test frame, and the loader refused it
  before the file was opened.
- The candidates' pieces were chosen on the train frames over many experiments, so their train numbers (No-correction
  187.0 of 219, With-correction 192.6, Current 168.1) lean optimistic. That is what this look checks.
- After this look the numbers are known to everyone who works on the color block that follows. Later versions are not
  blind to this test set in that sense.
