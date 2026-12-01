# 2026-11-30 speed: two faster helpers, same answers

Changes (branch `wip/speed`): `contrast._hmean` sums only rows with any score and gathers each window width's columns
once for all its rows; `detector.split_blob` cuts each piece out inside the blob's box instead of the full frame.

Proofs (all passed):
- `hmean_proof.py <src>`: the old `_hmean` (copied in) against the new one on every map `respond` makes on the 261
  non-test train frames, plus 300 random inputs: 1344 maps, bit-identical.
- `../2026-11-26_collapse/run_detect.py` + `diff.py` on the 5435 golden masks, old src against new: identical boxes and
  identical reason logs (sha256 of the boxes 4211c205a6a6d456 both).
- `run_photos.py <src> <out.json>` on the 261 non-test train photos through `pipeline.detect_frame`, old against new:
  identical boxes and logs (392 boxes, sha256 9cf4b9e875abd0ba both).

Timing: `../2026-11-30_timing/time_stages.py` run with the new src: `results/2026-11-30_speed/summary_after.md`.
