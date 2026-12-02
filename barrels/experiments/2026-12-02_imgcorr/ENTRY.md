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
  table +1.0. **Hurts:** the bathroom −0.25 (inside the margin). Of the 15 lost barrels 9 are "found → box off"
  (the box moves, mostly lamp-lit wood desk and bathroom) and 6 "found → missed" (corrected in round 2; round 1
  said 10 and 5). Why, picture by picture: round 2, part 3.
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

## Round 2 (addendum to PREREG, committed 85579bd before running)

### 1–2. Photo-noise robustness (`noise.py`; `results/.../noise.md`)

The photo re-shot as for the margins (gain 0.97–1.03, Gaussian sigma 2, seeds 1–6); today and the arm on the same
noisy picture. Δ = found(arm) − found(today), placements of 219.

| seed | today | D-W Δ (verdict) | D-K Δ (verdict) | A2-K Δ (verdict) |
|---|---|---|---|---|
| 1 | 172.8 | +6.00 (PASS) | +5.39 (no clear) | +5.17 (no clear) |
| 2 | 171.8 | +1.59 (**FAIL**: black table −2.0) | +1.73 (no clear) | +1.62 (no clear) |
| 3 | 172.4 | +2.87 (no clear) | +1.87 (PASS, boxes down) | +0.68 (PASS, boxes down) |
| 4 | 172.3 | +5.69 (no clear) | +4.58 (no clear) | +4.11 (no clear) |
| 5 | 168.2 | +6.14 (PASS) | +4.78 (no clear) | +4.39 (no clear) |
| 6 | 173.4 | +3.28 (no clear) | +4.03 (PASS, boxes down) | +3.42 (PASS, boxes down) |
| **min / mean / max** | | +1.59 / **+4.26** / +6.14 | +1.73 / +3.73 / +5.39 | +0.68 / +3.23 / +5.17 |
| Δ > 0 | | 6 of 6 | 6 of 6 | 6 of 6 |
| PASS and Δ > +5.70 | | 2 of 6 | 0 of 6 | 0 of 6 |

No arm puts a box on a clean empty frame under any seed. D-W's boxes not on a barrel stay near today's (within ±0.9);
D-K's and A2-K's are lower on 5 of 6 seeds. The black table, D-W's biggest single gain (+3 on the clean photos), moves
+2, −2, 0, +3, +1, 0 across the seeds: it is the fragile part.

**Read-out.** The gain is real in sign (above 0 on every seed, mean +4.3) but its size sits inside the noise margin:
+7.4 on the clean photos was the lucky end. By the rule written before running (D-K is the better pick only if D-W is
not above 0 on every seed, or passes on fewer seeds than D-K), **D-W stays the pick**. Plainly, though: D-W fails on
one seed (the black table) and D-K never fails, finds 0.5 less on average, and leaves fewer stray boxes. If the choice
is for safety rather than the top number, D-K is the steadier one.

### 3. Against the vendor, and Dave's frames (`vendor_check.py`; `vendor_*.txt`, `places_*.txt`)

Train frames with a vendor file: 124 frames, 108 placements at 6 measured places.

| place (placements) | today | D-W | vendor |
|---|---|---|---|
| ABP gray (16) | 15.0 | 16.0 | 16.0 |
| bathroom (15) | 13.5 | 13.2 | 7.0 |
| glass (15) | 14.8 | 15.0 | 12.0 |
| ottoman (15) | 8.0 | 9.8 | 11.8 |
| pale wood (15) | 13.0 | 13.0 | 12.0 |
| ABP white (32) | 27.0 | 27.0 | 24.0 |
| **measured, all (108)** | **91.3** | **94.0** | **82.8** |
| boxes not on a barrel (wrong / 2nd / none) | 1 / 1 / 5 | 1 / 1 / 5 | 0 / 0 / 7 |
| boxes on empty frames (glass, with clutter) | 0 | 2 | 7 |

Per frame: today 215, D-W 223, vendor 187 of 258. The ottoman still trails the vendor (9.8 against 11.8; mid-3 lamp
4 against 10). Dave's office frames (indicative, 34 barrels per frame, his boxes group touching barrels): today 23
strict, 13 not strict; D-W 22 and 12.

### 4. The 15 barrels D-W loses (`losses.py`; `losses.txt`, pictures in `losses/`, not committed)

Looked at one by one (today's box, D-W's box, the hand box, the paint before and after):

- **9 box moved off (#01, 02, 06, 07, 09, 10, 12, 13, 14):** blue barrels under the lamp (wood desk cool 3 and mid
  3, bathroom mid 3) whose body today is not painted at all. Today stage 11 finds them by contrast and draws the box
  its row predicts. Corrected, half the body now paints blue, so stages 1–10 box the barrel from that partial paint:
  the bottom ends 5–15 px high or the box is narrow, failing the strict rule; and stage 11 does not redraw a barrel
  that already has a box. The warm-bathroom and warm-ottoman orange ones (#12–14) move by 3–6 px, at the edge of the
  rule.
- **3 missed in an orange-behind-blue pair (#03, 05, 11; also #09/#10 above):** the lamp-lit wood desk "occl" scenes,
  an orange barrel standing behind a nearer blue one. Corrected, the front barrel's body paints solid blue and the two
  are read as one: D-W draws one box where there are two barrels (a blue box taking the pair, or an orange box on the
  blue barrel).
- **2 close-ups cut by the frame bottom (#08 ottoman mid 3, #15 black table held):** orange barrels with their stripe
  below the frame or barely in it; the paint looks about the same before and after, but today's box (stage 4 or
  contrast) is not drawn on the corrected picture. Not traced further.
- **1 cool-ottoman clutter (#04):** a blue barrel beside a nearer orange one; the paint hardly changes, and the blue
  box is gone. Not traced further.

So the losses come from partial paint on blue bodies (box geometry) and from touching or overlapping pairs, not from
color flooding.

## Takeaway

**After round 2:** the gain of exposure-then-half-gray-world is real in sign but about +4 on average, inside the
noise margin (+5.7). It passes on 2 of 6 re-shot photos and fails on one (the black table). It beats the vendor by
more on the measured places (94.0 against 82.8; today 91.3) but still trails it at the ottoman. D-K is the steadier
variant. Neither is ready to adopt on these numbers alone.

Round 1: Image correction helps now, after contrast, but modestly: the best arm, an exposure gain then half-strength gray world
on the whole pipeline, passes the judge (+7.4 of 219) and the gate, with no box on an empty frame, for about 19 ms per
frame. Full-strength white balance and CLAHE fail, as the physics said. The darkest frames (lamp brightness 1) are not
fixed by any correction: lifting them shows a person the barrels but not their colors. Next, if Tanush wants it: the
cheaper gray-world estimate (subsampled), and mode K as the cautious choice (fewer stray boxes); adoption needs a
walkthrough and Tanush's "understood".
