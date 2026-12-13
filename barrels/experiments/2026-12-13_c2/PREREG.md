# PREREG: C2 and N2, the pieces of the block L-a to L-g combined (2026-12-13)

Written by the coordinator at 05:55 on 2026-12-13, before the stage 1 results of L-a, L-b, L-c, L-d2 and L-g were
read. Already known when this was written, and so not a blind choice for these: L-f's asymmetric sandwich (C1s +0.11,
N10S1 +0.94 with boxes off a barrel +2.0) and L-e's combinations (N10S1 + body proposer + touching boundary: +1.69
against N10S1, 9 gained, 0 lost; C1s + patches: +1.53, 13 gained, 6 lost; N10S1's close-up rules on C1s: no change).

## Why

A full check (six noise seeds, the count gate, the flicker run) costs about two hours of a job slot per version and
noise model. Paying it once per item is not affordable (compute triage of 2026-12-13). So each item screens its
candidates on the clean photos (`check.py --clean`), and the full check goes to two combined finalists.

## Which pieces enter (fixed here)

A piece is one default-off switch from one item. Read on the clean train photos, against its own base (C1s for C2;
N10S1, or N10S1 + body proposer + touching boundary, for N2):

- **A piece that adds barrels** enters when: found rises by at least 0.5 placements; barrels gained are at least three
  times barrels lost; no box on a clean empty frame; boxes off a barrel rise by at most 0.5; boxes on cluttered empty
  frames do not rise.
- **A piece that removes wrong boxes** (stage 12's solid clumps, L-b) enters when: found falls by at most 0.5
  placements on the clean photos, and its own item shows fewer stray boxes that come and go under the camera-matched
  noise than its base.
- A piece that fails this on one base may still enter the other.
- If two pieces touch the same step and do not compose (identical boxes cannot be shown for the switch-off case), the
  one with the larger gain enters and the other is named in ENTRY.

## The two versions

- **C2** = C1s + every piece that enters on C1s.
- **N2** = N10S1 + body proposer + touching boundary + the still camera (L-e's N10S1_Cs) + every piece that enters on
  N10S1.
- If no piece enters on a base, that version is the base itself (C1s) or N10S1_Cs, and is judged all the same for N2.

## The checks

1. Clean photos first (`--clean`), against today and against the base. Stop a version here if it finds fewer than its
   base or puts a box on a clean empty frame.
2. The full check under the judge's noise: the pass rule against today, six seeds, the count gate, the flicker clause.
3. The same under the camera-matched noise (`--noise cal`).
4. Against its own base: the clean comparison and the six seeds under both noises (`--skip gate,flicker`), if slots
   allow; else the clean comparison only, said plainly.

**A version passes** when: PASS against today on the clean photos; no seed FAIL under either noise; the count gate
PASS; no box on a clean empty frame in any run; and against its base more gained than lost. The flicker clause is
reported under both noises with the stray boxes split bright / dim; a FAIL there on stray boxes alone is reported, not
hidden, and does not by itself fail the version (the count-or-share question is open with Tanush).

Train frames only. Brightness 1 out of every fitted number. Dave's two frames are looked at afterwards in the gallery,
never to choose anything. Nothing merges into `barrels`.

## Amendment 1 (2026-12-13, 06:25, before any run of C2 or N2): which pieces entered

Read from each item's stage 1 (clean photos) and, for L-b, its one run under the camera-matched noise.

| piece | on C1s | on N10S1 | C2 | N2 |
|---|---|---|---|---|
| L-a, the already-there rule with color and depth (`det.x_overlap`) | +1.44; 5 gained, 0 lost | +1.00; 1 / 0 | in | in |
| L-c, the one-sided stripe on frame-cut rows (`contrast.x_oneside_cut`) | +0.75; 3 / 0 | +0.75; 3 / 0 | in | in |
| L-b, stage 12 paints only clumps that fit one barrel (`s12_solid`) | 0 / 0; strays under the camera-matched noise 54 → 42 | 0 / 0; strays not measured | in | out (not shown on this base) |
| L-e, C1s's pieces on N10S1 (body proposer, touching boundary, still camera) | | +1.69; 9 / 0 | | the base, by plan |
| L-e / L-c, the yield and the two-color close-up on C1s | 0 / 0 | already in N10S1 | out (under +0.5) | in the base |
| L-e, the patches without correction on C1s | +1.53; 13 / 6 | | out (gained under three times lost) | |
| L-d2, the stripe's lowest row as the seam (`det.x_low_seam`) | +1.11; 7 / 9 | +1.49; 7 / 6, FAIL at the glass table | out | out |
| L-f, the asymmetric sandwich | +0.11; 1 / 0 | +0.94; 6 / 0, boxes off a barrel +2.0 | out | out |
| L-g, the bottom-row table for the proposer or as a switch | no gain; stray boxes or one barrel lost | no gain over N10S1 + the proposer | out | out |

So **C2** = C1s + `det.x_overlap` + `contrast.x_oneside_cut` + `s12_solid` and **N2** = N10S1_Cs + `det.x_overlap` + `contrast.x_oneside_cut`
(`experiments/versions/specs/C2.json`, `N2.json`). Expected on the clean photos if the pieces simply add: C2 about +2.2
over C1s (8 gained, 0 lost), N2 about +1.75 over N10S1_Cs (4 gained, 0 lost). Known when this was written: nothing of C2
or N2 themselves.

Runs, each through the job gate with `--jobs 3`, results under `results/2026-12-13_c2/`:
`check.py C2 N2 --clean` against today; `check.py C2 --base C1s --clean`; `check.py N2 --base N10S1_Cs --clean`; then
`check.py C2 --noise old`, `check.py N2 --noise old`, `check.py C2 --noise cal`, `check.py N2 --noise cal`; then, if slots
allow, the seeds against each base (`--base C1s` / `--base N10S1_Cs`, `--skip gate,flicker`, both noises).
