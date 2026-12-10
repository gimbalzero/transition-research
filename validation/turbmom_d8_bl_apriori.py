"""Derivation D8 (reports/turbmom_derivations.md): a-priori check of the D7 length in flat-plate boundary layers.
DNS only (Schlatter & Orlu 2010).  W = integral of total stress dy / wall stress (the same one-sided definition, now a
property of the solution, not of the geometry).  L_k = nu_t/(C sqrt(k)) against 1/L^2 = 1/(1.43 y)^2 + 1/W^2."""
import sys, glob
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
import turbmom_d5_width_length as D5
C, LW = 0.1374, 1.4292
if __name__ == "__main__":
    E = (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8)
    print("y/d99                      " + " ".join(f"{e:6.2f}" for e in E))
    for f_ in sorted(glob.glob(str(ROOT / "data/bl_dns/vel_*_dns.prof"))):
        a = D5.rows(f_)
        eta, yp = a[:, 0], a[:, 1]; Re = yp[1] / eta[1]
        k = 0.5 * (a[:, 3]**2 + a[:, 4]**2 + a[:, 5]**2); uv = np.abs(a[:, 6]); S = a[:, 12]
        tau = S + uv
        W = np.trapezoid(tau, yp) / Re                      # in units of d99 (tau_wall = 1)
        with np.errstate(divide="ignore", invalid="ignore"):
            Lk = uv / np.maximum(S, 1e-12) / (C * np.sqrt(k)) / Re
        d = [float(np.interp(e, eta[1:], Lk[1:])) for e in E]
        r = [((LW * e) ** -2 + W ** -2) ** -0.5 for e in E]
        print(f"Re_tau {Re:5.0f} W/d99 {W:.3f} DNS  " + " ".join(f"{v:6.3f}" for v in d))
        print(f"{'':24s}rule " + " ".join(f"{v:6.3f}" for v in r) + "  error % " + " ".join(f"{100*(p/q-1):+.0f}" for p, q in zip(r, d)))
