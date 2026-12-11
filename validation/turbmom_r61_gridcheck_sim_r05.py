"""Result 61 grid check, part 5: the round jet's Picard cycle at relax 0.05, two resolutions (reports/turbmom_ops/r61_gridcheck.md).

Part 4 (turbmom_r61_gridcheck_sim.log) shows a period-4 cycle of the round-jet Picard iterate at relax 0.2, whose
amplitude shrinks with relax. This script runs the scorecard's call (validation/turbmom_r61_gridcheck_common.py; rule and
constants unchanged) at relax 0.05 for 650 iterates at g1 (max_step 2e-3, nxi 6000) and g2 (1e-3, 12000), and prints
the band of the last 100 iterates; with parts 4's relax 0.2 and 0.1 bands it locates the limit relax -> 0.

    python validation/turbmom_r61_gridcheck_sim_r05.py > validation/turbmom_r61_gridcheck_sim_r05.log
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r61_gridcheck_common as C  # noqa: E402

G = {"g1": (2e-3, 6000), "g2": (1e-3, 12000)}


def run(g):
    r = C.sym("round_jet", *G[g], 650, 0.05)
    r["g"] = g
    return r


if __name__ == "__main__":
    R = {r["g"]: r for r in C.pool_map(run, [("g2",), ("g1",)], procs=2)}
    print(__doc__.split("\n\n")[0])
    print("band: round jet 0.086-0.102")
    for g in ("g1", "g2"):
        S = np.array(R[g]["S_hist"]); wo = np.array(R[g]["wo_hist"])
        print(f"   {g}: stop test met {R[g]['converged']}; iterates {R[g]['n_it']}")
        for a in (350, 450, 550):
            t = S[a:a + 100]
            print(f"      iterates {a}-{a + 100}: S min {t.min():.6f} max {t.max():.6f} mean {t.mean():.6f}"
                  f"; inner-peak iterates {int(np.sum(wo[a:a + 100] < 0.6))}/100")
    m = [float(np.mean(R[g]["S_hist"][550:650])) for g in ("g1", "g2")]
    print(f"   mean of iterates 550-650, g1 / g2: {m[0]:.6f} / {m[1]:.6f} ({100 * (m[1] / m[0] - 1):+.3f}%)")
    json.dump({g: v for g, v in R.items()}, open(Path(__file__).with_suffix(".json"), "w"), indent=0)
