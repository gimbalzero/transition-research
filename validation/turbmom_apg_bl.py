"""Held-out test: adverse-pressure-gradient boundary layers (Bobke et al. 2017), every constant frozen.

Each case is marched from its station at x = 347 (Re_theta ~ 630, past the trip) with the measured
U_e(x), and c_f(x) is compared with the LES downstream:
  capped stress length with the turbulent-edge cap: kappa, A, p from channel; edge c = 1.118 delta99
         from ONE zero-pressure-gradient station (a-priori, Re_theta 2001)
  sa     Spalart-Allmaras, standard constants
  lag    lagged stress length without the cap (Result 14; lam = 9.61 from one ZPG station)

    python validation/turbmom_apg_bl.py -> .log, .json
"""
import json, os, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import bl

DATA = Path(__file__).resolve().parents[1] / "data" / "apg_bl_dns"
LAM = 9.61
X0, X1 = float(os.environ.get("APG_X0", "347")), 2300.0   # data units; the end of the domain carries the fringe
XS = [x for x in [600, 900, 1200, 1500, 1800, 2100, 2300] if x > X0 + 100] if X0 > 347 else [600, 900, 1200, 1500, 1800, 2100, 2300]
lines, out = [], {}
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    d = np.load(DATA / f"bobke2017_{case}.npz")
    nu = float(d["nu"][0]); x = d["x"]
    j = int(np.argmin(np.abs(x[d["idx"]] - X0))); i0 = int(d["idx"][j]); x0 = float(x[i0])
    # solver units: nu = 1, velocities as in the data, lengths / nu
    ue_s = lambda xs, x=x, x0=x0, nu=nu, Ue=d["Ue"]: float(np.interp(x0 + xs * nu, x, Ue))
    y = bl.make_grid(ymax=4.0e5)
    yd = d["y"][j].astype(float) / nu; Ud = d["U"][j].astype(float); uvd = d["uv"][j].astype(float)
    u0 = np.interp(y, yd, Ud, right=Ud[-1]); u0[-1] = ue_s(0.0)
    S = np.gradient(Ud, yd); nutd = np.where(S > 1e-9, -uvd / np.maximum(S, 1e-9), 0.0)
    nutd[yd > 1.3 * d["delta99"][i0] / nu] = 0.0
    nut0 = np.interp(y, yd, np.maximum(nutd, 0.0), right=0.0)
    xs_rec = [(xx - x0) / nu for xx in XS]
    res = {}
    LD = os.environ.get("APG_LOCALDAMP", "0") == "1"
    slkw = dict(cap=1.118, kappa=0.401, A=25.2, p=0.639, s=0.5) if LD else dict(cap=1.118)
    for cl, kw in (("stress_length", slkw), ("sa", {})) + ((("lag", dict(lam=LAM)),) if X0 == 347.0 else ()):
        try:
            r = bl.march(u0, nut0, y, None, closure=cl, closure_kw=kw, ue=ue_s, x_end=(X1 - x0) / nu, dx_frac=0.02)
            xm = x0 + r["x"] * nu
            res[cl] = [float(np.interp(xx, xm, r["cf"])) for xx in XS]
        except Exception as e:                                   # report, do not hide
            res[cl] = [float("nan")] * len(XS); lines.append(f"{case} {cl} failed: {e!r}")
    cf_les = [float(np.interp(xx, x, d["Cf"])) for xx in XS]
    beta = [float(np.interp(xx, x, d["beta"])) for xx in XS]
    out[case] = dict(x=XS, cf_les=cf_les, beta=beta, **res)
    lines.append(f"== {case}   x: " + " ".join(f"{xx:7d}" for xx in XS))
    lines.append("   beta      " + " ".join(f"{b:7.2f}" for b in beta))
    lines.append("   cf LES    " + " ".join(f"{c*1e3:7.3f}" for c in cf_les) + "  (x1e-3)")
    for cl in res:
        lines.append(f"   {cl[:6]:6s} err " + " ".join(f"{100*(m/c-1):+6.1f}%" for m, c in zip(res[cl], cf_les)))
    print("\n".join(lines[-(3 + len(res)):]), flush=True)
SUF = ("" if X0 == 347.0 else f"_x0{X0:.0f}") + ("_localdamp" if os.environ.get("APG_LOCALDAMP", "0") == "1" else "")
Path(__file__).with_name(Path(__file__).stem + SUF + ".log").write_text("\n".join(lines) + "\n")
Path(__file__).with_name(Path(__file__).stem + SUF + ".json").write_text(json.dumps(out, indent=1))
