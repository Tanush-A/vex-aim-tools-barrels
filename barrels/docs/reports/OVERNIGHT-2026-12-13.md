# Overnight report, 2026-12-12 to 2026-12-13: the logic block L-a to L-g

**The short version.** Two combined versions came out of the block. C2 finds 187.0 of 219 barrels on the train frames and N2 finds 192.6, against 168.1 today, 184.8 for C1s and 189.2 for N10S1. Both pass every check under the judge's noise. Under the camera-matched noise both pass the count gate and the flicker clause, and each fails one noise seed of six. Three of the seven ideas produced a piece worth keeping. The census says two thirds of what C1s still misses is a color problem, not a logic bug.

Rules kept: train frames only, no test frame opened, brightness 1 out, no learned part, Dave's two frames looked at only. No test look and no merge. Every experiment is on its own branch, merged into `wip/versions`. Details and tables: `EXPERIMENTS.md`, the entries of 2026-12-12 and 2026-12-13.

**One departure from your rules, on compute.** A full check of one version costs about an hour of a job slot per noise model, even on a quiet machine. I had told the workers ten minutes. Their first full runs held the three slots for up to six hours, and other workers waited three to five hours. So from 05:30 every candidate was screened on the clean photos only, with a new `check.py --clean`. The seeds, the gate, the flicker run and both noise models went to the two combined versions. Each item's write-up says which checks were not run.

## What worked and what didn't

| item | result | how much it rests on |
|---|---|---|
| L-d, painted or not | Measuring only. C1s misses 28.9 placements with brightness 1 out: 19.8 no step painted, 4.5 logic, 4.6 a box that does not count. Color misses sit at the black table, the ottoman and under lamp 3. | Every train frame. The split moves with the threshold for "painted". |
| L-a, the "already there" rule | **Works.** Cause confirmed from the reason log. A box of the other color no longer blocks a new box when the two stand like one barrel in front of another. C1s +1.44, 5 gained, 0 lost. No fitted number. | Five frames. Four are one wood-desk scene under the cool lamp. |
| L-b, stage 12 specks | **Partly.** Solid clumps cannot be told from specks, because the barrels stage 12 finds are not solid paint either. A narrower rule works: drop the paint of clumps too big to be one barrel. Stray boxes that come and go under the camera-matched noise fall from 54 to 42 on C1s, no barrel lost. | A margin of 5 boxes, from 9 frames at three places. |
| L-c, close-ups | **Works, small.** A one-sided stripe, read only on the rows where the frame cuts the lower body, finds 3 more close-ups on each base and nothing on empty frames. The held blue barrel shows no stripe at all, so no stripe rule reads it. | One ottoman barrel under three lamps. |
| L-e, the combinations | C1s's pieces on N10S1 add +1.69, 9 gained, 0 lost. N10S1's close-up rules change no train frame on C1s. The patches without image correction lose 6 barrels on C1s. | 8 frames at two places. |
| L-f, warm indoor light | **The asymmetric sandwich does not work.** The form Dave's frames suggest puts a candidate on a clean empty frame. The tight form gains about one barrel and adds two boxes on cluttered empty frames. The useful result is the table of what each rule paints under a warm lamp: almost no blue, because blue saturation is about 40 against a floor of 113, and lit orange goes over hue 13. | The gain was 9 barrels on 7 lamp frames. |
| L-g, the table from the bottom rows | **The reader works, the uses don't.** It answers on 96 to 98 % of frames and is wrong on 0.5 to 3.5 % of those. But its reading does not tell safe frames from unsafe ones. The stray boxes of wider colors come from walls, jars and tiles above the bottom rows. | Three tables near the barrel colors: one wood desk, one bath floor, one glass table. |
| L-d2, a follow-up I added | **Cause found, rule not kept.** Four barrels have their box bottom 12 to 20 px high because the frame's side cuts the stripe, so the barrel reads as farther away. The rule tried fixes 7 barrels and breaks 9. | Three arrangements. |

**The two combined versions.** The rule for which pieces enter was written down before the items' results were read. C2 is C1s plus L-a's rule, L-c's one-sided stripe and L-b's shape rule. N2 is N10S1 plus C1s's pieces and the still camera, plus L-a's rule and the one-sided stripe.

| check | C2 | N2 |
|---|---|---|
| found on the clean photos | 187.0 | 192.6 |
| against its base | +2.2 over C1s, 8 gained, 0 lost | +1.75 over its base, 4 gained, 0 lost |
| judge's noise: six seeds | 6 PASS | 6 PASS |
| judge's noise: count gate, flicker clause | PASS, PASS | PASS, PASS |
| camera-matched noise: six seeds | 5 PASS, 1 FAIL | 5 PASS, 1 FAIL |
| camera-matched noise: count gate, flicker clause | PASS, PASS | PASS, PASS |
| stray boxes that come and go, camera-matched, today 36, margin 11 | 43 | 45 |
| barrels that flicker, camera-matched, today 109 of 406 | 53 of 428 | 62 of 444 |
| boxes on cluttered empty frames, clean photos | 0 | 0.45 |
| box on a clean empty frame, any run | none | none |

By the rule set in advance, which allows no failing seed, neither version passes. Both are better than their bases on every count measured. Against its base, neither loses a barrel on any noise seed under either noise, and C2 has fewer boxes off a barrel than C1s on every seed. C1s failed the flicker clause under the camera-matched noise with 54 stray boxes, and N10S1 failed it under both noises.

**The two failing seeds.** C2's is C1s's own. Two half-hidden back barrels at the home white table are found on the newest noisy copy and lost when the still camera reads the median of three copies. N2's is stage 12 drawing four blue boxes on one cluttered glass-table frame. N2's base draws the same boxes, so the new rules are not the cause.

**Dave's two frames, looked at only.** Every version boxes the orange close-up. On the other frame today, C1s and C2 draw a wrong orange box on the blue barrel. N10S1 and N2 draw the blue barrel, through the close-up yield rule. No version boxes the orange barrel under the hand.

## What I recommend, and the decisions I need

**Recommend:**

1. Take C2 forward as the careful candidate and N2 as the strong one, in one planned test look. C2 changes no pixel and puts no box on a cluttered empty frame. N2 finds 5.6 more barrels, gets Dave's blue barrel, and carries image correction and the 0.45 boxes on cluttered empty frames.
2. Before that look, fix the two failing seeds if a general rule exists. One is the still camera losing half-hidden barrels. The other is stage 12 under the still camera on clutter.
3. Put the next color effort where the census and the warm-lamp table point: blue saturation under warm light, and lit orange past the hue limit. The table switch and the asymmetric sandwich are not the way.
4. Keep the staged checks: clean photos for every candidate, the full check for finalists.

**Decisions:**

- **C2, N2 or both** for the test look.
- **The pass rule.** Does one failing seed of six, with a known cause, block a candidate? Both versions hit that.
- **The yield rule on C2.** It fixes Dave's blue barrel and changes no train frame, so the entry rule left it out. Adding it because of Dave's frame would be choosing on his frames. Your call.
- **Brightness 1.** The judge's headline still averages it in. With it out today reads 172.5, not 168.1, and C1s 190.1.
- **Still open from the last report:** the still recording under a lamp, stray boxes as a count or a share, and the walkthroughs. The walkthrough list now also has L-a's rule, the one-sided stripe and the shape rule.

**Not run, said plainly.** The single pieces were judged on the clean photos only. Exceptions: L-f's old-noise run and L-b's camera-matched run. If a combined version had failed, the piece at fault would not have been known without more runs. L-f's hold-one-place-out fold was not run. L-b's rule was not measured on N10S1.

Speed, measured on the quiet laptop: today 68 ms a frame, C1s 253, N10S1 243, C2 272, N2 380. That is about 3.7 frames a second for C2 and 2.6 for N2. Speed work has not started.

Housekeeping: the gallery has 14 tabs with Dave's two frames in each, at `results/versions/gallery/index.html` in the versions worktree. Heavy runs now go through a gate of three slots with one OpenCV thread each.
