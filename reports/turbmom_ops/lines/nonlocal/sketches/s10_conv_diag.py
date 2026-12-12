"""S10 convergence diagnostic: S_drift and last S iterates of the k-omega similarity solve (default iters/tol)."""
import sys, pathlib
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[5]; sys.path.insert(0, str(ROOT / "src"))
from turbmom.sigma import similarity
for kind in ("plane_jet", "plane_wake", "round_jet"):
    r = similarity(kind, closure="komega", n=1001)
    print("%-10s n 1001 iters %d converged %s S %.5f S_drift(last 200) %.2e S_last %s" % (
        kind, r["iters"], r["converged"], r["S"], r["S_drift"], " ".join("%.5f" % v for v in r["S_last"])), flush=True)
