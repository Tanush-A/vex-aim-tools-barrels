# The experiment block of 2026-12-02, in plain English

Tanush: "go crazy, work hella, come back with what works." Image correction had just been put on the table (DECISIONS 2026-12-02). Everything below is on its own branch; nothing is merged. Today's detector finds 168.1 of 219 barrels on the train frames (each barrel once). A change counts as better only above +5.70, the size of what re-shooting the same photo can do by luck.

## What was tried

1. **Why barrels are missed** at the black table, the wood desk under the lamp, the ottoman and the bathroom (measuring only). 151 of 165 misses lose a color in the color step, and stage 11 can't save them: the picture is too dark (the brightness-1 lamp: every barrel there), the stripe is too weak (glare on the black table), or the barrel shows no stripe (held in the hand, close-ups).
2. **Fix 1, the dark stripe of an orange barrel:** nearly nothing (+3 per frame). Under the lamp the lower body goes dark too, not only the stripe.
3. **Fix 2, paint weak stripes and let stages 1–10 check them:** finds 22 more barrels, but also boxes a red-and-white package on a clean empty frame, a jar and tins. Two more checks don't stop it. Stopped.
4. **Contrast gaps, re-judged:** still within the noise (+1.1). Only the frame-edge part (E) gains on places it wasn't built on.
5. **Image correction:** brighten a dark frame, then half-strength white balance (gray world), on the whole picture (D). +7.4 on the plain run, but over six re-shot photos only +4.3 on average. Real, but alone within the noise. Full white balance and local contrast (CLAHE) make things worse.
6. **Stage 12, the colors of this frame:** after stage 11, read the orange and blue of the barrels already found and paint pixels of those colors, then run stages 1–10 again. +6.0 with a guard (the box must end where its row says and be as wide as its row says), but 5 of its 15 new boxes are wrong (a dark bathroom wall, jar labels). It doesn't help close-ups or barrels held in the hand.
7. **The stack: D + E + stage 12 together (S4).** The pieces add up.

## What works

| | today | S4 (the stack) | S3 (the cautious stack) |
|---|---|---|---|
| found, of 219 | 168.1 | **180.4** | 179.8 |
| worst / mean of 6 re-shot photos (gain over today) | — | **+6.4 / +8.7** | +5.1 / +7.8 |
| barrels gained / lost (per frame) | — | 51 / 14 | 44 / 14 |
| boxes not on a barrel | 3.0 | 4.9 | 2.8 |
| boxes on a clean empty frame | 0 | 0 | 0 |
| black table | 5 of 26 | 12 of 26 | 13 of 26 |
| never-regress gate | — | PASS | PASS |
| time per frame (laptop) | 79 ms | 273 ms | 263 ms |

S4 is the first change since stage 11 that beats the noise on every re-shot photo. S3 does the correction for the color step only. It has fewer wrong boxes than today, but its worst re-shot photo is just under the bar.

**What S4 costs:**
- **14 barrels lost:** a blue barrel half painted after the correction gets a box drawn too short; an orange barrel behind a blue one is merged into one box; two close-ups.
- **New wrong boxes:** a jar label (6 frames), a blue tube, the warm bathroom floor, and blue boxes on orange barrels too dark to read.
- **Speed:** about 3.7 frames a second instead of 12.

**Cautions:**
- Stage 12's guard was designed after seeing its first round's wrong boxes.
- Everything was shaped while looking at these frames. A planned look at the test frames is the honest check before adopting.
- Adopting it changes main code, so it needs a walkthrough and Tanush's "understood".

## Also

The venv broke during the block: Homebrew upgraded Python 3.13.9 to 3.13.15. It was re-pointed to Homebrew's stable path; tests pass. Another venv of Tanush's (`~/src/mag/venv`) is broken the same way and was left alone.
