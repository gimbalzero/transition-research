"""Result 112 (copy of the Result 106 script, Result 52 column, turbmom_r112_* files), configuration R2y: space only, caps as R1 (every listed cap x10).  Refined grids with the same end
points (R106.md R2y): bl.make_grid 639, klbl 639, rans1d.grid n' = 2n - 1 per solver (Principle and Result 61
600 -> 1199, k-w 400 -> 799, S-A 400 -> 799), sim_n 2001, kkh_n 2401, r52_ml_n 2401, mix_n 1601, kl_n 3199,
kl_sim_n 4001, kl_mix (4801, 9601), Result 61 similarity nxi 12000 and max_step 1e-3, marched wake
y = [linspace(0, 3, 601), 3 geomspace(1, 3000, 599)[1:]].  Every in-scope job with a solver.  The final states of the
non-marched solvers are saved (turbmom_r112_R2y_states.npz) for the R5 warm starts; the committed copy is pruned to
the jobs R5 ran (RN.load_states / save_states on its 'triggers'), 0.2 MB instead of 9.5 MB.

    python validation/turbmom_r112_R2y.py [--jobs 4]   -> .log, .json, _states.npz
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r112_common as C  # noqa: E402
import turbmom_r112_run_common as RN  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    RN.run_config("R2y", lambda c, k, x: True, "space only (refined grids, same end points), caps as R1", save=True,
                  processes=a.jobs)
