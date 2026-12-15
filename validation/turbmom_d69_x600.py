"""D69 frozen diagnostic (ledger #85). (a) F8 inflow built at x0 = 347 / 450 / 525 (scorecard._apg_inflow's construction
with clip on and the start as a parameter); the Principle (scorecard sigma path) and S-A (bl.march, dx_frac 0.005)
marched to x = 700; C_f error at x = 600 and at x0 + 75. (b) LES momentum-integral residual."""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG, scorecard as SC, bl  # noqa: E402


def inflow(case, xstart):
    d = np.load(ROOT / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
    nu = float(d["nu"][0]); x = d["x"]
    j = int(np.argmin(np.abs(x[d["idx"]] - xstart))); i0 = int(d["idx"][j]); x0 = float(x[i0])
    Ue = d["Ue"]
    ue = lambda xs, x=x, x0=x0, nu=nu, Ue=Ue: float(np.interp(x0 + xs * nu, x, Ue))
    ya = bl.make_grid(ymax=4.0e5)
    yd = d["y"][j].astype(float) / nu; Ud = d["U"][j].astype(float); uvd = d["uv"][j].astype(float)
    lm, up = SC._mixing_length(Ud, uvd, yd)
    ua = np.minimum(np.interp(ya, yd, Ud, right=Ud[-1]), ue(0.0)); ua[-1] = ue(0.0)
    sa = np.interp(ya, yd, up, right=0.0); la = np.interp(ya, yd, lm, right=0.0)
    cut = ya > 1.3 * d["delta99"][i0] / nu
    sa[cut] = 0.0; la[cut] = 0.0
    S = np.gradient(Ud, yd); nutd = np.where(S > 1e-9, -uvd / np.maximum(S, 1e-9), 0.0)
    nutd[yd > 1.3 * d["delta99"][i0] / nu] = 0.0
    nut0 = np.interp(ya, yd, np.maximum(nutd, 0.0), right=0.0)
    return d, nu, x, x0, ue, ya, ua, sa, la, nut0


m = SC.MODELS["principle"]
for case in ("b1n", "m18n"):
    for xs in (347, 450, 525):
        d, nu, x, x0, ue, ya, ua, sa, la, nut0 = inflow(case, xs)
        kw = dict(SC._sig_kw(m), **SC._inflow_kw(m, sa, la))
        h, _ = SG.march(ya, ua, (700 - x0) / nu, "wall", ue, dx_frac=0.02, **kw)
        xp = x0 + np.array([r["x"] for r in h]) * nu; cp = np.array([2 * r["tw"] / r["ue"] ** 2 for r in h])
        r = bl.march(ua, nut0, ya, None, closure="sa", ue=ue, x_end=(700 - x0) / nu, dx_frac=0.005, nu_inf=3.0)
        xsa = x0 + np.array(r["x"]) * nu; csa = np.array(r["cf"])
        e = lambda xq, xm, cm: 100 * (float(np.interp(xq, xm, cm)) / float(np.interp(xq, x, d["Cf"])) - 1)
        print(f"{case} start x0 {x0:.0f}: Principle err x600 {e(600, xp, cp):+.1f}  at x0+75 {e(x0 + 75, xp, cp):+.1f} | "
              f"S-A err x600 {e(600, xsa, csa):+.1f}  at x0+75 {e(x0 + 75, xsa, csa):+.1f}")
print("LES momentum-integral residual r = [dtheta/dx + (H+2) theta/Ue dUe/dx]/(Cf/2) - 1")
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    d = np.load(ROOT / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
    x, th, ds, Ue, Cf = d["x"], d["theta"], d["deltas"], d["Ue"], d["Cf"]
    rhs = np.gradient(th, x) + (ds / th + 2) * th / Ue * np.gradient(Ue, x)
    r = rhs / (Cf / 2) - 1
    def w(a, b):
        mm = (x >= a) & (x <= b); return float(np.mean(r[mm])), float(np.min(r[mm])), float(np.max(r[mm]))
    print(f"  {case}: x 400-700 mean {w(400, 700)[0]:+.3f} (range {w(400, 700)[1]:+.3f} to {w(400, 700)[2]:+.3f}); "
          f"x 1400-1600 mean {w(1400, 1600)[0]:+.3f}")
print("check (added after the frozen run, labelled): C_f of the inflow profile itself on the solver grid vs the LES C_f at x0")
for case in ("b1n", "m18n"):
    for xs in (347, 450, 525):
        d, nu, x, x0, ue, ya, ua, sa, la, nut0 = inflow(case, xs)
        cf0 = 2 * (ua[1] - ua[0]) / (ya[1] - ya[0]) / ue(0.0) ** 2
        print(f"  {case} x0 {x0:.0f}: inflow-profile C_f / LES C_f - 1 = {100 * (cf0 / float(np.interp(x0, x, d['Cf'])) - 1):+.1f}%  "
              f"(first solver node y+ about {ya[1] * float(np.interp(x0, x, d['ut'])) :.2f}); LES beta {float(np.interp(x0, x, d['beta'])):.2f}")
