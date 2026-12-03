# ENTRY — flicker, part (b) (2026-12-03)

Branch `wip/exp-flicker` (from `barrels` 63ddc62, which holds the diagnosis and `PROPOSALS.md`, written before any fix).
Train frames only (261, 11 runs each: clean + photo-noise seeds 1..10) and the six tm rec sequences. No test frame.
Tests: 1002 pass.

## What flips a barrel (diagnosis, `results/2026-12-03_flicker/summary.md`)

60 of 537 true barrels (per frame) flicker under photo noise. 36 of them are "the box moves": the top and bottom
switch between the seen edge and the predicted edge at the edge tolerance (15 % of the height; `read_edges`), and the
sides switch between the side rules (body_span / hidden_side / whole_stripe) at `stripe_full`. The rest: the color
step loses a color and stage 11 does not catch it at its own threshold (strength 1.14 against 1.15; the blue barrel's
orange stripe 0.58 to 0.79 against `orange_min` 0.8, all 7 gaps of the black-table recording). Blinking stray boxes:
close-ups on the pale wood grain (B10), caps from stage 11.

## The arms (`arms.py`; flicker: `metric.py`; pass rule: `judge_arms.py`; gate: `gate_check.py`)

| arm | what | judge (clean) | found | noise Δ min / mean | flickering barrels | flips | edge jitter >10 % | shown jumps (noise) | rec gaps | rec shown on/off | gate |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base | today | — | 168.08 | — | 60 | 151 | 26.5 % | 89 | 12 | 38 | — |
| F1a | edges: half seen, half predicted, tapering to predicted at the tolerance | NO CLEAR (+2.26, 11 gained, 2 lost; stray 3.02 → 2.66) | 170.33 | +0.14 / +1.73 | 39 | 104 | 17.2 % | 59 | 12 | 38 | PASS |
| F1b | the same, three quarters seen | NO CLEAR (+3.26, 11 / 1; stray 2.77) | 171.33 | +0.14 / +2.08 | 39 | 105 | 17.7 % | 56 | 12 | 38 | PASS |
| F2 | live hysteresis: inside a shown box stage 11 needs strength 0.9, orange part 0.5 | same as today on stills | 168.08 | — | 61 | 149 | 27.0 % | 90 | **5** | **30** | (stills unchanged) |
| **F1b2** | **F1b + F2 (the pick)** | as F1b | 171.33 | as F1b | 39 | 97 | 18.2 % | 56 | **5** | **30** | PASS |
| T5 | F12 + tracker median of 5 | — | — | — | 39 | 98 | — | 32 | 5 | 30 | rejected: lag |

- **F1** makes a box move smoothly when its seen edge moves, instead of jumping 7–10 px at the tolerance. It also
  places edges better (`edges.py`: seen edge 2.1–2.5 % of the height off at the median, predicted 3.6–3.7 %).
- **F2** is live only: a still photo has no shown box, so every still-photo number is today's by construction. On
  the black-table recording (Tanush's flicker scene): gaps 7 → 0, shown on/off 9 → 1. Stray boxes in the 11-run
  sequences: 16.7 → 17.0 per run summed over frames (+0.3).
- **Rejected:** F3, a close-up fill check (B10): true hand-held lids fill their box 0.23–0.38, the wood grain
  0.25–0.33, no number separates them. F4, side rules (hidden side before body span): shown jumps 89 → 87, code
  removed. T5, a median of 5 in the tracker: jumps 59 → 32 but on the pan recording the shown box lags the
  barrel by over 10 % of its height in 45 % of frames (13 % with 3).

## Code on the branch

`detector.py`: `DetConfig.edge_mix` (0 = today; F1b = 0.25) and `_mixed` in `read_edges`. `contrast.py`:
`hint_strength_min` 0.9, `hint_orange_min` 0.5, `hints` through `find` / `measure` / `contrast_mask` /
`add_boxes`. `pipeline.detect_frame(..., hints=(), contrast_cfg=None)`. `worldmap_bridge.on_image(..., hints=())`,
`camview` passes the boxes it showed last frame. `edge_mix` stays 0 on the branch until Tanush says "understood".
