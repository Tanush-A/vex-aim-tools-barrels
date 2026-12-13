# L-e and L-c: the combinations never run, and a close-up path on C1s (plan, 2026-12-12)

Written before any judged run. Branch `wip/exp-lce-closeup`, from `wip/versions`. Train frames only. No test frame
is opened. No new data, nothing learned. Brightness 1 (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) is out of
every number I count myself; brightness 3 is in. Dave's two frames are for looking only, never for a number.

## Part 1, L-e: the combinations

### The versions (specs only, written by `make_specs.py` from the registered specs)

| version | what it is | base |
|---|---|---|
| `N10S1_C` | N10S1 + the body-against-table proposer (`body: {}`) + the boundary between touching barrels (`cutout`, adjacent) | N10S1 |
| `N10S1_Cs` | N10S1_C + the still camera (median of 3 frames, sticky pixels) | N10S1 |
| `C1s_Y` | C1s + the close-up yield (`yield: true`) | C1s |
| `C1s_T` | C1s + the two-color close-up (`x_closeup_two: 0.4`) | C1s |
| `C1s_YT` | C1s + both close-up rules | C1s |
| `C1s_P` | C1s + the wider colors in barrel-sized patches (R1P's patches), no image correction | C1s |

No number is new and none is fitted. Every piece keeps the value it was judged with.

### Do the spec keys compose?

Read in `arms.make` and `versions.make` before this plan, and tried on six train frames (a smoke run, not a judged
run). They compose without a code change:

- `sized` then `cutout`: the patches are the color step, and `cutout.prepare` wraps whatever color step it is given.
  Registered before as `R3k_N10S1`.
- `body` wraps the finished detector and only adds boxes. Its paint goes into `color_mask(spec, frame)`, which knows
  `stack` and `sized`. Registered before as `N10S1_q2p`.
- `yield` is passed to `stack.run`, which every version with a `stack` uses. C1s has one (no correction, edge, stage 12).
- `x_closeup_two` is a detector number.
- `avg` and the sticky `x_mask` wrap last, in `versions.make`. `x_mask` is handed to the patches as their per-pixel
  step. Registered before as `N10S1_med3stick`.
- Order of wrappers for `N10S1_Cs`: median of 3 frames, then (correction, sticky pixels inside the patches, cutout
  boundary, stages 1 to 12 with the yield), then the body proposer. `still` and `reset` come from `versions.make` as
  for C1s.

Known and unchanged: the body proposer's own color mask does not use the sticky memory (C1 ENTRY, caution 4).

Proof that existing versions are unchanged: no code under `src/` or `experiments/` that an existing version reads is
edited in part 1. The driver also writes the clean boxes of `today`, `C1s` and `N10S1`, and `same_boxes.py` compares
them with the stored `results/versions/<name>/boxes.json` on all 261 frames.

### How it is judged

The standard check (`experiments/versions/check.py`): the pass rule on the clean photos, six noise seeds, the count
gate, the flicker clause. Under both noise models (`--noise old`, `--noise cal`). Against today and against its base.

One detail decided here: `check_multi.py`. It runs every version once and makes the comparisons against today, C1s
and N10S1 from the same runs. It calls check.py's own worker, judge, gate, flicker and summary code. It saves about
a third of the machine time on the shared slots. The verdicts are what `check.py --base B` gives.

### The rule

A combination **is a candidate** when all of these hold under both noise models:

1. against today: clean PASS, no seed FAIL, count gate PASS, no box on a clean empty frame in any run;
2. against its base: clean not FAIL, and no seed FAIL.

A piece **adds up** on a base when the combination is a clean PASS against that base (found up by more than the
margin, +5.70 old, +5.42 calibrated). It **adds a little** when found is up inside the margin with nothing lost
beyond the margin. It **overlaps** when the barrels it gains on its first base are already found by the second base.
I count the overlap per placement on the clean photos: barrels gained by both pieces, by one only.

The flicker clause is reported as it stands. It does not decide "candidate" here, because both bases already fail
it under the calibrated noise (C1s on stray boxes 54 against 36; N10S1 under both). A combination that makes the
clause worse than its base by more than the margin of the measure (stray boxes 6 old, 11 calibrated) is said so.

### What I expect

- `N10S1_C`: about 190.9 found, +1.7 over N10S1, NO CLEAR DIFFERENCE against N10S1, nothing lost. Alone on N10S1
  the proposer gave +1.44 (8 / 0) and the boundary +0.25 (1 / 0). On R1 the proposer gave +6.66: most of its barrels
  (black table) N10S1 already finds with correction and patches. So the two **overlap**.
- `N10S1_Cs`: the same boxes as N10S1_C on the clean photos (one photo is read unchanged). Fewer flickering barrels.
  The stray-box clause still fails. Against N10S1 a seed may FAIL: `N10S1_med3stick` had one (-7.33).
- `C1s_Y`: no box changes on the clean train photos (the yield changed none on N10S1). 184.81.
- `C1s_T`: 0 to +1 barrel. The rule needs both colors painted, and C1s has no wider colors.
- `C1s_YT`: the same as the two alone. So N10S1's close-up rules add nothing to C1s on the train frames.
- `C1s_P`: +2 to +5 over C1s, NO CLEAR DIFFERENCE, with a few barrels lost (patches on R1: +5.53, 16 / 5). More
  stray boxes under noise. The patches and the body proposer overlap at the black table.

## Part 2, L-c: a close-up path on C1s

A close barrel fills the frame. The stripe is in view but the body below it (or above it) is cut by the frame edge.
Stage 11 needs the stripe against the body above AND below, so it cannot read it. With this camera stage 11 searches
stripe rows 99 to 438; a stripe lower than that has its lower body band cut to under half.

### Measuring step (before the rule is written)

**A labelled close-up barrel** is a label box whose bottom edge is within 2 px of the frame's bottom edge, or whose
top edge is within 2 px of the frame's top edge, or which is at least 40 % of the frame's height (192 px; a whole
barrel is that tall when its bottom row is about 396). `closeups.py` lists them with what today, C1s and N10S1 do
(from the stored boxes; no detector runs).

For each one that C1s or N10S1 misses, `why.py` says what stops it: the reason log of stages 1 to 10 on the
version's own color mask, stage 11's candidates inside the label box with their reasons, and whether stage 11 can
search the stripe's row at all.

**The one-sided reading, as measured:** stage 11's own response with the stripe band compared with the ONE body
band that is in the frame. Same channel, same bands, same margin (0.5), same width share (0.5), same strength floor
(1.15). No new number at this step. Counted with `oneside_census.py`:

- how many missed close-up barrels it reads (a candidate of the right color with its stripe point in the label box);
- how many candidates the same reading makes on clean empty frames and on cluttered empty frames;
- how many it makes on far barrels and elsewhere when it is allowed at every row (to show what the "only where the
  other side is off the frame" condition is worth).

### The rule (pre-registered as Amendment 1 below, after the measuring step and before it is built or judged)

Already fixed now:

- It may fire only where the other side is off the frame: the body band on that side is cut by the frame edge to
  under the share stage 11 needs, so stage 11 cannot read that row. It never competes with stage 11 on a row both
  can read.
- It is add-only: a box it makes is added only when it is on no box found so far.
- Its fields are `x_oneside_*` in `ContrastConfig`, off by default. Today stays 168.08.
- If a number is fitted, it is fitted leave one place out.
- **Stop condition:** stop part 2 and report if the one-sided reading would read fewer than 3 in-scope close-up
  barrels that C1s misses, or if it would make a candidate on any clean empty frame where it may fire.

### How it is judged

`C1s_O` (C1s + one-sided), `N10S1_O` (N10S1 + one-sided) and the best close-up combination of part 1 plus one-sided
(expected name `C1s_YTO`). The standard check, both noise models, against today and against the base. The candidate
rule of part 1 applies. Beside it: close-up barrels found, of the labelled close-ups in scope.

## Amendments

### Amendment 1 (2026-12-13, written before any judged result exists): staged checks

**Why.** The coordinator's compute triage, not the results. With one OpenCV thread a frame costs 2 to 3 times what
was planned, and versions with the still camera more. My first run (the six combinations, old noise, the full check
against three bases) held a slot for 6 hours 20 minutes and was stopped on the coordinator's order before it wrote
anything. No judged number of this experiment has been seen.

**The new protocol.**

1. **Stage 1, every candidate:** the pass rule on the clean photos only (`check.py --clean`; `check_multi.py --clean`
   does it for today, C1s and N10S1 in one pass). No noise seeds, no count gate, no flicker.
2. **Stage 2, one finalist for L-e and L-c together:** the full check under the old noise (six seeds, the count gate,
   the flicker clause). Only when its clean result shows a real gain against its own base: more barrels gained than
   lost, and no box on a clean empty frame.
3. **Stage 3:** the camera-matched noise, only if the finalist passes stage 2, and only its seeds
   (`--skip gate,flicker`).

**Checks dropped for every version that is not the finalist:** the six noise seeds, the count gate, the flicker
clause, and everything under the camera-matched noise. For the finalist: the count gate and the flicker clause under
the camera-matched noise.

**What this does to the rule above.** "Is a candidate" can be said of the finalist only, and only under the checks
that ran. For the others the report says "clean result only". "Adds up", "adds a little" and "overlaps" are judged on
the clean photos, as planned.

**How the finalist is picked (fixed now).** Among the versions with a real clean gain against their own base, the
one with the most found on the clean photos against today; on a tie the one with fewer boxes off a barrel. If the
one-sided rule of part 2 passes its own stage 1 on that version (it reads missed close-ups and puts no box on a clean
empty frame), it is folded in: the finalist is that version plus the one-sided rule, so that the one full check
covers both parts. If no version has a real clean gain against its base, there is no finalist and no stage 2.

**Part 2** gets stage 1 only, unless it is folded into the finalist. The measuring census of the one-sided reading
(one pass of stage 11's response over the in-scope frames, a single process) runs outside the slots if it takes under
5 minutes, as the coordinator allows.
