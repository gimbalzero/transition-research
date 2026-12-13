"""Result 111, configuration I0: interpolated edge read, primary grid (bl_n 320, zpg_dx and apg_dx 0.02), R0 caps (solver defaults).

    python validation/turbmom_r111_I0.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r111_common as Q  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    cfg, mult, out = Q.run_cfg("I0", lambda c, k, x: c == Q.R61, processes=a.jobs)
    Q.write("I0", cfg, mult, out, "Result 61 ZPG/APG, interpolated delta99 in the edge cap, primary grid, R0 caps")
