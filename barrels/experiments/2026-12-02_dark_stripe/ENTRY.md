# 2026-12-02 — Fix 1, the dark stripe of an orange barrel (branch `wip/exp-dark-stripe`)

**Hypothesis** (PROPOSALS.md, written before running): under a warm or dim lamp an orange barrel's blue stripe goes
dark while the orange body above and below stays orange in the fixed mask; a band at the predicted stripe rows, under
0.6 x the darker body band's brightness, with orange over half of both body bands, is that stripe.

**Method.** `contrast.find_dark` and `paint_dark` (a second kind of stage-11 candidate; `ContrastConfig.dark_ratio
= 0.6`, 0 turns it off). The candidate's check is the mask version of `measure`'s extent check (just above the
top and just below the bottom is not mostly orange), since `measure` cannot read pixels under brightness 25. Judge:
`run.py`, today (dark_ratio 0) against dark_ratio 0.6 on every train frame; nothing fitted.

**Result: NO CLEAR DIFFERENCE.** 168.1 -> 168.6 of 219 placements (+0.5; per frame 362 -> 365): 3 gained
(lampmid3_wood_clutter_01, lampmid6_wood_core_01, lampwarm6_bathtile_occl_02), 0 lost, boxes not on a barrel 3.0 ->
3.0, no box on an empty frame. 1002 tests pass.

**Why so little: the picture is not what the hypothesis said.** On the 53 "body kept, stripe lost" misses the
lower body is rarely orange in the fixed mask too: the lamp lights the top of the barrel, so the lower body goes
brown or gray with the stripe (`lampwarm1_wood_touch_02`: upper band 0.85 orange, lower 0.0). And some of the 53 are
not dark stripes at all: an orange barrel behind a blue barrel whose blue went gray under the lamp (`occl_04`), which
the stripe-share test counted as "stripe lost". So the rule as written fires on 3.

**Next.** Not adopted as written. Ask Tanush: loosen to one orange body band (more risk), or drop.
