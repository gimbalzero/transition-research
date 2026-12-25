"""Exploration, screen-grade, paper only: "only news destroys memory", endless range, round turbulence, no mean flow.
Page with the predictions, pushed before this file: reports/turbmom_ops/ideas/round_3/cosima/forms.md.   Units: energy flux 1, E = Ko k^(-5/3).
   S(k|p,q) = theta c [k^2 E_p E_q - p^2 E_q E_k],  c = (k/(p q)) (p/k)(x y + z^3), both orders of p, q
Form 1: dR_k/da = int int theta c k^2 (E_p E_q / E_k) (R_p R_q - R_k),  theta = int g_k g_p g_q da,  g = R^(1/2) (1a) or R (1b)
Form 2: R = exp(-r a), r = a0 k^(2/3):  r_k = int int theta c k^2 (E_p E_q / E_k) (1 - r_k/(r_p + r_q)),  theta = 2/(sum r) (2a) or 1/(sum r) (2b)
Nothing is put in; Ko is an output."""
import os
from concurrent.futures import ProcessPoolExecutor

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):                # four processes on four cores: one thread each
    os.environ[v] = "1"
import numpy as np  # noqa: E402


def nodes(ns, nl, lo=1e-4, hi=1e4, per=1.0):
    """k = 1: smaller leg s in log pieces, larger leg l in [max(s, 1 - s), 1 + s]; returns both orders (p, q), weights without theta"""
    x, w = np.polynomial.legendre.leggauss(ns)
    y, v = np.polynomial.legendre.leggauss(nl)
    cuts = np.concatenate([np.linspace(np.log(lo), np.log(0.5), int(8 / per) + 1), np.linspace(np.log(0.5), np.log(hi), int(10 / per) + 1)[1:]])
    a, b = cuts[:-1, None], cuts[1:, None]
    s, ws = np.exp((a + b) / 2 + (b - a) / 2 * x).ravel(), ((b - a) / 2 * w).ravel()
    ws = ws * s
    low = np.maximum(s, 1 - s)[:, None]
    l = (low + 1 + s[:, None]) / 2 + (1 + s[:, None] - low) / 2 * y
    wl = (1 + s[:, None] - low) / 2 * v
    s, l, W = (np.broadcast_to(s[:, None], l.shape)).ravel(), l.ravel(), (ws[:, None] * wl).ravel()
    p, q, W = np.concatenate([s, l]), np.concatenate([l, s]), np.concatenate([W, W])
    X, Y, Z = (p * p + q * q - 1) / (2 * p * q), (1 + q * q - p * p) / (2 * q), (1 + p * p - q * q) / (2 * p)
    return p, q, W * (X * Y + Z ** 3) / q


def flux(p, q, c, th):
    """flux of k^(-5/3) with this theta, by the slope of the transfer in the exponent"""
    T = lambda n: (c * th * (p ** n * q ** n - p * p * q ** n)).sum()
    d = 1e-3
    return -(T(-5 / 3 + d / 2) - T(-5 / 3 - d / 2)) / (2 * d), T(-5 / 3)


def form2(ns, nl, **kw):
    p, q, c = nodes(ns, nl, **kw)
    P, Q = p ** (2 / 3), q ** (2 / 3)
    th = 1 / (1 + P + Q)
    J, T0 = flux(p, q, c, th)
    I = (c * th * (p * q) ** (-5 / 3) * (1 - 1 / (P + Q))).sum()
    out = {}
    for name, m in (("2a", 2.0), ("2b", 1.0)):                      # a0^2 = m Ko I,  1 = Ko^2 m J / a0
        Ko = (I / (m * J * J)) ** (1 / 3)
        out[name] = (Ko, np.sqrt(m * Ko * I))
    return J, T0, I, out


class Climb:
    """form 1 seen from the moving front: R = F(z), z = ln k + 1.5 ln t, x = k^(2/3) t = exp(2 z/3);  dF/d(ln t) = -1.5 dF/dz + x Q[F],
    Q = int int theta c k^2 (E_p E_q/E_k) (F_p F_q - F_k).   Known (F = 1) below the grid, the last value above it"""
    def __init__(self, n, ns, nl, lo=-2.0, hi=9.0, small=1e-4):
        self.p, self.q, self.c = nodes(ns, nl, lo=small)
        self.z = np.linspace(lo, hi, n)
        self.x = np.exp(2 * self.z / 3)
        self.base = self.c * (self.p * self.q) ** (-5 / 3)
        self.A, self.a0 = zip(*(self.shift(v) for v in (self.p, self.q)))
        h = self.z[1] - self.z[0]
        D = (np.diag(np.full(n, 1.5)) - np.diag(np.full(n - 1, 2.0), -1) + np.diag(np.full(n - 2, 0.5), -2)) / h      # upwind, second order
        self.D, self.d0 = D, np.zeros(n)
        self.d0[0], self.d0[1] = -1.5 / h, 0.5 / h

    def shift(self, v):
        """value at z + ln v, four points: list of (columns, weights) and the known part from below the grid"""
        h, n = self.z[1] - self.z[0], len(self.z)
        m = np.floor(np.log(v) / h).astype(int)
        u = np.log(v) / h - m
        w = [-u * (u - 1) * (u - 2) / 6, (u + 1) * (u - 1) * (u - 2) / 2, -(u + 1) * u * (u - 2) / 2, (u + 1) * u * (u - 1) / 6]
        out, known = [], 0
        for j in range(4):
            i = np.arange(n)[:, None] + m + j - 1
            out.append((np.clip(i, 0, n - 1), np.where(i < 0, 0, w[j])))
            known = known + np.where(i < 0, w[j], 0)
        return out, known

    def matrix(self, th):
        self.w = self.base * th
        self.sum = self.w.sum()

    def change(self, F, slope=False):
        a, b = (self.a0[m] + sum(F[i] * w for i, w in self.A[m]) for m in (0, 1))
        r = -1.5 * (self.D @ F + self.d0) + self.x * ((a * b) @ self.w - self.sum * F)
        if not slope:
            return r
        n = len(F)
        J, row = np.zeros((n, n)), np.arange(n)[:, None] * n
        for m, other in ((0, b), (1, a)):
            for i, w in self.A[m]:
                J += np.bincount((row + i).ravel(), (other * w * self.w).ravel(), n * n).reshape(n, n)
        return r, -1.5 * self.D + self.x[:, None] * (J - self.sum * np.eye(n))

    low = 0.0

    def curve(self, F, ds=0.02):
        """steps in ln t, implicit, small first (a real history from the seed), then to the steady shape"""
        for it in range(400):
            r, J = self.change(F, True)
            step = np.linalg.solve(np.eye(len(F)) / ds - J, r)
            if np.abs(step).max() > 0.3:
                ds /= 2
                continue
            F = F + step
            if np.abs(step).max() < 1e-5 and ds > 50:
                break
            ds = min(ds * (1.5 if np.abs(step).max() < 0.03 else 1), 1e6)
        self.low, self.high = F.min(), F.max()
        self.steady = np.abs(step).max() < 1e-5 and ds > 50
        return F

    def theta(self, x, R, power):
        t = np.concatenate([[0], np.geomspace(1e-4, 1, 40), np.linspace(1, 60, 400)[1:]]) * np.interp(-0.5, -R, x)
        g = lambda f: np.interp(f[:, None] * t, x, R, left=1.0, right=0.0) ** power
        return np.trapezoid(g(np.ones(len(self.p))) * g(self.p ** (2 / 3)) * g(self.q ** (2 / 3)), t, axis=1)

    def solve(self, power, seed):
        th = 1 / (1 + self.p ** (2 / 3) + self.q ** (2 / 3))
        F = 1 - seed / (1 + np.exp(-(self.z - 2.0) / 0.4))
        mid = np.argmin(np.abs(self.p - 1) + np.abs(self.q - 1))
        for turn in range(30):
            size = 3 * th[mid]                                       # exact scaling: theta larger by a factor, times shorter by it; keeps the front inside the grid
            self.matrix(th / size)
            F = self.curve(F)
            x, R = self.x / size, np.clip(F, 0, 1)                   # rounding and interpolation leave -1e-4 where memory is gone
            new = self.theta(x, R, power)
            move = np.abs(np.log(new / th)[(self.p > 0.01) & (self.p < 100)]).max()
            th = np.sqrt(th * new)                                   # longer memory, faster loss: the mean settles
            if move < 1e-3:
                break
        J, _ = flux(self.p, self.q, self.c, th)                      # solved with Ko = 1; theta goes as Ko^(-1/2)
        Ko = J ** (-2 / 3)
        self.found = x / np.sqrt(Ko), R
        mode = np.sort(np.linalg.eigvals(self.change(F, True)[1]).real)[-1]
        x = x / np.sqrt(Ko)
        life = np.trapezoid(np.concatenate([[1], R]), np.concatenate([[0], x]))
        amp = np.trapezoid(np.concatenate([[1], np.sqrt(R)]), np.concatenate([[0], x]))
        y = np.log(x)                                                # error energy = G t: int Ko k^(-5/3) (1 - R) dk = t int 1.5 Ko x^(-2) (1 - R) dx
        G = 1.5 * Ko * (np.trapezoid((1 - R) / x, y) + 1 / x[-1])
        return Ko, life, amp, G, [np.interp(-v, -R, x) for v in (0.9, 0.5, 0.1)], move, mode


def given_trio_time(n):
    """not a form: how copies part when the trio time is 1/(m sum k^(2/3)), m chosen to carry flux 1 at a stated Ko.  Times go as J Ko; G doesn't depend on Ko"""
    c = Climb(n, 5, 8)
    th = 1 / (1 + c.p ** (2 / 3) + c.q ** (2 / 3))
    J, _ = flux(c.p, c.q, c.c, th)
    c.matrix(th)
    R = np.clip(c.curve(1 - 1 / (1 + np.exp(-(c.z - 2.0) / 0.4))), 0, 1)
    y = np.log(c.x)
    return J, np.trapezoid(np.concatenate([[1], R]), np.concatenate([[0], c.x])) * J, 1.5 * (np.trapezoid((1 - R) / c.x, y) + 1 / c.x[-1]) / J, np.interp(-0.5, -R, c.x) * J


def job(a):
    if a[0] == 2:
        return form2(*a[1:3], **a[3])
    c = Climb(*a[1:4], **a[6])
    return *c.solve(*a[4:6]), c.steady, c.low, c.high


if __name__ == "__main__":
    two = [(2, 6, 8, {}), (2, 8, 16, {"per": 0.5}), (2, 6, 8, {"lo": 1e-6}), (2, 6, 8, {"lo": 1e-2})]
    one = [(1, 56, 5, 8, 0.5, 1.0, {}), (1, 56, 5, 8, 0.5, 0.01, {}), (1, 111, 5, 8, 0.5, 1.0, {}), (1, 111, 8, 12, 0.5, 1.0, {}),
           (1, 56, 5, 8, 0.5, 1.0, {"small": 1e-6}), (1, 56, 5, 8, 0.5, 1.0, {"small": 1e-2}), (1, 56, 5, 8, 1.0, 1.0, {}), (1, 111, 5, 8, 1.0, 1.0, {})]
    with ProcessPoolExecutor(4) as ex:
        res = list(ex.map(job, one + two, chunksize=1))
    print("Form 2, one rate per swirl. Flux constant with theta = 1/(sum k^(2/3)): known 0.1904")
    for a, r in zip(two, res[len(one):]):
        print("  smallest partner %.0e, %d x %d points: flux %.4f  energy sum %.0e  news integral %.3f   2a Ko %.2f rate %.2f   2b Ko %.2f rate %.2f"
              % (a[3].get("lo", 1e-4), a[1], a[2], *r[:3], *r[3]["2a"], *r[3]["2b"]))
    print("Form 1, whole curve")
    for a, r in zip(one, res):
        print("  1%s, %3d sizes, %d x %d points, seed %.2f, smallest partner %.0e: Ko %.3f  life of R %.3f  of its root %.3f  growth G %.3f  R = 0.9, 0.5, 0.1 at %.2f %.2f %.2f  settled %s  least and largest R %.0e %.6f  slowest mode %.2f (-1)"
              % ("a" if a[4] == 0.5 else "b", *a[1:4], a[5], a[6].get("small", 1e-4), *r[:4], *r[4], r[5] < 1e-3 and r[7] and r[6] < -0.5, *r[8:], r[6]))
    print("Not a form: trio time 1/(m sum k^(2/3)) with m set by flux 1 at a given Ko")
    for n in (56, 111):
        J, life, G, half = given_trio_time(n)
        print("  %3d sizes: growth G %.3f at any Ko;" % (n, G), "  ".join("Ko %.2f: like-sized trio lasts %.2f, one swirl's motion can be predicted for %.1f, half of it lost at %.1f" % (Ko, 1 / (3 * J * Ko ** 2), life * Ko, half * Ko) for Ko in (1.5, 1.72)))
