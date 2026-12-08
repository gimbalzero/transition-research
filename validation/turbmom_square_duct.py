"""Square duct (Pirozzoli et al. 2018 DNS, Re*_tau 150-1055), principle unchanged, with tau
the stress field set by the forcing (the laminar stress under the same pressure gradient,
which is exactly the tau used in every parallel flow so far); nearest wall gives d and the
foot-point normalisation. No secondary flows. Diagnostic: the same 2-D solver driven by the
DNS eddy viscosity |<u'v'>,<u'w'>| / |grad U| (not available at 1055) shows how much of the
error is the closure and how much is the missing secondary motion.
    python validation/turbmom_square_duct.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import RegularGridInterpolator as RGI
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import duct

D = Path(__file__).resolve().parents[1] / "data" / "square_duct_dns"
CASES = ((150, 4410), (227, 7000), (519, 17800), (1055, 40000))


def dns_fields(Re):
    d = np.load(D / f"duct_Retau{Re}.npz")
    z = (d["z"] + 1) * Re; y = (d["y"] + 1) * Re
    return d, z, y


def solve_with_nut(Re, nut_dns, z, y, n=110):
    """2-D momentum balance with a prescribed eddy viscosity (same discretisation as duct.solve)."""
    x = duct.grid(Re, n)
    f = RGI((np.r_[0, z], np.r_[0, y]), np.pad(nut_dns, ((1, 0), (1, 0)), mode="constant"), bounds_error=False, fill_value=None)
    X1, X2 = np.meshgrid(x, x, indexing="ij")
    nut = np.maximum(f(np.stack([X2.ravel(), X1.ravel()], -1)).reshape(n, n), 0.0)
    r = duct.solve(Re, n=n, iters=1, nut_fixed=nut)
    return r


lines = ["Re*_tau  Ub+ DNS  | principle: Ub+  Cf err | DNS nu_t (no secondary flow): Ub+  Cf err | grid n=160: Cf err",
         "         wall stress along the wall, z/h = 0.1 0.25 0.5 0.75 1.0 (DNS / principle)"]
for Re, Reb in CASES:
    ub = Reb / (2 * Re)
    r = duct.solve(Re, n=110)
    r2 = duct.solve(Re, n=160)
    d, z, y = dns_fields(Re)
    s = f"{Re:5d}   {ub:6.2f}   | {r['Ub']:6.2f} {100*((ub/r['Ub'])**2-1):+6.1f}% | "
    if np.all(np.isfinite(d["uv"])):
        U = d["U_plus"].astype(float)
        Uz = np.gradient(U, z, axis=0); Uy = np.gradient(U, y, axis=1); g = np.hypot(Uz, Uy)
        nut_d = np.minimum(np.hypot(d["uv"], d["uw"]) / np.maximum(g, 1e-3), 5 * Re)
        rd = solve_with_nut(Re, nut_d, z, y)
        s += f"{rd['Ub']:6.2f} {100*((ub/rd['Ub'])**2-1):+6.1f}%   "
    else:
        s += "  (no shear stresses in the DNS file)    "
    s += f"| {100*((ub/r2['Ub'])**2-1):+6.1f}%"
    lines.append(s)
    tw_d = d["U_plus"][:, 0].astype(float) / y[0]          # along z, wall y = 0
    zs = np.array([0.1, 0.25, 0.5, 0.75, 1.0]) * Re
    lines.append("         " + " ".join(f"{np.interp(q, z, tw_d):.2f}/{np.interp(q, r['x'], r['tw']):.2f}" for q in zs))
    print("\n".join(lines[-2:]), flush=True)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
