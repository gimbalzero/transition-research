"""Result 35: imported stress, a minimal non-local ingredient (src/turbmom/nonlocal_stress.py).

RULE (fixed before any held-out case was solved; see the module docstring):
    sigma - (1/m) d/dy(m C l_g^2 dsigma/dy) = |tau|  over the whole flow; sigma_self the same in
    each wall's own region with zero flux at its zero-stress surface;
    tau_eff = max(|tau| + sigma - sigma_self, 0) / tau_w,own replaces tau in the principle.
    l_g = the principle's length without the stress factor (kappa d D (r/r_w)^q x edge cap).
ONE new constant C, fixed on ONE designated case: the wall-jet inner layer at x/b = 100 only
(ERCOFTAC 055 LDV), matching U+(y0) with the measured stress profile. Then frozen for:
    (1) channel, pipe, Couette, open channel (scorecard set), (2) the other five wall-jet stations,
    (3) the 16 held-out Orlandi 2025 annuli (+ the 4 Zhao annuli), (4) Couette-Poiseuille CP0.
Comparison variant (also one constant, same calibration): plain smoothing, tau_eff = sigma/tau_w
(no mirror subtraction), to show what the subtraction is for.

Wall jet: GIVEN the measured total stress (as Result 33, row (m)): the source |tau| is the measured
stress over the whole measured profile (inner layer and outer jet layer, up to the last LDV point);
the inner region is [0, y0]; the momentum balance is integrated from the wall to y0 with the measured
stress. delta_e = 1%-of-U_max height of the measured profile (as in the principle's wall jet).

    python validation/turbmom_nonlocal_import.py [calib|all] -> turbmom_nonlocal_import.log
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import CONST  # noqa: E402
from turbmom import nonlocal_stress as NL  # noqa: E402
from turbmom.walljet import edge  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data" / "wall_jet_ercoftac"
NU = 1.041e-6
K, A, P = CONST["kappa"], CONST["A"], CONST["p"]
CAL_STATION = 100


def load(i):
    txt = (D / f"table{i}.dat").read_text().splitlines()
    hdr = " ".join(txt[:12])
    get = lambda key: float(hdr.split(key)[1].split("=")[1].split()[0])
    rows = [list(map(float, l.split())) for l in txt if l.strip() and not l.startswith("#")]
    rows = np.array([r for r in rows if len(r) == 6])
    rows = rows[np.argsort(rows[:, 0])]
    return dict(xb=get("x/b"), ut=get("utau"), ymax=get("Ymax") * 1e-3, y=rows[:, 0] * 1e-3,
                U=rows[:, 1], uv=rows[:, 5])


def walljet_setup(i):
    """Measured stress and geometry of one station, in wall units (same reduction as
    validation/turbmom_wall_jet_inner.py)."""
    d = load(i)
    ut = d["ut"]; yp = d["y"] * ut / NU; Up = d["U"] / ut; uvp = d["uv"] / ut**2
    _, ui = np.unique(yp, return_index=True); yp, Up, uvp = yp[ui], Up[ui], uvp[ui]
    dU = np.gradient(Up, yp)
    k = np.where((uvp[:-1] < 0) & (uvp[1:] >= 0) & (yp[:-1] > 20))[0][0]
    y0 = yp[k] - uvp[k] * (yp[k + 1] - yp[k]) / (uvp[k + 1] - uvp[k])
    U0 = np.interp(y0, yp, Up)
    ym = np.concatenate([[0.0], yp])
    tm = np.where(ym < 3, 1.0, np.concatenate([[1.0], -uvp + np.where(yp < 30, dU, 0)]))
    de, _, _ = edge(yp, Up, 0.01)
    # grid: uniform to y0 (as Result 33), then stretched to the last measured point
    yi = np.linspace(0, y0, 20001)
    yo = y0 + (yp[-1] - y0) * np.linspace(0, 1, 4001)[1:] ** 1.5
    y = np.concatenate([yi, yo]); j0 = len(yi) - 1
    t = np.interp(y, ym, tm)                         # signed total stress / tau_w
    cap = np.maximum(1 - y / (CONST["c"] * de), 0.0)
    lg = NL.geometric_length(y, y, 1.0, cap)
    return dict(xb=d["xb"], y=y, t=t, lg=lg, j0=j0, y0=y0, U0=U0, de=de)


def walljet_U0(s, C, mode="import"):
    y, t, j0 = s["y"], s["t"], s["j0"]
    src = np.abs(t)
    if mode == "local":
        te = np.maximum(t[: j0 + 1], 0)
    else:
        ex, sig = NL.excess(y, src, s["lg"], C, [(0, j0), (j0, len(y) - 1)])
        te = np.maximum(np.maximum(t[: j0 + 1], 0) + ex[: j0 + 1], 0) if mode == "import" else sig[: j0 + 1]
    yy = y[: j0 + 1]; tt = np.maximum(t[: j0 + 1], 0)
    l = NL.length(yy, yy, te)
    S = 2 * tt / (1 + np.sqrt(1 + 4 * l**2 * tt))
    return float(np.trapezoid(S, yy)), te


STATIONS = {20: 4, 40: 5, 70: 6, 100: 7, 150: 8, 200: 9}
out = []


def log(s=""):
    out.append(s); print(s, flush=True)
    (Path(__file__).with_suffix(".log")).write_text("\n".join(out) + "\n")


what = sys.argv[1] if len(sys.argv) > 1 else "all"
log("Result 35: imported stress (src/turbmom/nonlocal_stress.py). Constants frozen: "
    + ", ".join(f"{k}={v}" for k, v in CONST.items() if v is not None) + f", q={NL.Q}")
log("")
log(f"== CALIBRATION (the only case used to fix C): wall-jet inner layer, x/b = {CAL_STATION}, measured stress ==")
sc = walljet_setup(STATIONS[CAL_STATION])
Cs = {}
for mode in ("import", "smooth"):
    f = lambda C: walljet_U0(sc, C, mode)[0] - sc["U0"]
    Cgrid = [0.0, 0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30]
    vals = [f(C) for C in Cgrid]
    log(f"  {mode:6s}: U+(y0) - LDV vs C: " + "  ".join(f"{C:g}:{v:+.2f}" for C, v in zip(Cgrid, vals)))
    br = [(a, b) for a, b, va, vb in zip(Cgrid[:-1], Cgrid[1:], vals[:-1], vals[1:]) if va * vb < 0]
    Cs[mode] = brentq(f, *br[0], xtol=1e-6) if br else np.nan
    log(f"  {mode:6s}: C = {Cs[mode]:.4g}  (U+(y0) LDV {sc['U0']:.2f})")
C_IMP, C_SM = Cs["import"], Cs["smooth"]
log(f"FROZEN: C = {C_IMP:.4g} (imported-stress rule); comparison variant C_smooth = {C_SM:.4g}")
if what == "calib":
    sys.exit()
