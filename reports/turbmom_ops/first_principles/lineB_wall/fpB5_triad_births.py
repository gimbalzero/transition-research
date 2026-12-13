"""fpB5: births from the quasi-normal covariance of the nonlinear term on one shell, as frozen in LOOPB5_FREEZE.md
(d4f4285). Owner sandbox, line B, 2026-12-13. Screen-grade, NOT blind. Exits non-zero unless both scored parts pass.
"""
import os
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import brentq
from scipy.linalg import solve_continuous_lyapunov
import fpB1_wall_modes as b1
import fpB4_localised_foot as b4

BETA_MAX = 80.0
NPSI = 48
TC = np.array([0.526, 0.188, 0.287, 0.139])
SGRID = np.round(np.arange(0.2, 2.0001, 0.1), 2)
SIX = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]


class Shell:
    """Directions, rapid-distortion matrices and direction bins for one grid."""

    def __init__(self, ntheta, nphi, steps):
        self.nt, self.nphi, self.steps = ntheta, nphi, steps
        mu, wmu = np.polynomial.legendre.leggauss(ntheta)
        self.mu, self.wmu = mu, wmu
        self.edges = -1 + np.cumsum(wmu)
        phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
        MU, PH = np.meshgrid(mu, phi, indexing="ij")
        st = np.sqrt(1 - MU**2)
        self.n0 = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)
        self.wt = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()
        self.iphi = np.tile(np.arange(nphi), ntheta)
        n = len(self.n0)
        self.P = np.eye(3)[None] - self.n0[:, :, None] * self.n0[:, None, :]
        nx, ny0, nz = self.n0[:, 0], self.n0[:, 1], self.n0[:, 2]
        dbeta = BETA_MAX / steps
        self.beta = np.arange(steps + 1) * dbeta

        def rhs(beta, M):
            k = self.n0.copy()
            k[:, 1] = ny0 - beta * nx
            col = 2 * k * (nx / np.sum(k * k, 1))[:, None]
            col[:, 0] -= 1.0
            return col[:, :, None] * M[:, 1:2, :]

        M = np.repeat(np.eye(3)[None], n, 0)
        self.M = np.empty((steps + 1, n, 3, 3), np.float32)
        self.basis = np.empty((steps + 1, n, 4), np.float32)
        band = np.empty((steps + 1, n), np.int64)
        for i in range(steps + 1):
            b = i * dbeta
            self.M[i] = M
            ky = ny0 - b * nx
            k2 = nx**2 + ky**2 + nz**2
            self.basis[i] = np.stack([nx**2 / k2, ky**2 / k2, nz**2 / k2, -2 * nx * ky / k2], 1)
            band[i] = np.clip(np.searchsorted(self.edges, ky / np.sqrt(k2)), 0, ntheta - 1)
            k1 = rhs(b, M); k2_ = rhs(b + dbeta / 2, M + dbeta / 2 * k1)
            k3 = rhs(b + dbeta / 2, M + dbeta / 2 * k2_); k4 = rhs(b + dbeta, M + dbeta * k3)
            M = M + dbeta / 6 * (k1 + 2 * k2_ + 2 * k3 + k4)
        self.flat = band * nphi + self.iphi[None, :]
        self.flat_m = (ntheta - 1 - band) * nphi + ((self.iphi + nphi // 2) % nphi)[None, :]
        self.tw = np.full(steps + 1, dbeta); self.tw[[0, -1]] = dbeta / 2
        self.binw = np.repeat(wmu, nphi) / (2 * nphi)
        psi = (np.arange(NPSI) + 0.5) * 2 * np.pi / NPSI
        self.triads = self._triads(self.n0, psi)

    def lookup(self, d):
        band = np.clip(np.searchsorted(self.edges, d[..., 1]), 0, self.nt - 1)
        ph = np.mod(np.arctan2(d[..., 2], d[..., 0]), 2 * np.pi)
        return band * self.nphi + np.minimum((ph / (2 * np.pi / self.nphi)).astype(int), self.nphi - 1)

    def _triads(self, kh, psi):
        ref = np.where(np.abs(kh[:, 1:2]) < 0.9, np.array([[0.0, 1.0, 0.0]]), np.array([[1.0, 0.0, 0.0]]))
        e1 = np.cross(kh, ref); e1 /= np.linalg.norm(e1, axis=1)[:, None]
        e2 = np.cross(kh, e1)
        p = 0.5 * kh[:, None, :] + (np.sqrt(3) / 2) * (np.cos(psi)[None, :, None] * e1[:, None, :] + np.sin(psi)[None, :, None] * e2[:, None, :])
        q = kh[:, None, :] - p
        return self.lookup(p), self.lookup(q)

    def births(self, dens, kh=None, wt=None):
        """F at directions kh (default: the grid) from the density dens[bin, 3, 3]; includes the weights, trace sums to 1."""
        if kh is None:
            kh, wt, (ip, iq), P = self.n0, self.wt, self.triads, self.P
        else:
            psi = (np.arange(NPSI) + 0.5) * 2 * np.pi / NPSI
            ip, iq = self._triads(kh, psi)
            P = np.eye(3)[None] - kh[:, :, None] * kh[:, None, :]
        Pp, Pq = dens[ip], dens[iq]
        a = np.einsum("ni,npij,nj->np", kh, Pp, kh)
        t1 = np.einsum("np,npab->nab", a, Pq)
        vq = np.einsum("npan,nn->npa", Pq, kh) if False else np.einsum("npaj,nj->npa", Pq, kh)
        vp = np.einsum("npbj,nj->npb", Pp, kh)
        t2 = np.einsum("npa,npb->nab", vq, vp)
        F = P @ (t1 + t2) @ P
        F = 0.5 * (F + F.transpose(0, 2, 1)) * wt[:, None, None]
        return F / np.trace(F, axis1=1, axis2=2).sum()

    def iso_births(self):
        return self.wt[:, None, None] * self.P / 2

    def evaluate(self, s, Rhat, F):
        """One pass: growth rate, stresses, direction-resolved density, mean hazard, and the weights W."""
        C = (self.M @ F[None].astype(np.float32)) @ self.M.transpose(0, 1, 3, 2)
        e = (C[..., 0, 0] + C[..., 1, 1] + C[..., 2, 2]).astype(np.float64)
        q = 3 * s * (self.basis @ Rhat.astype(np.float32)).astype(np.float64)
        dbeta = self.beta[1] - self.beta[0]
        Lam = np.zeros_like(q)
        Lam[1:] = np.cumsum(0.5 * (q[1:] + q[:-1]), 0) * dbeta
        surv = np.exp(-Lam)
        H = np.sum(q * surv * e, 1)
        E0 = float(e[0].sum())
        Fn = lambda l: b1.trap(H * np.exp(-l * self.beta), self.beta) - E0
        if Fn(-0.02) <= 0:
            return None
        lam = brentq(Fn, -0.02, 20.0)
        W = surv * (np.exp(-lam * self.beta) * self.tw)[:, None]
        R = np.array([np.sum(W * C[..., i, j]) for i, j in ((0, 0), (1, 1), (2, 2), (0, 1))])
        R[3] = -R[3]
        nb = self.nt * self.nphi
        dens = np.zeros((nb, 3, 3))
        for i, j in SIX:
            wv = (W * C[..., i, j]).ravel()
            m = 0.5 * (np.bincount(self.flat.ravel(), wv, nb) + np.bincount(self.flat_m.ravel(), wv, nb)) / self.binw
            dens[:, i, j] = dens[:, j, i] = m
        hbar = float(np.sum(q * W * e) / np.sum(W * e))
        return lam, R / R[:3].sum(), dens, hbar, W

    def solve(self, s, triad=True, iters=400):
        Rhat = np.array([1 / 3, 1 / 3, 1 / 3, 0.0])
        F = self.iso_births()
        for it in range(iters):
            out = self.evaluate(s, Rhat, F)
            if out is None:
                return None
            lam, Rn, dens, hbar, W = out
            Fn = self.births(dens) if triad else F
            dR = np.max(np.abs(Rn - Rhat))
            dF = np.max(np.abs(Fn - F)) / np.max(np.abs(F))
            Rhat = 0.5 * Rhat + 0.5 * Rn
            F = 0.5 * F + 0.5 * Fn
            if dR < 1e-6 and dF < 1e-4:
                return dict(s=s, lam=lam, R=Rhat, F=F, dens=dens, hbar=hbar, W=W, it=it + 1, conv=True)
        return dict(s=s, lam=lam, R=Rhat, F=F, dens=dens, hbar=hbar, W=W, it=iters, conv=False)


_SH = {}


def shell(res):
    if res not in _SH:
        _SH[res] = Shell(*res)
    return _SH[res]


def scan_one(args):
    res, s = args
    o = shell(res).solve(s)
    return None if o is None else (s, o["lam"], o["R"], o["it"], o["conv"])


def foot(sh, sol, cs, F=None):
    """rho(c) = (uu, vv, ww, -uv) of the wall-free population seen through the exact blocked fields of LOOPB1."""
    F = sol["F"] if F is None else F
    out = []
    for c in cs:
        acc = np.zeros(4)
        for lo in range(0, len(sh.n0), 288):
            ix = slice(lo, lo + 288)
            A = np.array(b1.trajectories(c, 0, 0, sh.steps, n0=sh.n0[ix], wt=sh.wt[ix], keepA=True)[4])
            Rm = np.real((A @ F[ix][None]) @ np.conj(A.transpose(0, 1, 3, 2)))
            Wc = sol["W"][:, ix]
            acc += np.array([np.sum(Wc * Rm[..., 0, 0]), np.sum(Wc * Rm[..., 1, 1]), np.sum(Wc * Rm[..., 2, 2]), -np.sum(Wc * Rm[..., 0, 1])])
        out.append(acc)
    return np.array(out)


def foot_numbers(sh, sol, F=None):
    cw = 1.648 * np.geomspace(0.042, 0.15, 5)
    rho = foot(sh, sol, np.r_[1e-3, cw], F)
    return rho[0, 2] / rho[0, 0], rho[1:, 2].mean() / rho[1:, 0].mean(), rho


class Damped(b4.ChannelProfile):
    def __init__(self, dbar):
        super().__init__()
        self.f = dbar / b4.DAMP

    def __call__(self, y):
        U, Up, Upp, d, dp = super().__call__(y)
        return U, Up, Upp, self.f * d, self.f * dp


def response_F(args):
    N, Re, k, Fk, yh, w, prof = args
    g = b4.Grid(N)
    U, Up, Upp, d, dp = prof(g.yi)
    kx, ky, kz = k
    k2 = kx**2 + kz**2
    L, Minv, (Cu, Cv, Cw), _ = b4.operator(g, Re, kx, kz, U, Up, Upp, d, dp)
    env = np.exp(-(g.x - yh) ** 2 / (2 * w**2)) * np.exp(1j * ky * (g.x - yh))
    val, vec = np.linalg.eigh(Fk)
    cols = []
    for lamb, a in zip(val, vec.T):
        if lamb <= 1e-12 * val.max():
            continue
        fu, fv, fw = a[0] * env, a[1] * env, a[2] * env
        dv = (g.D @ (1j * kx * fu + 1j * kz * fw))[1:N]
        cols.append(np.sqrt(lamb) * np.r_[Minv @ (-k2 * fv[1:N] - dv), 1j * kz * fu[1:N] - 1j * kx * fw[1:N]])
    B = np.stack(cols, 1)
    X = solve_continuous_lyapunov(L, -B @ B.conj().T)
    XU, XW = Cu @ X, Cw @ X
    return np.stack([np.real(np.einsum("ij,ij->i", XU, Cu.conj())), np.real(np.einsum("ij,ij->i", XW, Cw.conj()))], 1)


if __name__ == "__main__":
    BASE, FINE = (24, 48, 1600), (36, 72, 2400)
    ok = True
    sh = shell(BASE)
    # T1: isotropic population gives isotropic births
    dens_iso = np.zeros((sh.nt * sh.nphi, 3, 3))
    dens_iso[:] = (np.eye(3)[None] - sh.n0[:, :, None] * sh.n0[:, None, :]) / 2
    Fi = sh.births(dens_iso)
    t1 = float(np.max(np.abs(Fi - sh.iso_births()) / sh.wt[:, None, None]))
    ok &= t1 < 0.02
    print(f"T1 isotropic population -> births: largest deviation from P/2, in units of the mean trace, {t1:.1e}: {'PASS' if t1 < 0.02 else 'FAIL'}")
    o = sh.solve(0.45, triad=False)
    ref = np.array([0.511, 0.182, 0.306, 0.127])
    t2 = o is not None and np.max(np.abs(o["R"] / ref - 1)) < 0.02 and abs(o["lam"] / 0.2531 - 1) < 0.02
    ok &= bool(t2)
    print("T2 isotropic births at s = 0.45: " + ", ".join(f"{v:.3f}" for v in o["R"]) + f", lambda {o['lam']:.4f} (LOOP4: 0.511, 0.182, 0.306, 0.127, 0.2531): {'PASS' if t2 else 'FAIL'}")
    iso_sol = o
    with ProcessPoolExecutor(4) as ex:
        rows = list(ex.map(scan_one, [(BASE, s) for s in SGRID]))
    print("triad births, straight shear (base grid):    s   lambda   uu/q2   vv/q2   ww/q2  -uv/q2   iterations")
    valid = []
    for s, r in zip(SGRID, rows):
        if r is None:
            print(f"   {s:4.1f}  no growing state")
            continue
        print(f"   {r[0]:4.1f}  {r[1]:.4f}  " + "  ".join(f"{v:.3f}" for v in r[2]) + f"   {r[3]}{'' if r[4] else '  NOT CONVERGED'}")
        if r[4]:
            valid.append(r)
    if not valid:
        print("no converged fixed point: FAIL\nVERDICT B5-a (straight shear): FAIL\nVERDICT B5-b (wall foot): FAIL")
        sys.exit(1)
    best = max(valid, key=lambda r: r[1])
    sstar = best[0]
    interior = SGRID[0] < sstar < SGRID[-1]
    near = [s for s in SGRID if abs(s - sstar) < 0.11]
    with ProcessPoolExecutor(3) as ex:
        frows = [r for r in ex.map(scan_one, [(FINE, s) for s in near]) if r is not None and r[4]]
    fbest = max(frows, key=lambda r: r[1]) if frows else None
    same = fbest is not None and fbest[0] == sstar
    sol = sh.solve(sstar)
    emin = float(np.min(np.linalg.eigvalsh(sol["F"] / sh.wt[:, None, None])))
    t3 = emin > -1e-6
    ok &= bool(t3)
    print(f"T3 births positive semi-definite at s*: smallest eigenvalue {emin:.1e} of the mean trace: {'PASS' if t3 else 'FAIL'}")
    fa0, faw, rho = foot_numbers(sh, sol)
    shf = shell(FINE)
    solf = shf.solve(sstar)
    ff0, ffw, _ = foot_numbers(shf, solf)
    dconv = max(float(np.max(np.abs(solf["R"] / sol["R"] - 1))), abs(ffw / faw - 1))
    t4 = bool(interior and same and dconv < 0.02 and sol["conv"] and solf["conv"])
    ok &= t4
    print(f"T4 s* = {sstar:.1f} (interior: {interior}; refined grid picks {fbest[0] if fbest else 'none'}); largest change on refinement of a ratio or of the foot ratio {dconv:.1e}: {'PASS' if t4 else 'FAIL'}")
    err = sol["R"] / TC - 1
    print(f"B5-a straight shear at s* = {sstar:.1f}, lambda {sol['lam']:.4f}: " + ", ".join(f"{n} {v:.3f} ({e:+.0%})" for n, v, e in zip(b1.NAMES, sol["R"], err)) + "  (Tavoularis & Corrsin 0.526, 0.188, 0.287, 0.139; limit 15%)")
    print(f"B5-b wall foot: rho_ww/rho_uu over the window {faw:.3f} (refined {ffw:.3f}); measured 0.465; error {faw/0.465-1:+.0%} (limit 30%); at c = 1e-3: {fa0:.3f}")
    pa = bool(ok and np.all(np.abs(err) <= 0.15))
    pb = bool(ok and abs(faw / 0.465 - 1) <= 0.30)
    print("reported, not scored:")
    i0, iw, _ = foot_numbers(sh, iso_sol)
    print(f"   same foot with isotropic births (LOOP4 population, s = 0.45): window {iw:.3f}, c = 1e-3 {i0:.3f}")
    s45 = sh.solve(0.45)
    if s45 is not None:
        a0, aw, _ = foot_numbers(sh, s45)
        print(f"   triad births at s = 0.45: ratios " + ", ".join(f"{v:.3f}" for v in s45["R"]) + f", lambda {s45['lam']:.4f}; foot ratio window {aw:.3f}")
    bw = sol["F"] / sh.wt[:, None, None]
    tr = np.trace(bw, axis1=1, axis2=2)
    print(f"   shape of the births at s*: share of born energy in uu, vv, ww = " + ", ".join(f"{np.trace(sol['F'][:, [i]][:, :, [i]].sum(0)):.3f}" for i in range(3))
          + f"; birth rate per direction, max/min = {tr.max()/tr.min():.1f}; mean hazard {sol['hbar']:.3f}")
    # LOOPB4 operator with these births (reported)
    dirs = b4.directions(10, 12, 1.648 / 0.5)
    kh = np.array([k / np.linalg.norm(k) for k, _ in dirs])
    Fk = sh.births(sol["dens"], kh, np.array([w for _, w in dirs]))
    prof = Damped((sol["hbar"] + sol["lam"]) / 2)
    with ProcessPoolExecutor(4) as ex:
        res = list(ex.map(response_F, [(200, prof.ret, k, Fk[i], -0.5, 0.25, prof) for i, (k, _) in enumerate(dirs)], chunksize=4))
    tot = sum(res)
    g = b4.Grid(200)
    xi = 1 + g.yi
    od = np.argsort(xi)
    lw = np.linspace(np.log(0.042), np.log(0.15), 200)
    wu, ww_ = (np.interp(lw, np.log(xi[od]), tot[od, j]).mean() for j in (0, 1))
    print(f"   LOOPB4 operator with these births (damping {(sol['hbar'] + sol['lam'])/2:.3f} |dU/dy|): slope ratio ww/uu = {ww_/wu:.3f} (isotropic births gave 1.07)")
    print("VERDICT B5-a (straight shear): " + ("PASS" if pa else "FAIL"))
    print("VERDICT B5-b (wall foot): " + ("PASS" if pb else "FAIL"))
    sys.exit(0 if (pa and pb) else 1)
