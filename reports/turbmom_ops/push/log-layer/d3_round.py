"""Round turbulence, form 1c with its cap, no mean flow.  Energy enters either by stirring s(k) or by a linear feed L = +a(k) (it sits in G, as shear would).
    dQ/dt = 2 (a - nu k²) Q + s + gain - 2 z Q,   gain - 2 z Q = 4 pi int int dp dq k p q b th Q(q) [Q(p) - Q(k)],  th = int g_k g_p g_q dtau
    g' = (a - nu k² - h(tau)) g, g <= 1 (cap);  h = 2 pi int int dp dq (k q³/p) (1 - y²)² J(q),  J' = A² Q, A' = -(h + nu k²) A/2
E = 4 pi k² Q.  Net drain per amplitude D = z - gain/(2 Q) = a - nu k² + s/(2Q).  A fed wave keeps its memory for ever if D > h(late).  No mean flow, no kappa."""
import sys
import numpy as np


class Round:
    def __init__(self, lo, hi, dx, nu, last=40.0, nages=36, np_=14):
        self.x = np.arange(np.log(lo), np.log(hi) + dx / 2, dx); self.k = k = np.exp(self.x); n = len(k)
        self.nu, self.dx = nu, dx
        t, w = np.polynomial.legendre.leggauss(np_)
        K, Qq = k[:, None, None], k[None, :, None]
        a, b = abs(K - Qq), K + Qq
        p = (a + b) / 2 + (b - a) / 2 * t; W = (b - a) / 2 * w * Qq * dx                 # dp dq, trapezoid in ln q
        X = (Qq**2 + p**2 - K**2) / (2 * p * Qq); Y = (K**2 + Qq**2 - p**2) / (2 * K * Qq); Z = (K**2 + p**2 - Qq**2) / (2 * K * p)
        self.cz = 4 * np.pi * W * K * p * Qq * (p / K) * (X * Y + Z**3)
        self.ch = (2 * np.pi * W * K * Qq**3 / p * (1 - Y**2) ** 2).sum(-1)
        lp = np.log(p); ok = (lp >= self.x[0]) & (lp <= self.x[-1])
        i = np.clip(((lp - self.x[0]) / dx).astype(int), 0, n - 2)
        self.f, self.i = np.clip((lp - self.x[i]) / dx, 0, 1), i
        self.inside = ok
        r = last ** (1 / nages); s = np.r_[0, 0.004 * np.cumsum(1.0 * np.geomspace(1, 200, nages))]
        self.s = s * last / s[-1]; d = np.diff(self.s); self.d = d; self.w = np.r_[d / 2, 0] + np.r_[0, d / 2]

    def memory(self, Q, a, cap=True):
        n = len(self.k); v = self.nu * self.k**2
        lg, A2, J, hs = [np.zeros(n)], np.ones(n), np.zeros(n), [np.zeros(n)]
        for d in self.d:
            h = self.ch @ (J + d / 2 * A2 * Q)                                          # as in the bench: value at mid step
            mid = A2 * np.exp(-(h + v) * d / 2)
            J, A2 = J + d * mid * Q, A2 * np.exp(-(h + v) * d)
            l = lg[-1] + d * (a - v - h)
            lg.append(np.minimum(l, 0) if cap else l); hs.append(self.ch @ J)
        return np.array(lg), np.array(hs), J

    def rates(self, Q, lg):
        """gain and z"""
        n = len(self.k); g = np.exp(lg); lQ = np.log(Q)
        i, f = self.i, self.f
        lp = lQ[i] * (1 - f) + lQ[i + 1] * f; Qp = np.exp(lp) * self.inside
        gp = np.exp(np.maximum(lg[:, i] * (1 - f) + lg[:, i + 1] * f, -60))
        th = np.einsum("t,tkqa,tk,tq->kqa", self.w, gp, g, g, optimize=True)
        C = self.cz * th * Q[None, :, None]
        return (C * Qp).sum((1, 2)), (C * self.inside).sum((1, 2)) / 2

    def steady(self, a, src, rounds=300, Q=None, verbose=False):
        k = self.k; Q = 0.02 * k**2 / (1 + k**2) ** 3 + 1e-12 if Q is None else Q
        v = self.nu * k**2
        for m in range(rounds):
            lg, hs, J = self.memory(Q, a)
            gain, z = self.rates(Q, lg)
            dt = 0.7 / (z + v + 0.3)
            new = (Q + dt * (gain + src + 2 * a * Q)) / (1 + 2 * dt * (z + v))
            res = abs(new / Q - 1)[Q * k**3 > 1e-4 * (Q * k**3).max()].max()
            Q = np.maximum(new, 1e-30)
            if res < 2e-4:
                break
        lg, hs, J = self.memory(Q, a); gain, z = self.rates(Q, lg)
        self.res = res, m + 1
        return Q, lg, hs[-1], gain, z


def kernels():
    """angle averages at equal memory: loss kernel b and pressure kernel, per unit k² E(q) dq"""
    y, w = np.polynomial.legendre.leggauss(400)
    print("partner size q/k    loss without gain    pressure fading h    ratio (all times equal)")
    for q in (0.03, 0.1, 0.3, 0.7, 1.0, 1.5, 3, 10, 100):
        p = np.sqrt(1 + q * q - 2 * q * y); X, Z = (q - y) / p, (1 - q * y) / p
        l, h = (w / 2 * p * (X * y + Z**3)).sum(), (w / 2 * q**2 * (1 - y * y) ** 2 / p**2).sum()
        print(f"   {q:6.2f}          {l:.4f}               {h:.4f}              {l / h:.3f}")


def show(R, name, a, src, band):
    Q, lg, h, gain, z = R.steady(a, src)
    k = R.k; j = int(np.argmin(abs(R.x - np.log(band)))); D = z - gain / (2 * Q); E = 4 * np.pi * k**2 * Q
    net = (k**3 * (gain - 2 * z * Q)).sum() / (k**3 * abs(gain - 2 * z * Q)).sum()
    fed = (a > 1e-3 * a.max()) if a.max() > 0 else np.zeros(len(k), bool)
    m = int(np.argmax(np.where(E > 1e-3 * E.max(), D / h, -9)))
    print(f"{name:44s} D/h {D[j] / h[j]:6.3f}  z/h {z[j] / h[j]:6.3f}  h {h[j]:7.4f}  largest D/h {D[m] / h[m]:6.3f} at k = {k[m]:5.2f}   g_k(last) {np.exp(lg[-1, j]):.2e}   change/round {R.res[0]:.0e} ({R.res[1]}), exchange sum {net:+.3f}", flush=True)
    return Q


def ridge():
    """streak u at k = (0,0,1): R ~ exp(-kx²/(2 d² k²)), partners of one size q in all directions, all times equal.
    net drain D = sum (k.P_q.k) [1 - R(k-q)/R(k)],  h_uu = 2 sum q_x² (k.P_q.k)/|k-q|²"""
    c, w = np.polynomial.legendre.leggauss(80); f = np.arange(64) * 2 * np.pi / 64
    sn = np.sqrt(1 - c * c)[:, None]; W = w[:, None] / 2 / 64
    print("net drain over h_uu for a streak whose energy is gathered around kx = 0 with width d (in kx/k); in brackets 1/(4 d²)")
    print("   q/k   " + "".join(f"d = {d:<4} ({1 / (4 * d * d):6.2f})    " for d in (0.1, 0.2, 0.35, 0.5, 0.8)))
    for q in (0.02, 0.1, 0.3, 1.0, 3.0):
        nx, nz = sn * np.cos(f), c[:, None] + 0 * f
        L = 1 - nz**2; h = 2 * (W * (q * nx) ** 2 * L / (1 + q * q - 2 * q * nz)).sum()
        kp2 = 1 + q * q - 2 * q * nz
        print(f"  {q:5.2f}  " + "".join(f"{(W * L * (1 - np.exp(-(q * nx) ** 2 / (2 * d * d * kp2)))).sum() / h:9.2f}               " for d in (0.1, 0.2, 0.35, 0.5, 0.8)))


def kolmogorov():
    """check of the factors in h, th and the exchange: endless range Q = k^(-11/3); Kaneda's published constant is 1.72"""
    y, w = np.polynomial.legendre.leggauss(60)
    lq = np.arange(-9, 9.01, 0.1); q = np.exp(lq)[:, None]; p2 = 1 + q * q - 2 * q * y
    H = (w / 2 * q**2 * (1 - y * y) ** 2 / p2).sum(-1) * 4 * np.pi * np.exp(lq * (3 - 11 / 3)) * 0.1
    s = np.r_[0, np.geomspace(1e-5, 8, 300)]; lg = -s
    I = lambda f: np.r_[0, np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(s))]
    for _ in range(60):
        J = I(np.exp(lg)); last = J[-1]
        r = np.exp(lq * 2 / 3)
        h = sum(Hq / rq * np.interp(rq * s, s, J, right=last) for Hq, rq in zip(H, r))
        lg = (lg - I(h)) / 2
    x, wx = np.polynomial.legendre.leggauss(24); ages, wa = s[1:], np.gradient(s[1:])
    def T(k, p, q):
        G = lambda z: np.exp(np.interp(z ** (2 / 3) * ages, s, lg, right=lg[-1] - 30))
        X, Y, Z = (p * p + q * q - k * k) / (2 * p * q), (k * k + q * q - p * p) / (2 * k * q), (k * k + p * p - q * q) / (2 * k * p)
        E = lambda z: 4 * np.pi * z ** (-5 / 3)
        return (wa * G(k) * G(p) * G(q)).sum() * k / p / q * p / k * (X * Y + Z**3) * E(q) * (k * k * E(p) - p * p * E(k))
    def tri(sign):                                         # k beyond 1, both partners on the other side of 1
        tot = 0
        for u, wu in zip((x + 1) / 2, wx / 2):
            if sign > 0:                                   # 1 < k < 2, p, q < 1
                k = 1 + u; a, b = k - 1, 1.0; jk = 1.0
                qs = a + (b - a) * ((x + 1) / 2) ** 2; wq = (b - a) * (x + 1) / 2 * wx
                lims = [(k - q_, 1.0) for q_ in qs]
            else:                                          # k < 1, p, q > 1
                k = u**2; jk = 2 * u
                v = (x + 1) / 2; qs = 1 / (1 - v + 1e-12); wq = wx / 2 * qs**2
                lims = [(max(1.0, q_ - k), q_ + k) for q_ in qs]
            for q_, w_, (lo, hi) in zip(qs, wq, lims):
                if hi > lo:
                    tot += wu * jk * w_ * sum((hi - lo) / 2 * wp * T(k, (hi + lo) / 2 + (hi - lo) / 2 * z, q_) for z, wp in zip(x[::2], wx[::2] * 2))
        return tot
    flux = tri(1) - tri(-1)
    print(f"endless range: E = {4 * np.pi / flux ** (2 / 3):.3f} eps^(2/3) k^(-5/3)")


if __name__ == "__main__":
    what = sys.argv[1]
    bump = lambda R, c, w: np.exp(-(R.x - np.log(c)) ** 2 / (2 * w * w))
    if what == "kernels":
        kernels(); ridge(); kolmogorov()
    if what == "bands":
        for w, dx, last in ((0.7, 0.2, 30), (0.7, 0.14, 30), (0.35, 0.1, 30), (0.35, 0.1, 60), (0.18, 0.1, 30), (0.1, 0.07, 30)):
            R = Round(0.1 if w > 0.5 else 0.2, 25 if w > 0.5 else 14, dx, 0.02 if w > 0.5 else 0.03, last=float(last), np_=12)
            show(R, f"stirred, width {w} in ln k, dx {dx}, last {last}", 0 * R.k, 0.01 * bump(R, 1, w) / (0.35 + w), 1.0)
            show(R, f"linear feed, width {w}, dx {dx}, last {last}", bump(R, 1, w), 0 * R.k + 1e-12, 1.0)
    if what == "sharp":                                    # broad stirring at k = 1; one shell at kb has a narrow linear feed, net rate c h0
        for nu, kb, last, dx, cs in ((0.02, 4.0, 30.0, 0.05, (1.0, 2.5)), (0.08, 6.0, 30.0, 0.05, (0.5, 1.5, 3.0, 5.0)), (0.08, 6.0, 60.0, 0.05, (1.5, 3.0)), (0.08, 6.0, 30.0, 0.035, (1.5,)))[int(sys.argv[2]):int(sys.argv[2]) + 1]:
            R = Round(0.3, 10 if nu > 0.05 else 14, dx, nu, last=last, np_=12, nages=36)
            src = 0.01 * bump(R, 1, 0.35) / 0.7
            Q = show(R, f"nu {nu}, last {last:.0f}, dx {dx}: stirring only, at k = {kb:.0f}", 0 * R.k, src, kb)
            lg, hs, J = R.memory(Q, 0 * R.k); j = int(np.argmin(abs(R.x - np.log(kb)))); h0 = hs[-1][j]
            for c in cs:
                a = (c * h0 + nu * R.k[j] ** 2) * bump(R, kb, 0.06)
                Q1, lg, h, gain, z = R.steady(a, src, Q=Q)
                D = a[j] - nu * R.k[j] ** 2
                print(f"   net feed = {c:.1f} h0:  D/h {D / h[j]:.3f}  z/h {z[j] / h[j]:6.2f}   Q/Q without feed {Q1[j] / Q[j]:8.2f}   h/h0 {h[j] / h0:.3f}   g at half and last age {np.exp(np.interp(last / 2, R.s, lg[:, j])):.3f} {np.exp(lg[-1, j]):.3f}   change/round {R.res[0]:.0e}", flush=True)
