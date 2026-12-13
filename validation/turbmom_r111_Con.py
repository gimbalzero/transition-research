"""Result 111, configuration Con: control C-all, option on: I1's cfg (bl_edge interp, caps as R1) on every column except Result 61, ZPG and\nAPG jobs.  The option reaches only the r52 path; stop rule 1 compares this with Coff bit for bit.

    python validation/turbmom_r111_Con.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r111_common as Q  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    cfg, mult, out = Q.run_cfg("Con", lambda c, k, x: c != Q.R61, processes=a.jobs)
    Q.write("Con", cfg, mult, out, "C-all option on: every other column's ZPG/APG jobs with I1's cfg (bl_edge interp), caps as R1")
