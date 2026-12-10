# 2026-12-09 — R6 rank 2: the body against the table beside it (draft entry for EXPERIMENTS.md)

**Branch** `wip/exp-r6-body` (from `wip/versions`); nothing merged, nothing pushed. Plan: `PREREG.md` (committed before
the first measurement, `3bead5f`). Train frames only; no test frame, no `robot_snap`, no new data, nothing learned, no
pixel changed. Brightness 1 is shown apart and decided nothing.

**Hypothesis.** A barrel-sized box that is more orange (or more blue) than the table on its left and right, on the same
rows, is evidence for a barrel that needs no color window. Used (a) as a second proposer beside stage 11, add-only, it
should gain barrels whose stripe is small, far or half hidden; used (b) as a guard in place of "the orange part reads
reddish at all", it should give fewer boxes on things that match the table.

**Method.** `src/barrels/bodytable.py`. A box's color = mean R, G, B over usable pixels, then `q = log((R+8)/(B+8))`
(and `log R/G`, `log B/G` for the tables). Body box = middle 60 % of the width, rows top + 15 % to bottom - 10 %, minus
the stripe rows. Side boxes = one barrel width wide, a quarter width away, same rows; dropped when the frame cuts them
to under half or another barrel covers a quarter of them. Score = body minus table (signed by color), the smaller over
the sides left. Step-2 numbers are stage 11's own, reused, nothing fitted: weaker stripe 0.9 (`hint_strength_min`),
body against table 0.5 and orange against table 0.5 (`margin`). Off-by-default switches: `ContrastConfig.x_orange_vs_table`
(guard), spec key `body` in `arms.py` (proposer). Versions: `today_q2p/q2g`, `R1_q2p/q2g`, `N10S1_q2p/q2g`.

## Step 1: the measure (`measure.py`; `results/2026-12-09_r6_body/measure.md`)

474 barrels (brightness 1 out), 30 empty frames in scope (33 with brightness 1; 7 clean) cut into 12,203 barrel-sized grid boxes.

- **Stop condition (written as a number before measuring):** a place fires when more than 5 % of its empty-frame grid
  boxes score at least the place's median barrel; stop at 2 places. **0 places fired.** Highest: wood desk 2.0 %,
  then glass and campus 0.3 %.
- **Where it is weak** (median score, orange / blue; 10th percentile in brackets): wood desk under the lamp
  orange 0.16 to 0.71 (10th pct -0.37 to 0.12), blue 0.85 to 1.43: orange paint on warm wood barely stands out. On the
  wood desk, 47 % of empty boxes score like a 10th-percentile barrel. Bath tile under the warm lamp: orange 0.26. Black
  table in window glare: 0.71 / 0.79 (10th pct 0.33 / 0.20) and 7 of 26 barrels with no readable table. Strong: ABP gray,
  campus, glass, home white (1.3 to 1.9). The pale wood was NOT weak (1.09 / 1.75), against the report's guess.
- The glass table's empty frames hold the largest empty-box scores (99th percentile about 1.0 / 1.1: the jar).
- By how the barrel is seen: plain median 1.26, occluded 0.65, truncated 1.13. Far barrels are almost absent from the
  train frames (1 barrel under 25 px wide), so "far" cannot be tested here.
- "Orange against the table" (the guard's number) is under 0.5 for most barrels under a warm lamp on wood (median 0.20
  at `lampwarm6_wood`) and on bath tile (0.33 at `lampwarm6_bathtile`): the table there is almost as red as the paint.
  This predicted the guard's failure before it was judged.

## Step 2: the checks (`check.py`; `results/2026-12-09_r6_body/checks.md`, `breakdown.md`)

| version | clean | found (of 219) | noise seeds 1-6 | gate | flicker share, on/off, jumps (base) | off a barrel | empty clean / clutter |
|---|---|---|---|---|---|---|---|
| today_q2p | PASS | 168.08 -> 174.24, 16 gained / 0 lost | 1 PASS, 5 NCD (+1.8 to +5.9) | PASS | 0.151 (0.154), 18 (17), 90 (89) | 3.02 -> 3.02 | 0 / 0 -> 0 |
| R1_q2p | PASS | 177.67 -> 184.33, 15 / 0 | 6 NCD (+1.3 to +5.4) | PASS | 0.112 (0.111), 22 (23), 52 (51) | 3.72 -> 3.72 | 0 / 0 -> 0 |
| N10S1_q2p | NCD | 189.17 -> 190.61, 8 / 0 | 6 NCD (+0.9 to +3.2) | PASS | 0.128 (0.139), 28 (31), 61 (57) | 2.72 -> 2.72 | 0 / 0.45 -> 0.45 |
| today_q2g | FAIL | 168.08 -> 166.52, 3 / 23 | 6 FAIL | FAIL (bathroom, wood desk) | 0.153 (0.154), 20 (17), 87 (89) | 3.02 -> 3.66 | 0 / 0 -> 1 |
| R1_q2g | FAIL | 177.67 -> 174.53, 1 / 26 | 6 FAIL | FAIL (bathroom) | 0.128 (0.111), 29 (23), 52 (51) | 3.72 -> 4.61 | 0 / 0 -> 1 |
| N10S1_q2g | NCD | 189.17 -> 189.17, 2 / 2 | 6 NCD | FAIL (glass) | 0.143 (0.139), 36 (31), 57 (57) | 2.72 -> 4.83 | 0 / 0.45 -> 2.45 |

Setup checks: the bases gave 168.08, 177.67, 189.17 (the known numbers); `today` identical to `pipeline.detect_frame`;
`python -m pytest` 1010 passed. No version put a box on a clean empty frame in any run (clean, six seeds, 11 flicker runs).

**Proposer (a).** Clean PASS on today and R1 (+6.2, +6.7, nothing lost, no new box off a barrel), but only weakly
under noise: on today 1 seed PASS and 5 NO CLEAR DIFFERENCE, on R1 all six NO CLEAR DIFFERENCE (every one positive).
Flicker misses "not above the base" by one event: today on/off 18 vs 17 and jumps 90 vs 89 (share lower); R1 share
0.112 vs 0.111 and jumps 52 vs 51 (on/off lower). So by the pre-registered rule it **does not pass**; it is "promising,
not passed". On N10S1 it is NO CLEAR DIFFERENCE (+1.4, 8 gained, none lost; flicker share and on/off lower, jumps +4).
Gains (per frame): blue barrels on the wood desk at brightness 3 (cool, mid, warm), orange barrels half hidden on the
ottoman (cool, mid, warm 6), close and held barrels on the black table in glare (today and R1 only; N10S1 finds those
already). Gained barrels are near ones (median width 56 to 61 px), plain 8, occluded 4 or 5, truncated 2 to 4: the
"small, far stripe" part of the hypothesis is not what happened (the train frames hardly hold far barrels).

**Guard (b).** FAIL on today and R1 (23 and 26 barrels lost, all at the warm-lamp wood desk and bath tile, blue barrels
too: their orange stripe is not redder than a warm table), gate FAIL. On N10S1 NO CLEAR DIFFERENCE on found but boxes off
a barrel rise 2.72 -> 4.83 and the gate FAILs on the glass table: the relative check admits things the absolute check
refused (one more box on the glass table's cluttered empty frame `window_glass_occlx_16`). The opposite of the
hypothesis. No round 2 (PREREG.md, reasons written before anything else ran).

**Takeaway.** As evidence the body against the table separates barrels from empty table well at 9 of 10 places, and as
an add-only proposer it finds about 15 barrels the stripe alone misses without a single new false box. Its noise and
flicker are not clean enough to pass. As a replacement for the absolute redness check it is wrong where the table
itself is warm: a relative question cannot tell orange paint from a warm table under a warm lamp.

**Cautions.** Nothing was fitted; every number is one stage 11 had. Step 1 handles neighbours with the labels, step 2
with the boxes found; on the frame-edge step of R1 and N10S1 the guard does not see the found boxes. Several gained
barrels have a low step-1 score (0.1 to 0.2 on `window_black_held_01`, `close_02`): the added box comes from stages
1-10 re-run on the painted mask and may belong to a neighbour of the candidate that passed; read them before trusting
the gain. For today and R1 (and their versions) the flicker numbers with and without brightness 1 are the same (they find no barrel there in any run); for N10S1 they differ, and the in-scope ones are used.
`arms.py` now calls the `detect_frame` taken at import: `check.py`'s gate patched `pl.detect_frame` and a plain-path
version (today + a key) called itself (a harness bug, fixed here, `81f81f4`).

**Next (if anyone wants it).** The proposer's gains are real and false-box free; what holds it back is noise and
flicker on a few weak candidates. A live hold (the tracker) is the place for weak evidence like this, not a still frame.
