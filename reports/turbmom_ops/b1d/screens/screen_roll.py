"""Screen S-ROLL (plan: screen_roll_plan.md). Streamwise rolls on the solved stress-transport background, curved channel."""
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eig

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_rsm_screen as scr  # noqa: E402


POINTS = (130, 200, 280)      # first run: 100, 130 with the expanded operator (screen_roll_output_first.txt)


def cheb(n):
    x = np.cos(np.pi * np.arange(n + 1) / n)
    c = np.r_[2, np.ones(n - 1), 2] * (-1.0) ** np.arange(n + 1)
    X = np.tile(x, (n + 1, 1)).T
    D = np.outer(c, 1 / c) / (X - X.T + np.eye(n + 1))
    D -= np.diag(D.sum(1))
    return (x[::-1] + 1) / 2, 2 * D[::-1, ::-1]


def mode(D, nu, turn, shear, k):
    """Least stable roll: lambda, v, u. turn = 2U/r, shear = dU/dr + U/r."""
    n = len(nu)
    eye = np.eye(n)
    D2 = D @ D
    # the plan's operator, regrouped so that nu is never differentiated on its own (its slope has a kink)
    op = (D2 + k * k * eye) @ np.diag(nu) @ (D2 + k * k * eye) - 4 * k * k * D @ np.diag(nu) @ D
    au = D @ np.diag(nu) @ D - k * k * np.diag(nu)
    au[0], au[-1] = eye[0], eye[-1]
    rhs = np.diag(shear).astype(float)
    rhs[0] = rhs[-1] = 0
    lift = np.linalg.solve(au, rhs)
    m = k * k * np.diag(turn) @ lift
    for row, bc in ((0, eye[0]), (1, D[0]), (n - 2, D[-1]), (n - 1, eye[-1])):
        op[row], m[row] = bc, 0
    mu, vec = eig(m, op)
    good = np.isfinite(mu) & (np.abs(mu.imag) < 1e-8 * np.abs(mu) + 1e-14) & (mu.real > 1e-12)
    if not good.any():
        return np.inf, None, None
    i = np.flatnonzero(good)[np.argmax(mu[good].real)]
    v = vec[:, i].real
    return 1 / mu[i].real, v, lift @ v


def least(*args):
    ks = np.geomspace(1.0, 30.0, 18)
    v = [mode(*args, k)[0] for k in ks]
    if not np.isfinite(v).any():
        return np.inf, np.nan, None, None
    i = int(np.argmin(v))
    fine = np.linspace(ks[max(i - 1, 0)], ks[min(i + 1, 17)], 9)
    w = [mode(*args, k)[0] for k in fine]
    j = int(np.argmin(w))
    return w[j], fine[j], *mode(*args, fine[j])[1:]


def cumulative(D, f):
    """Integral of f from the lower wall."""
    A = D.copy()
    A[0] = 0
    A[0, 0] = 1
    g = f.copy()
    g[0] = 0
    return np.linalg.solve(A, g)


def wall_change(D, r, nub, s):
    """Change of total stress at the two walls when stress s is added: dtau = a + b/r^2, dg = (dtau - s)/nub."""
    def du(stress):
        return r * cumulative(D, stress / nub / r)
    parts = [du(np.ones_like(r)), du(1 / r**2), du(-s)]
    mean = [cumulative(D, p * r)[-1] for p in parts]
    a, b = np.linalg.solve([[parts[0][-1], parts[1][-1]], [mean[0], mean[1]]], [-parts[2][-1], -mean[2]])
    return a + b / r[0] ** 2, a + b / r[-1] ** 2


for n in POINTS:
    y, D = cheb(n)
    one = np.ones(n + 1)
    lam, k, *_ = least(D, one, one, -one)
    print("control: constant viscosity, points %d: %.1f at k %.2f (exact 1707.8 at 3.12)" % (n, lam, k))
    print("control: no coupling, points %d: %s" % (n, least(D, one, 0 * one, -one)[0]))
print("r_c/H  points  lambda0     k   change convex  change concave   error before (convex, concave)   convex error, concave repaired")
for p in scr.curved_points()[:3]:
    res = scr.one_solve("curved", scr.curved_case, p, 400, 1.0, 1e-9, "area")
    assert res["ok"]
    s, q, nu = res["s"], res["q"], 1 / p["Re_b"]
    f = s.fields(q, s.cell_grad(s.extended(q)[0]))
    lo, hi = s.yf[0], s.yf[-1]
    rr = np.r_[lo, s.yc, hi]
    U = CubicSpline(rr, np.r_[0, q[:, 0], 0])
    V = CubicSpline(rr, np.r_[nu, nu + 0.21 * f["T"] * f["R"][:, 0, 0], nu])
    before = [res["fr"][w] / p["dns"][w] - 1 for w in ("convex", "concave")]
    for n in POINTS:
        y, D = cheb(n)
        r = lo + y
        lam, k, v, u = least(D, V(r), 2 * U(r) / r, U(r, 1) + U(r) / r)
        if v is None:
            print("%5g  %6d  no growing roll" % (p["rc"], n))
            continue
        t = wall_change(D, r, V(r), -u * v / np.abs(u * v).max())
        rel = (2 * t[0] / res["fr"]["convex"], -2 * t[1] / res["fr"]["concave"])     # tau is negative at the concave wall
        amp = (1 / (1 + before[1]) - 1) / rel[1]
        after = (1 + before[0]) * (1 + amp * rel[0]) - 1
        print("%5g  %6d  %7.4f  %5.2f   %+.4f (per concave change)   amplitude sign %+d   %+.3f %+.3f   %+.3f" % (
            p["rc"], n, lam, k, rel[0] / rel[1], np.sign(amp), *before, after))
