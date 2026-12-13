"""Supersonic square duct (Modesti, Pirozzoli & Grasso 2019, IJHFF 76; newton.dma.uniroma1.it/supduct):
the duct of Result 19 and the variable-property closure + energy of Result 22 combined, nothing
refitted (omega = 0.683 as fitted to the channel/pipe DNS mu(T) in Result 22).
Inputs: M_b and the mass-flux Reynolds number Re_b = 2 Re*_tau <rho^ u+> (from the DNS fields).
Predicted: Re*_tau (drag), centreline density, and the wall-stress distribution.
    python validation/turbmom_supersonic_duct.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.compressible_duct import solve
from turbmom.data import _numeric_rows

D = Path(__file__).resolve().parents[1] / "data" / "supduct_dns"
CASES = [("D15A", 1.5, 228, 64), ("D15B", 1.5, 507, 128), ("D3", 3.0, 483, 128)]
lines = ["case  M_b  Re_b(mass) | Re*_tau DNS model err | Cf err | rho_c/rho_w DNS model | tau_w(z/h=0.1)/tau*_w DNS model | n"]
centre = []
for name, M, Ret, N in CASES:
    a = _numeric_rows(D / f"{name}.dat")
    y = a[:N, 0]; z = a[::N, 1]
    rho = a[:, 2].reshape(N, N); u = a[:, 3].reshape(N, N)           # [iz, iy], y fastest
    yy = y + 1; zz = z + 1                                           # distance from the walls, 0..1
    # quadrant averages (cell centres given; extend to the wall with u = 0, rho = rho_w = 1 and to the centre by symmetry)
    ye = np.concatenate([[0], yy, [1]]); ze = np.concatenate([[0], zz, [1]])
    def ext(f, wallval):
        g = np.pad(f, 1, mode="edge"); g[0, :] = wallval; g[:, 0] = wallval
        return g
    R_ = ext(rho, 1.0); U_ = ext(u, 0.0)
    avg = lambda f: np.trapezoid(np.trapezoid(f, ye, axis=1), ze)
    m = avg(R_ * U_); rb = avg(R_); ub = m / rb
    Re_b = 2 * Ret * m
    cf_d = 2 / (rb * ub**2)
    # wall stress along the bottom wall at z/h = 0.1 (from the wall) from the first two points
    iz = np.argmin(np.abs(zz - 0.1))
    tw_d = u[iz, 0] / (yy[0] * Ret)                                  # mu_w = 1 in wall units
    # Historical table reports whole units, truncated, using T/Tw = rho_w/rho.
    rc = rho[-1, -1]
    centre.append(f"{name} {int(Ret * np.sqrt(rc) / (1 / rc)**0.683)}")
    for n in (100, 140):
        r = solve(Re_b, M, 0.95 * Ret, n=n)
        e = r["eta"]; i1 = np.argmin(np.abs(e - 0.1))
        lines.append(f"{name:5s} {M:3.1f} {Re_b:7.0f}   | {Ret} {r['Re_tau']:6.1f} {100*(r['Re_tau']/Ret-1):+5.1f}% | "
                     f"{100*(r['Cf']/cf_d-1):+5.1f}% | {rho[-1,-1]:.3f} {r['rho'][-1,-1]:.3f} | {tw_d:.2f} {r['tw'][i1]:.2f} | {n}")
        print(lines[-1], flush=True)
# The last two lines identify historical comparison runs, not outputs of solve().
lines.extend([
    "Semi-local Re_tau* at the centre, Re*_tau sqrt(rho_c)/mu_c with mu = T^0.683: " + ", ".join(centre) + ".",
    "Reference errors from the single-axis tests: incompressible duct Re*_tau 519 -9.2% (isotropic ceiling -7.4%),",
    "supersonic channel/pipe at Re_tau* ~ 145 +8% to +14% (low-Re offset, Result 23).",
])
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
