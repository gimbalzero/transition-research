"""Result 106, configuration Rw: k-w and S-A wall rows on rans1d.grid (channel, pipe, open channel, plane Couette;
not the k-w Couette-Poiseuille rows; S-A has none) on R2y's grid size n' = 2n - 1 = 799 with yp_first 0.025 in place
of 0.05; caps as R1.  Compared with R2y (WALL-y1).  geomspace re-stretches the whole grid, so WALL-y1 is attributed to
the near-wall stretching, not to the first cell alone (parent clarification).

    python validation/turbmom_r106_Rw.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r106_common as C  # noqa: E402
import turbmom_r106_run_common as RN  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    RN.run_config("Rw", lambda c, k, x: c in ("k-w 2006", "S-A") and k == "parallel",
                  "k-w and S-A wall rows, n' = 799, yp_first 0.025, caps as R1", processes=a.jobs)
