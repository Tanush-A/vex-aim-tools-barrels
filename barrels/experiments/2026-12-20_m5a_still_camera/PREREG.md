# PREREG: M5a, a gentler still camera (2026-12-20)

Branch `wip/exp-m5a-still-camera` (from `wip/versions`). Written after the measuring of step 1 and before any judged
run (`check.py`). Train frames only. No test frame opened; `results/2026-12-20_test_look/` not read. No new data, no
learned part. Brightness 1 is in no number that picked a rule (the census leaves it out).

## What was known when this was written

**The item as given:** under the camera-matched noise No-correction fails noise copy 4: found at the home white table
28 to 26. Two half-hidden back barrels, `window_light_occl_01` barrel 1 and `window_light_occl_02` barrel 1. The
suspected cause: the median of three drops thin paint that only one copy has.

**What the replay of that copy shows** (`two_barrels.py`; paint of the barrel's color inside its label box padded 8 px):

| | newest copy alone | still camera | the still camera drops | the still camera adds |
|---|---|---|---|---|
| `occl_01` barrel 1 (blue, behind the orange barrel) | 784 px | 861 px | 10 px (9 painted in one copy only; 3 thin, 7 solid) | 87 px (52 kept only by the memory, 35 by the median picture; 60 of them above the barrel's top, on the blue-gray wall) |
| `occl_02` barrel 1 (orange, behind the blue barrel) | 651 px | 659 px | 2 px at the right edge (one painted in one copy, one in two) | 10 px (one above the top row) |

- **`occl_01`: the barrel is lost to paint the still camera ADDS, not to paint it drops.** One old copy painted a clump
  of wall pixels above the barrel's top. The sticky pixels (the memory) keep it, because the wall's color stays within
  2 noise units of the blue limit. The clump touches the barrel, so the barrel's top reads 6 rows higher (row 108, not
  114) and 4 px wider (47, not 43). A barrel with its top at row 108 would be 37.7 px wide. 47 is over the limit of 1.2
  times that. Stage 6 (the top showing above a nearer barrel) refuses it: "not barrel-wide for its row".
- **`occl_02`: two edge pixels dropped and one added.** The top is 40 px wide in the newest copy and 39 in the still
  camera's mask; its top row moves from 117 to 116. With these the bottom reading switches from the predicted bottom
  (row 161) to a seen end at row 152, the end of the small piece of the same barrel left of the front barrel. The box
  is 9 px shorter and fails the bottom-edge rule. A change of one pixel decides it.

So the suspected cause holds for two pixels of the second barrel only. The larger effect is the reverse one.

**The census of the paint** (`census.py`, `results/2026-12-20_m5a_still_camera/census.md`; 231 train frames, brightness
1 out, the fixed colors; pixels per frame). Camera-matched noise:

- One noise copy. Newest copy alone 12057 painted; still camera 13199. It drops 949 px the newest copy has (thin on a
  barrel 99, thin off a barrel 495, solid on a barrel 114, solid off 242) and adds 2092 (556 on a barrel, 1536 off).
- Against the clean photo's paint: false paint 1366 (newest copy alone) to 1761 (still camera); missing paint 1246 to
  498. The median removes false paint (974 with no memory); the memory brings it back and more.
- A long still scene (the flicker run's 11 frames): paint that changes from one frame to the next, 3585 px with no
  still camera, 589 with it. That fall of 84 % is what the still camera is for.

What each rule would do (the same census; "given back" = the share of that fall the rule brings back):

| rule | given back, camera-matched / judge's noise | false paint off a barrel (today 1347) | paint on a barrel dropped against the newest copy (today 212) |
|---|---|---|---|
| median only, no memory | +36 % / +39 % | 738 | 280 |
| memory only where it touches confirmed paint | +7 % / +5 % | 1177 | 215 |
| newest copy's paint where it touches (the brief's first idea) | +7 % / +4 % | 1628 | 67 |
| memory where it touches + newest where it touches | +17 % / +12 % (home white +23 %) | 1458 | 70 |
| newest copy's thin paint (the brief's second idea) | +9 % / +8 % | 1644 | 133 |
| all of the newest copy's paint | +12 % / +8 % | 1769 | 32 |
| vote of the three copies + memory (the brief's third idea) | −5 % / −2 % | 1235 | 231 |
| vote with 1 px tolerance + memory (the brief's fourth idea) | +8 % / +6 % | 1975 | 48 |
| **vote + memory only where it touches** | **+1 % / +1 %** | **999** | 232 |

**Boxes, looked at before this plan** (`looks.py`; never the full check):

- Noise copy 4 at the home white table, the target (16 frames; found per frame): still camera today 26, newest copy
  alone 28, memory where it touches 27 (`occl_01` back), vote 27 (`occl_02` back), memory where it touches + newest
  where it touches 28, vote + memory where it touches 28. Newest where it touches alone: 27, and it loses another barrel.
- Fresh noise copies 11, 12, 13, not the check's (camera-matched, all 261 train frames; found per frame summed / boxes
  not the one box on their barrel): today 1226 / 77; newest copy alone 1205 / 78; median only 1218 / 67; memory where it
  touches 1226 / 79; memory + newest where they touch 1224 / 87; vote 1223 / 66; vote + memory where it touches
  1221 / 64. At the home white table on these copies the still camera finds 28, 28, 28 and the newest copy alone 27,
  26, 27.
- Home white, fresh copies 14 to 19 (16 frames): today 167 of 168, newest alone 166, memory + newest where they touch
  166, vote + memory where it touches 167.

Reading: at box level no rule finds more or fewer barrels than today's still camera by more than what another noise
draw does (the newest copy alone differs from it on 69 barrels of those three copies). The failing copy is one draw
where two one-pixel decisions fall the wrong way at one place with a margin of one barrel. What the rules differ in is
measured in the paint: flicker given back, false paint, and boxes on no barrel.

## The rule (one, with a fallback)

Spec key **`still_gentle`**, next to `avg` and `x_mask`, default off (`experiments/2026-12-20_m5a_still_camera/gentle.py`).
It acts only when the three copies are there. One photo, and the first two frames after a stop, are read as today.

**Lead: `{"base": "vote", "memory": "touch"}`.**

1. *The vote.* A pixel is painted when two of the three copies paint it, each copy read on its own by today's test.
   Today the three copies are first mixed into one picture, channel by channel, and that picture is tested; a pixel
   mixed from three copies can fail a test that two of the copies pass.
2. *The memory only where it touches.* A pixel that only the memory keeps (it was painted on the frame before and the
   median picture's reading is within 2 noise units of the limit, as today) stays only where it touches (8 neighbours) a
   pixel the vote paints. Today the memory keeps every such pixel, so a clump one old copy painted stays.

No new number: "touches" is the 3 x 3 neighbourhood, 2 noise units is the sticky pixels' own.

**Fallback: `{"memory": "touch"}`** (part 2 alone, on the median picture as today). The smallest change that removes
the measured cause of `occl_01`.

**Not judged, and why.** The brief's first idea in its literal form (newest copy's paint where it touches, with the
memory rule) recovers both barrels too, but gives back 17 % of the paint flicker (23 % at the home white table, at the
edge of the stop line), raises false paint, and on the fresh copies raises boxes on no barrel from 77 to 87.
No-correction's stray boxes that come and go stand 4 under the flicker clause's limit (43, limit 47). The newest
copy's thin paint and the vote with tolerance add the most false paint.

## Versions (registered by name before their first judged run)

- `No-correction+gentler-still-camera` = No-correction + the lead rule.
- `With-correction+gentler-still-camera` = With-correction + the lead rule.
- `No-correction+still-camera-touching-memory` = No-correction + the fallback rule.

## Checks before any full run (stop conditions)

- **S1, already applied:** a rule that gives back more than a quarter of the paint flicker the still camera removes
  is not judged. No registered rule does (+1 %, +7 %).
- **S2:** `check.py NAME --clean --base BASE` for each registered version: 0 gained, 0 lost, found unchanged, and the
  same boxes on every train frame (`boxes.json` equal). If not, stop and fix or report.
- **S3:** `python -m pytest` passes; `Current` is `pipeline.detect_frame` and finds 168.08.

## The judged runs (three full checks at most)

1. `No-correction+gentler-still-camera`, camera-matched noise.
2. If run 1 passes: the same version under the judge's noise. If run 1 fails: `No-correction+still-camera-touching-memory`
   under the camera-matched noise.
3. If runs 1 and 2 pass: `With-correction+gentler-still-camera` under the camera-matched noise. If run 1 failed and run 2
   (the fallback) passed: the fallback under the judge's noise. If both failed: no third run; the tables are the result.

## Pass rule (a version against its stored base, the same noise copies; `results/2026-12-13_c2/`)

Under the camera-matched noise a version passes when all of these hold:

- **P1, the target.** No-correction based: noise copy 4 is no longer FAIL (home white 27 or 28 of 28). With-correction
  based: its failing copy 4 has another cause (stage 12 boxes on one glass frame, M5's other half); it is not a
  target here and does not block (the base fails it too).
- **P2.** No noise copy FAILs that the base passes.
- **P3.** The count gate is PASS and no clean empty frame gets a box in any run.
- **P4, flicker.** The flicker clause is PASS. And the version gives back no more than a quarter of what the still
  camera removes at box level. The stored measure of that (C1 without it, C1s with it, camera-matched noise):
  flickering barrels 81 to 53, edge moves 148 to 75, steady 345 to 369. So against its base: flickering barrels up by at
  most 7, edge moves up by at most 18, steady barrels down by at most 6. For `No-correction+…` that is flickering at
  most 60 (base 53 of 428), edge moves at most 91 (base 73 of 438), steady at least 369 (base 375); strays that come
  and go at most 47 (the clause's own limit; base 43). For `With-correction+…`: flickering at most 69 (base 62),
  edge moves at most 131 (base 113), steady at least 376 (base 382), strays at most 47 (base 45).
  Shown on/off and shown jumps are reported; the flicker clause decides them.

Under the judge's noise (base: 6 of 6 copies PASS, steady 401, flickering 22 of 423, strays 22): no noise copy FAILs,
the count gate and the flicker clause are PASS, and flickering barrels rise by at most 4 (a quarter of the 17 the still
camera removed on R1 under this noise, 45 to 28).

A version that passes meets the coordinator's entry rule for a noise piece (clean photos unchanged; the targeted
failure gone or smaller; no failing copy the base does not also fail).

## What is reported whatever happens

The table of every judged run beside its base: noise copies PASS and which fail, count gate, flicker clause, steady
barrels, flickering share, edge moves, stray boxes that come and go, shown on/off, shown jumps. The measuring tables.
Which runs were not made.

## Cautions written down now

- The target is two barrels on one noise copy at one place. A rule that passes shows that this draw no longer fails;
  it does not show that no draw fails. On fresh copies each version, the base included, flips a barrel at the home
  white table about once in six copies.
- Both lead rules were seen to recover both barrels on copy 4 before this was written. That part is not blind.
- The census read the paint of noise copies 1, 2, 3 (no boxes). Boxes were looked at on copies 11 to 19 and on copy 4
  at the home white table only.
- The dim part of the camera-matched noise rests on 13 recorded frames at two places.
