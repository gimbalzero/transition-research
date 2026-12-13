"""Result 111, configuration I2x: as I1 with zpg_dx and apg_dx 0.01, caps as R1.

    python validation/turbmom_r111_I2x.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r111_common as Q  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    cfg, mult, out = Q.run_cfg("I2x", lambda c, k, x: c == Q.R61, processes=a.jobs)
    Q.write("I2x", cfg, mult, out, "Result 61 ZPG/APG, interpolated edge read, zpg_dx and apg_dx 0.01, caps as R1")
