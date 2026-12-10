"""Derivation D24 (reports/turbmom_derivations.md): with D23's length pair (transport and dissipation lengths equal
away from the wall), does the boundary layer take the mixing layer's outer length?
Mixing layer needs 0.707 T for both lengths (D20, Result 74 constants).  Here: zero-pressure-gradient boundary layer,
Result 88 solver, 1/L^2 = 1/(1.43y)^2 + 1/(fT)^2, 1/L_eps^2 = 1/(2.86y)^2 + 1/(fT)^2, T = its stress width.
Post hoc (the factor comes from the mixing layer, not from this flow, but the data were seen in D10 and D20)."""
import sys
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
from turbmom import klbl
import turbmom_r88_bl_march as R

_w = klbl.width


def job(a):
    fac, n, dxf, start = a
    klbl.width = lambda y, u, nut: fac * _w(y, u, nut)
    y, u, k = R.inflow(start, n)
    with np.errstate(all="ignore"):
        r = klbl.march(u, k, y, R.END, a1=None, dx_frac=dxf, kinf=1e-8, const=dict(eps_cap=1.0))
    return a, dict(Rt=r["Re_theta"], cf=r["cf"], H=r["H"])


if __name__ == "__main__":
    tgt = {s: R.dns(s)[1] for s in R.STATIONS}
    f = 2 ** -0.5
    jobs = [(f, 320, 0.02, "0670"), (f, 640, 0.01, "0670"), (f, 320, 0.01, "1000"), (1.0, 320, 0.02, "0670"), (0.8, 320, 0.02, "0670")]
    with Pool(4) as pool:
        res = dict(pool.map(job, jobs))
    print("error % at the DNS stations (factor on T, grid, step, inflow station)")
    print("   Re_theta                      " + " ".join(f"{tgt[s]['Re_theta']:6.0f}" for s in R.STATIONS))
    for j in jobs:
        for q in ("cf", "H"):
            e = [100 * (float(np.interp(tgt[s]["Re_theta"], res[j]["Rt"], res[j][q])) / tgt[s][q] - 1) for s in R.STATIONS]
            print(f"   {j[0]:.3f} n{j[1]} dx{j[2]} in{j[3]} {q:2s}   " + " ".join(f"{v:+6.2f}" for v in e))
