# ENTRY — stacking D, E and stage 12 F_G1 (2026-12-02)

Branch `wip/exp-stack` (from `barrels` e3c0674). Plan: `PREREG.md` (committed 051c25b before any run). Code:
`stack.py`, `run.py` (clean judge and photo noise), `gate_check.py`, `timing.py`, `look.py`. Pieces brought in
unchanged: `experiments/2026-12-02_imgcorr/corr.py` (D), `experiments/2026-11-27_contrast_gaps/gaps.py` (E, edge
0.6: every leave-one-place-out fold picked 0.6, the same as in-sample), `src/barrels/stage12.py` + its tests (F_G1).
Outputs: `results/2026-12-02_stack/` (`summary.md`, `clean.json`, `noise.json`, `judge_<arm>/`, `gate_S*.md`,
`timing.json`, `look_S4.md`; pictures in `look_S4/` not committed). Train frames only; no test frame opened. Tests:
1010 pass.

**Checks of the code.** With D, E and F off the stack gives `pipeline.detect_frame`'s boxes on all 261 frames. Every
reference arm reproduces its branch exactly: E alone 169.16, F_G1 alone 174.08, D-K 173.97, D-W 175.44.

## Results (today = 168.08 of 219; margins: found +5.70 / −4.75, boxes +6.17)

| arm | D | E | F_G1 | clean verdict | found | Δ | gained / lost (frames) | boxes not on a barrel | clean-empty | clutter-empty | noise Δ min / mean / max | gate | ms/frame |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | K | ✓ | | PASS | 174.56 | +6.48 | 37 / 14 (35 / 12) | 3.02 → 1.63 | 0 | 0 → 0.2 | +2.06 / +4.05 / +5.72 | PASS | 158 |
| S2 | W | ✓ | | PASS | 176.03 | +7.95 | 45 / 15 (41 / 13) | 3.02 → 3.74 | 0 | 0 → 1.2 | +2.17 / +4.75 / +6.73 | PASS | 161 |
| S3 | K | ✓ | ✓ | PASS | 179.78 | +11.70 | 44 / 14 (39 / 12) | 3.02 → 2.78 | 0 | 0 → 0.2 | +5.09 / +7.76 / +10.31 | PASS | 263 |
| **S4** | W | ✓ | ✓ | **PASS** | **180.36** | **+12.28** | 51 / 14 (45 / 12) | 3.02 → 4.89 | 0 | 0 → 1.2 | **+6.39 / +8.66 / +10.67** | PASS | 273 |

Today: 79 ms per frame in the same timing run (one process, 261 frames, run alone; other sessions may have shared the
laptop). Noise per seed (Δ, seeds 1–6): S1 +5.72 +2.06 +2.21 +4.81 +5.12 +4.37; S2 +6.33 +2.17 +3.21 +6.17 +6.73 +3.87
(seed 2 FAIL); S3 +10.31 +5.53 +5.09 +9.25 +8.17 +8.20; S4 +10.67 +6.39 +6.76 +10.39 +9.53 +8.20 (PASS on all six). No
arm put a box on a clean empty frame on the clean run or on any seed.

**Places (clean run, Δ placements):** S4: black table +7.0 of 26 (5 → 12), wood desk +2.3, ottoman +1.75, ABP gray
+1.0, glass +0.2; nothing lower. S3: black +8.0, wood desk +2.0, ottoman +0.5. The pieces stack nearly additively:
D-W +7.4, F_G1 +6.0 (black table +5), E +1.1; S4 +12.3.

**Gate:** all four PASS. Lower inside the margin for S4: GLASS (boxes 0.6 → 2.2, margin 2), BATHROOM (boxes 0.5 →
1.0), WOODDESK (boxes 0.7 → 1.4), boxes on cluttered empty frames.

## The pick (rule written before running)

All four are eligible (no clean-empty box on any seed, gate PASS). Highest noise mean: **S4 (+8.66)**. Its noise
minimum **+6.39 > +5.70, so by the rule it is adopt-worthy.** S3 is second (mean +7.76, min +5.09, not above the
margin) with far fewer stray boxes (2.78 against 4.89).

## Every change of S4, looked at (`look_S4.md`, pictures `look_S4/sheet_01..07.png`)

- **51 gained barrels: every one looked right** on the pictures. Lamp-lit wood desk blue bodies now painted (D),
  frame-cut barrels at the side (E: lampcool3/mid3/warm3 core, bathroom edge), the dark ottoman's blue barrels
  (contrast on the corrected picture), the black table's blue barrels and touching / hidden pairs (stage 12 and D),
  the five hand-held close-ups (`*_wood_held_01`, a blue barrel at the frame bottom).
- **14 lost:** the same as D-W's in `wip/exp-imgcorr` round 2: 9 "box moved off" (a blue body half painted by D, the
  box drawn short or narrow), the orange-behind-blue pairs at the lamp-lit wood desk (`occl_02`, `occl_04`: one box
  where there are two barrels, or the wrong one), two close-ups cut by the frame bottom (`lampmid3_ottoman_close_01`,
  `window_black_held_01`).
- **New boxes not on a barrel (net +1.9 per arrangement; per frame +12 on nothing, +10 wrong color, +1 second, with
  6, 6 and 1 removed):**
  - **Jar labels** (red jar with a blue label on the glass and bathroom tables): 6 frames, 4 from stage 12
    (`lampcool6_bathtile_occl_02`, `lampcool6_glass_clutter_01`, `lampmid6_bathtile_occl_02`, `lampmid6_glass_occl_02`),
    2 from the corrected color step (`lampcool6_glass_neg_02`, an empty frame with clutter; `window_glass_clutter_01`).
    The jar is stage 12's known trap; D-W adds it too.
  - **Empty frame with clutter `window_glass_occlx_16`:** a blue box on a blue tube (contrast on the corrected picture).
  - **Warm bathroom floor** (`lampwarm6_bathtile_touch_01`): a small orange box on the tile beside the barrels.
  - **Wrong color on dark barrels** (brightness-1 wood desk: `lampcool1_wood_clutter_01`, `_occl_02`,
    `lampmid1_wood_cluster_01`, `_clutter_01`, `lampwarm1_wood_*`): a blue box on an orange barrel too dark to read.
    Contrast on the lifted picture finds a stripe but reads its colors the wrong way round.
  - **Wrong color at the pink book** (`lampmid6_wood_occl_01`, `lampwarm6_wood_occl_01`): an orange box on a blue
    barrel standing in front of an orange book cover.
  - `lampmid6_ottoman_clutter_01`: a second blue box on one barrel; `lampwarm6_wood_clutter_01`, `lampcool1_wood_clutter_01`:
    small boxes on the barrel tops' edges.

## Takeaway

The three ideas add up. S4 (D on the whole pipeline, E, stage 12 with G1) finds 180.4 of 219 against 168.1 today, and
under six re-shot photos it stays +6.4 to +10.7 above today, every seed a PASS. It is the first candidate since contrast
whose worst noise seed beats the found margin. By the pre-registered rule it is the pick and adopt-worthy. What it
costs: 3.5× today's time (273 ms per frame on the laptop, about 3.7 frames a second; stage 12 alone is about 100 ms,
E about 60, D about 20), and boxes not on a barrel up from 3.0 to 4.9 (inside the +6.17 margin). Most of those are
jar labels (stage 12's known trap), colors read backwards on barrels too dark to read, and two boxes on cluttered
empty frames. S3 (D in mode K) gives up 0.6 found and its worst seed (+5.09) is under the margin, but leaves fewer
stray boxes (2.8) and only 0.2 on cluttered empty frames. Before adopting: Tanush's walkthrough of all three pieces,
the frame rate on the robot, and a decision on the jar-label trap.
