"""SMOKE (not a result, no number enters a score): turbulent runs of the SU2 patches 0004 and 0005 on NON-ROW parameters.

Claims examined (all on a laminar-to-turbulent plane channel, forced by a pressure drop, 2-D slab, rho = 1):
  A. For an eddy-viscosity model the fully developed spanwise-rotating channel is the non-rotating channel: Coriolis
     enters only through the mean flow, so U(y) does not change and the wall-normal pressure carries -2 Omega U.
     Checked for S-A (no correction) and SST (V1994m, vorticity production, the B1D reference form).
  B. S-A with SA_OPTIONS= ROTATION: the correction uses the absolute vorticity (SA_ROT_FRAME_VORTICITY= ABSOLUTE) or the relative
     vorticity (RELATIVE, the default and the scored form, the model as solved in the rotating frame); the two differ.
  C. KW2006 on a blowing wall: the Wilcox (2008) Eqs. 17-18 omega condition (TRANSPIRATION_OMEGA_MASS_TRANSFER= YES)
     changes the wall omega and the run completes.
Non-row parameters: nu = 1e-4, h = 1, force G = 1.6e-3 (u_tau about 0.04, Re_tau about 400), Omega = 0.4; blowing v/u_tau = 0.1.
Run from the repository root: python -I validation/turbmom_b1d_su2_patches_smoke.py
"""
import math
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import su2_patch_checks as c  # noqa: E402

W = Path(tempfile.mkdtemp(prefix="su2_patch_smoke_"))
h, nu, G, Om, dx = 1.0, 1e-4, 1.6e-3, 0.4, 0.25
OK = True


def run(name, model, ny=96, **kw):
    d = W / name
    d.mkdir()
    c.write_mesh(d / "m.su2", c.two_wall_nodes(ny, h, 3.5), dx)
    c.write_cfg(d / "run.cfg", model=model, nu=nu, mesh="m.su2", dx=dx, dp=G * 4 * dx, uinit=0.6, iters=20000, cfl=200,
                conv=-10, **kw)
    rc = c.run(d)
    global OK
    if rc != 0:
        OK = False
        print(f"  RUN FAILED {name}")
    last = (d / "history.csv").read_text().splitlines()[-1].split(",")
    return c.profile(d / "restart.csv"), last[3].strip(), d


def bulk(p):
    return np.trapezoid(p["u"], p["s"]) / (2 * h)


print("A. S-A (no correction) and SST: U(y) with and without rotation (SMOKE)")
trend = []
for model, nys in (("SA", (48, 96, 192)), ("SST", (96,))):
    for ny in nys:
        p0, r0, _ = run(f"{model}_Ro0_{ny}", model, ny)
        p1, r1, _ = run(f"{model}_Ro_{ny}", model, ny, coriolis=Om)
        ub0, ub1 = bulk(p0), bulk(p1)
        dU = np.abs(p1["u"] - p0["u"]).max() / p0["u"].max()
        # wall-normal pressure: exact consequence for the converged U of the rotating run
        dp = p1["p"] - p1["p"][0]
        pe = -2.0 * Om * np.concatenate([[0.0], np.cumsum(0.5 * (p1["u"][1:] + p1["u"][:-1]) * np.diff(p1["s"]))])
        dpe = np.abs(dp - pe).max() / np.ptp(pe)
        Ro = 2 * Om * h / ub0
        if model == "SA":
            trend.append(dU)
        print(f"  {model} ny {ny:3d}: U_b(Omega=0) {ub0:.6f}, U_b(Omega={Om}) {ub1:.6f} (Ro_b = 2 Omega h / U_b = {Ro:.2f});"
              f" max|dU|/U_cl {dU:.2e}; max|dp - (-2 Omega int U)|/range {dpe:.2e}")
        OK &= dpe < 5e-3
        if model == "SST":
            OK &= dU < 3e-3
o = c.order(trend)
print(f"  S-A: the rotating/non-rotating difference falls with the grid, observed order {o[0]:.2f}, {o[1]:.2f}"
      " (numerical, not physical)")
OK &= trend[-1] < 5e-4 and min(o) > 1.5

print("B. S-A with SA_OPTIONS= ROTATION (SMOKE)")
q0, _, _ = run("SAR_Ro0", "SA", sa_rot=True)
qa, _, _ = run("SAR_abs", "SA", sa_rot=True, coriolis=Om, coriolis_abs=True)
qr, _, _ = run("SAR_rel", "SA", sa_rot=True, coriolis=Om)   # default: SA_ROT_FRAME_VORTICITY= RELATIVE
print(f"  U_b: Omega=0 {bulk(q0):.6f}; Omega, relative vorticity {bulk(qr):.6f}; Omega, absolute vorticity {bulk(qa):.6f}")
dr = np.abs(qr["u"] - q0["u"]).max() / q0["u"].max()
da = np.abs(qa["u"] - q0["u"]).max() / q0["u"].max()
print(f"  max|U - U(Omega=0)|/U_cl: relative-vorticity form {dr:.2e}, absolute-vorticity form {da:.2e}")
OK &= dr < 3e-3 and da > 1e-2
print(f"  relative form reproduces the non-rotating answer, absolute form differs: {dr < 3e-3 and da > 1e-2}")

print("C. KW2006 on a blowing wall, Wilcox surface mass-transfer omega on and off (SMOKE)")
vw = 0.1 * 0.04
res = {}
for tag, flag in (("off", False), ("on", True)):
    p, r, d = run(f"KW_blow_{tag}", "KW2006", transp={"lo": vw, "hi": -vw},
                  extra=[f"TRANSPIRATION_OMEGA_MASS_TRANSFER= {'YES' if flag else 'NO'}"])
    h_, a = c.table(d / "restart.csv")
    s = a[:, h_.index("y")]
    om = a[:, h_.index("Omega")] if "Omega" in h_ else None
    w0 = a[np.abs(s) < 1e-12, h_.index("Omega")].mean() if om is not None else float("nan")
    res[tag] = (bulk(p), w0)
    print(f"  mass-transfer omega {tag}: U_b {bulk(p):.6f}, wall omega {w0:.6e}")
OK &= res["on"][1] != res["off"][1]
print(f"  wall omega differs between on and off: {res['on'][1] != res['off'][1]}")

print()
print("SMOKE COMPLETE (no number is a result)" if OK else "SMOKE FAILED")
shutil.rmtree(W, ignore_errors=True)
sys.exit(0 if OK else 1)
