"""Result 114 cell hill_kw_192 (reports/turbmom_results/R114.md). Settings: validation/turbmom_sep_common.py.

Production: tools/run_resumable.sh hill_kw_192 validation/turbmom_sep_runs/hill_kw_192.out 'validation/turbmom_sep_ckpt/hill_kw_192.ckpt.pkl' --
            sh -c 'python validation/turbmom_sep_hill_kw_192.py > validation/turbmom_sep_hill_kw_192.log'
Replay:     python validation/turbmom_sep_hill_kw_192.py   (from the start, no checkpoint; stdout = the .log)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turbmom_sep_common as S  # noqa: E402

if __name__ == "__main__":
    S.main("hill_kw_192")
