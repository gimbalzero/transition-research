"""Full gap with zero stress at one smooth wall: does the velocity look like Stratford's square root? S-A and k-omega 2006.
Not a benchmark row; no data read. Second part: the plain 1/l equation (../v2_supply.md, section 12). Units nu = 1, dp/dx = 1 (so u_p = 1, lengths in nu/u_p): total stress = y, gap H.
Because the stress is given, S = dU/dy follows from the viscosity and only the turbulence equations are solved.
Model terms as in src/turbmom/b1d.py; this solver is separate from it. Printed: local exponent 1 + d ln S/d ln y
(0.5 for a square root with any offset), d ln U/d ln y, and dU/d(sqrt y)."""
import numpy as np
from scipy.linalg import solve_banded

cb1, cb2, sig, kap, cw2, cw3, cv1 = .1355, .622, 2 / 3, .41, .3, 2., 7.1
cw1 = cb1 / kap**2 + (1 + cb2) / sig


def mesh(H, n):
    a, b = .5, .5 / np.sqrt(H)
    y = np.unique(np.concatenate([[0], np.geomspace(1e-4 * b, H / 2, 100000), H - np.geomspace(1e-4 * b, H / 2, 100000), [H]]))
    N = np.log(1 + y / a) - np.log((H - y + b) / (H + b)) + 4 * y / H
    g = np.interp(np.linspace(0, N[-1], n + 1), N, y)
    g[0], g[-1] = 0, H
    return g


def diff(y, g, f):                                 # d/dy(g df/dy) at inner nodes
    F = .5 * (g[1:] + g[:-1]) * np.diff(f) / np.diff(y)
    return np.diff(F) / (.5 * (y[2:] - y[:-2]))


def grad(y, f):
    h = np.diff(y)
    return (h[:-1]**2 * (f[2:] - f[1:-1]) + h[1:]**2 * (f[1:-1] - f[:-2])) / (h[:-1] * h[1:] * (h[:-1] + h[1:]))


def sa(y, q):
    v = q[0]
    d = np.maximum(np.minimum(y, y[-1] - y), 1e-300)
    f1 = v**3 / (v**3 + cv1**3)
    S = y / (1 + v * f1)
    vi, di, Si = v[1:-1], d[1:-1], S[1:-1]
    f2 = 1 - vi / (1 + vi * f1[1:-1])
    B = vi * f2 / (kap * di)**2
    St = np.maximum(np.where(B >= -.7 * Si, Si + B, Si + Si * (.49 * Si + .9 * B) / np.where(B < -.7 * Si, -.5 * Si - B, 1)), 1e-12)
    r = np.minimum(vi / (St * (kap * di)**2), 10)
    g = r + cw2 * (r**6 - r)
    fw = g * ((1 + cw3**6) / (g**6 + cw3**6))**(1 / 6)
    t2 = 1.2 * np.exp(-.5 * vi**2)
    R = cb1 * (1 - t2) * St * vi - (cw1 * fw - cb1 * t2 / kap**2) * (vi / di)**2 + (diff(y, 1 + v, v) + cb2 * grad(y, v)**2) / sig
    return [R], S


def kw(y, q):                                      # second unknown p = 1/sqrt(omega), zero and linear at a wall
    k, p = q
    kp = k * p * p
    S = y / (1 + kp)
    with np.errstate(divide="ignore"):
        w = np.where(p > 0, p, 1e-30)**-2.
    lim = .875 * S / .3 > w
    S = np.where(lim, np.maximum(y - .3 * k / .875, 1e-3 * y), S)
    wh = np.maximum(w, .875 * S / .3)
    ki, pi, wi, Si, whi = k[1:-1], p[1:-1], w[1:-1], S[1:-1], wh[1:-1]
    dk, dp = grad(y, k), grad(y, p)
    gw = 1 + .5 * kp
    Rk = diff(y, 1 + .6 * kp, k) + np.minimum(ki / whi * Si**2, 1.8 * wi * ki) - .09 * wi * ki
    X = .125 / wi * np.maximum(-2 * dk * dp / pi**3, 0)
    Rp = diff(y, gw, p) - 3 * gw[1:-1] * dp**2 / pi - .5 * pi**3 * (.52 * Si**2 * wi / whi + X) + .5 * .0708 / pi
    return [Rk, Rp], S


def solve(f, y, q, tol=1e-9):
    """Newton with a shrinking pseudo-time term; block tridiagonal Jacobian by coloured differences."""
    m, n = len(q), len(y) - 2
    q = [a.copy() for a in q]
    pack = lambda R: np.array(R).T.ravel()
    lam, last = 1., np.inf
    for it in range(3000):
        R = pack(f(y, q)[0])
        J = np.zeros((4 * m - 1, m * n))
        ub = 2 * m - 1
        for v in range(m):
            for c in range(3):
                idx = np.arange(c, n, 3)
                h = 1e-7 * np.maximum(q[v][idx + 1], 1e-12)
                q2 = [a.copy() for a in q]
                q2[v][idx + 1] += h
                D = (pack(f(y, q2)[0]) - R).reshape(n, m)
                for o in (-1, 0, 1):
                    j = idx[(idx + o >= 0) & (idx + o < n)]
                    for e in range(m):
                        row, col = (j + o) * m + e, j * m + v
                        J[ub + row - col, col] = D[j + o, e] / h[:len(idx)][np.isin(idx, j)]
        diag = np.abs(J[ub])
        J[ub] -= lam * diag
        dq = solve_banded((ub, ub), J, -R).reshape(n, m)
        big = max(np.max(np.abs(dq[:, v]) / q[v][1:-1]) for v in range(m))
        for v in range(m):
            q[v][1:-1] = np.clip(q[v][1:-1] + dq[:, v], .5 * q[v][1:-1], 2 * q[v][1:-1])
        lam = min(lam * (.5 if big < .5 else 2.), 1e3)
        if lam < 1e-9:
            lam = 0.
        if big < tol and lam < 1e-6:
            return q, it
    raise RuntimeError(f"not converged: {big:.1e} lam {lam:.1e}")


def start(name, y):
    H = y[-1]
    d = np.minimum(y, H - y)
    us = np.sqrt(np.maximum(y, .01 * H))
    nt = .4 * d * us * (1 - np.exp(-d * us / 26))**2 * .5
    if name == "S-A":
        v = nt + 1e-3 * np.minimum(d * us, 1)
        v[0] = v[-1] = 0
        return [v]
    k = us**2 / .3 * (1 - np.exp(-d * us / 15))**2 + 1e-12
    p = 1 / np.sqrt(us / (.12 * np.maximum(d, 1e-30)) + 6 / (.0708 * np.maximum(d, 1e-30)**2))
    k[0] = k[-1] = p[0] = p[-1] = 0
    return [k, p]


if __name__ == "__main__":
    fr = (.001, .01, .1, .2)
    print("gap H in nu/u_p; columns y/H =", *fr)
    for name, f in (("S-A", sa), ("k-omega 2006", kw)):
        for H in (1e3, 1e6):
            for n in (400, 800):
                y = mesh(H, n)
                q, it = solve(f, y, start(name, y))
                S = f(y, q)[1]
                # U from the stress-free wall: near it S = y, so the trapezoid is exact there
                U = np.concatenate([[0], np.cumsum(.5 * (S[1:] + S[:-1]) * np.diff(y))])
                e = np.interp(np.log(np.array(fr) * H), np.log(y[1:-1]), (y * S)[1:-1] / U[1:-1])
                g = np.interp(np.log(np.array(fr) * H), np.log(y[1:-1]), 2 * np.sqrt(y[1:-1]) * S[1:-1])
                x = np.interp(np.log(np.array(fr) * H), np.log(y[1:-1]), 1 + y[1:-1] * grad(y, S) / S[1:-1])
                print(f"  {name:12s} H {H:.0e} cells {n}: local exponent " + " ".join("%.3f" % a for a in x) + "   d ln U/d ln y " + " ".join("%.3f" % a for a in e)
                      + "   dU/d sqrt(y) " + " ".join("%.2f" % a for a in g) + f"   ({it} steps)", flush=True)

    # ---- plain equation for psi = k^p l^q, constants from four flows (kl_models.py: plain, Y_log = 1) ----
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        from kl_models import plain
    sets = [(m, X, n) for m in (1.0, 1.2, 1.4) for X in (1.4, 1.6, 1.8) for n in (1.05, 1.2, 1.35, 1.5)]
    print("\n1/l: the layer exists only if 2 n^2 > 1 + n, that is n > 1 (n: shear-free decay)")
    for n in (.95, 1.0, 1.001, 1.05, 1.2):
        ok = sum((plain(0, -1, m, X, n) or (0,) * 6)[5] > 1e-9 for m in (1.0, 1.2, 1.4) for X in (1.4, 1.6, 1.8))
        print(f"   n {n:.3f}: {ok}/9 sets, 2n^2 - 1 - n = {2*n*n-1-n:+.4f}")
    print("Family: range of p with all 36 sets, step 0.01")
    for q in (-.5, -1, -2):
        good = [p for p in np.round(np.arange(-300, 301) / 100, 2) if all(plain(p, q, *c) for c in sets)]
        parts = np.split(np.array(good), np.where(np.diff(good) > .011)[0] + 1)
        print(f"   q {q:4.1f}: p " + " and ".join(f"{a[0]:+.2f} to {a[-1]:+.2f}" for a in parts))
    c = np.array([plain(0, -1, *s)[0] for s in sets])
    print(f"   1/l: c1 {c.min():+.2f} to {c.max():+.2f}")

    def powers(p, q, C):
        """k(1 + a d^s), psi(1 + b d^s) about the square-root layer: the four s."""
        c1, c2, sk, sp, Y, PE = C
        r = p + q

        def det(s):
            M = []
            for a, b in ((1., 0.), (0., 1.)):
                l = (b - p * a) / q
                n, e = a / 2 + l, 1.5 * a - l
                M.append((-PE * n - e + Y / sk * (s + 1.5) * (n + (1 + s) * a),
                          (b - a) * (c1 * PE - c2) - c1 * PE * n - c2 * e + Y / sp * (s + r + .5) * (r * n + (r + s) * b)))
            return M[0][0] * M[1][1] - M[0][1] * M[1][0]
        t = np.linspace(-6, 6, 5)
        return np.sort_complex(np.roots(np.polyfit(t, [det(v) for v in t], 4)))

    s = np.array([powers(0, -1, plain(0, -1, *c)) for c in sets])
    grow, fall = (s.real > 0).sum(1), (s.real < 0).sum(1)
    print(f"1/l layer approached (two growing, two decaying exponents): {((grow == 2) & (fall == 2)).sum()}/36 sets; "
          f"slowest exponent {np.abs(s.real).min(1).min():.2f} to {np.abs(s.real).min(1).max():.2f}; largest imaginary part {np.abs(s.imag).max():.1e}")

    # ---- the 1/l equation in the full gap, viscosity left out: gap 1, stress y, layer values at y0, log law at 1 - y0 ----
    C = plain(0, -1, 1.2, 1.6, 1.35)
    c1, c2, sk, sp, Y, PE = C
    Yl = kap**2 / .3
    sk, sp, Y = sk * Yl, sp * Yl, Y * Yl

    def ell(y, q):
        k, l = q
        nt, ep = .09**.25 * np.sqrt(k) * l, .09**.75 * k**1.5 / l
        P = y**2 / nt
        return [diff(y, nt / sk, k) + (P - ep)[1:-1], -l[1:-1]**2 * (diff(y, nt / sp, 1 / l) + ((c1 * P - c2 * ep) / k / l)[1:-1])], y / nt

    print("1/l in the full gap without viscosity (m 1.2, P/eps 1.6, n 1.35), local exponent at y/H =", *fr)
    for y0 in (1e-6, 1e-8):
        for n in (400, 800):
            z = np.linspace(np.log(y0), -np.log(y0), n + 1)
            y = 1 / (1 + np.exp(-z))
            lam = np.sqrt(Y * .3)
            q0 = [np.minimum(y / np.sqrt(.09 * PE), 1 / .3), np.minimum(lam * y, kap / (1 + np.exp(z)))]
            q, it = solve(ell, y, q0)
            S = ell(y, q)[1]
            e = np.interp(np.log(fr), np.log(y[1:-1]), 1 + y[1:-1] * grad(y, S) / S[1:-1])
            print(f"  y0 {y0:.0e} cells {n}: " + " ".join("%.3f" % a for a in e) + f"   ({it} steps)")
