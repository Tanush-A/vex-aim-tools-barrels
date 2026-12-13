#!/bin/zsh
# L-a judged runs (PREREG.md). Each step is one heavy command through the shared slot wrapper (3 heavy jobs
# machine-wide), --jobs 3, one after the other.
#   zsh run.sh old | cal | vs | all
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

what=${1:-all}
if [[ $what == old || $what == all ]]; then
  step versions_old today_ov C1s_ov N10S1_ov --noise old --out $R/versions_old
fi
if [[ $what == cal || $what == all ]]; then
  step versions_cal today_ov C1s_ov N10S1_ov --noise cal --out $R/versions_cal
fi
if [[ $what == vs || $what == all ]]; then
  step vs_C1s_old C1s_ov --base C1s --skip gate,flicker --noise old --out $R/vs_C1s_old
  step vs_C1s_cal C1s_ov --base C1s --skip gate,flicker --noise cal --out $R/vs_C1s_cal
  step vs_N10S1_old N10S1_ov --base N10S1 --skip gate,flicker --noise old --out $R/vs_N10S1_old
  step vs_N10S1_cal N10S1_ov --base N10S1 --skip gate,flicker --noise cal --out $R/vs_N10S1_cal
fi
