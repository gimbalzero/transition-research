"""Result 61 grid check, part 4: the starred similarity rows, round jet and plane wake (reports/turbmom_ops/r61_gridcheck.md).

In turbmom_scorecard_k_r61.log the round jet (S 0.0855*) and plane wake (S 0.0663*) carry '*': unify.symmetric reached
its iteration cap (900) without meeting its stop test (relative change < 1e-6 in S, Y_v, w_o and r_o). The scorecard's
r52-path similarity job ignores sim_n, so its coarse configuration repeats the same resolution and the grid check never
tested these rows. This script runs the scorecard's call (validation/turbmom_r61_gridcheck_common.py; rule and constants
unchanged) at two resolutions, g1 (max_step 2e-3, nxi 6000: the scorecard's) and g2 (1e-3, 12000), relax 0.2 (the
scorecard's) with 300 iterates, and the round jet at relax 0.1 (g1, 600 iterates); it prints the tail of the Picard
iterates, their period, min/max/mean over the last 40, and which stress peak holds the production site.

    python validation/turbmom_r61_gridcheck_sim.py > validation/turbmom_r61_gridcheck_sim.log
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r61_gridcheck_common as C  # noqa: E402

G = {"g1": (2e-3, 6000), "g2": (1e-3, 12000)}
JOBS = [("round_jet", "g1", 0.1, 600), ("round_jet", "g2", 0.2, 300), ("plane_wake", "g2", 0.2, 300),
        ("round_jet", "g1", 0.2, 300), ("plane_wake", "g1", 0.2, 300)]


def run(kind, g, relax, iters):
    r = C.sym(kind, *G[g], iters, relax)
    r["g"] = g
    return r


def report(r, last=40):
    S = np.array(r["S_hist"]); wo = np.array(r["wo_hist"]); t = S[-last:]
    p = C.period(S, 1e-6 * S[-1])
    print(f"   {r['kind']:<10} {r['g']} relax {r['relax']:<4g} iterates {r['n_it']:<4d} stop test met {r['converged']}")
    print(f"      last {last}: S min {t.min():.6f} max {t.max():.6f} mean {t.mean():.6f}; spread {(t.max() - t.min()) / t.mean():.1e}"
          f"; period {p if p else 'none (< 40 or drifting)'}; last S {S[-1]:.6f}")
    print(f"      w_o_new/w_max over the last {last}: " + ", ".join(f"{v:.3f}" for v in sorted(set(np.round(wo[-last:], 3))))
          + f"; relative change of w_o_new between iterates up to {np.max(np.abs(np.diff(wo[-last:]) / wo[-last:-1])):.1e}")
    k = max(p, 4) if p else 8
    print("      final cycle (S / w_o_new/w_max): " + "  ".join(f"{a:.5f}/{b:.3f}" for a, b in zip(S[-k:], wo[-k:])))
    return dict(min=float(t.min()), max=float(t.max()), mean=float(t.mean()), period=p)


if __name__ == "__main__":
    R = C.pool_map(run, JOBS, procs=3)
    R = {(r["kind"], r["g"], r["relax"]): r for r in R}
    print(__doc__.split("\n\n")[0])
    print("bands: round jet 0.086-0.102, plane wake 0.060-0.105; scorecard values 0.0855* and 0.0663* (relax 0.2, 900 iterates, g1)")
    print()
    B = {}
    for key in (("plane_wake", "g1", 0.2), ("plane_wake", "g2", 0.2), ("round_jet", "g1", 0.2), ("round_jet", "g2", 0.2),
                ("round_jet", "g1", 0.1)):
        B[key] = report(R[key])
    print()
    pw = [B[("plane_wake", g, 0.2)]["mean"] for g in ("g1", "g2")]
    print(f"plane wake g1 / g2 mean of last 40: {pw[0]:.6f} / {pw[1]:.6f} ({100 * (pw[1] / pw[0] - 1):+.3f}%)")
    rj = [B[("round_jet", g, 0.2)] for g in ("g1", "g2")]
    print(f"round jet relax 0.2 band g1 {rj[0]['min']:.5f}-{rj[0]['max']:.5f}, g2 {rj[1]['min']:.5f}-{rj[1]['max']:.5f}")
    json.dump({f"{k[0]}_{k[1]}_{k[2]:g}": v for k, v in R.items()}, open(Path(__file__).with_suffix(".json"), "w"), indent=0)
