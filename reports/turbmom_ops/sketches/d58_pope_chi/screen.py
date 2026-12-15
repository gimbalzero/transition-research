"""D58 sketch screen (SCREEN-GRADE), committed with prediction P-D58 before the run.
Candidate R2 on the Principle's round jet: l -> l exp(-C chi_hat), chi_hat = (V/r)/(2|U_r - V_x|) = chi/(4|omega_xr|^3)
(exact axisymmetric chi = omega_xr^2 V/r with omega_xr = (U_r - V_x)/2). Plane flows: chi = 0 identically.
Decisive tests stated in advance:
  (a) S(C) decreasing over C in [0, 20] (monotone) on the round jet, n 1001;
  (b) C_needed for S = 0.094 (band middle) lies in [1.2, 5.5];
  (c) the sign of the stress-weighted chi_hat over 0.2 <= xi <= 1.3 at C = 0 is positive.
Also: two-grid check (n 1001, 2001) at C_needed; the plane jet is not run (exactly unchanged by construction).
"""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402


def chi_hat(xi, f, fp, I, S):
    xs = np.maximum(xi, 1e-12)
    Vx = -S**2 * (xi * f + xi**2 * fp)          # units u_c/(S x), D55 E4 e
    om = fp - Vx                                 # U_r - V_x
    Vo = S * (f - I / xs**2)                     # V/r
    with np.errstate(invalid="ignore", divide="ignore"):
        c = Vo / (2.0 * np.abs(om))              # omega_xr^2 V/r / |omega_xr|^3, omega_xr = om/2
    return np.where(np.isfinite(c) & (f > 0), c, 0.0)


def solve(C, n=1001, L=5.0, iters=3000, tol=1e-7, relax=0.5, kind="round_jet"):
    k_ = SG.CONST
    xi = np.linspace(0.0, L, n); h = xi[1] - xi[0]
    xe = 3.0
    N = np.maximum(k_["kappa"] * SG.H(xe + xi, np.maximum(xe - xi, 0)) * 0.3, 1e-6)
    S_old = None; conv = False
    for it in range(iters):
        i1 = int(round(1.0 / h)); lo, hi = 1e-6, 50.0
        for _ in range(80):
            mid = np.sqrt(lo * hi)
            fm, _ = SG._shoot_f(kind, mid, xi[: i1 + 1], N[: i1 + 1])
            lo, hi = (mid, hi) if fm[-1] > 0.5 else (lo, mid)
            if hi / lo < 1 + 1e-10:
                break
        S = np.sqrt(lo * hi)
        f, I = SG._shoot_f(kind, S, xi, N)
        w = I * f / np.maximum(xi, 1e-12)
        fp = -S * w / np.maximum(N, 1e-12); fp[f <= 0] = 0.0
        jj = int(np.argmax(f < 0.01))
        x01 = float(np.interp(0.01, [f[jj], f[jj - 1]], [xi[jj], xi[jj - 1]])) if jj > 0 else L
        xe_new = k_["c"] * x01
        rb = np.clip(xi / xe, 0, 1)
        Lam = SG.length(np.full(n, np.inf), np.ones(n), np.full(n, np.inf), xe + xi, np.maximum(xe - xi, 0.0), 1.0, rb)
        ch = chi_hat(xi, f, fp, I, S)
        g = np.exp(-C * np.clip(ch, -5.0, 50.0))
        Nn = np.maximum((g * Lam) ** 2 * np.abs(fp), 1e-12)
        dN = float(np.max(np.abs(np.log(Nn[f > 0.02]) - np.log(N[f > 0.02]))))
        N = np.exp((1 - relax) * np.log(N) + relax * np.log(Nn))
        conv = S_old is not None and abs(S / S_old - 1) < tol and abs(xe_new - xe) < 1e-6 and dN < 1e-5
        S_old = S
        if conv:
            break
        xe = 0.5 * xe + 0.5 * xe_new
    m = (xi >= 0.2) & (xi <= 1.3)
    chibar = float(np.trapezoid(ch[m] * w[m], xi[m]) / np.trapezoid(w[m], xi[m]))
    return S, conv, chibar, x01


S0, c0, chib0, x0 = solve(0.0)
print(f"[screen] round jet C 0: S {S0:.4f} (conv {c0}); stress-weighted chi_hat over 0.2-1.3 = {chib0:+.4f}; "
      f"test (c) {'PASS' if chib0 > 0 else 'FAIL'}")
Cs = [0.5, 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20]
Ss = [S0]
for C in Cs:
    S, cv, chib, x01 = solve(C)
    Ss.append(S)
    print(f"[screen] round jet C {C:4.1f}: S {S:.4f} (conv {cv}, x_1% {x01:.3f}, chi_hat bar {chib:+.4f})")
mono = all(b < a for a, b in zip(Ss[:-1], Ss[1:]))
print(f"[screen] test (a) monotone decreasing over C 0-20: {'PASS' if mono else 'FAIL'}")
lo, hi = 0.0, 20.0
for _ in range(40):
    mid = 0.5 * (lo + hi)
    lo, hi = (mid, hi) if solve(mid)[0] > 0.094 else (lo, mid)
Cn = 0.5 * (lo + hi)
s1, s2 = solve(Cn, 1001)[0], solve(Cn, 2001)[0]
print(f"[screen] C_needed for S 0.094: {Cn:.3f}; S at n 1001 {s1:.4f}, n 2001 {s2:.4f} (two-grid {abs(s2 / s1 - 1):.1e}); "
      f"test (b) {'PASS' if 1.2 <= Cn <= 5.5 else 'FAIL'}")
