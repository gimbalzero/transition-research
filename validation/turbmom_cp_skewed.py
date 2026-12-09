"""Held-out: skewed (generalized) Couette-Poiseuille DNS of Zhang, Pullin, Cheng & Luo 2024, Re = 6000.
Rule fixed before solving (the principle extended to a two-component mean flow, nothing fitted):
  stress vector tau(y) = tau_b + G (y + h)  (G = mean pressure-gradient vector, momentum balance);
  nu_t = l^2 |dU/dy| (isotropic), |dU/dy| from (nu + nu_t)|S| = |tau|, direction of S = direction of tau;
  each wall owns the region up to the interior minimum of |tau| (the zero-stress surface when aligned); when
  |tau| has no interior minimum (Couette-type), the gap is split at mid-gap, the convention of the existing
  two-wall solver (nonlocal_stress.two_wall, Results 35/40). [This fallback was added after the first run failed
  to converge on Couette-type cases, where the first version left one wall owning nothing.]
  stress factor |tau| / |tau_w,own|, damping with the own wall's friction velocity; constants frozen.
Unknowns tau_b (2) and G (2) from U(h) - U(-h) = (-2 Uc, 0) and (1/2nu) int U dy = Re_M (cos phi, sin phi).
Compare max over theta = 0..90 (15 deg) of the resultant Re_tau on each wall with the table. Run from repo root."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import fsolve
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import CONST

K, A, P = CONST["kappa"], CONST["A"], CONST["p"]
Re = 6000.0
n = 6001
y = -np.cos(np.linspace(0, np.pi, n))              # -1..1, h = 1, nu = 1/Re -> work with nu = 1, velocities in Re units
NU = 1.0


def profile(tb, G):
    tau = tb[None, :] + np.outer(y + 1, G)          # (n, 2)
    tm = np.hypot(tau[:, 0], tau[:, 1])
    j0 = int(np.argmin(tm))
    if j0 <= 0 or j0 >= n - 1 or not (tm[j0] < tm[0] - 1e-12 and tm[j0] < tm[-1] - 1e-12):
        j0 = n // 2
    lower = np.arange(n) <= j0
    d = np.where(lower, y + 1, 1 - y)
    tw = np.where(lower, tm[0], tm[-1])
    ut = np.sqrt(np.maximum(tw, 1e-30))
    t = np.maximum(tm / np.maximum(tw, 1e-30), 1e-12)
    dp = d * ut / NU
    l = K * d * (1 - np.exp(-dp * np.sqrt(t) / A)) * t**P
    Sm = 2 * tm / (NU + np.sqrt(NU**2 + 4 * l**2 * tm))
    S = tau * (Sm / np.maximum(tm, 1e-300))[:, None]
    U = np.vstack([np.zeros(2), np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y)[:, None], axis=0)])
    return U, tm


def solve(theta, phi, x0):
    Uc = Re * np.cos(theta); ReM = Re * np.sin(theta)
    sc = max(Re / 300.0, 1.0) ** 2

    def res(x):
        tb, G = x[:2] * sc, x[2:] * sc
        U, _ = profile(tb, G)
        U = U + np.array([Uc, 0.0])                 # lab frame: bottom wall at +Uc
        M = 0.5 * np.trapezoid(U, y, axis=0)
        return np.concatenate([(U[-1] - np.array([-Uc, 0.0])) / Re,
                               (M - ReM * np.array([np.cos(phi), np.sin(phi)])) / Re])
    x, info, ier, msg = fsolve(res, x0, full_output=True, xtol=1e-12)
    U, tm = profile(x[:2] * sc, x[2:] * sc)
    return x, np.sqrt(tm[0]), np.sqrt(tm[-1]), ier == 1, np.max(np.abs(res(x)))


T = np.loadtxt(Path(__file__).resolve().parents[1] / "data/couette_poiseuille_zhang2024/zhang2024_fig2b.dat")
lines = ["phi | Re_tau,t max: DNS model err | Re_tau,b max: DNS model err | theta of model max (t, b) | per-theta model (Re_t, Re_b)"]
sc0 = (Re / 300.0) ** 2
for phi_d, Dt, Db in T:
    phi = np.radians(phi_d)
    rows = []
    x0 = None
    for th_d in range(0, 91, 5):
        th = np.radians(th_d)
        if x0 is None:                               # Couette: tau uniform, opposite to wall motion
            x0 = np.array([-(350.0) ** 2 / sc0, 0.0, 0.0, 0.0])
        x, rt, rb, ok, r = solve(th, phi, x0)
        x0 = x
        if th_d % 15 == 0:
            rows.append((th_d, rt, rb, r))
    rts = np.array([r[1] for r in rows]); rbs = np.array([r[2] for r in rows])
    it, ib = int(np.argmax(rts)), int(np.argmax(rbs))
    lines.append(f"{phi_d:.0f} | {Dt} {rts[it]:.1f} {100*(rts[it]/Dt-1):+.1f}% | {Db} {rbs[ib]:.1f} {100*(rbs[ib]/Db-1):+.1f}% | "
                 f"{rows[it][0]}, {rows[ib][0]} | " + " ".join(f"{a}:{b:.0f}/{c:.0f}{'' if r < 1e-6 else '!'}" for a, b, c, r in rows))
    print(lines[-1], flush=True)
lines.append("(! = residual > 1e-6, root not found)")
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
