"""fpB1: hand-over model above an impermeable wall, as frozen in LOOPB1_FREEZE.md (5f4d22a).

Owner sandbox, line B, 2026-12-13. Screen-grade. Exits non-zero if the frozen criterion FAILS.
Units: shear S = 1, lengths in units of the wall distance y of the observation point; c = k0 y.
The rapid-distortion right-hand side is the one of fp7_handover_selfconsistent.py (not imported: that script has
no main guard and would run on import).
"""
import os
import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "..", "data")
S_COUP, S_UNIF, I_LRA, K_O = 0.45, 0.32, 1.187, 1.72
BETA_MAX = 80.0
NAMES = ["uu/q2", "vv/q2", "ww/q2", "-uv/q2"]


def grid(ntheta, nphi):
    mu, wmu = np.polynomial.legendre.leggauss(ntheta)
    phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
    MU, PH = np.meshgrid(mu, phi, indexing="ij")
    wt = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()
    st = np.sqrt(1 - MU**2)
    n0 = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)
    return n0, wt


def phi12(z):
    """(e^z - 1)/z and (e^z (z - 1) + 1)/z^2, with series for small |z|."""
    small = np.abs(z) < 1e-3
    zs = np.where(small, 1.0, z)
    p1 = np.where(small, 1 + z / 2 + z**2 / 6 + z**3 / 24, (np.exp(zs) - 1) / zs)
    p2 = np.where(small, 0.5 + z / 3 + z**2 / 8 + z**3 / 30, (np.exp(zs) * (zs - 1) + 1) / zs**2)
    return p1, p2


def trajectories(c, ntheta, nphi, steps, n0=None, wt=None, keepA=False):
    """Blocked stresses r = (uu, vv, ww, -uv) at height y per mode and step (E8), and the basis of n.R.n."""
    if n0 is None:
        n0, wt = grid(ntheta, nphi)
    n = len(n0)
    dbeta = BETA_MAX / steps
    P0 = 0.5 * (np.eye(3)[None] - n0[:, :, None] * n0[:, None, :])
    nx, ny0, nz = n0[:, 0], n0[:, 1], n0[:, 2]
    Kh = np.sqrt(nx**2 + nz**2)
    ex = np.where(Kh > 1e-12, nx / np.maximum(Kh, 1e-300), 0.0)
    ez = np.where(Kh > 1e-12, nz / np.maximum(Kh, 1e-300), 0.0)
    E = np.exp(-c * Kh)
    om = c * nx
    p1, p2 = phi12(1j * om * dbeta)

    def rhs(beta, M):
        k = n0.copy()
        k[:, 1] = ny0 - beta * nx
        col = 2 * k * (nx / np.sum(k * k, 1))[:, None]
        col[:, 0] -= 1.0
        return col[:, :, None] * M[:, 1:2, :]

    fof = lambda b: 1.0 / (nx**2 + (ny0 - b * nx) ** 2 + nz**2)
    M = np.repeat(np.eye(3)[None], n, 0)
    J = np.zeros(n, complex)
    r = np.empty((steps + 1, n, 4), np.float32)
    basis = np.empty((steps + 1, n, 4), np.float32)
    As = [] if keepA else None
    yhat = np.array([0.0, 1.0, 0.0])
    for i in range(steps + 1):
        b = i * dbeta
        ky = ny0 - b * nx
        k2 = nx**2 + ky**2 + nz**2
        f = 1.0 / k2
        rot = E * np.exp(-1j * om * b) * J
        g = np.stack([1j * ex * f * E + ez**2 * rot, -f * E + 0j, 1j * ez * f * E - ex * ez * rot], 1)
        A = M * np.exp(1j * c * ky)[:, None, None] + g[:, :, None] * yhat[None, None, :]
        if keepA:
            As.append(A.copy())
        R = np.real((A @ P0) @ np.conj(A.transpose(0, 2, 1)))
        r[i] = np.stack([R[:, 0, 0], R[:, 1, 1], R[:, 2, 2], -R[:, 0, 1]], 1)
        basis[i] = np.stack([nx**2 / k2, ky**2 / k2, nz**2 / k2, -2 * nx * ky / k2], 1)
        if i == steps:
            break
        f1 = fof(b + dbeta)
        J = J + np.exp(1j * om * b) * dbeta * (f * p1 + (f1 - f) * p2)
        k1 = rhs(b, M); k2_ = rhs(b + dbeta / 2, M + dbeta / 2 * k1)
        k3 = rhs(b + dbeta / 2, M + dbeta / 2 * k2_); k4 = rhs(b + dbeta, M + dbeta * k3)
        M = M + dbeta / 6 * (k1 + 2 * k2_ + 2 * k3 + k4)
    return (np.arange(steps + 1) * dbeta, wt, r, basis) + ((As,) if keepA else ())


def trap(f, x):
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x)))


def renewal(form, s, Rhat, beta, wt, r, basis):
    dbeta = beta[1] - beta[0]
    if form == "coupling":
        q = 3 * s * (basis @ Rhat.astype(np.float32)).astype(np.float64)
    else:
        q = np.full(basis.shape[:2], s)
    Lam = np.zeros_like(q)
    Lam[1:] = np.cumsum(0.5 * (q[1:] + q[:-1]), 0) * dbeta
    surv = np.exp(-Lam) * wt[None, :]
    e = (r[:, :, 0] + r[:, :, 1] + r[:, :, 2]).astype(np.float64)
    E0 = float(np.sum(wt * e[0]))
    H = np.sum(q * surv * e, 1)
    F = lambda l: trap(H * np.exp(-l * beta), beta) - E0
    if F(-0.02) <= 0:
        return None
    lam = brentq(F, -0.02, 20.0)
    w = np.exp(-lam * beta)
    R = np.array([trap(np.sum(surv * r[:, :, cc], 1) * w, beta) for cc in range(4)])
    return lam, R / R[:3].sum(), H[-1] * w[-1]


def solve(form, s, c, res, Rhat=None):
    traj = trajectories(c, *res)
    Rhat = np.array([1 / 3, 1 / 3, 1 / 3, 0.0]) if Rhat is None else Rhat.copy()
    for it in range(400):
        out = renewal(form, s, Rhat, *traj)
        if out is None:
            return None
        done = np.max(np.abs(out[1] - Rhat)) < 1e-6
        Rhat = 0.5 * Rhat + 0.5 * out[1]
        if done:
            birth = np.sum(traj[1][:, None] * traj[2][0].astype(np.float64), 0)
            return out[0], Rhat, birth / birth[:3].sum(), out[2]
    return None


# ---------------------------------------------------------------- C1: exactness of the coded fields
def mode_fields(k0, u0, y, t):
    """Independent evaluation of (u, v, w) horizontal-Fourier amplitudes at (y, t) from E4-E7 (quadrature)."""
    kx, ky0, kz = k0
    K = np.hypot(kx, kz)
    k02 = kx**2 + ky0**2 + kz**2
    vhat = lambda tt: u0[1] * k02 / (kx**2 + (ky0 - tt * kx) ** 2 + kz**2)
    eta0 = 1j * kz * u0[0] - 1j * kx * u0[2]
    cq = lambda fn: quad(lambda x: fn(x).real, 0, t, epsabs=1e-13, epsrel=1e-13)[0] + 1j * quad(
        lambda x: fn(x).imag, 0, t, epsabs=1e-13, epsrel=1e-13)[0]
    eta_f = (eta0 - 1j * kz * cq(lambda tt: vhat(tt) + 0j)) * np.exp(1j * (ky0 - t * kx) * y)
    eta_h = 1j * kz * np.exp(-K * y) * cq(lambda tt: vhat(tt) * np.exp(-1j * kx * y * (t - tt)))
    ky = ky0 - t * kx
    v = vhat(t) * (np.exp(1j * ky * y) - np.exp(-K * y))
    vy = vhat(t) * (1j * ky * np.exp(1j * ky * y) + K * np.exp(-K * y))
    eta = eta_f + eta_h
    return np.array([(1j * kx * vy - 1j * kz * eta) / K**2, v, (1j * kz * vy + 1j * kx * eta) / K**2])


def d1(fn, x, h):
    return (-fn(x + 2 * h) + 8 * fn(x + h) - 8 * fn(x - h) + fn(x - 2 * h)) / (12 * h)


def d2(fn, x, h):
    return (-fn(x + 2 * h) + 16 * fn(x + h) - 30 * fn(x) + 16 * fn(x - h) - fn(x - 2 * h)) / (12 * h * h)


def check_exact():
    rng = np.random.default_rng(7)
    worst, wall, link = 0.0, 0.0, 0.0
    n0s, u0s, ts = [], [], []
    for _ in range(20):
        k0 = rng.normal(size=3); k0 *= rng.uniform(0.5, 2.0) / np.linalg.norm(k0)
        u0 = rng.normal(size=3); u0 -= k0 * (u0 @ k0) / (k0 @ k0)
        y, t, h = rng.uniform(0.3, 2.0), rng.uniform(0.5, 3.0), 0.02
        kx, kz = k0[0], k0[2]; K2 = kx**2 + kz**2
        F = lambda yy, tt: mode_fields(k0, u0, yy, tt)
        size = np.linalg.norm(F(y, t))
        cont = 1j * kx * F(y, t)[0] + d1(lambda yy: F(yy, t)[1], y, h) + 1j * kz * F(y, t)[2]
        eta = lambda yy, tt: 1j * kz * F(yy, tt)[0] - 1j * kx * F(yy, tt)[2]
        e2 = d1(lambda tt: eta(y, tt), t, h) + 1j * kx * y * eta(y, t) + 1j * kz * F(y, t)[1]
        lapv = lambda yy, tt: d2(lambda z: F(z, tt)[1], yy, h) - K2 * F(yy, tt)[1]
        e1 = d1(lambda tt: lapv(y, tt), t, h) + 1j * kx * y * lapv(y, t)
        worst = max(worst, abs(cont) / size, abs(e2) / size, abs(e1) / size)
        wall = max(wall, abs(F(0.0, t)[1]) / size)
        n0s.append(k0); u0s.append(u0); ts.append(t)
    # link to the production code: same modes at y = 1 (c = |k0|), time on the production grid
    for k0, u0 in zip(n0s, u0s):
        c = np.linalg.norm(k0)
        out = trajectories(c, 0, 0, 2000, n0=(k0 / c)[None, :], wt=np.ones(1), keepA=True)
        for i in (25, 50, 75):
            ref = mode_fields(k0, u0, 1.0, out[0][i])
            link = max(link, np.linalg.norm(out[4][i][0] @ u0 - ref) / np.linalg.norm(ref))
    good = worst < 1e-5 and wall < 1e-12 and link < 1e-5
    print(f"C1 exactness: worst residual of continuity, E2, E1 over 20 random modes {worst:.1e}; v at the wall {wall:.1e}; "
          f"production code against the independent evaluation {link:.1e}: {'PASS' if good else 'FAIL'}")
    return good


def channel(tag):
    f = np.array([[float(t) for t in ln.split()] for ln in open(os.path.join(
        DATA, "wall_budget_dns", "channel_lee_moser", f"LM_Channel_{tag}_vel_fluc_prof.dat")) if ln.strip() and not ln.lstrip().startswith("%")])
    ret = float(tag)
    sel = (f[:, 1] > 3 * np.sqrt(ret)) & (f[:, 1] < 0.15 * ret)
    q2 = f[sel, 2] + f[sel, 3] + f[sel, 4]
    return np.array([np.median(f[sel, 2] / q2), np.median(f[sel, 3] / q2), np.median(f[sel, 4] / q2), np.median(-f[sel, 5] / q2)])


if __name__ == "__main__":
    BASE, FINE = (28, 56, 1600), (42, 84, 2400)
    ok = check_exact()

    b = solve("coupling", S_COUP, 1e-3, BASE)
    birth = b[2] if b else np.full(4, np.nan)
    c2 = b is not None and abs(birth[0] - 0.5) < 1e-3 and abs(birth[2] - 0.5) < 1e-3 and abs(birth[1]) < 1e-3
    ok &= bool(c2)
    print(f"C2 Hunt-Graham limit, birth state at c = 1e-3: uu, vv, ww = {birth[0]:.4f}, {birth[1]:.4f}, {birth[2]:.4f} (exact 1/2, 0, 1/2): {'PASS' if c2 else 'FAIL'}")

    far = solve("coupling", S_COUP, 20.0, BASE)
    ref = np.array([0.511, 0.182, 0.306, 0.127])
    c3 = far is not None and np.max(np.abs(far[1] / ref - 1)) < 0.02 and abs(far[0] / 0.2531 - 1) < 0.02
    ok &= bool(c3)
    print("C3 far from the wall, c = 20: " + (", ".join(f"{v:.3f}" for v in far[1]) + f", lambda {far[0]:.4f}" if far else "no solution")
          + f" (LOOP4: 0.511, 0.182, 0.306, 0.127, 0.2531): {'PASS' if c3 else 'FAIL'}")

    CS = [0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.4, 2.0, 3.0, 5.0, 8.0, 12.0, 20.0]
    targets = {"coupling": S_COUP * I_LRA / (3 * K_O), "uniform": S_UNIF * I_LRA / (3 * K_O)}
    r_jump = np.exp(I_LRA / K_O)
    fork = S_COUP * (1 - r_jump ** (-2 / 3)) / 2
    tables = {}
    for form, s in (("coupling", S_COUP), ("uniform", S_UNIF)):
        rows, Rhat = [], None
        for c in CS[::-1]:
            out = solve(form, s, c, BASE, Rhat)
            rows.append((c, out))
            Rhat = out[1] if out else None
        tables[form] = rows[::-1]
        print(f"table, {form} form (s = {s}); target lambda/2 = {targets[form]:.4f}" + (f" (discrete-cascade fork {fork:.4f})" if form == "coupling" else ""))
        print("        c   lambda/2   uu/q2   vv/q2   ww/q2  -uv/q2 | birth uu, vv, ww")
        for c, out in tables[form]:
            if out is None:
                print(f"   {c:6.2f}   no growing state or fixed point not converged")
            else:
                print(f"   {c:6.2f}   {out[0]/2:.4f}   " + "  ".join(f"{v:.3f}" for v in out[1]) + " | " + "  ".join(f"{v:.3f}" for v in out[2][:3]))

    def root(form, s, target, res):
        rows = tables[form]
        g = [(c, o[0] / 2 - target) for c, o in rows if o is not None]
        br = [(g[i][0], g[i + 1][0]) for i in range(len(g) - 1) if g[i][1] * g[i + 1][1] < 0]
        if not br:
            return None, br
        fn = lambda c: solve(form, s, c, res)[0] / 2 - target
        cstar = brentq(fn, br[-1][0], br[-1][1], xtol=1e-3, rtol=1e-3)
        return (cstar, solve(form, s, cstar, res)), br

    def kappa(s, cstar, out):
        return (s * I_LRA) ** 1.5 * np.sqrt(2 * out[1][3] / out[0]) / cstar

    meas = channel("5200")
    print("measured, channel 5200 log layer (seen before the freeze): " + ", ".join(f"{n} {v:.3f}" for n, v in zip(NAMES, meas)))
    sol, br = root("coupling", S_COUP, targets["coupling"], BASE)
    if sol is None:
        print("no root c* of lambda/2 = target in [0.05, 20]: FAIL (no equilibrium size)")
        print("VERDICT ratios: FAIL\nVERDICT kappa: FAIL")
        sys.exit(1)
    cstar, out = sol
    print(f"sign changes of lambda/2 - target on the grid: {br} (the largest-c bracket is used)")
    solf, _ = root("coupling", S_COUP, targets["coupling"], FINE)
    cf, outf = solf
    dconv = max(float(np.max(np.abs(outf[1] / out[1] - 1))), abs(cf / cstar - 1))
    c4 = dconv < 0.02
    ok &= c4
    print(f"C4 convergence: c* = {cstar:.4f} (refined {cf:.4f}); largest change of a ratio or of c* {dconv:.1e}: {'PASS' if c4 else 'FAIL'}")
    err = out[1] / meas - 1
    print(f"prediction at c* = {cstar:.3f}: " + ", ".join(f"{n} {v:.3f} ({e:+.0%})" for n, v, e in zip(NAMES, out[1], err)))
    a, half = out[1][3], out[0] / 2
    print(f"model's own consistency: -uv/q2 = {a:.4f} against lambda/2 = {half:.4f}; pressure transport of the image term = "
          f"{half/a-1:+.0%} of production ({'W3/W7 self-contradicted' if abs(half/a-1) > 0.2 else 'within 20%'})")
    kap = kappa(S_COUP, cstar, out)
    print(f"Karman constant: kappa = {kap:.3f} (refined {kappa(S_COUP, cf, outf):.3f}); band 0.30 to 0.50")
    ratios_ok = bool(ok and np.all(np.abs(err) <= 0.20))
    kappa_ok = bool(ok and 0.30 <= kap <= 0.50)
    print("reported, not scored:")
    sol2, _ = root("coupling", S_COUP, fork, BASE)
    if sol2:
        print(f"   discrete-cascade fork (target {fork:.4f}): c* = {sol2[0]:.3f}, ratios " + ", ".join(f"{v:.3f}" for v in sol2[1][1]) + f", kappa = {kappa(S_COUP, *sol2):.3f}")
    else:
        print(f"   discrete-cascade fork (target {fork:.4f}): no root")
    sol3, _ = root("uniform", S_UNIF, targets["uniform"], BASE)
    if sol3:
        print(f"   uniform-rate form (s = 0.32, target {targets['uniform']:.4f}): c* = {sol3[0]:.3f}, ratios " + ", ".join(f"{v:.3f}" for v in sol3[1][1]) + f", kappa = {kappa(S_UNIF, *sol3):.3f}")
    else:
        print(f"   uniform-rate form (s = 0.32, target {targets['uniform']:.4f}): no root")
    print("   channel 1000 log layer: " + ", ".join(f"{n} {v:.3f}" for n, v in zip(NAMES, channel("1000"))))
    print("VERDICT ratios: " + ("PASS" if ratios_ok else "FAIL"))
    print("VERDICT kappa: " + ("PASS" if kappa_ok else "FAIL"))
    sys.exit(0 if (ratios_ok and kappa_ok) else 1)
