# R1: the liked package, without image correction (plan, written before the first run; 2026-12-09)

**Asked by:** Tanush, `docs/TODO.md` R1 (2026-12-09): judge together the pieces he likes, with no image correction.

**The version `R1`** (`experiments/versions/specs/R1.json`), on top of today's `pipeline.detect_frame`:

| piece | from | setting (unchanged from where it was judged before) |
|---|---|---|
| frame-edge rule (E) | `2026-11-27_contrast_gaps`, re-judged in `2026-12-02_stack` | 0.6 |
| stage 12, colors from this frame, with its guard | `2026-12-02_stage12` | `Stage12Config(g_extent=True)` |
| edge blend | `2026-12-03_flicker` | `edge_mix` 0.25 |
| side blend | `2026-12-04_color` | `x_side_mix` 0.1 |
| horizon clip | `2026-12-04_color` | on |

No image correction, no wider color windows, no close-up yield, no two-color close-up. `R1_live` = R1 with the live
pieces (hints in stage 11 and stage 12, tracker hold 3), for the flicker rows only.

**Nothing is fitted here:** every number above was fixed in its own experiment. So no leave-one-place-out run.

**Hypothesis.** Stage 12 alone was +6.0 and the frame-edge rule alone +1.1 on the 219 placements; the two blends and
the horizon clip change no count. So R1 should land near +7: just above the margin of +5.70, well under S3F (+14.8),
whose extra gain came from the correction.

**Measured with** `python experiments/versions/check.py R1 R1_live S3F N10S1 N10S1_live` (train frames only; no test
frame is opened; Dave's two frames are not read):

1. the pass rule against today on the clean frames;
2. the same on photo-noise seeds 1 to 6;
3. `report.py --gate`;
4. flicker on still frames (11 runs a frame), raw and through the tracker.

**R1 is "the first candidate for a test look" when all of these hold:**
- clean: PASS;
- noise seeds: none FAIL (PASS on all six = strong; a mix of PASS and NO CLEAR DIFFERENCE = weak, said so);
- the gate: PASS; no box on a clean empty frame in any run;
- flicker, brightness 1 left out: the share of flickering barrels, shown on/off and shown jumps not above today's.

S3F and N10S1 are run in the same command only to check the new harness against their known numbers (182.89 and
189.17) and to put every version on the same flicker yardstick.
