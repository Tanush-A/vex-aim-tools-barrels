#!/usr/bin/env python3
"""R4 Part 2: the judged runs, one after the other (each is the standard command; this only saves typing and keeps a
log per step in results/2026-12-09_r4_half/logs/). A step whose log ends with "DONE" is skipped.

    python run_judged.py main        # 4 worker processes: check.py on every base, the boxes by kind, flicker of HP
    python run_judged.py side        # one process: the gate of the stacked versions, leave one place out
    python run_judged.py STEP ...    # named steps (see STEPS)
"""
from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LOGS = ROOT / "results" / "2026-12-09_r4_half" / "logs"
PY = sys.executable
CHECK = str(HERE.parent / "versions" / "check.py")
JUDGE = str(ROOT / "tools" / "judge.py")
ARMS = ("H0", "HW", "HP", "HPR", "HPB")
ALL7 = "0,1,2,3,4,5,6"


def names(base, arms=ARMS):
    return [f"{base}_{a}" for a in arms]


STEPS = {
    "check_today": [CHECK, *names("today"), "--base", "today", "--jobs", "4"],
    "judge_R1": [CHECK, *names("R1"), "--base", "R1", "--jobs", "4", "--skip", "flicker"],
    "judge_N10S1": [CHECK, *names("N10S1"), "--base", "N10S1", "--jobs", "4", "--skip", "flicker"],
    "gate_today": [CHECK, *names("today", ("HP", "H0", "HPR", "HPB", "HW")), "--base", "today", "--skip", "judge,flicker"],
    "flicker_today": [CHECK, "today_HP", "--base", "today", "--jobs", "4", "--skip", "judge,gate"],
    "kinds_HP": [str(HERE / "collect_half.py"), "--suffix", "HP", "--seeds", ALL7, "--jobs", "4"],
    "flicker_R1": [CHECK, "R1_HP", "--base", "R1", "--jobs", "4", "--skip", "judge"],
    "flicker_N10S1": [CHECK, "N10S1_HP", "--base", "N10S1", "--jobs", "4", "--skip", "judge"],
    "kinds_HPR": [str(HERE / "collect_half.py"), "--suffix", "HPR", "--seeds", ALL7, "--jobs", "4"],
    "kinds_HPB": [str(HERE / "collect_half.py"), "--suffix", "HPB", "--seeds", ALL7, "--jobs", "4"],
    "kinds_HW": [str(HERE / "collect_half.py"), "--suffix", "HW", "--seeds", ALL7, "--jobs", "4"],
    "gate_R1": [CHECK, *names("R1", ("HP", "H0", "HPR", "HPB", "HW")), "--base", "today", "--skip", "judge,flicker"],
    "gate_N10S1": [CHECK, *names("N10S1", ("HP", "H0", "HPR", "HPB", "HW")), "--base", "today", "--skip", "judge,flicker"],
    "lopo_today": [JUDGE, "--cand-fit", f"{HERE / 'lopo.py'}:fit_today", "--name", "r4_HP_lopo_today", "--no-extreme",
                   "--out", str(ROOT / "results" / "2026-12-09_r4_half" / "lopo_today")],
    "lopo_R1": [JUDGE, "--cand-fit", f"{HERE / 'lopo.py'}:fit_R1", "--base-callable", f"{HERE / 'lopo.py'}:base_R1", "--name", "r4_HP_lopo_R1",
                "--no-extreme", "--out", str(ROOT / "results" / "2026-12-09_r4_half" / "lopo_R1")],
    "lopo_N10S1": [JUDGE, "--cand-fit", f"{HERE / 'lopo.py'}:fit_N10S1", "--base-callable", f"{HERE / 'lopo.py'}:base_N10S1", "--name", "r4_HP_lopo_N10S1",
                   "--no-extreme", "--out", str(ROOT / "results" / "2026-12-09_r4_half" / "lopo_N10S1")],
}
GROUPS = {"main": ["check_today", "judge_R1", "judge_N10S1", "kinds_HP", "flicker_R1", "flicker_N10S1", "kinds_HPR", "kinds_HPB", "kinds_HW"],
          "resume": ["kinds_HP", "flicker_today", "flicker_R1", "flicker_N10S1", "kinds_HPR", "kinds_HPB", "kinds_HW"],
          "resume_side": ["gate_today"],
          "side": ["lopo_today", "gate_R1", "lopo_R1", "gate_N10S1", "lopo_N10S1"]}


def main():
    todo = [s for a in sys.argv[1:] for s in GROUPS.get(a, [a])]
    LOGS.mkdir(parents=True, exist_ok=True)
    env = {**os.environ, "PYTHONPATH": str(ROOT / "src")}
    for step in todo:
        log = LOGS / f"{step}.txt"
        if log.exists() and log.read_text().rstrip().endswith("DONE"):
            print(f"{step}: already done", flush=True)
            continue
        t = time.time()
        with log.open("w") as f:
            rc = subprocess.run([PY, *STEPS[step]], cwd=ROOT, env=env, stdout=f, stderr=subprocess.STDOUT).returncode
        with log.open("a") as f:
            f.write(f"\nexit code {rc}, {time.time() - t:.0f} s\n" + ("DONE\n" if rc == 0 or (step.startswith("lopo") and rc in (1, 3)) else "FAILED\n"))
        print(f"{step}: exit code {rc}, {time.time() - t:.0f} s", flush=True)


if __name__ == "__main__":
    main()
