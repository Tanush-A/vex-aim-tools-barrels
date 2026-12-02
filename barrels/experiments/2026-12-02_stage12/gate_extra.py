"""NOT pre-registered (written after the judged run, report only): the never-regress check for the arms PREREG did not
gate (``F_edge``, ``F_near``, ``H_all``), because the best arm ``F_all`` failed it. Train frames only.

    python barrels/experiments/2026-12-02_stage12/gate_extra.py [ARM ...]
Outputs: results/2026-12-02_stage12/gate_<arm>.txt
"""
import sys

import run as R

if __name__ == "__main__":
    for name in sys.argv[1:] or ["F_edge", "F_near", "H_all"]:
        print(name, R.run_gate(name, R.ARMS[name]))
