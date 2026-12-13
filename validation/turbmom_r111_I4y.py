"""Result 111, configuration I4y: as I1 on bl_n 1279 (reported only, no label), caps as R1.

    python validation/turbmom_r111_I4y.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r111_common as Q  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    cfg, mult, out = Q.run_cfg("I4y", lambda c, k, x: c == Q.R61, processes=a.jobs)
    Q.write("I4y", cfg, mult, out, "Result 61 ZPG/APG, interpolated edge read, bl_n 1279, caps as R1")
