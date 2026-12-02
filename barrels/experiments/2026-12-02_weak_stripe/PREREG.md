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

## ADDENDUM — round 2 (written 2026-12-02 after round 1, before any round-2 run)

**Plainly: these checks were designed after seeing round 1's false boxes** (arm B: a red-and-white package on the
clean frame `campus_light_neg_04`, the gold-lidded jar on the bathroom floor x3, a cardboard/book edge on the wood
desk, a blue-lidded cream tin). That is an in-sample risk: the checks are shaped by these six. So besides the verdict
we report how many of round 1's 22 B gains each arm keeps. No new free number: both checks reuse numbers stage 11
already has (0.5, the window share; 0.15 d, the extent check). Weak candidates (strength < 1.15) only; strong ones
are untouched.

**Check 1 — a full-width body on both sides of the stripe (`weak_fill = 0.5`).** Physics: a barrel is a solid
cylinder; above and below its stripe the body spans the full predicted width. A label band on a package, a jar's lid
band, a book edge give a stripe-sized band but the "body" around it is not a barrel-wide block of one color. Rule:
paint the weak candidate as today into a trial copy; in its upper body band and its lower body band (the rows stage 11
already reads), over its counting window (0.8 of the predicted width), a column counts when at least half the band's
rows are the barrel's body class in the painted mask (fixed paint included); the share of counting columns must be at
least **0.5 in both bands**. Fails: the paint is discarded (reason `weak_fill`).

**Check 2 — the barrel ends at its predicted sides (`weak_side = 0.15`).** Physics: `measure` already asks that the
body color stops at the predicted top and bottom; a barrel is also only W wide, while a table edge, a book, a package
or a band running across the picture continues sideways. Rule: of the surround cells left and right of the predicted
box (`measure`'s `around`), at least one differs from the body by **at least 0.15 d** (a side the frame cuts off
counts as differing). At least one, not both, so a barrel touching a same-colored barrel on one side is kept. Fails:
reason `weak_side`.

**Arms** (all = arm B plus): **B1** check 1; **B2** check 2; **B12** both. Same judge against today, gate on the best
(same rule as before: no clean-empty box, then fewest new boxes not on a barrel, then most found), every new box
looked at.
