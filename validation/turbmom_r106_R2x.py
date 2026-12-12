"""Result 106, configuration R2x: step only, caps as R1, marched rows only (ZPG, APG, marched wake, and the mixing
layers marched through sigma.march with mix_dx: Principle, k-w and S-A columns): zpg_dx 0.01, apg_dx 0.01,
wm_dx 0.005, mix_dx 0.005.

    python validation/turbmom_r106_R2x.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r106_common as C  # noqa: E402
import turbmom_r106_run_common as RN  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    RN.run_config("R2x", lambda c, k, x: C.is_marched(c, k), "step only (marched rows), caps as R1", processes=a.jobs)
