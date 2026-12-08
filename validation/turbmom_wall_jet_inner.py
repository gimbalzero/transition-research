"""Wall ownership in the plane wall jet (ERCOFTAC 055, Karlsson-Eriksson-Persson LDV).

In a wall jet the total shear stress falls from tau_w at the wall to zero at y0, which lies
BELOW the velocity maximum ymax (the counter-gradient region y0 < y < ymax). The principle's
wall-ownership rule (Result 32) says the wall's eddies live in [0, y0] with tau/tau_w as the
stress factor. Test: integrate the principle from the wall with frozen constants and compare
U+(y) with the LDV profile up to y0 and the velocity at y0 (i.e. the skin friction given
U(y0)). Alternatives: (m) measured total stress, (l) linear stress to zero at y0,
(x) linear stress to zero at ymax (velocity-maximum ownership, the classical inner-layer edge).
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import length  # noqa

D = Path(__file__).resolve().parents[1] / "data" / "wall_jet_ercoftac"
NU = 1.041e-6


def load(i):
    txt = (D / f"table{i}.dat").read_text().splitlines()
    hdr = " ".join(txt[:12])
    get = lambda key: float(hdr.split(key)[1].split("=")[1].split()[0])
    rows = [list(map(float, l.split())) for l in txt if l.strip() and not l.startswith("#")]
    rows = np.array([r for r in rows if len(r) == 6])
    rows = rows[np.argsort(rows[:, 0])]
    return dict(xb=get("x/b"), ut=get("utau"), ymax=get("Ymax") * 1e-3, Um=get("Umax "), y=rows[:, 0] * 1e-3,
                U=rows[:, 1], uv=rows[:, 5])


def integrate(yp, tau, yp_end, no_factor=False):
    y = np.linspace(0, yp_end, 20001)
    t = np.interp(y, yp, tau)
    l = length(y, np.maximum(t, 0)) if not no_factor else 0.401 * y * (1 - np.exp(-y * np.sqrt(np.maximum(t, 1e-12)) / 25.2))
    S = 2 * t / (1 + np.sqrt(1 + 4 * l**2 * np.maximum(t, 0)))
    U = np.concatenate([[0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
    return y, U


lines = ["x/b | y0+ ymax+ | U+(y0) LDV | (m) measured tau | (l) linear to y0 | (x) linear to ymax | Umax+ LDV | U+ rms err below y0: m l x"]
nf = ["(n) measured stress, stress factor tau^p removed (l = kappa y D only): x/b | U+(y0)"]
for i in range(4, 10):
    d = load(i)
    ut = d["ut"]; yp = d["y"] * ut / NU; Up = d["U"] / ut; uvp = d["uv"] / ut**2
    # total stress: viscous from a smoothed gradient + Reynolds stress
    _, ui = np.unique(yp, return_index=True); yp, Up, uvp = yp[ui], Up[ui], uvp[ui]
    dU = np.gradient(Up, yp)
    tau = dU - uvp
    k = np.where((uvp[:-1] < 0) & (uvp[1:] >= 0) & (yp[:-1] > 20))[0][0]
    y0 = yp[k] - uvp[k] * (yp[k + 1] - yp[k]) / (uvp[k + 1] - uvp[k])
    ymp = d["ymax"] * ut / NU
    U0 = np.interp(y0, yp, Up)
    tm = np.concatenate([[1.0], np.interp(yp, yp, -uvp + np.where(yp < 5, dU, 0)) ])
    ym = np.concatenate([[0.0], yp])
    # measured: viscous part only where resolved; elsewhere -uv (viscous negligible beyond y+ ~ 30)
    tm = np.where(ym < 3, 1.0, np.concatenate([[1.0], -uvp + np.where(yp < 30, dU, 0)]))
    res = {}
    for key, (ty, tt, yend) in dict(m=(ym, tm, y0), l=([0, y0], [1, 0], y0), x=([0, ymp], [1, 0], ymp)).items():
        yy, UU = integrate(np.asarray(ty, float), np.asarray(tt, float), yend)
        sel = (yp > 30) & (yp < y0)
        res[key] = (np.interp(y0, yy, UU), np.sqrt(np.mean((np.interp(yp[sel], yy, UU) - Up[sel]) ** 2)) / U0 * 100)
    yy, UU = integrate(ym, tm, y0, no_factor=True)
    nf.append(f"{d['xb']:.0f} | {np.interp(y0, yy, UU):.2f} ({100*(np.interp(y0, yy, UU)/U0-1):+.1f}%)")
    lines.append(f"{d['xb']:.0f} | {y0:.0f} {ymp:.0f} | {U0:.2f} | {res['m'][0]:.2f} ({100*(res['m'][0]/U0-1):+.1f}%) | "
                 f"{res['l'][0]:.2f} ({100*(res['l'][0]/U0-1):+.1f}%) | {res['x'][0]:.2f} ({100*(res['x'][0]/U0-1):+.1f}%) | "
                 f"{Up.max():.2f} | {res['m'][1]:.1f} {res['l'][1]:.1f} {res['x'][1]:.1f}%")
    print(lines[-1])
Path(__file__).with_suffix(".log").write_text("\n".join(lines + nf) + "\n")
