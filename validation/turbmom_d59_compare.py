"""D59 diagnostic (existing scored models only; no new law): the Principle and K2B (scorecard SC.k2(1.0, damped=True),
free-shear part) in the self-similar plane jet, round jet and plane wake. Prints S at two grids, and across xi the
scaled eddy viscosity N = nu_t/(U_s y_1/2), the effective mixing length l_eff/y_1/2 = sqrt(N/|f'|) (both grids), and (K2B) the
energy K = k/U_s^2 and its stress-weighted width W."""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG, scorecard as SC  # noqa: E402

m = SC.k2(1.0, damped=True)
XS = (0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0)


def k2b(kind, n):
    kl = dict(C=m["C"], CD=m["CD"], sk=m.get("sk", 1.0))
    if kind in ("plane_jet", "round_jet"):
        kl["cn"] = m["cn"]
    if kind == "round_jet":
        kl["G"] = m["G"]
    return SG.similarity(kind, closure="kl", kl=kl, L=SC.KL_DOM[kind], n=n, init=None, **SC.KL_SIM)


def prof(r, name):
    xi, f, N = r["xi"], r["f"], r["N"]
    fp = np.gradient(f, xi)
    le = np.sqrt(N / np.maximum(np.abs(fp), 1e-12))
    row = []
    for x in XS:
        i = int(np.argmin(np.abs(xi - x)))
        row.append(f"xi {x:4.2f}: N {N[i]:.4f} l_eff {('%.3f' % le[i]) if abs(fp[i]) > 1e-3 else '  inf'}")
    print(f"  {name}: " + " | ".join(row))
    return le


for kind in ("plane_jet", "round_jet", "plane_wake"):
    p1, p2 = (SG.similarity(kind, closure="principle", n=n, iters=1500, init=None) for n in (1001, 2001))
    k1, k2_ = k2b(kind, 1001), k2b(kind, 2001)
    print(f"{kind}: Principle S {p1['S']:.4f} / {p2['S']:.4f}  (n 1001/2001);  K2B S {k1['S']:.4f} / {k2_['S']:.4f}"
          f"  (conv {k1['converged']}/{k2_['converged']})")
    prof(p1, "Principle n1001")
    prof(p2, "Principle n2001")
    prof(k1, "K2B n1001      ")
    prof(k2_, "K2B n2001      ")
    if "K" in k1:
        K = k1["K"]; xi = k1["xi"]
        print(f"  K2B: K(0) {K[0]:.4f}, K max {K.max():.4f} at xi {xi[int(np.argmax(K))]:.2f}; W (stress-weighted width) "
              f"{k1.get('W', float('nan')):.3f}" if np.isscalar(k1.get('W', 0.0)) else f"  K2B: K(0) {K[0]:.4f}")
    # momentum-advection share: S*int w over [0,1] for the two models at their own S (integral of the stress budget)
