#!/bin/zsh
# L-a judged runs (PREREG.md, amendment 1: staged). Each step is one command through the shared slot wrapper
# (3 heavy jobs machine-wide), --jobs 3, one after the other.
#   zsh run.sh stage1     clean photos only: the three versions against today and against their own base
#   zsh run.sh stage2     C1s_ov, the full check under the old noise (only if stage 1 shows a real gain)
#   zsh run.sh stage3     C1s_ov, the six seeds under the calibrated noise (only if it passes stage 2)
W=${0:A:h:h:h}                                   # .../barrels
PY=$HOME/Desktop/Celeste/env/bin/python
H=/Users/tanush/Desktop/Celeste/vex-aim-tools/.claude/heavy/heavy.py
R=$W/results/2026-12-12_la_overlap
C=$W/experiments/versions/check.py
export PYTHONPATH=$W/src
mkdir -p $R/logs

step() {                                         # step NAME check.py-arguments...
  local name=$1; shift
  echo "$(date '+%H:%M:%S') start $name"
  $PY $H "L-a $name" -- $PY $C "$@" --jobs 3 > $R/logs/$name.txt 2>&1
  echo "$(date '+%H:%M:%S') end   $name rc $?"
}

case ${1:-stage1} in
  stage1)
    step stage1 today_ov C1s_ov N10S1_ov C1s N10S1 --clean --out $R/stage1
    step stage1_vs_C1s C1s_ov --base C1s --clean --out $R/stage1_vs_C1s
    step stage1_vs_N10S1 N10S1_ov --base N10S1 --clean --out $R/stage1_vs_N10S1 ;;
  stage2)
    step stage2_old C1s_ov --noise old --out $R/stage2_old ;;
  stage3)
    step stage3_cal C1s_ov --noise cal --skip gate,flicker --out $R/stage3_cal ;;
  *)
    echo "usage: zsh run.sh stage1 | stage2 | stage3" ;;
esac
