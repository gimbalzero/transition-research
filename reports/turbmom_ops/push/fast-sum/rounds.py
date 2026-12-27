"""How many evaluations does a steady solve of a pair closure need? Form 1c in a round field (Kaneda's theory), stirred at k about 1, viscosity nu.
R_k = r(k) P_k, E = 4 pi k^2 r.   0 = f - 2 nu k^2 r + X(r),   X = int d3p theta (gain - loss),   theta = int g_k g_p g_q dtau
dg/dtau = -(h + nu k^2) g,  g = a^2,  h_k(tau) = 2 pi int p^2 dp J_p(tau) k^2 p^2 int (1-x^2)^2/|k+p|^2 dx,  J_p = r_p int_0^tau g_p     (equation.md (4), (5))
One evaluation = memory and exchange from the present r. Unknown: ln r at waves spaced by ratio."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time
import numpy as np

def lag(z, n):
    """four-point interpolation at real index z: indices, weights; straight line in the logarithms outside"""
    i = np.clip(np.floor(z).astype(int) - 1, 0, n - 4); s = z - i; w = np.stack([-(s - 1) * (s - 2) * (s - 3) / 6, s * (s - 2) * (s - 3) / 2, -s * (s - 1) * (s - 3) / 2, s * (s - 1) * (s - 2) / 6])
    lo, hi = s < 0, s > 3; w[:, lo] = np.stack([1 - s[lo], s[lo], 0 * s[lo], 0 * s[lo]]); w[:, hi] = np.stack([0 * s[hi], 0 * s[hi], 3 - s[hi], s[hi] - 2]); return i, w

class Round:
    def __init__(self, nu, per_decade=10, k0=.2, reach=1.5, nx=12, np_=8):
        self.nu = nu; kd = nu**-.75; n = int(np.ceil(per_decade * np.log10(reach * kd / k0))) + 1; self.k = k0 * 10**(np.arange(n) / per_decade); self.n, self.pd = n, per_decade; k = self.k; self.evals = 0
        self.f = np.exp(-(np.log(k) / .35)**2 / 2); self.f /= np.trapezoid(4 * np.pi * k**3 * self.f, np.log(k))          # energy input 1
        x, wx = np.polynomial.legendre.leggauss(nx); y, wy = np.polynomial.legendre.leggauss(4); L = np.log(k); idx = lambda q: (np.log(q) - L[0]) * per_decade / np.log(10); K = []
        # partners: the smaller of p, q is the integration variable, both shares counted
        for a in range(n):
            lo, hi = np.log(k[0] / 10), L[-1]; m = max(4, int((hi - lo) * np_ / 4)); e = np.sort(np.r_[np.linspace(lo, hi, m), L[a] - np.log(2)]); s = ((e[1:, None] + e[:-1, None]) / 2 + np.diff(e)[:, None] / 2 * y).ravel(); w = (np.diff(e)[:, None] / 2 * wy).ravel(); p = np.exp(s)
            up = np.minimum(1, k[a] / (2 * p))                            # q >= p  <=>  x <= k / 2p,  q^2 = k^2 + p^2 - 2 k p x
            X = (up[:, None] + 1) / 2 * (x + 1) - 1; W = (up[:, None] + 1) / 2 * wx; P = np.broadcast_to(p[:, None], X.shape); q = np.sqrt(k[a]**2 + P**2 - 2 * k[a] * P * X); v = 2 * np.pi * P**3 * w[:, None] * W
            c = lambda u, t: ((k[a]**2 + t**2 - u**2) / (2 * k[a] * t), (k[a]**2 + u**2 - t**2) / (2 * k[a] * u), (u**2 + t**2 - k[a]**2) / (2 * u * t))   # cosines: angle opposite u, opposite t, opposite k
            def coef(u, t): cu, ct, ck = c(u, t); return 2 * k[a] * u * (ck * cu + ct**3)       # X = int d3p coef(p,q) r_q (r_p - r_k), both orders
            keep = (q < k[-1]) ; K.append((np.full(keep.sum(), a), P[keep], q[keep], (v * coef(P, q))[keep], (v * coef(q, P))[keep]))
        self.a, p, q, self.c1, self.c2 = (np.concatenate(z) for z in zip(*K)); self.ip, self.wp = lag(idx(p), n); self.iq, self.wq = lag(idx(q), n)
        # fading
        g, wg = np.polynomial.legendre.leggauss(40); kk, pp = k[:, None, None], k[None, :, None]; I = (wg * (1 - g**2)**2 / (kk**2 + pp**2 + 2 * kk * pp * g)).sum(-1); wl = np.full(n, np.log(10) / per_decade); wl[[0, -1]] /= 2; self.H = 2 * np.pi * wl * k**3 * k[:, None]**2 * k**2 * I
        self.wl = wl
    def at(self, i, w, F): return sum((w[j] if F.ndim == 1 else w[j][:, None]) * F[i + j] for j in range(4))
    def parts(self, lr, per_age=8):
        """gain, loss rate: X = gain - rate r"""
        self.evals += 1; r, k, nu = np.exp(lr), self.k, self.nu; fast = nu * k**2 + (self.H @ r)**.5
        # one net of ages for all waves, by ratio: from a small part of the shortest life to many of the longest
        lo, hi = .03 / fast.max(), 12 / fast.min(); t = np.r_[0, np.geomspace(lo, hi, 2 + int(per_age * np.log10(hi / lo)))]; J, G = np.zeros(self.n), np.zeros(self.n); lg = [G.copy()]; g = np.ones(self.n)
        for d in np.diff(t):
            h0 = self.H @ J
            for _ in range(2): J1 = J + r * d * (g + np.exp(G1) if _ else 2 * g) / 2; h1 = self.H @ J1; G1 = G - d * ((h0 + h1) / 2 + nu * k**2)
            J, G = J + r * d * (g + np.exp(G1)) / 2, G1; g = np.exp(G); lg.append(G.copy())
        lg = np.array(lg); d = np.diff(t); th = np.zeros(len(self.a)); T = self.at(self.ip, self.wp, lg.T) + self.at(self.iq, self.wq, lg.T) + lg.T[self.a]
        rate = np.diff(T, axis=1); th = (d * np.exp(np.minimum(T[:, :-1], 0)) * np.where(abs(rate) < 1e-6, 1 + rate / 2, np.expm1(rate) / np.where(rate == 0, 1, rate))).sum(1)       # exponential between ages
        rp, rq = np.exp(self.at(self.ip, self.wp, lr)), np.exp(self.at(self.iq, self.wq, lr)); s = lambda v: np.bincount(self.a, v, self.n)
        self.held = th, rp, rq; return s(th * (self.c1 + self.c2) * rp * rq), s(th * (self.c1 * rq + self.c2 * rp))
    def slope(self, r):
        """d X / d ln r with the memory theta held, gain and loss together: matrix [wave, wave]"""
        th, rp, rq = self.held; rk = r[self.a]; dp = th * rp * ((self.c1 + self.c2) * rq - self.c2 * rk); dq = th * rq * ((self.c1 + self.c2) * rp - self.c1 * rk); A = np.zeros(self.n * self.n)
        for j in range(4): A += np.bincount(self.a * self.n + self.ip + j, dp * self.wp[j], self.n**2) + np.bincount(self.a * self.n + self.iq + j, dq * self.wq[j], self.n**2)
        A = A.reshape(self.n, self.n); A[np.diag_indices(self.n)] -= np.bincount(self.a, th * rk * (self.c1 * rq + self.c2 * rp), self.n); return A
    def held_exchange(self, lr):
        th = self.held[0]; rp, rq = np.exp(self.at(self.ip, self.wp, lr)), np.exp(self.at(self.iq, self.wq, lr)); self.held = th, rp, rq; r = np.exp(lr); s = lambda v: np.bincount(self.a, v, self.n); g, b = s(th * (self.c1 + self.c2) * rp * rq), s(th * (self.c1 * rq + self.c2 * rp)); return g, b
    def together(self, lr, dt=None, inner=1):
        """one renewal with only the memory held: `inner` Newton steps on f + X - 2 nu k^2 r = (r - r_old)/dt"""
        e, g, b = self.residual(lr); r0 = np.exp(lr); l = lr.copy(); v = 2 * self.nu * self.k**2
        for i in range(inner):
            if i: g, b = self.held_exchange(l)
            r = np.exp(l); one = 0 if dt is None else 1 / dt; res = self.f + g - b * r - v * r - one * (r - r0); A = self.slope(r); A[np.diag_indices(self.n)] -= (v + one) * r; sc = 1 / np.maximum.reduce([self.f, g, abs(b * r), v * r]); step = np.linalg.solve(A * sc[:, None], -res * sc); l = l + np.clip(step, -1, 1)
            if abs(step).max() < 1e-6: break
        return l, e
    def residual(self, lr):
        g, b = self.parts(lr); r = np.exp(lr); visc = 2 * self.nu * self.k**2 * r; return (self.f + g - b * r - visc) / np.maximum.reduce([self.f, g, abs(b * r), visc]), g, b
    def repeat(self, lr):
        """the renewal of the bench: memory, gain and loss rate held, r implicit"""
        e, g, b = self.residual(lr); r = np.exp(lr); return np.log(np.maximum(self.f + g + np.maximum(-b, 0) * r, 1e-300) / (np.maximum(b, 0) + 2 * self.nu * self.k**2)), e

if __name__ == "__main__":
    T0 = time.time()
    for nu, pd in ((1e-2, 10), (1e-3, 10), (1e-3, 16), (1e-4, 10)):
        m = Round(nu, pd); k = m.k; lr = np.log(.15 / (.5 + k**2)**(11 / 6) * np.exp(-5 * k * nu**.75) + 1e-30)
        for i in range(60):
            new, e = m.repeat(lr); lr = lr + .7 * np.clip(new - lr, -2, 2)
            if abs(e).max() < 1e-3: break
        t = time.time(); g, b = m.parts(lr); t = time.time() - t; r = np.exp(lr); E = 4 * np.pi * k**2 * r; eps = 2 * nu * (m.wl * k**3 * E).sum(); X = g - b * r; comp = E * k**(5 / 3) * eps**(-2 / 3)
        print(f"nu {nu} per decade {pd}: {m.n} waves, {len(m.a)} partners, {i + 1} rounds, largest residual {abs(e).max():.1e}, {t:.2f} s an evaluation; energy left over / moved {(m.wl * k**3 * X).sum() / (m.wl * k**3 * abs(X)).sum():.4f}, dissipation {eps:.4f} (input 1); E k^5/3 around", np.round(comp[(k * nu**.75 > .01) & (k * nu**.75 < .2)], 2), flush=True)
    print("wall %.0f s" % (time.time() - T0))
