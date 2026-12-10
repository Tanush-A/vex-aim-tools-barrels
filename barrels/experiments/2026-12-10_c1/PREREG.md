# C1: the surviving pieces of the 2026-12-09 block, combined (plan, written before the first run; 2026-12-10)

**Why.** Tanush asked for each idea on more than one version and for the best combined version(s) at the end of the
block. Every piece below was judged alone on R1 and kept nothing of R1 lost; none was fitted.

| version | pieces | alone on R1 (clean) |
|---|---|---|
| `C1` | R1 + body-against-table proposer (`body: {}`, R6 color 2, add-only) + stripe boundary between touching barrels (`cutout` part b, R3k) | q2p +6.66 (15 / 0); R3k +0.47 (3 / 0) |
| `C1s` | C1 + the still camera: median of the last 3 frames, sticky pixels (`avg` med 3, `x_mask` sticky 2.0; R2 mask) | med3stick: 0 on a clean photo by construction; flickering 45 to 28 |

Left out, with the reason: add-only correction (R5; it raises stray boxes, the one number every candidate fails in the
flicker gate); the half pass (R4; no clear difference, new boxes jump); patches (they make a new hard switch, R2 mask).

**Hypothesis.** The two proposers find different barrels (wood desk blue, ottoman half-hidden, black table close for
the body proposer; touching pairs for R3k), so C1 lands near R1 + 7, about 184.8, losing nothing to R1. C1s finds the
same on the clean frames and flickers less than C1.

**Measured with** `check.py C1 C1s --base today` and `check.py C1 C1s --base R1` (judge, six noise seeds, gate with the
flicker clause, flicker on still frames). Train frames only. Known caveat written now: the noise seeds use the judge's
simulated noise, whose structure the burst audit found wrong; a camera-matched noise check runs separately
(`wip/exp-noise-calib`) and will be reported beside these numbers.

**C1 is a candidate for a test look when:** against today clean PASS; no noise seed FAIL; count gate PASS; no box on a
clean empty frame in any run; against R1 nothing lost beyond the margin and no seed FAIL. The flicker clause is
reported as it stands; it is expected to fail on raw stray boxes that come and go, as R1 does (38 against 22); the
same number through the tracker is reported beside it.
