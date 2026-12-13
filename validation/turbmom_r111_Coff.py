"""Result 111, configuration Coff: control C-all, option absent: the same jobs as Con with bl_edge not set (base commit, caps as\nR1); the comparison for stop rule 1.

    python validation/turbmom_r111_Coff.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r111_common as Q  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    cfg, mult, out = Q.run_cfg("Coff", lambda c, k, x: c != Q.R61, processes=a.jobs)
    Q.write("Coff", cfg, mult, out, "C-all option absent: every other column's ZPG/APG jobs, bl_edge not set, caps as R1")
