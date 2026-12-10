# DRAFT: a planned look at the test frames for C1 (R7). Not run. Runs only after Tanush says go.

Written 2026-12-10 by Claude Code (logic chat), on `wip/exp-c1`. When Tanush says go, this file is renamed
`PREREG.md`, the commit hash of the code is filled in below, and it is committed and pushed before any test frame is
opened. The model is the look of 2026-11-27 (`experiments/2026-11-27_test_look/PREREG.md`).

## What is scored, chosen now

- **The candidate: `C1`** (`experiments/versions/specs/C1.json`): R1 (frame-edge rule, stage 12 with its guard, edge
  blend, side blend, horizon clip) + the body-against-table proposer (add-only) + the stripe boundary between
  touching barrels. On one still photo C1s gives exactly C1's boxes (its median and sticky pixels need several frames
  and change nothing on the first), so the test frames, which are single photos, score C1 and C1s alike. C1s's flicker
  cannot be judged on the test frames.
- **For comparison, report only:** `today` (`pipeline.detect_frame` on `barrels` at the hash of the look) and `R1`.
- **The vendor:** its saved boxes on every test frame with a usable vendor file, scored by the same rule.
- **Frames:** every frame of the test split in `data/splits.json`: the same 78 frames as the looks of 2026-11-25 and
  2026-11-27.
- **Code:** a copy of `experiments/2026-11-27_test_look/run.py` with the three arms named by version
  (`versions.make`), then `tables.py`. `run.py --rehearse` on the train frames first.

## Numbers, reported as they come

The strict v2 rule (`docs/EVAL.md`); per frame and per placement where possible; boxes not on their barrel; boxes on
clean and cluttered empty frames; by set, place and condition; with vendor files, the vendor side by side. Brightness
1 frames, if any are in the test split, are reported apart and out of scope (Tanush 2026-12-09).

## Rules

- Test frames are opened only by `run.py`. No picture of a test frame is looked at before the numbers.
- Nothing is changed afterwards because of these numbers. A problem found is reported as found on the test set.
- Honesty: this is the third look at the same 78 frames. Nothing in C1 was chosen on them: every piece was judged on
  the train frames only (2026-12-02 to 2026-12-10).

## What the look decides (written now)

C1 is ready for the walkthrough when, on the test frames, it is not worse than today by more than the eval margins
(found −4.75 placements; any one place −1.00; boxes not on their barrel +6.17; any new box on a clean empty frame
fails). Whether it beats the vendor is reported, not required.
