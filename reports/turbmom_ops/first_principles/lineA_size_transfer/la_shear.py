"""la_shear: solver for homogeneous shear with the triad pair-exchange hand-over, as frozen in LOOPA2_FREEZE.md.
Rapid-distortion cohorts carrying size, direction and polarisation; births given by the tabulated triad kernel.
Sandbox line A, screen-grade. Library; the frozen runs are in fpA2_shear_triad.py."""
import os
import sys
import numpy as np
import scipy.sparse as sp
from multiprocessing import Pool
from scipy.sparse.linalg import eigs, LinearOperator
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from fp9_curved_predict import operator          # exact rapid-distortion operator (unit shear, with pressure)
from la_kernel import ThetaLRA, ThetaEDQNM

KO, TMAX, KMIN, KMAX = 1.72, 200.0, 1e-3, 1e3
C_LRA = 2                                         # response-kernel factor fixed by LOOPA1 (K_o = 1.7223)
G = {}


# ---------------------------------------------------------------- direction grid
class Grid:
    def __init__(self, ntheta, nphi):
        mu, wmu = np.polynomial.legendre.leggauss(ntheta)
        phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
        MU, PH = np.meshgrid(mu, phi, indexing="ij")
        st = np.sqrt(1 - MU**2)
        self.k = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)     # polar axis y
        self.e2 = np.stack([np.sin(PH), 0 * PH, -np.cos(PH)], -1).reshape(-1, 3)
        self.e1 = np.cross(self.e2, self.k)
        self.w = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()
        th = np.arccos(mu)                                                               # decreasing in mu index
        self.th_mid = 0.5 * (th[1:] + th[:-1])[::-1]                                     # increasing
        self.ntheta, self.nphi, self.N = ntheta, nphi, ntheta * nphi

    def cell(self, v):
        """Index of the nearest grid direction (in polar angle and azimuth) of vectors v[..., 3]."""
        r = np.linalg.norm(v, axis=-1)
        th = np.arccos(np.clip(v[..., 1] / r, -1, 1))
        it = self.ntheta - 1 - np.searchsorted(self.th_mid, th)
        ip = np.floor(np.mod(np.arctan2(v[..., 2], v[..., 0]), 2 * np.pi) / (2 * np.pi / self.nphi)).astype(int)
        return it * self.nphi + np.minimum(ip, self.nphi - 1)


def rotate_to(v, a, b):
    """Minimal rotation taking unit vector a to unit vector b, applied to vectors v normal to a."""
    return v - (np.sum(b * v, -1) / (1 + np.sum(a * b, -1)))[..., None] * (a + b)


# ---------------------------------------------------------------- rapid distortion of polarised cohorts
def precompute(ntheta, nphi, dt):
    g = Grid(ntheta, nphi)
    N = g.N
    nt = int(round(TMAX / dt))
    k0 = g.k
    kx = k0[:, 0]
    V = np.stack([g.e1, g.e2], -1)                                   # (N, 3, 2): columns M e_a

    def rhs(t, V):
        k = k0.copy(); k[:, 1] -= t * kx
        return operator(k, kx, 0.0) @ V

    Tm = np.empty((nt, N, 3, 3), np.float32)                         # death components <- birth components
    S4 = np.empty((nt, N, 3, 4), np.float32)                         # uu, vv, ww, -uv <- birth components
    lnmag = np.empty((nt, N), np.float32)
    cellp = np.empty((nt, N), np.int32)
    for i in range(nt):
        t = i * dt
        a = rhs(t, V); b = rhs(t + dt / 2, V + dt / 2 * a); c = rhs(t + dt / 2, V + dt / 2 * b); d = rhs(t + dt, V + dt * c)
        Vn = V + dt / 6 * (a + 2 * b + 2 * c + d)
        m = 0.5 * (V + Vn)                                           # mid-step
        V = Vn
        k = k0.copy(); k[:, 1] -= (t + dt / 2) * kx
        mag = np.linalg.norm(k, axis=1)
        kh = k / mag[:, None]
        ci = g.cell(kh)
        m1, m2 = m[:, :, 0], m[:, :, 1]
        r1, r2 = rotate_to(m1, kh, g.k[ci]), rotate_to(m2, kh, g.k[ci])
        n11, n21 = np.sum(g.e1[ci] * r1, 1), np.sum(g.e2[ci] * r1, 1)
        n12, n22 = np.sum(g.e1[ci] * r2, 1), np.sum(g.e2[ci] * r2, 1)
        Tm[i, :, 0] = np.stack([n11**2, n21**2, n11 * n21], -1)                         # birth comp 11 -> (11, 22, 12)
        Tm[i, :, 1] = np.stack([n12**2, n22**2, n12 * n22], -1)                         # birth comp 22
        Tm[i, :, 2] = np.stack([2 * n11 * n12, 2 * n21 * n22, n11 * n22 + n12 * n21], -1)   # birth comp 12
        S4[i, :, 0] = np.stack([m1[:, 0]**2, m1[:, 1]**2, m1[:, 2]**2, -m1[:, 0] * m1[:, 1]], -1)
        S4[i, :, 1] = np.stack([m2[:, 0]**2, m2[:, 1]**2, m2[:, 2]**2, -m2[:, 0] * m2[:, 1]], -1)
        S4[i, :, 2] = np.stack([2 * m1[:, 0] * m2[:, 0], 2 * m1[:, 1] * m2[:, 1], 2 * m1[:, 2] * m2[:, 2],
                                -(m1[:, 0] * m2[:, 1] + m2[:, 0] * m1[:, 1])], -1)
        lnmag[i] = np.log(mag)
        cellp[i] = ci
    ch = np.ones((nt, N), bool); ch[1:] = cellp[1:] != cellp[:-1]     # runs of constant cell along each path
    seg = np.cumsum(ch, 0) - 1
    off = np.concatenate([[0], np.cumsum(seg[-1] + 1)[:-1]])
    seg = (seg + off[None]).astype(np.int32)
    nseg = int(seg.max()) + 1
    seg_cell = np.empty(nseg, np.int64); seg_cell[seg[ch]] = cellp[ch]
    seg_d0 = np.empty(nseg, np.int64); seg_d0[seg[ch]] = np.nonzero(ch)[1]
    trmax = np.max(S4[..., :3].sum(-1)[:, :, :2], axis=(1, 2))        # largest energy growth at each age
    G.update(grid=g, dt=dt, nt=nt, Tm=Tm, S4=S4, lnmag=lnmag, seg=seg, nseg=nseg, seg_cell=seg_cell, seg_d0=seg_d0,
             trmax=trmax, cellp=cellp)
    return g


# ---------------------------------------------------------------- the triad kernel on the grid
def catalyst_quadrature(chi, delta, s_max=32.0, per_bin=3, ng=24, na=24):
    n_s = int(np.ceil(np.log(s_max / chi) / (delta / per_bin))) + 1
    ls = np.linspace(np.log(chi), np.log(s_max), n_s)
    wls = np.gradient(ls); wls[0] *= 0.5; wls[-1] *= 0.5
    wls[0] += 0.75                                                    # catalysts below chi, lumped on the shell s = chi
    xg, wg = np.polynomial.legendre.leggauss(ng)
    al = (np.arange(na) + 0.5) * 2 * np.pi / na
    S, C, A = np.meshgrid(np.exp(ls), xg, al, indexing="ij")
    W = wls[:, None, None] * wg[None, :, None] * np.ones(na)[None, None, :] / na
    return S.ravel(), C.ravel(), A.ravel(), W.ravel()


def triad_coefficients(theta, S, C):
    """Rates per d(ln s) d(cos gamma) d(alpha)/(2 pi), without K_o: S, V, X parts; and rho."""
    rho = np.sqrt(1 + S * S + 2 * S * C)
    sg2 = 1 - C * C
    base = theta(rho**(2 / 3), 1.0, S**(2 / 3)) * rho * S**(-2 / 3)
    aS = sg2 / rho
    aV = (1 - S * S) * (rho * rho - S * S) * sg2 / rho**3
    aX = (1 - S * S) * sg2 / rho**2
    return base * aS, base * aV, base * aX, rho


def build_kernel(g, delta, chi, theta, pref):
    """K[o, (d', c'), (d, c)]: share of the covariance dying at direction d, component c that is reborn at direction
    d', component c', o size bins away. pref = K_o x (prefactor of theta). Returns K, the lowest offset and eta0."""
    S, C, A, W = catalyst_quadrature(chi, delta)
    rS, rV, rX, rho = triad_coefficients(theta, S, C)
    rS, rV, rX = (pref * W * r for r in (rS, rV, rX))
    eta0 = float(np.sum(0.5 * (rS + rV)))
    lr = np.log(rho) / delta
    omin = int(np.floor(np.log(1 / 32.0) / delta))
    omax = int(np.ceil(np.log(33.0) / delta)) + 1
    lr = np.clip(lr, omin, omax - 1e-9)
    o0 = np.floor(lr).astype(int); f = lr - o0
    noff = omax - omin + 1
    N = g.N
    K = np.zeros((noff, 3 * N, 3 * N), np.float32)
    ca, sa, sg = np.cos(A), np.sin(A), np.sqrt(1 - C * C)
    # parent components (11, 22, 12) -> triangle basis
    Caa = np.stack([ca**2, sa**2, 2 * sa * ca], -1)
    Cbb = np.stack([sa**2, ca**2, -2 * sa * ca], -1)
    Cab = np.stack([-sa * ca, sa * ca, ca**2 - sa**2], -1)
    for d in range(N):
        p, e1, e2 = g.k[d], g.e1[d], g.e2[d]
        ep = ca[:, None] * e1 + sa[:, None] * e2
        nh = -sa[:, None] * e1 + ca[:, None] * e2
        k = p[None] + S[:, None] * (C[:, None] * p[None] + sg[:, None] * ep)
        kh = k / np.linalg.norm(k, axis=1)[:, None]
        ek = np.cross(nh, kh)
        ci = g.cell(kh)
        u = rotate_to(ek, kh, g.k[ci]); v = rotate_to(nh, kh, g.k[ci])
        u1, u2 = np.sum(g.e1[ci] * u, 1), np.sum(g.e2[ci] * u, 1)
        v1, v2 = np.sum(g.e1[ci] * v, 1), np.sum(g.e2[ci] * v, 1)
        dV = np.stack([u1 * u1, u2 * u2, u1 * u2], -1) * rV[:, None]              # daughter (11, 22, 12)
        dS = np.stack([v1 * v1, v2 * v2, v1 * v2], -1) * rS[:, None]
        dX = np.stack([2 * u1 * v1, 2 * u2 * v2, u1 * v2 + u2 * v1], -1) * rX[:, None]
        for c in range(3):
            val = dV * Caa[:, c:c + 1] + dS * Cbb[:, c:c + 1] + dX * Cab[:, c:c + 1]   # (nodes, 3 daughter comps)
            for cp in range(3):
                key = (o0 - omin) * (3 * N) + ci * 3 + cp
                col = np.bincount(key, val[:, cp] * (1 - f), noff * 3 * N) + np.bincount(key + 3 * N, val[:, cp] * f, noff * 3 * N + 3 * N)[:noff * 3 * N]
                K[:, :, d * 3 + c] += col.reshape(noff, 3 * N).astype(np.float32)
    K /= eta0
    return K, omin, eta0


def apply_kernel(K, omin, deaths, nb, N):
    """deaths (nb, 3N) -> births (nb, 3N), plus the trace leaving above the top and below the bottom bin."""
    births = np.zeros((nb, 3 * N), np.float32)
    out = low = 0.0
    tr = np.zeros(3 * N, np.float32); tr[0::3] = 1; tr[1::3] = 1
    for io in range(K.shape[0]):
        o = io + omin
        lo, hi = max(0, o), min(nb, nb + o)                           # daughter bins j' = j + o
        Ko = K[io]
        if hi > lo:
            births[lo:hi] += deaths[lo - o:hi - o] @ Ko.T
        colsum = tr @ Ko                                              # trace sent by each parent component
        if o > 0:
            out += float(np.sum(deaths[max(0, nb - o):] @ colsum))
        if o < 0:
            low += float(np.sum(deaths[:min(nb, -o)] @ colsum))
    return births, out, low


# ---------------------------------------------------------------- births -> deaths along the rapid-distortion paths
def cohort_block(args):
    j0, lam, eta0, delta, nb = args
    Tm, S4, lnmag, seg, nseg, dt, nt = (G[k] for k in ("Tm", "S4", "lnmag", "seg", "nseg", "dt", "nt"))
    N = lnmag.shape[1]
    l0 = np.log(KMIN)
    lk0 = l0 + (j0 + 0.5) * delta
    W = np.ones(N)
    acc = np.zeros((nseg * nb, 9))
    Rcol = np.zeros((N, 3, 4)); Ecol = np.zeros((N, 3, nb)); outc = np.zeros((N, 3)); lowc = np.zeros((N, 3))
    CH = 250
    dcol = np.arange(N)[None, :]
    for s in range(0, nt, CH):
        idx = np.arange(s, min(s + CH, nt))
        tm = (idx + 0.5) * dt
        lk = lk0 + lnmag[idx].astype(float) + 0.5 * lam * tm[:, None]
        h = eta0 * np.exp(lk * (2.0 / 3.0))
        cum = np.cumsum(h * dt, 0)
        Wstart = W[None] * np.exp(-(cum - h * dt))
        frac = -np.expm1(-h * dt)
        base = Wstart * np.exp(-lam * tm)[:, None]
        dead = base * frac
        dwell = dead / h
        T = Tm[idx].astype(float); S = S4[idx].astype(float)
        Rcol += np.einsum("tn,tncs->ncs", dwell, S)
        trc = S[..., :3].sum(-1)                                      # (t, N, 3 birth comps)
        x = (lk - l0) / delta - 0.5
        top = x >= nb - 0.5; bot = x < -0.5
        outc += np.einsum("tn,tnc->nc", dead * top, trc)
        lowc += np.einsum("tn,tnc->nc", dead * bot, trc)
        ok = ~(top | bot)
        xx = np.clip(x, 0, nb - 1 - 1e-9)
        i0 = np.floor(xx).astype(np.int64); f = xx - i0
        w0 = np.where(ok, 1 - f, 0.0); w1 = np.where(ok, f, 0.0)
        key = seg[idx].astype(np.int64) * nb + i0
        k0r, k1r = key.ravel(), key.ravel() + 1
        for c in range(3):
            ed = dwell * trc[..., c]
            kk = (dcol * nb + i0).ravel()
            Ecol[:, c, :] += (np.bincount(kk, (ed * w0).ravel(), N * nb + 1)[:N * nb] + np.bincount(kk + 1, (ed * w1).ravel(), N * nb + 1)[:N * nb]).reshape(N, nb)
            for cp in range(3):
                v = dead * T[:, :, c, cp]
                acc[:, c * 3 + cp] += np.bincount(k0r, (v * w0).ravel(), nseg * nb + 1)[:nseg * nb] + np.bincount(k1r, (v * w1).ravel(), nseg * nb + 1)[:nseg * nb]
        W = W * np.exp(-cum[-1])
        if s + CH < nt and np.max(W) * np.exp(-lam * tm[-1]) * np.max(G["trmax"][idx[-1]:]) < 1e-9:
            break
    nz = np.nonzero(np.any(acc != 0, 1))[0]
    sg, bn = nz // nb, nz % nb
    rows, cols, vals = [], [], []
    for c in range(3):
        for cp in range(3):
            rows.append((bn * N + G["seg_cell"][sg]) * 3 + cp)
            cols.append((j0 * N + G["seg_d0"][sg]) * 3 + c)
            vals.append(acc[nz, c * 3 + cp])
    return (np.concatenate(rows), np.concatenate(cols), np.concatenate(vals).astype(np.float32), Rcol, Ecol, outc, lowc)


class Model:
    def __init__(self, ntheta=16, nphi=32, dt=0.02, m=4, chi=0.25, closure="lra", nproc=4, verbose=True):
        self.delta = (1.187 / KO) / m                                # bin width as in LOOP13: 0.690 / m
        self.nb = int(np.ceil(np.log(KMAX / KMIN) / self.delta))
        self.kap = KMIN * np.exp((np.arange(self.nb) + 0.5) * self.delta)
        self.g = precompute(ntheta, nphi, dt)
        self.N = self.g.N
        if closure == "lra":
            theta, pref = ThetaLRA(), KO / np.sqrt(C_LRA * KO)
        else:                                                        # EDQNM with mu fixed by K_o = 1.72 (LOOPA1 S2)
            theta, pref = ThetaEDQNM(0.2198 * KO**1.5 * np.sqrt(0.75 * KO)), KO
        self.K, self.omin, self.eta0 = build_kernel(self.g, self.delta, chi, theta, pref)
        self.nproc, self.verbose = nproc, verbose
        self.v0 = None
        tr = np.zeros(3 * self.N); tr[0::3] = 1; tr[1::3] = 1
        self.trace_err = float(np.max(np.abs(np.einsum("r,orc->c", tr, self.K.astype(float)) - tr)))

    def assemble(self, lam):
        n = self.nb * self.N * 3
        with Pool(self.nproc) as pool:
            res = pool.map(cohort_block, [(j, lam, self.eta0, self.delta, self.nb) for j in range(self.nb)], chunksize=1)
        D = sp.csr_matrix((np.concatenate([r[2] for r in res]), (np.concatenate([r[0] for r in res]), np.concatenate([r[1] for r in res]))), shape=(n, n))
        cols = dict(R=np.stack([r[3] for r in res]).reshape(n, 4), E=np.stack([r[4] for r in res]).reshape(n, self.nb),
                    out=np.stack([r[5] for r in res]).reshape(n), low=np.stack([r[6] for r in res]).reshape(n))
        return D, cols

    def matvec(self, D, b):
        deaths = (D @ b.astype(np.float32)).reshape(self.nb, 3 * self.N)
        births, out, low = apply_kernel(self.K, self.omin, deaths, self.nb, self.N)
        return births.reshape(-1).astype(float), out, low, deaths

    def dominant(self, lam):
        D, cols = self.assemble(lam)
        n = D.shape[0]
        op = LinearOperator((n, n), matvec=lambda b: self.matvec(D, np.real(b))[0], dtype=float)
        ev, V = eigs(op, k=3, which="LM", v0=self.v0, tol=1e-7, maxiter=400)
        i = int(np.argmax(np.real(ev)))
        b = np.real(V[:, i])
        b = b / np.sum(b)
        self.v0 = b
        return ev[i], ev, b, D, cols

    def solve(self, grid=(0.02, 0.06, 0.10, 0.14, 0.18, 0.22, 0.26, 0.30), bracket=None):
        def f(lam):
            return float(np.real(self.dominant(lam)[0])) - 1.0
        if bracket is None:
            vals = [f(l) for l in grid]
            if self.verbose:
                print("   dominant eigenvalue minus one on the growth-rate grid: " + " ".join(f"{l:.2f}:{v:+.3f}" for l, v in zip(grid, vals)), flush=True)
            br = [(a, b) for a, b, fa, fb in zip(grid, grid[1:], vals, vals[1:]) if fa * fb < 0]
            if not br:
                return None
            bracket = br[0]
        lam = brentq(f, *bracket, xtol=2e-5)
        ev, evs, b, D, cols = self.dominant(lam)
        births, outK, lowK, deaths = self.matvec(D, b)
        flux = outK + cols["out"] @ b
        sc = 2.0 / flux                                              # trace flux 2 eps with eps = 1
        b = b * sc
        R = cols["R"].T @ b
        Eb = cols["E"].T @ b
        low = (lowK * sc + cols["low"] @ b) / 2.0
        tail = 3 * KO * KMAX**(-2.0 / 3.0)
        q2r = R[:3].sum(); q2 = q2r + tail
        Rf = np.array([R[0] + tail / 3, R[1] + tail / 3, R[2] + tail / 3, R[3]]) / q2
        sel = (self.kap > 50) & (self.kap < 300)
        comp = float(np.mean(0.5 * Eb[sel] / self.delta * self.kap[sel]**(2.0 / 3.0)))
        dtr = (deaths.reshape(self.nb, self.N, 3)[..., :2].sum(-1) * sc) / (self.eta0 * self.kap[:, None]**(2 / 3))   # energy per cell
        return dict(lam=lam, ev=complex(ev), evs=[complex(e) for e in evs], Rf=Rf, PE=float(R[3]), eps=1 / q2, comp=comp,
                    ident=2 * R[3] / q2r - 2.0 / q2r, low=float(low), peak=float(self.kap[np.argmax(Eb)]), q2=q2, Eb=Eb,
                    neg=float(dtr.min() / dtr.max()), negshare=float(-dtr[dtr < 0].sum() / dtr[dtr > 0].sum()),
                    b=b, dtr=dtr, eta0=self.eta0, trace_err=self.trace_err)


def show(tag, r):
    if r is None:
        print(f"{tag}: no growth rate satisfies the stationarity condition", flush=True)
        return
    print(f"{tag}: growth rate {r['lam']:.4f}, P/eps {r['PE']:.3f}, eps/(S q2) {r['eps']:.4f}, uu vv ww -uv = "
          + " ".join(f"{v:.3f}" for v in r["Rf"]) + f"; eta0 {r['eta0']:.3f}, energy peak at kappa {r['peak']:.3f}, "
          f"compensated spectrum {r['comp']:.3f}, identity {r['ident']:.4f}, below bottom {r['low']:.1e}, "
          f"eigenvalue {r['ev'].real:.5f}{r['ev'].imag:+.1e}i, most negative cell {r['neg']:+.2e} (share {r['negshare']:.1e}), "
          f"kernel trace error {r['trace_err']:.1e}", flush=True)
