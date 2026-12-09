"""Result 60, mixing-layer grid check (added after the scorecard showed n 1201 -> 2401 changing S by ~10%):
unify.mixing_layer at n = 1201, 2401, 4801 for the rule (r60, beta 0.6035) and for Result 52's form
(geometric W, beta 0.3906; = D3 in the mixing layer), r = 0.6, and r = 0 and 0.9 at n 4801 for the rule.

    .venv/bin/python validation/turbmom_unify_entrain_mlgrid.py -> .log alongside
"""
import sys
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import unify  # noqa: E402

BETA, BETA_G = 0.6035, 0.3906


def job(a):
    rr, n, r60 = a
    m = unify.mixing_layer(BETA if r60 else BETA_G, rr, n=n, r60=r60)
    return a, (m["S"], m["converged"], m["iters"])


if __name__ == "__main__":
    jobs = [(0.6, n, r) for n in (1201, 2401, 4801) for r in (True, False)] + [(0.0, 4801, True), (0.9, 4801, True)]
    with Pool(4) as p:
        R = dict(p.imap_unordered(job, sorted(jobs, key=lambda j: -j[1])))
    L = ["mixing layer S against grid n (pseudo-time to residual 1e-9; conv = converged, iters)"]
    for rr in (0.6,):
        for r in (True, False):
            L.append(f"r={rr} {'Result 60' if r else 'Result 52 form (geometric W)':30s} " +
                     "  ".join(f"n{n}: {R[(rr, n, r)][0]:.4f} ({R[(rr, n, r)][1]}, {R[(rr, n, r)][2]})" for n in (1201, 2401, 4801)))
    for rr in (0.0, 0.9):
        L.append(f"r={rr} Result 60 n4801: {R[(rr, 4801, True)][0]:.4f} ({R[(rr, 4801, True)][1]}, {R[(rr, 4801, True)][2]})")
    print("\n".join(L)); Path(__file__).with_suffix(".log").write_text("\n".join(L) + "\n")
