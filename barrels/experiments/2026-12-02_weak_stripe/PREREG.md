# Pre-registration — the weak stripe, painted and re-checked by stages 1-10 (2026-12-02, branch `wip/exp-weak-stripe`)

Written and committed **before** any arm is run on a frame. Fix 2 of `experiments/2026-12-02_miss_causes/PROPOSALS.md`
plus Tanush's simpler version. Train frames only; no test frame is loaded.

## Hypothesis

26 misses (`results/2026-12-02_miss_causes/`) have a stage-11 contrast signal at the barrel with strength 0.6-1.15,
12 of them at the black table under glare. Stage 11 throws them away at `strength_min` 1.15 (set there because a red
jar with a teal label reads 1.09). Tanush: once a weak stripe exists, paint it as today and let the re-run of
stages 1-10 on the painted mask be the second check (it already checks the stripe's height, body above and below,
width). Fix 2 adds a cheaper second reading: the stripe's two edges are where the row predicts them.

## Arms (every number fixed here)

| arm | what changes in stage 11 |
|---|---|
| today (baseline) | nothing: `weak_min = strength_min = 1.15` |
| **A "Tanush"** | candidates with strength in **[0.75, 1.15)** are also found, `measure`d (same checks: unreadable, orange_min 0.8, extent 0.15 d above and below), painted (same paint) and the re-run's boxes added as today (on no existing box) |
| **B "edge check"** | as A, and a weak candidate is kept only if, in the red-against-blue channel, over its counting window (the columns x +- half; rows from the top of its upper body band to the bottom of its lower body band; per row the mean over usable pixels, a row needs half its pixels usable), the strongest row-to-row step **of the sign that enters the stripe** (orange barrel: the channel falls into the bluer stripe; blue barrel: rises into the redder stripe) lies within **max(1 px, 0.25 x predicted stripe height)** of the predicted stripe top, and the strongest step of the other sign as near the predicted stripe bottom |
| C (sensitivity) | A with the floor **0.9** instead of 0.75. Reported; not picked on its own |

Code: `ContrastConfig.weak_min` (default = `strength_min`, so today's answer is unchanged by default) and
`ContrastConfig.weak_edge` (0 = no edge check; 0.25 = arm B).

## Weak candidates never displace strong ones

- `find` sorts all points strongest first, so every strong point (>= 1.15) is taken, recentred and does its
  suppression before any weak point is looked at; a weak point can only be suppressed, never suppress a strong one.
- `max_candidates` (20) counts strong candidates first; weak ones only fill slots left over. The strong list is
  therefore identical to today's.
- Paint: a weak candidate paints only pixels still OTHER after every strong candidate has painted (today a later
  candidate may write over an earlier one's paint; a weak one may not).
- What cannot be ruled out by construction: the re-run of stages 1-10 sees the whole painted mask, so weak paint next
  to strong paint could change a box the strong paint made. The judge shows that as a lost barrel.

## Judge and decision

`judge.judge(candidate, baseline)` per arm, baseline = today (same code, `weak_min = 1.15`), all train frames, nothing
fitted (so no leave one place out). Report: verdict, found of 219 placements, gained / lost per frame, boxes not on a
barrel, boxes on empty frames, place by place. Every new box and every lost barrel looked at as a crop and named
(barrel? jar? clutter?). `report.py --gate`-style never-regress check on the best arm.

The best arm is the one with a PASS (or the highest found with no FAIL) **and no box on a clean empty frame and no new
box that is not on a barrel**; between A and B, B is preferred unless A finds more with no new wrong box (a box in
the wrong place is worse than a miss). C is reported only. Nothing is merged; adoption is Tanush's call.
