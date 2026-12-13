"""Result 111, configuration I2y: as I1 on R106's R2y grids (bl_n 639), caps as R1.

    python validation/turbmom_r111_I2y.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r111_common as Q  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    cfg, mult, out = Q.run_cfg("I2y", lambda c, k, x: c == Q.R61, processes=a.jobs)
    Q.write("I2y", cfg, mult, out, "Result 61 ZPG/APG, interpolated edge read, R2y grids (bl_n 639), caps as R1")
