## 2026-12-02 — Contrast gaps re-judged under today's eval

**Branch** `wip/exp-contrast-gaps-2` (from `barrels` at 7d804b7; the code of `experiments/2026-11-27_contrast_gaps/`
brought over, two edits that change no answer). Plan: `PREREG.md` (committed before any judged run). Code:
`rejudge.py` (runs the original `run.py`: same families, grids, fold rule), `gate.py` (the gate on a gaps setting).
Results: `results/2026-12-02_contrast_gaps_rejudge/`.

**What changed since 2026-11-27.** The eval: every condition judged (261 train frames, 219 placements, 10 places; was
172 at 8), margins found +5.70 / -4.75, boxes off a barrel +6.17, clean empty frames 0, all 10 places protected by the
gate. Main code: a speed-up only. `check.py`: with every addition off, `gaps.detect` gives today's boxes on all 261
train frames (IDENTICAL). Gate on all-off: PASS, nothing changed.

**The five additions.** E: a window the side of the frame cuts is counted inside the frame. H: the half sandwich at the
frame bottom (close-ups). S: split a fixed-colors box two barrels wide. B: a weaker candidate beside a found barrel at
its stripe row. O: two boxes of different colors on one barrel, drop the added one the stripe supports less.

**Results.** Today: 168.08 of 219 placements, 362 of 537 per frame, boxes not on their barrel 3.02 (once per arrangement).

| arm | round | setting | verdict | found of 219 | per frame of 537 | gained / lost | boxes not on barrel | empty-frame boxes |
|---|---|---|---|---|---|---|---|---|
| E edge | leave one place out | 0.6 in every fold | NO CLEAR DIFFERENCE | 169.16 (+1.08) | 368 | 6 / 0 | 3.02 | 0 |
| H half | leave one place out | off when ottoman held out | NO CLEAR DIFFERENCE | 168.08 | 362 | 0 / 0 | 3.02 | 0 |
| S split | leave one place out | off when ottoman held out | NO CLEAR DIFFERENCE | 168.08 | 362 | 0 / 0 | 3.02 | 0 |
| B beside | leave one place out | 1.0 (0.9 with campus held out) | NO CLEAR DIFFERENCE | 168.08 | 362 | 0 / 0 | 4.02 (campus +1) | 0 |
| O other | leave one place out | 0.4 (0.5 with bathroom held out) | NO CLEAR DIFFERENCE | 168.08 | 362 | 0 / 0 | 2.91 | 0 |
| **ALL** | leave one place out | per family | **NO CLEAR DIFFERENCE** | 169.16 (+1.08) | 368 | 6 / 0 | 3.91 | 0 |
| E edge | in-sample | 0.6 | NO CLEAR DIFFERENCE | 169.16 | 368 | 6 / 0 | 3.02 | 0 |
| H half | in-sample | 1.3 | NO CLEAR DIFFERENCE | 168.83 | 365 | 3 / 0 | 3.02 | 0 |
| S split | in-sample | 1.25 | NO CLEAR DIFFERENCE | 168.33 | 363 | 1 / 0 | 3.02 | 0 |
| B beside | in-sample | 1.0 | NO CLEAR DIFFERENCE | 168.33 | 363 | 1 / 0 | 3.02 | 0 |
| O other | in-sample | 0.4 | NO CLEAR DIFFERENCE | 168.08 | 362 | 0 / 0 | 2.66 | 0 |
| ALL | in-sample | e0.6 h1.3 s1.25 b1 o0.4 | NO CLEAR DIFFERENCE | 170.41 (+2.33) | 373 | 11 / 0 | 2.66 | 0 |

No arm puts a box on a clean empty frame or on a cluttered one, none adds a box on the traps (`*_neg_02`,
`lampwarm6_glass_occl_02`), and no arm loses a barrel that today finds. No hard limit of the PREREG is broken.

**The gate** (`gate.py best`, the in-sample ALL setting, all 10 protected sets, home re-fits passed through): **PASS**.
BATHROOM 13.5 -> 14.2 (three edge barrels), OTTOMAN 8.0 -> 9.2 (three close-ups, two touching barrels), WOODDESK
8.8 -> 9.1 (three frame-cut core barrels); boxes not on their barrel down at the bathroom, the wood desk and Dave's snap
07 (the wrong blue box O was made for). `results/.../gate_ALL.txt`.

**What is new against 2026-11-27.** E now gains held out: the frame-cut barrel is at two places today (bathroom edge,
and the wood-desk core under three lamps, which was not judged then), so each fold sees it at the other place and picks
0.6. The rest is the same structure as before: H, S and B fix barrels only at the ottoman, so the fold that holds the
ottoman out turns them off; B with the campus held out picks 0.9 and draws the same blue box on a purple sign
(`campus_light_clutter_02`, 394 115 437 169) as in the first round. O moves one barrel from "box off" to "missed"
(`lampmid6_wood_occl_04`, the hidden orange barrel, known since 2026-11-27).

**Takeaway.** Under today's eval nothing passes: the largest gain, in-sample ALL, is +2.3 placements against a margin
of +5.70, and held out ALL is +1.1. Every arm is clean (no empty-frame box, no trap box, no barrel lost, the gate
passes). E alone is the one addition now shown held out (+1.08, six barrels at two places, no new box anywhere): the
cleanest candidate if a fix may be adopted without beating the margin. B is the only one that ever drew a false box.

**Next.** A decision for Tanush/Dave: whether a clean fix that is under the margin (E; or ALL with B left out) may be
adopted on its pictures and the gate. Not merged.
