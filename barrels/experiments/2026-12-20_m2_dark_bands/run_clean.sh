#!/bin/zsh
# M2, the judged runs of PREREG.md: the stage-1 checks (clean train photos only) and the noise look on the empty train
# frames, one after the other inside ONE job slot:
#   PYTHONPATH=$W/src $PY <repo>/.claude/heavy/heavy.py "M2 clean checks" -- /bin/zsh experiments/2026-12-20_m2_dark_bands/run_clean.sh
# A base is also named as a version in its own call, so that its clean boxes are stored and can be compared with the
# boxes its experiment stored (the switch off changes nothing).
set -e
W=${0:A:h:h:h}
PY=~/Desktop/Celeste/env/bin/python
export PYTHONPATH=$W/src
OUT=$W/results/2026-12-20_m2_dark_bands
C=$W/experiments/versions/check.py
D=dark-band-channel
$PY $C "Current" "Current+$D" "No-correction+$D" "With-correction+$D" --clean --out $OUT/clean_vs_Current --jobs 3
$PY $C "No-correction" "No-correction+$D" "No-correction+$D-offset8" "No-correction+$D-no-ratio" --base "No-correction" --clean --out $OUT/clean_vs_No-correction --jobs 3
$PY $C "With-correction" "With-correction+$D" --base "With-correction" --clean --out $OUT/clean_vs_With-correction --jobs 3
for s in 1 2 3; do
  $PY $W/experiments/2026-12-13_c2/seed_empty.py $s cal "Current" "Current+$D" "No-correction" "No-correction+$D" "With-correction" "With-correction+$D" > $OUT/seed_empty_cal_$s.txt
done
