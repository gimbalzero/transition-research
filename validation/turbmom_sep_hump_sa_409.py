"""Result 114 cell hump_sa_409 (reports/turbmom_results/R114.md). Settings: validation/turbmom_sep_common.py.

Production: tools/run_resumable.sh hump_sa_409 validation/turbmom_sep_runs/hump_sa_409.out 'validation/turbmom_sep_ckpt/hump_sa_409.ckpt.pkl' --
            sh -c 'python validation/turbmom_sep_hump_sa_409.py > validation/turbmom_sep_hump_sa_409.log'
Replay:     python validation/turbmom_sep_hump_sa_409.py   (from the start, no checkpoint; stdout = the .log)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turbmom_sep_common as S  # noqa: E402

if __name__ == "__main__":
    S.main("hump_sa_409")
