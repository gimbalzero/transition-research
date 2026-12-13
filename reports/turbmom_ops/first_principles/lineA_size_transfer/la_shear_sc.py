"""la_shear_sc: the LOOPA2 solver with the self-consistent catalyst of LOOPA4_FREEZE.md (C2 replaced by C2').
The catalyst energy at wavenumber q is the model's own shell-averaged spectrum, phi(q) times the Kolmogorov value,
instead of the Kolmogorov value at every size. Everything else (rapid distortion, triangle coefficients, LRA response
time, numerics) is imported unchanged from la_shear.py. Sandbox line A, screen-grade. Library."""
import numpy as np
import scipy.sparse as sp
from multiprocessing import Pool
from scipy.sparse.linalg import eigs, LinearOperator
from scipy.optimize import brentq
import la_shear as ls
from la_shear import KO, KMIN, KMAX, C_LRA, G, precompute, catalyst_quadrature, triad_coefficients, rotate_to
from la_kernel import ThetaLRA

S_MAX = 32.0


def build_group_kernels(g, delta, chi, theta, pref):
    """Kernels split by catalyst-size group. Group 0 is the lump (catalysts below chi); group m >= 1 holds the
    quadrature nodes with ln(s/chi) in [(m-1) delta, m delta). Returns a list of (omin, Kraw[noff, 3N, 3N], eta_m,
    centre ln s) with Kraw the unnormalised rates (trace of each column = eta_m)."""
    S, C, A, W = catalyst_quadrature(chi, delta, s_max=S_MAX)
    lsn = np.log(S)
    n_s = len(np.unique(np.round(lsn, 12)))
    first = np.isclose(lsn, np.log(chi))
    # split the first shell: regular half-trapezoid weight stays in group 1, the lumped 0.75 goes to group 0
    Wreg = W.copy()
    wls0 = (np.log(S_MAX / chi) / (n_s - 1)) * 0.5
    frac_reg = wls0 / (wls0 + 0.75)
    Wreg[first] = W[first] * frac_reg
    Wlump = np.where(first, W * (1 - frac_reg), 0.0)
    grp = 1 + np.minimum(np.floor((lsn - np.log(chi)) / delta + 1e-9).astype(int), int(np.ceil(np.log(S_MAX / chi) / delta)) - 1)
    rS0, rV0, rX0, rho = triad_coefficients(theta, S, C)
    groups = []
    ngr = grp.max() + 1
    for m in range(ngr):
        if m == 0:
            Wm = Wlump; sel = first
            lc = None
        else:
            Wm = Wreg; sel = grp == m
            lc = np.log(chi) + (m - 0.5) * delta
        sel = sel & (Wm > 0)
        groups.append(_kernel_for(g, delta, S[sel], C[sel], A[sel], Wm[sel], rS0[sel], rV0[sel], rX0[sel], rho[sel], pref) + (lc,))
    return groups


def _kernel_for(g, delta, S, C, A, W, rS, rV, rX, rho, pref):
    rS, rV, rX = (pref * W * r for r in (rS, rV, rX))
    eta = float(np.sum(0.5 * (rS + rV)))
    lr = np.log(rho) / delta
    lr = np.clip(lr, np.floor(np.log(1 / 32.0) / delta), np.ceil(np.log(33.0) / delta) - 1e-9)
    o0 = np.floor(lr).astype(int); f = lr - o0
    omin, omax = int(o0.min()), int(o0.max()) + 1
    noff = omax - omin + 1
    N = g.N
    K = np.zeros((noff, 3 * N, 3 * N), np.float32)
    ca, sa, sg = np.cos(A), np.sin(A), np.sqrt(1 - C * C)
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
        dV = np.stack([u1 * u1, u2 * u2, u1 * u2], -1) * rV[:, None]
        dS = np.stack([v1 * v1, v2 * v2, v1 * v2], -1) * rS[:, None]
        dX = np.stack([2 * u1 * v1, 2 * u2 * v2, u1 * v2 + u2 * v1], -1) * rX[:, None]
        for c in range(3):
            val = dV * Caa[:, c:c + 1] + dS * Cbb[:, c:c + 1] + dX * Cab[:, c:c + 1]
            for cp in range(3):
                key = (o0 - omin) * (3 * N) + ci * 3 + cp
                col = np.bincount(key, val[:, cp] * (1 - f), noff * 3 * N) + np.bincount(key + 3 * N, val[:, cp] * f, noff * 3 * N + 3 * N)[:noff * 3 * N]
                K[:, :, d * 3 + c] += col.reshape(noff, 3 * N).astype(np.float32)
    return omin, K, eta


def cohort_block_sc(args):
    """As la_shear.cohort_block, with the loss rate eta(kappa) kappa^(2/3) interpolated along the path."""
    j0, lam, lkb, etab, delta, nb = args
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
        h = np.interp(lk, lkb, etab) * np.exp(lk * (2.0 / 3.0))
        cum = np.cumsum(h * dt, 0)
        Wstart = W[None] * np.exp(-(cum - h * dt))
        frac = -np.expm1(-h * dt)
        base = Wstart * np.exp(-lam * tm)[:, None]
        dead = base * frac
        dwell = np.where(h > 0, dead / np.maximum(h, 1e-300), base * dt)
        T = Tm[idx].astype(float); S = S4[idx].astype(float)
        Rcol += np.einsum("tn,tncs->ncs", dwell, S)
        trc = S[..., :3].sum(-1)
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


class ModelSC:
    def __init__(self, ntheta=16, nphi=32, dt=0.02, m=4, chi=0.25, nproc=4, sparse=False):
        self.delta = (1.187 / KO) / m
        self.nb = int(np.ceil(np.log(KMAX / KMIN) / self.delta))
        self.kap = KMIN * np.exp((np.arange(self.nb) + 0.5) * self.delta)
        self.lk = np.log(self.kap)
        self.chi = chi
        self.g = precompute(ntheta, nphi, dt)
        self.N = self.g.N
        self.groups = build_group_kernels(self.g, self.delta, chi, ThetaLRA(), KO / np.sqrt(C_LRA * KO))
        self.eta_K = sum(gr[2] for gr in self.groups)                    # Kolmogorov catalyst: LOOPA2's eta0
        self.nproc = nproc
        self.v0 = None
        tr = np.zeros(3 * self.N); tr[0::3] = 1; tr[1::3] = 1
        self.trace_err = max(float(np.max(np.abs(np.einsum("r,orc->c", tr, gr[1].astype(float)) - tr * gr[2]))) / max(abs(gr[2]), 1e-30)
                             for gr in self.groups if abs(gr[2]) > 1e-12)
        self.set_phi(np.ones(self.nb))
        if sparse:                                                       # storage only: same float32 entries, CSR per offset
            self.groups = [(omin, [sp.csr_matrix(K[i]) for i in range(K.shape[0])], eta, lc) for (omin, K, eta, lc) in self.groups]

    def phi_at(self, lk):
        """phi at ln kappa: interpolated on the bins; 1 above the top bin (analytic Kolmogorov tail), 0 below the bottom."""
        return np.interp(lk, self.lk, self.phi, left=0.0, right=1.0)

    def set_phi(self, phi):
        self.phi = np.asarray(phi, float)
        F = np.zeros((len(self.groups), self.nb))
        u = np.linspace(np.log(1e-4), np.log(self.chi), 200)              # lump: catalysts below chi, weight s^(4/3)
        wu = np.exp(u * 4 / 3); wu /= wu.sum()
        for m, (omin, K, eta, lc) in enumerate(self.groups):
            if lc is None:
                F[m] = np.array([np.sum(wu * self.phi_at(l + u)) for l in self.lk])
            else:
                F[m] = self.phi_at(self.lk + lc)
        self.F = F
        self.etab = np.array([gr[2] for gr in self.groups]) @ F          # loss coefficient per bin (eta0 of LOOPA2 when phi = 1)

    def apply(self, deaths):
        nb, N = self.nb, self.N
        births = np.zeros((nb, 3 * N), np.float64)
        out = low = 0.0
        tr = np.zeros(3 * N); tr[0::3] = 1; tr[1::3] = 1
        for m, (omin, K, eta, lc) in enumerate(self.groups):
            dm = deaths * np.divide(self.F[m], self.etab, out=np.zeros(self.nb), where=self.etab > 0)[:, None]
            for io in range(len(K)):
                o = io + omin
                Ko = K[io]
                lo, hi = max(0, o), min(nb, nb + o)
                if hi > lo:
                    if sp.issparse(Ko):
                        births[lo:hi] += (Ko @ dm[lo - o:hi - o].astype(np.float32).T).T
                    else:
                        births[lo:hi] += (dm[lo - o:hi - o].astype(np.float32) @ Ko.T)
                colsum = np.asarray(tr @ Ko).ravel()
                if o > 0:
                    out += float(np.sum(dm[max(0, nb - o):] @ colsum))
                if o < 0:
                    low += float(np.sum(dm[:min(nb, -o)] @ colsum))
        return births, out, low

    def assemble(self, lam):
        n = self.nb * self.N * 3
        with Pool(self.nproc) as pool:
            res = pool.map(cohort_block_sc, [(j, lam, self.lk, self.etab, self.delta, self.nb) for j in range(self.nb)], chunksize=1)
        D = sp.csr_matrix((np.concatenate([r[2] for r in res]), (np.concatenate([r[0] for r in res]), np.concatenate([r[1] for r in res]))), shape=(n, n))
        cols = dict(R=np.stack([r[3] for r in res]).reshape(n, 4), E=np.stack([r[4] for r in res]).reshape(n, self.nb),
                    out=np.stack([r[5] for r in res]).reshape(n), low=np.stack([r[6] for r in res]).reshape(n))
        return D, cols

    def matvec(self, D, b):
        deaths = (D @ b.astype(np.float32)).reshape(self.nb, 3 * self.N).astype(float)
        births, out, low = self.apply(deaths)
        return births.reshape(-1), out, low, deaths

    def dominant(self, lam):
        D, cols = self.assemble(lam)
        n = D.shape[0]
        op = LinearOperator((n, n), matvec=lambda b: self.matvec(D, np.real(b))[0], dtype=float)
        ev, V = eigs(op, k=3, which="LM", v0=self.v0, tol=1e-7, maxiter=400)
        i = int(np.argmax(np.real(ev)))
        b = np.real(V[:, i]); b = b / np.sum(b)
        self.v0 = b
        return ev[i], ev, b, D, cols

    def solve(self, bracket, log=print):
        f = lambda lam: float(np.real(self.dominant(lam)[0])) - 1.0
        a, c = bracket
        fa, fc = f(a), f(c)
        tries = 0
        while fa * fc > 0 and tries < 6:                                  # widen towards the root
            if fa > 0:
                a, fa = c, fc; c = c * 1.2; fc = f(c)
            else:
                c, fc = a, fa; a = a / 1.2; fa = f(a)
            tries += 1
        log(f"      bracket {a:.4f}:{fa:+.4f} {c:.4f}:{fc:+.4f}")
        if fa * fc > 0:
            return None
        lam = brentq(f, a, c, xtol=2e-5) if a < c else brentq(f, c, a, xtol=2e-5)
        ev, evs, b, D, cols = self.dominant(lam)
        births, outK, lowK, deaths = self.matvec(D, b)
        flux = outK + cols["out"] @ b
        sc = 2.0 / flux
        b = b * sc
        R = cols["R"].T @ b
        Eb = cols["E"].T @ b
        low = (lowK * sc + cols["low"] @ b) / 2.0
        tail = 3 * KO * KMAX**(-2.0 / 3.0)
        q2r = R[:3].sum(); q2 = q2r + tail
        Rf = np.array([R[0] + tail / 3, R[1] + tail / 3, R[2] + tail / 3, R[3]]) / q2
        selk = (self.kap > 50) & (self.kap < 300)
        compb = 0.5 * Eb / self.delta * self.kap**(2.0 / 3.0)
        dtr = deaths.reshape(self.nb, self.N, 3)[..., :2].sum(-1) * sc
        return dict(lam=lam, ev=complex(ev), Rf=Rf, PE=float(R[3]), eps=1 / q2, comp=float(np.mean(compb[selk])), phi_new=compb / KO,
                    ident=2 * R[3] / q2r - 2.0 / q2r, low=float(low), peak=float(self.kap[np.argmax(Eb)]), q2=q2, Eb=Eb, b=b,
                    neg=float(dtr.min() / dtr.max()), etamin=float(self.etab.min()))
