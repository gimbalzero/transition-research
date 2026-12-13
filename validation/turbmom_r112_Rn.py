"""Result 112 (copy of the Result 106 script, Result 52 column, turbmom_r112_* files), configuration Rn: Result 52 ZPG and APG on the primary grid with the edge cap's delta99 read by
bl._delta99_interp (interpolated) instead of the node read bl.delta99; caps as R1.  Diagnostic only, never scored.

    python validation/turbmom_r112_Rn.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r112_common as C  # noqa: E402
import turbmom_r112_run_common as RN  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    RN.run_config("Rn", lambda c, k, x: c == "Result 52" and k in ("zpg", "apg"),
                  "Result 52 ZPG/APG, interpolated delta99 in the edge cap, primary grid, caps as R1", processes=a.jobs)
