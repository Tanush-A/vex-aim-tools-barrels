#!/bin/zsh
# L-f: the judged runs of PREREG.md ("Runs") AFTER the first one (versions_old), one heavy command at a time through the
# shared slot wrapper. It waits for the first run's END line in the wrapper's log, then runs the other seven in order.
#     zsh run_judged.sh
W=${0:A:h:h:h}                                      # .../barrels
PY=$HOME/Desktop/Celeste/env/bin/python
HV=$HOME/Desktop/Celeste/vex-aim-tools/.claude/heavy
R=$W/results/2026-12-12_lf_warm
CHECK=$W/experiments/versions/check.py
export PYTHONPATH=$W/src
until grep -q "END .*\[L-f old\]" $HV/heavy.log; do sleep 10; done
$PY $HV/heavy.py "L-f cal" -- $PY $CHECK today_asym C1s_asym N10S1_asym --noise cal --out $R/versions_cal --jobs 3
for n in old cal; do
  $PY $HV/heavy.py "L-f vsC1s $n" -- $PY $CHECK C1s_asym C1s_asymW --base C1s --skip gate,flicker --noise $n --out $R/vs_C1s_$n --jobs 3
  $PY $HV/heavy.py "L-f vsN10S1 $n" -- $PY $CHECK N10S1_asym N10S1_asymW --base N10S1 --skip gate,flicker --noise $n --out $R/vs_N10S1_$n --jobs 3
  $PY $HV/heavy.py "L-f lopo $n" -- $PY $CHECK today_asymW --skip gate,flicker --noise $n --out $R/lopo_$n --jobs 3
done
echo "L-f: all judged runs done"
