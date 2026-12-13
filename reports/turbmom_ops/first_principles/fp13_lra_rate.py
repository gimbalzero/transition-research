"""fp13: the isotropic Lagrangian response function of Kaneda's LRA and the scrambling rate it implies, as frozen in
LOOP9_FREEZE.md. Owner sandbox, 2026-12-13. Screen-grade. Exits non-zero if the self-check or the statement FAILS.
"""
import sys
import numpy as np

KO = 1.72


def A_of(x, n=400):
    mu, w = np.polynomial.legendre.leggauss(n)
    return np.array([np.sum(w * (1 - mu**2)**2 / (1 + xi**2 - 2 * xi * mu)) for xi in x])


def solve(nxi, nx, xi_max=12.0):
    xi = np.linspace(0.0, xi_max, nxi)
    lx = np.linspace(np.log(1e-6), np.log(1e6), nx)                  # x = q/k on a log grid
    x = np.exp(lx)
    kern = KO / 4 * x**(-1 / 3) * A_of(x) * x                        # dx = x d(ln x)
    g = np.exp(-xi**2)
    for it in range(500):
        I = np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(xi))])
        z = np.outer(xi, x**(2 / 3))
        Iz = np.interp(z, xi, I, right=I[-1])                         # I is flat beyond the grid (g has decayed)
        h = np.sum(0.5 * (kern[1:] * Iz[:, 1:] + kern[:-1] * Iz[:, :-1]) * np.diff(lx), 1)
        H = np.concatenate([[0.0], np.cumsum(0.5 * (h[1:] + h[:-1]) * np.diff(xi))])
        new = np.exp(-H)
        d = np.max(np.abs(new - g))
        g = 0.5 * g + 0.5 * new
        if d < 1e-10:
            break
    I = np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(xi))])
    return xi, g, I[-1], h[-1], it + 1


xi, g, Iinf, c, its = solve(2401, 1200)
xi2, g2, Iinf2, c2, _ = solve(4801, 2400)
gv = [float(np.interp(v, xi, g)) for v in (1, 2, 3)]
mono = bool(np.all(np.diff(g) <= 1e-12))
chk = 0.55 <= gv[0] <= 0.68 and 0.10 <= gv[1] <= 0.20 and gv[2] < 0.05 and mono
conv = abs(Iinf2 / Iinf - 1) < 0.01
print(f"response function: g(1) = {gv[0]:.3f}, g(2) = {gv[1]:.3f}, g(3) = {gv[2]:.3f}, monotonic {mono} "
      f"(figure 1 read by eye: 0.55-0.68, 0.10-0.20, < 0.05): {'PASS' if chk else 'FAIL'}")
print(f"integral time I_inf = {Iinf:.4f} (refined {Iinf2:.4f}): {'PASS' if conv else 'FAIL'}; long-time decay rate c = {c:.4f} "
      f"(refined {c2:.4f}); {its} iterations")
ai = 1.5 * KO / Iinf
aii = 2 * ai
lo, hi = ai / 1.25, 1.25 * aii
inside = lo <= 1.806 <= hi
print(f"derived one-point number: a_i = {ai:.3f} (rate at the energy peak), a_ii = {aii:.3f} (cospectrum-weighted)")
print(f"calibrated on straight shear (LOOP7): a = 1.806; frozen interval [{lo:.3f}, {hi:.3f}]: {'INSIDE' if inside else 'OUTSIDE'}")
ok = chk and conv and inside
print("VERDICT: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
