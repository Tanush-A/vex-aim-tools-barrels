# ENTRY — correct the picture before the pipeline (2026-12-02)

Branch `wip/exp-imgcorr` (from `barrels` e3c0674). Plan: `PREREG.md` (committed d137a63 before any judged run).
Code: `corr.py` (the corrections), `sheets.py` (the look), `run.py` (judge all arms), `gate_check.py` (the gate),
`timing.py`. Outputs: `results/2026-12-02_imgcorr/` (`summary.json`, `run.log`, `judge_<arm>_<mode>/`,
`gate_*.txt`, `timing_single.json`; `sheets/*.png` not committed, 10 MB: `python barrels/experiments/2026-12-02_imgcorr/sheets.py`). Train frames only (261 ordinary, 219 placements at 10 places);
no test frame was opened. Baseline = today's default, 168.1 of 219. Experiment only: nothing adopted.

**Modes.** W = the whole pipeline sees the corrected picture (color step and contrast). K = the color step (and
stages 1–10) read the corrected picture; stage 11 contrast reads the original.

## Results (judge, stored margins: found better above +5.70, worse below −4.75; boxes worse above +6.17)

| arm | verdict | found of 219 | Δ | barrels gained / lost (frames) | boxes not on a barrel (3.0 today) | clean-empty boxes | clutter-empty (0.0) | correction ms |
|---|---|---|---|---|---|---|---|---|
| A1 gray world, W | **FAIL** (wood desk, bathroom) | 165.5 | −2.6 | 36 / 56 (34 / 37) | 4.8 | 0 | 2.0 | 13.6 |
| A1 gray world, K | no clear | 170.9 | +2.8 | 37 / 16 (36 / 16) | 5.1 | 0 | 2.0 | 13.6 |
| A2 gray world ½, W | no clear | 173.2 | +5.1 | 31 / 15 (30 / 12) | 2.4 | 0 | 1.2 | 13.6 |
| A2 gray world ½, K | **PASS** (boxes down) | 173.4 | +5.3 | 30 / 14 (29 / 12) | 1.4 | 0 | 0.2 | 13.6 |
| B white patch 99, W | no clear | 171.3 | +3.2 | 31 / 20 (30 / 17) | 4.0 | 0 | 0.2 | 14.2 |
| B white patch 99, K | no clear | 170.7 | +2.6 | 28 / 17 (27 / 15) | 4.0 | 0 | 0.2 | 14.2 |
| C exposure gain, W | no clear | 169.2 | +1.1 | 9 / 4 (7 / 4) | 3.8 | 0 | 0.0 | 4.9 |
| C exposure gain, K | no clear | 167.7 | −0.4 | 1 / 3 (1 / 3) | 3.0 | 0 | 0.0 | 4.9 |
| **D exposure + gray world ½, W** | **PASS** | **175.4** | **+7.4** | 41 / 15 (38 / 13) | 3.6 | 0 | 1.2 | 19.4 |
| D exposure + gray world ½, K | **PASS** | 174.0 | +5.9 | 33 / 14 (32 / 12) | 1.6 | 0 | 0.2 | 19.4 |
| E CLAHE on L, W | **FAIL** (found, 3 places, empty) | 159.5 | −8.6 | 15 / 69 (13 / 38) | 8.7 | 0 | 4.2 | 1.7 |
| E CLAHE on L, K | no clear | 169.0 | +0.9 | 14 / 9 (13 / 9) | 4.6 | 0 | 0.0 | 1.7 |
| F1 tone lift, W | no clear | 172.1 | +4.0 | 15 / 7 (14 / 6) | 6.3 | 0 | 2.6 | 6.7 |
| F1 tone lift, K | no clear | 169.8 | +1.8 | 5 / 4 (5 / 4) | 4.0 | 0 | 1.2 | 6.7 |
| F2 tone lift + gray world ½, W | **FAIL** (cluttered empty 4.8 > 3.6) | 172.1 | +4.0 | 41 / 23 (39 / 20) | 8.6 | 0 | 4.8 | 21.6 |
| F2 tone lift + gray world ½, K | no clear | 170.0 | +1.9 | 32 / 20 (31 / 17) | 4.0 | 0 | 1.4 | 21.6 |

No arm put a box on a clean empty frame. Correction time: one process, mean over the 261 frames, the correction alone;
today's whole pipeline is 77 ms mean on the same run.

**Place by place (Δ found, placements):**

| arm | home | campus | ABP gray | wood desk | bathroom | glass | ottoman | pale wood | ABP white | black |
|---|---|---|---|---|---|---|---|---|---|---|
| A2, K | 0 | 0 | +1.0 | +1.3 | −0.25 | +0.2 | 0 | 0 | 0 | +3.0 |
| D, W | 0 | 0 | +1.0 | +1.7 | −0.25 | +0.2 | +1.75 | 0 | 0 | +3.0 |
| D, K | 0 | 0 | +1.0 | +1.4 | −0.25 | +0.2 | +0.5 | 0 | 0 | +3.0 |
| C, W | 0 | 0 | 0 | +0.1 | 0 | 0 | +1.0 | 0 | 0 | 0 |
| F1, W | 0 | 0 | 0 | +0.2 | 0 | 0 | +0.75 | +2.0 | 0 | +1.0 |

## The best arm: D, exposure gain then half gray world, mode W

Chosen by the pre-registered order (largest Δ found among PASS arms).

- **Judge: PASS.** 168.1 → 175.4 of 219 placements (+7.4, margin +5.7); per frame 362 → 388 of 537; 41 barrels
  gained in 38 frames, 15 lost in 13; boxes not on their barrel 3.0 → 3.6 (on nothing 6 → 8, wrong color 6 → 10 per
  frame); clean empty frames 0 → 0; empty frames with clutter 0.0 → 1.2 (margin 3.6).
- **Gate (`gate_check.py`, `report.py --gate` with `pipeline.detect_frame` patched in-process): PASS.** No protected set
  worse than its margin, no clean empty frame gained a box. Lower inside the margin: GLASS (boxes 0.6 → 1.8, margin 2),
  BATHROOM (found 13.5 → 13.25), WOODDESK (boxes 0.7 → 1.3), boxes on cluttered empty frames. D in mode K and A2 in
  mode K also pass the gate (information).
- **Helps:** the black table +3.0 of 26 (5 → 8), the ottoman +1.75 of 15, the wood desk +1.7 of 21, the ABP gray
  table +1.0. **Hurts:** the bathroom −0.25 (inside the margin). Of the 15 lost barrels 10 are "found → box off"
  (the box moves, mostly lamp-lit wood desk and warm bathroom) and 5 "found → missed" (lampcool3/6 wood, cool ottoman
  clutter, mid-3 ottoman close-up, black table held).
- **Cost:** 19.4 ms per frame on the laptop (exposure 4.9 + gray world on the full frame ~14; the gray-world mean is
  plain numpy on every pixel and could be read from a subsample). About +25 % on today's 77 ms.
- **Caveat.** +7.4 is above the found margin (+5.7) by 1.7 placements; re-shooting a photo moved found by up to +5.7.
  D in mode K is the steadier variant: +5.9 with fewer stray boxes (1.6, below today's 3.0).

## What the pictures showed (sheets, looked at before judging; no arm dropped)

`results/2026-12-02_imgcorr/sheets/`: black, wood_b1, wood_b3, ottoman, bathroom_home.

- **Full gray world (A1) and white patch (B) flood blue** on warm, dark scenes: the ottoman under the warm lamp
  (39 % and 28 % of the frame painted blue), the wood desk's empty frames under warm light (7–9 %), the brightness-1
  empty frame (6 %), the warm bathroom's clutter frame (6–7 %). That is the 2026-11-27 failure again. Not dropped,
  because judging was cheap and the numbers say the same (A1 W fails; B is noisy on boxes).
- **Half gray world** paints the warm bathroom's blue barrel's body blue again (today only its orange stripe is
  painted), restores the blue bodies at the mid-3 wood desk, and cuts the pale-wood table's orange speckle from
  5.7 % to 1.2 % of the frame.
- **Exposure gain** makes the brightness-1 desk frames look normal to a person but adds almost no paint: the dark
  barrels' colors are too unsaturated and noisy once lifted. The 42 too-dark misses are mostly still missed (2 gained
  at brightness 1). Its value is as a first step for gray world, which cannot read a frame with fewer than 200 pixels
  above 40 (the ottoman mid-3 frames): that is why D finds +1.75 at the ottoman and A2 alone −0.25.
- **CLAHE on L** shifts color in dark frames (an orange barrel turns pinkish under the lamp) and raises the table's
  texture; in mode W it breaks contrast's stripe signal (−6 at the ottoman, 69 barrels lost).
- **Tone lift** lifts dark ottoman fabric into readable range; in mode W it lets contrast find more (+4.0) but brings
  boxes on dark clutter (6.3).
- The black table changes little on the two sheet frames; its +2 to +3 (every arm with half gray world) was not traced
  barrel by barrel here (`judge_D_exposure_halfgray_W/changes.csv` lists them).

## Takeaway

Image correction helps now, after contrast, but modestly: the best arm, an exposure gain then half-strength gray world
on the whole pipeline, passes the judge (+7.4 of 219) and the gate, with no box on an empty frame, for about 19 ms per
frame. Full-strength white balance and CLAHE fail, as the physics said. The darkest frames (lamp brightness 1) are not
fixed by any correction: lifting them shows a person the barrels but not their colors. Next, if Tanush wants it: the
cheaper gray-world estimate (subsampled), and mode K as the cautious choice (fewer stray boxes); adoption needs a
walkthrough and Tanush's "understood".
