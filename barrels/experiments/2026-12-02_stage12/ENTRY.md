## 2026-12-02 — Stage 12, "colors from this frame" (pre-registered, one round; branch `wip/exp-stage12`; nothing adopted)

- **Hypothesis:** a barrel found in a frame (stages 1-11) shows what orange and blue look like in THIS photo. Painting
  the frame's other pixels that look like those colors and running stages 1-10 again should find barrels stage 11
  cannot paint: close-ups, frame-cut, hidden, stripes the lamp turned brown (miss groups 1 and 5).
- **Method:** `src/barrels/stage12.py` (called by nothing that runs by default; 6 unit tests). Plan
  `PREREG.md` (commit ca416ab, before any judged run); `run.py`. After today's path: per color the median feature
  (`contrast.features`) of that color's pixels inside found boxes (final mask, stage 11's paint included); background
  colors from an 8 x 4 grid of cells; a free pixel (under row 50, OTHER, outside found boxes grown 10 %) takes color c
  when c is the nearest reference and nearer than 0.5 x d (d = orange-blue distance); flood guard 3 % of the frame;
  stages 1-10 again; a box is added when it is on no existing box and holds ≥ 20 newly painted pixels. Arms: where the
  paint may go (`all`, `near` found boxes, pieces touching the frame `edge`), selfcal's widened hs ranges (`H_all`),
  `match` leave one place out.
- **Data:** 261 ordinary train frames, 219 placements, 10 places; margins of 2026-12-01. No test frame opened.
- **Results** (`results/2026-12-02_stage12/summary.md`; today 168.08 placements, 362 per frame, boxes not on their
  barrel 3.02, none on empty frames):

  | arm | verdict | found of 219 | gained / lost (per frame) | boxes not on their barrel | boxes on empty frames | gate | stage 12 ms/frame |
  |---|---|---|---|---|---|---|---|
  | `F_all` (main) | PASS (+6.11) | 174.19 | 10 / 0 | 3.02 → 6.08 | 0 | **FAIL** (BATHROOM boxes +1.8) | 99 |
  | `F_near` | NO CLEAR DIFFERENCE (+1.36) | 169.44 | 3 / 0 | → 4.13 | 0 | PASS* | 91 |
  | `F_edge` | NO CLEAR DIFFERENCE (+1.75) | 169.83 | 4 / 0 | → 3.22 | 0 | PASS* | 88 |
  | `H_all` (selfcal ranges) | NO CLEAR DIFFERENCE (+3.33) | 171.41 | 6 / 0 | → 5.27 | 0 | PASS* | 32 |
  | `F_all_lopo` | NO CLEAR DIFFERENCE (+5.11) | 173.19 | 9 / 0 | → 6.08 | 0 | — | 99 |
  | `F_all_m035` / `_m065` (sensitivity) | NCD +5.11 / PASS +7.11 | 173.19 / 175.19 | 9 / 11, 0 lost | 5.53 / 6.08 | 0 | — | 57 / 127 |

  \* gate run after the judged run, not pre-registered (`gate_extra.py`), because the best arm failed it.
  Today's path took 81 ms/frame in the same run (the laptop was loaded by three other runs: ratios only).

  - **Best arm by the PREREG rule: `F_all`. It passes the judge but fails never-regress** (BATHROOM: 4 small orange
    boxes on the dark wall above the floor in `lampmid3_bathtile_edge_01`, one each in two `touch_01` frames, one on a
    jar). By the PREREG it is not a candidate for adoption as it is.
  - LOPO picked `match` 0.65 for 9 of 10 places, 0.35 when the black table was held out (it costs the black table 2):
    +5.11, inside the noise.
  - **Where the gains are:** black table +5.0 of 26 (5 barrels the fixed colors lost under the window light, vouched for by
    the barrels found next to them), bathroom +0.75 (the blue barrel cut by the left edge, all three lamps), ottoman
    +0.25 (a near orange barrel under the warm lamp), wood desk +0.11. Miss groups of the 10 gained: group 3 (contrast
    too weak) 5, group 4 (contrast refused or blocked) 3, group 1 (lost blue stripe) 2. **Group 5 (held, close-ups,
    hidden): none.** Group 2 (too dark) none, as expected.
- **What the pictures show** (`sheets/F_all/`, all 14 frames looked at): the 10 gained boxes sit on their barrels
  (black table far row, the two touching orange ones, the frame-cut blue at the left on the black table and the
  bathroom floor, the ottoman close one). The 10 wrong boxes: 6 small orange boxes on the dark brown wall / skirting
  under the bathroom lamp (wall pixels match the frame's orange once the light is that warm), two orange boxes on
  orange jar labels (glass table, bathroom), a 284 x 117 orange "close-up" box on the pale-wood table under dim light, and a
  blue box on the top of an orange barrel behind another (wood desk, wrong color). Each wrong box is the kind EVAL
  says is worse than a miss.
- **Takeaway:** the frame's own colors find real barrels the fixed colors and contrast both miss (mostly the black
  table under window glare), but painting anywhere lets the warm wall, jars and the table take the color; one wrong
  box per right one. Restricting where the paint goes keeps it clean but leaves too little: `F_edge` 4 right, 1 wrong
  (the jar). Stage 12 does NOT reach the close-up / held / hidden group it was meant for: those barrels have no
  stripe or are under a hand, and their body color alone is not enough for stages 1-10 (stage 4 needs the stripe
  below the frame, which those frames do not have).
- **Next (not done; a second round would need its own PREREG addendum):** (1) paint only within a band of rows the
  geometry allows for a barrel on the table (the wall boxes are above the far table edge); (2) require an added box's
  pixels to also pass stage 11's extent check (top and bottom not the body color) — the jar and table boxes fail it;
  (3) `F_all` restricted that way, judged and gated again. Not proposed for adoption; nothing in the default changed.

### Round 2 (2026-12-02): guards against round 1's wrong boxes (PREREG addendum, committed before the run; designed after seeing round 1's wrong boxes, so optimistic)

`run2.py`, `results/2026-12-02_stage12/round2/`. G1 = an added box passes stage 11's extent check (with the frame's
reference color) and its width agrees with its bottom row (0.7-1.3; bottom-cut boxes refused). G2 = paint only rows
≥ 90 (top of a 16 px barrel) and the box needs ≥ 10 px of the other color in its middle rows. G3 = both colors
referenced from ≥ 150 px each. Today: 168.08, boxes off 3.02.

| arm | verdict | found of 219 | gained / lost (per frame) | boxes off a barrel | empty-frame boxes | gate | stage 12 ms/frame |
|---|---|---|---|---|---|---|---|
| `F_all` (round 1 again, reproduced) | PASS +6.11 | 174.19 | 10 / 0 | 6.08 | 0 | FAIL (round 1) | 103 |
| **`F_G1`** (best by the rule) | **PASS +6.00** | **174.08** | 9 / 0 | **4.22** | 0 | **PASS** (GLASS, BATHROOM lower inside the margin) | 104 |
| `F_G2` | no clear difference +5.69 | 173.77 | 13 / 0 (2 box off) | 5.05 | 0 | — | 97 |
| `F_G3` | PASS +6.11 | 174.19 | 10 / 0 | 5.83 | 0 | — | 98 |
| `F_G123` | no clear difference +5.58 | 173.66 | 12 / 0 (2 box off) | 3.69 | 0 | — | 94 |

Today's path: 86 ms/frame in the same run (the laptop was loaded).

- **Answer by the plan: `F_G1`: PASS and the gate passes.** It refused 6 round-1 boxes (extent_bottom 4, extent_top 1,
  bottom_cut 1: the pale-wood box, the wrong-color box and wall boxes) and lost one right box (wood desk
  `lampcool6_wood_clutter_01`, −0.11 against `F_all`).
- **Pictures, F_G1** (all 15 added boxes looked at): 9 right (the blue cut at the left edge of the bathroom floor
  under 3 lamps, the near orange on the ottoman, 3 on the black-table far row, the cut blue and the touching orange
  on the black table). **5 still wrong:** 2 small orange boxes on the dark bathroom wall (`lampmid3_bathtile_edge_01`),
  1 on the wall in `lampmid6_bathtile_touch_01`, 2 on orange jar labels (bathroom, glass). The wall boxes pass G1
  because just above and below them the wall reads differently from the barrel's orange reference.
- **F_G123** has fewer wrong boxes (4: one wall, one jar, a blue box on an orange barrel's top, a tiny orange box on
  the wood) and finds frame-cut wood-desk close-ups G1 alone does not (G2's row floor changes the background
  colors), but it is inside the noise.
- G3 skipped 16 frames and removed one wall box against `F_all`. Gained by miss group (F_G1): group 3: 5, group 4: 3,
  group 1: 1. **Group 5 (held, close-ups, hidden) still none.**
- **Takeaway:** with G1, stage 12 is +6.0 placements (mostly the black table +5.0), PASS, and passes never-regress,
  but **one box in three that it adds is still wrong** (wall, jar labels), at about +100 ms a frame on a loaded
  laptop. A box in the wrong place is worse than a miss: not proposed for adoption without Tanush seeing the 5 wrong
  boxes. G1 + G2 together (not pre-registered) would be a round 3 with its own addendum.
