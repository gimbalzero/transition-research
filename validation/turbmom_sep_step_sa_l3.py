"""Result 114 cell step_sa_l3 (reports/turbmom_results/R114.md). Settings: validation/turbmom_sep_common.py.

Production: tools/run_resumable.sh step_sa_l3 validation/turbmom_sep_runs/step_sa_l3.out 'validation/turbmom_sep_ckpt/step_sa_l3.ckpt.pkl' --
            sh -c 'python validation/turbmom_sep_step_sa_l3.py > validation/turbmom_sep_step_sa_l3.log'
Replay:     python validation/turbmom_sep_step_sa_l3.py   (from the start, no checkpoint; stdout = the .log)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turbmom_sep_common as S  # noqa: E402

if __name__ == "__main__":
    S.main("step_sa_l3")
