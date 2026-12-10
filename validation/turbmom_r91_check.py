"""Result 91: checks of the normal-stress term's similarity form (rule frozen in reports/turbmom_results/R91.md).

1. Finite-difference check, at fixed y, of d/dx [c_n u_c(x)^2 khat(y/(S x))] against the derived forms
   plane jet (u_c ~ x^-1/2): -c_n (u_c^2/x) (xi khat)';   round jet (u_c ~ 1/x): -c_n (u_c^2/x) (1/xi)(xi^2 khat)'.
2. Plane jet with a uniform eddy viscosity N = nuhat and a prescribed khat (Gaussian, amplitude 0.095, 1/e width 1.3
   half-widths, D19): S from the solver's own shooting routine (sigma._shoot_f with the term) and from an independent
   ODE solve (scipy solve_ivp + brentq), against the closed form S = nuhat/(F_inf^2/4 + c_n int xi khat dxi).

    python3 -I validation/turbmom_r91_check.py -> .log alongside
"""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402

lines = []


def emit(s=""):
    lines.append(s); print(s, flush=True)


CN, NUH, KA, KW = 0.37, 0.03, 0.095, 1.3
khat = lambda z: KA * np.exp(-(z / KW) ** 2)
dkhat = lambda z: -2 * z / KW**2 * khat(z)

emit("RESULT 91 CHECKS: similarity form of the normal-stress term -d(c_n k)/dx")
emit()
emit("1. x-derivative at fixed y, central difference (dx/x 1e-5) against the derived form (S 0.1, x 3)")
S0, x0 = 0.1, 3.0
for kind, p in (("plane_jet", 0.5), ("round_jet", 1.0)):
    uc = lambda x: x ** (-p)
    n_ = lambda x, y: CN * uc(x) ** 2 * khat(y / (S0 * x))
    err = 0.0
    for xi in (0.25, 0.5, 1.0, 1.5, 2.5):
        y = xi * S0 * x0; dx = 1e-5 * x0
        fd = (n_(x0 + dx, y) - n_(x0 - dx, y)) / (2 * dx)
        if kind == "plane_jet":
            form = -CN * uc(x0) ** 2 / x0 * (khat(xi) + xi * dkhat(xi))
        else:
            form = -CN * uc(x0) ** 2 / x0 * (2 * khat(xi) + xi * dkhat(xi))
        err = max(err, abs(fd / form - 1))
    emit(f"  {kind:10s} u_c ~ x^-{p:g}: max relative difference over xi 0.25-2.5 = {err:.1e}")
emit()
emit(f"2. plane jet, uniform N = {NUH}, khat = {KA} exp(-(xi/{KW})^2), c_n {CN}")


def shoot_repo(cn, n, L=8.0):
    xi = np.linspace(0, L, n); h = xi[1] - xi[0]; i1 = int(round(1 / h)); N = np.full(n, NUH)
    ns = cn * xi * khat(xi) if cn else None
    lo, hi = 1e-6, 50.0
    for _ in range(200):
        mid = np.sqrt(lo * hi)
        fm, _ = SG._shoot_f("plane_jet", mid, xi[: i1 + 1], N[: i1 + 1], None if ns is None else ns[: i1 + 1])
        lo, hi = (mid, hi) if fm[-1] > 0.5 else (lo, mid)
        if hi / lo < 1 + 1e-13:
            break
    S = np.sqrt(lo * hi)
    f, F = SG._shoot_f("plane_jet", S, xi, N, ns)
    return S, F[-1]


def shoot_indep(cn, L=8.0):
    def run(S, xe):
        rhs = lambda x, z: [-S * (0.5 * z[0] * z[1] + cn * x * khat(x)) / NUH, z[0]]
        return solve_ivp(rhs, (0, xe), [1.0, 0.0], rtol=1e-12, atol=1e-14)
    S = brentq(lambda S: run(S, 1.0).y[0, -1] - 0.5, 0.01, 1.0, xtol=1e-14)
    # F_inf: integrate until f = 0 (f may cross zero only beyond the layer; stop there)
    ev = lambda x, z: z[0]; ev.terminal = True
    rhs = lambda x, z: [-S * (0.5 * z[0] * z[1] + cn * x * khat(x)) / NUH, z[0]]
    sol = solve_ivp(rhs, (0, L), [1.0, 0.0], rtol=1e-12, atol=1e-14, events=ev)
    return S, sol.y[1, -1]


Ik = float(np.trapezoid(np.linspace(0, 8, 200001) * khat(np.linspace(0, 8, 200001)), np.linspace(0, 8, 200001)))
emit(f"  int xi khat dxi = {Ik:.6f} (exact {KA * KW**2 / 2:.6f})")
emit(f"  {'c_n':>5s} {'route':28s} {'S':>9s} {'F_inf^2/4':>10s} {'closed form':>11s} {'diff':>8s}")
for cn in (0.0, CN):
    for lab, (S, Fi) in (("repo _shoot_f n 2001", shoot_repo(cn, 2001)), ("repo _shoot_f n 4001", shoot_repo(cn, 4001)),
                         ("independent solve_ivp", shoot_indep(cn))):
        cf = NUH / (Fi**2 / 4 + cn * Ik)
        emit(f"  {cn:5.2f} {lab:28s} {S:9.5f} {Fi**2 / 4:10.5f} {cf:11.5f} {100 * (S / cf - 1):7.3f}%")
Sa, _ = shoot_indep(0.0); Sb, _ = shoot_indep(CN)
emit(f"  fall of S at fixed uniform eddy viscosity: {100 * (1 - Sb / Sa):.1f}%"
     f"  (D19 paper estimate 11-13%)")
emit("  (closed form holds when f reaches 0 inside the domain; with the term f reaches 0 at a finite xi and stays 0)")
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
