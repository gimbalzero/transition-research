"""fp29: EDQNM_SHEAR_FREEZE.md, stage 2. Anisotropic EDQNM for homogeneous shear on a sheared Fourier lattice.

Q_ij(k) = <u_i(k) u_j(k)*>, box 2 pi, lattice k = (i, j - beta i, l), beta = S t mod 1 (exact remesh at beta = 1).
dQ/dt = L Q + Q L^T - 2 nu k^2 Q + T + T^H,  L_im = -S d_m2 (d_i1 - 2 k_i k_1/k^2).
T_ij(k) = -i P_im k_n sum_{p+q=k} theta(k,p,q) [Src1 + Src2 + Src3](p, q, -k)   (quasi-normal, Markovian), reduced to
  T = -P A1 Q - P A2 Q + P A3 Q - P A4 Q + P (A5 + A6) P^T    (derivation in EDQNM_SHEAR_FREEZE.md and comments)
with, summed over repeated indices and over p + q = k with theta:
  A1_mb = P_ma(p) p_n p_b Q_na(q)      A2_ma = P_ma(p) p_n p_b Q_nb(q)     A3_mb = p_n p_b Q_ma(p) P_na(q)
  A4_ma = p_n Q_mb(p) P_na(q) q_b      A5_ma = p_n p_b Q_ma(p) Q_nb(q)     A6_ma = p_n Q_mb(p) q_b Q_na(q)
theta = 1/(eta_k + eta_p + eta_q) written as sum_l w_l exp(-t_l eta_k) exp(-t_l eta_p) exp(-t_l eta_q); each
convolution is done with FFTs on a 3/2-padded lattice. eta(k) = nu k^2 + lam (int_0^k p^2 E dp)^(1/2), lam = 0.4918.
"""
import json
import os
import sys
import time
import numpy as np
import scipy.fft as sfft

LAM = 0.4918
WORKERS = int(os.environ.get("FP29_WORKERS", "4"))
DT = np.complex128


class Lattice:
    def __init__(self, N):
        self.N, self.M = N, 3 * N // 2
        n = np.fft.fftfreq(N, 1.0 / N).astype(int)
        self.n = n
        self.I, self.J, self.L = np.meshgrid(n, n, n, indexing="ij")
        self.pos = n % self.M
        self.kc = N // 2 - 1

    def kvec(self, beta):
        k = np.array([self.I, self.J - beta * self.I, self.L], dtype=float)
        k2 = (k**2).sum(0)
        mask = (k2 <= self.kc**2) & (k2 > 0)
        k2s = np.where(k2 > 0, k2, 1.0)
        P = np.eye(3)[:, :, None, None, None] - k[:, None] * k[None, :] / k2s
        return k, np.sqrt(k2), P, mask

    def X(self, f):
        """physical-space field of a lattice function (sum f(p) e^{ipx}, up to M^3)."""
        g = np.zeros((self.M,) * 3, DT)
        g[np.ix_(self.pos, self.pos, self.pos)] = f
        return sfft.ifftn(g, workers=WORKERS)

    def back(self, x):
        g = sfft.fftn(x, workers=WORKERS) * self.M**3
        return g[np.ix_(self.pos, self.pos, self.pos)]


def shell_spectrum(lat, Q, kmag, mask):
    tr = np.real(Q[0, 0] + Q[1, 1] + Q[2, 2]) * mask
    nb = lat.kc + 2
    sh = np.rint(kmag).astype(int)
    E = np.bincount(sh.ravel(), weights=0.5 * tr.ravel(), minlength=nb)[:nb]
    return E


def eta_field(lat, Q, kmag, mask, nu, lam):
    E = shell_spectrum(lat, Q, kmag, mask)
    ks = np.arange(len(E), dtype=float)
    Z = np.cumsum(ks**2 * E)            # int_0^k p^2 E dp with unit shells
    eta_sh = nu * ks**2 + lam * np.sqrt(np.maximum(Z, 0.0))
    return nu * kmag**2 + lam * np.sqrt(np.maximum(np.interp(kmag, ks, Z), 0.0)), eta_sh


def expsum(xmin, xmax, h):
    """1/x = int exp(u - x e^u) du, trapezoid: nodes t_l = e^{u_l}, weights h e^{u_l}."""
    u = np.arange(np.log(1 / xmax) - 9.0, np.log(1 / xmin) + 3.5, h)
    return np.exp(u), h * np.exp(u)


SYM = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]


def transfer(lat, Q, beta, nu, lam=LAM, h=1.0):
    k, kmag, P, mask = lat.kvec(beta)
    eta, _ = eta_field(lat, Q, kmag, mask, nu, lam)
    eta = np.where(mask, eta, 0.0)
    emin = max(eta[mask].min(), 1e-6)
    t_l, w_l = expsum(3 * emin, 3 * eta[mask].max(), h)
    Qm = Q * mask
    Pm = P * mask
    A = {nm: np.zeros((3, 3) + Q.shape[2:], DT) for nm in ("A1", "A2", "A3", "A4", "A56")}
    for t, w in zip(t_l, w_l):
        e = np.exp(-t * eta) * mask
        Xq = [[lat.X(Qm[a, b] * e) for b in range(3)] for a in range(3)]
        Xpq = [[[lat.X(k[n] * Qm[m, b] * e) for n in range(3)] for b in range(3)] for m in range(3)]
        pp = {(n, b): k[n] * k[b] for (n, b) in SYM}
        Xppq = {(m, a, n, b): lat.X(pp[(n, b)] * Qm[m, a] * e) for m in range(3) for a in range(3) for (n, b) in SYM}
        XG = {(m, a, n, b): lat.X(Pm[m, a] * pp[(n, b)] * e) for (m, a) in SYM for (n, b) in SYM}
        XP = {(n, a): lat.X(Pm[n, a] * e) for (n, a) in SYM}
        XPq = {(n, a, b): lat.X(Pm[n, a] * k[b] * e) for (n, a) in SYM for b in range(3)}
        s = lambda d, i, j: d[(min(i, j), max(i, j))] if len(next(iter(d))) == 2 else None
        G = lambda m, a, n, b: XG[(min(m, a), max(m, a), min(n, b), max(n, b))]
        PP = lambda n, a: XP[(min(n, a), max(n, a))]
        PQ = lambda n, a, b: XPq[(min(n, a), max(n, a), b)]
        PPQ = lambda m, a, n, b: Xppq[(m, a, min(n, b), max(n, b))]
        wk = w * np.exp(-t * eta) * mask
        for m in range(3):
            for b in range(3):
                x1 = sum(G(m, a, n, b) * Xq[n][a] for a in range(3) for n in range(3))
                x3 = sum(PPQ(m, a, n, b) * PP(n, a) for a in range(3) for n in range(3))
                A["A1"][m, b] += wk * lat.back(x1)
                A["A3"][m, b] += wk * lat.back(x3)
        for m in range(3):
            for a in range(3):
                x2 = sum(G(m, a, n, b) * Xq[n][b] for n in range(3) for b in range(3))
                x4 = sum(Xpq[m][b][n] * PQ(n, a, b) for n in range(3) for b in range(3))
                x56 = sum(PPQ(m, a, n, b) * Xq[n][b] + Xpq[m][b][n] * Xpq[n][a][b] for n in range(3) for b in range(3))
                A["A2"][m, a] += wk * lat.back(x2)
                A["A4"][m, a] += wk * lat.back(x4)
                A["A56"][m, a] += wk * lat.back(x56)
    mm = lambda X, Y: np.einsum("ab...,bc...->ac...", X, Y)
    T = (-mm(mm(P, A["A1"]), Q) - mm(mm(P, A["A2"]), Q) + mm(mm(P, A["A3"]), Q) - mm(mm(P, A["A4"]), Q)
         + mm(mm(P, A["A56"]), np.transpose(P, (1, 0, 2, 3, 4))))
    return T * mask, len(t_l)


def rhs(lat, Q, beta, S, nu, nonlinear=True, h=1.0):
    k, kmag, P, mask = lat.kvec(beta)
    k2 = np.where(kmag > 0, kmag**2, 1.0)
    Lm = np.zeros((3, 3) + Q.shape[2:])
    for i in range(3):
        Lm[i, 1] = -S * ((1.0 if i == 0 else 0.0) - 2 * k[i] * k[0] / k2)
    mm = lambda X, Y: np.einsum("ab...,bc...->ac...", X, Y)
    d = mm(Lm, Q) + mm(Q, np.transpose(Lm, (1, 0, 2, 3, 4))) - 2 * nu * kmag**2 * Q
    if nonlinear:
        T, _ = transfer(lat, Q, beta, nu, h=h)
        d = d + T + np.conj(np.transpose(T, (1, 0, 2, 3, 4)))
    return d * mask


def isotropic(lat, kp, beta=0.0):
    k, kmag, P, mask = lat.kvec(beta)
    E = kmag**4 * np.exp(-2 * (kmag / kp)**2)
    Q = (E / (4 * np.pi * np.where(kmag > 0, kmag, 1.0)**2))[None, None] * P * mask
    Q = Q.astype(DT)
    return Q / np.real(Q[0, 0] + Q[1, 1] + Q[2, 2]).sum()


def stats(lat, Q, beta, S, nu):
    k, kmag, P, mask = lat.kvec(beta)
    R = np.real(Q.sum(axis=(2, 3, 4)))
    q2 = np.trace(R)
    eps = nu * np.real((kmag**2 * (Q[0, 0] + Q[1, 1] + Q[2, 2])).sum())
    b = R / q2 - np.eye(3) / 3
    return dict(q2=q2, eps=eps, b11=b[0, 0], b22=b[1, 1], b33=b[2, 2], b12=b[0, 1],
                P_eps=-S * R[0, 1] / eps, Sq2_eps=S * q2 / eps)


def remesh(lat, Q):
    """beta reached 1: k2 = j - I equals the index j' = j - i; move Q[i, j] to Q[i, j - i]."""
    N = lat.N
    out = np.zeros_like(Q)
    n = lat.n
    for a, i in enumerate(n):
        src = n                    # j index values
        dst = src - i
        ok = (dst >= -N // 2) & (dst <= N // 2 - 1)
        out[:, :, a, (dst[ok] % N), :] = Q[:, :, a, (src[ok] % N), :]
    return out


def run(N, kp, St_end, dSt, h=1.0, out=None, ReL=29.8, S_star=4.73):
    lat = Lattice(N)
    Q = isotropic(lat, kp)
    k, kmag, P, mask = lat.kvec(0.0)
    tr = np.real(Q[0, 0] + Q[1, 1] + Q[2, 2])
    K2 = np.sum(kmag**2 * tr)              # eps/nu, q2 = 1
    lam_T = np.sqrt(15 * (1 / 3) / K2)     # Taylor microscale, eps = nu K2
    nu = np.sqrt(1 / 3) * lam_T / ReL
    S = S_star * nu * K2 / 1.0
    dt = dSt / S
    beta, St = 0.0, 0.0
    rows = [dict(St=0.0, **stats(lat, Q, beta, S, nu))]
    t0 = time.time()
    nsteps = int(round(St_end / dSt))
    for it in range(nsteps):
        k1 = rhs(lat, Q, beta, S, nu, h=h)
        k2_ = rhs(lat, Q + dt * k1, beta + dSt, S, nu, h=h)
        Q = Q + 0.5 * dt * (k1 + k2_)
        Q = 0.5 * (Q + np.conj(np.transpose(Q, (1, 0, 2, 3, 4))))     # keep Hermitian
        beta += dSt; St += dSt
        if beta > 1 - 1e-9:
            Q = remesh(lat, Q); beta = 0.0
        if abs(St / 0.5 - round(St / 0.5)) < 1e-6:
            r = dict(St=round(St, 6), **stats(lat, Q, beta, S, nu))
            rows.append(r)
            print(f"  St {St:5.2f}  b12 {r['b12']:+.4f} b11 {r['b11']:+.4f} b22 {r['b22']:+.4f} b33 {r['b33']:+.4f} "
                  f"P/eps {r['P_eps']:.3f} Sq2/eps {r['Sq2_eps']:.2f} q2 {r['q2']:.3f}  ({time.time()-t0:.0f} s)", flush=True)
            if out:
                json.dump(dict(N=N, kp=kp, dSt=dSt, h=h, nu=nu, S=S, rows=rows), open(out, "w"), indent=1)
    return rows


if __name__ == "__main__":
    N, kp, St_end, dSt, h, out = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
    print(f"fp29 run: N {N}, kp {kp}, St to {St_end}, dSt {dSt}, exponential-sum step {h}", flush=True)
    run(N, kp, St_end, dSt, h=h, out=out)
