"""Exploration, screen-grade, paper only: takes a rule for the memory of three swirls and returns the numbers of reports/turbmom_ops/pieces/memory/tests.md (demands pushed before this file).
Own rule: subclass Rule or Rate, then  run(MyRule()).   Known theories first (this file run as a script).   Units: viscosity 1, stirring 1, smallest swirl k = 1.
   0 = T + F - 2 k^2 E,  T from theta = int GGG ds  (box);   first order in a weak main flow S:  d/dt y = force + (exact motion over the memory) + M y,  y = lopsided part of R over its round part"""
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import expm

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_v2_timed_family_shear as tf  # noqa: E402
import turbmom_v2_weak_shear as ws  # noqa: E402
from turbmom_v2_lra_box import Lagrangian  # noqa: E402

RL = 284.0
ETA, EPS, SHEAR = 4.30e-3, 0.0712, 0.5                                    # Ishihara, Yoshida & Kaneda 2002, table I and text
TAU = ((ETA ** 4 * EPS) ** (1 / 3) / EPS) ** 0.5                          # Kolmogorov time there
GRIDS = {"coarse": (44, 7, 7), "fine": (60, 10, 9)}
AX, PL = np.diag([-0.5, -0.5, 1.0]), np.diag([1.0, -1.0, 0.0])


# ---------------------------------------------------------------- rules
class Rule:
    """hand in memory(box, E): sets box.now to whatever theta, age and out_of_step need.  Members of a triad: box.k[box.i], box.s, box.g"""
    name = "?"
    fitted = False

    def memory(self, box, E):
        raise NotImplementedError

    def theta(self, box):                     # int GGG ds
        raise NotImplementedError

    def age(self, box):                       # int s GGG ds
        raise NotImplementedError

    def out_of_step(self, box, w):            # int GGG cos(w s) ds
        raise NotImplementedError

    def half(self, box):                      # time for G of one wave to fall to a half, or None
        return None

    def tilt(self, box, E):                   # change of the loss of one wave by the main flow, S (u.G.u) (c + D y): (c, D) or None
        return None

    lumped = None                             # lumped(Sk_e, vv_k, y_) -> T e/k;  y_ = distance to the wall over sqrt(vv) k/e, nan without a wall
    loss_matrix = None                        # loss_matrix(K, R) -> (N, 3, 3) for waves K and state R, or None


class Rate(Rule):
    """one loss rate per wave, viscosity added; hand in rate(box, E)"""

    def rate(self, box, E):
        raise NotImplementedError

    def memory(self, box, E):
        box.H = np.maximum(box.tidy(self.rate(box, E)), 0) + box.visc * box.k ** 2
        lH = np.log(np.maximum(box.H, 1e-300))
        box.now = box.H[box.i] + np.exp(box.Is @ lH) + np.exp(box.Ig @ lH)

    def theta(self, box):
        return 1 / box.now

    def age(self, box):
        return 1 / box.now ** 2

    def out_of_step(self, box, w):
        return box.now / (box.now ** 2 + w ** 2)

    def half(self, box):
        return np.log(2) / box.H


class Kaneda(Rule):
    name = "Kaneda's theory"

    def memory(self, box, E):
        old = getattr(box, "Phi", None)
        box.Phi = box.memory(E, old)
        k = box.k[box.i]
        logs = np.log(np.maximum(box.Phi[:, 1:], 1e-300))
        box.now = lambda c: np.concatenate([np.zeros((len(k[c]), 1)), np.minimum(box.Phi[box.i[c], 1:] + np.exp(box.Is[c] @ logs) + np.exp(box.Ig[c] @ logs), 700)], 1)

    def over(self, box, what):
        out, t = np.empty(len(box.i)), box.t
        mid, dt = (t[1:] + t[:-1]) / 2, np.diff(t)
        for a in range(0, len(out), 4000):
            c = slice(a, a + 4000)
            out[c] = what(c, box.piece(box.now(c), dt), mid)
        return out

    def theta(self, box):
        return self.over(box, lambda c, p, m: p.sum(1))

    def age(self, box):
        return self.over(box, lambda c, p, m: p @ m)

    def out_of_step(self, box, w):
        return self.over(box, lambda c, p, m: (p * np.cos(w[c][:, None] * m)).sum(1))

    def half(self, box):
        return np.array([np.interp(np.log(2), p, box.t) for p in box.Phi])

    @staticmethod
    def loss_matrix(K, R):
        """pressure made by a swirl and a stirrer, growth of the loss with the lag (seventh form, item 4, no walls)"""
        q2 = ((K[:, None] + K[None]) ** 2).sum(-1)
        w = np.where(q2 > 0, 2 / np.maximum(q2, 1e-9), 0) * np.einsum("ki,pij,kj->kp", K, R, K)
        P = ws.proj(K)
        return P @ np.einsum("kp,pi,pj->kij", w, K, K) @ P


class Size(Rate):
    name = "fifth form"

    def rate(self, box, E):
        k = box.k
        h = getattr(box, "h", None)
        h = 0.8 * k ** (2 / 3) if h is None else h
        Es, Eg = np.exp(box.Is @ np.log(E)), np.exp(box.Ig @ np.log(E))
        f = box.W * (box.geo[0][3] * Es + box.geo[1][3] * Eg)
        for _ in range(200):
            lH = np.log(h + box.visc * k * k)
            new = np.bincount(box.i, f / (np.exp(lH)[box.i] + np.exp(box.Is @ lH) + np.exp(box.Ig @ lH)), len(k))
            off = np.abs(np.log(box.tidy(new) / h)).max()
            h = box.tidy(h ** 0.4 * new ** 0.6)
            if off < 1e-9:
                break
        box.h = h
        return h


class Classical(Rate):
    name = "classical, number fitted"
    fitted = True

    def rate(self, box, E):
        L, y = np.log(box.k), box.k ** 3 * E
        part = np.diff(L) * np.where(np.abs(np.diff(y)) < 1e-12 * y[1:], y[1:], np.diff(y) / np.where(y[1:] == y[:-1], 1, np.log(y[1:] / y[:-1])))      # power law between points
        return 0.45 * np.sqrt(np.concatenate([[0], np.cumsum(part)]) + 0.75 * y[0])


class Carried(Rate):
    name = "loss by plain carrying"

    def rate(self, box, E):
        return box.k * np.sqrt(2 / 3 * (box.w @ E))


# ---------------------------------------------------------------- box turbulence
class Bench(Lagrangian):
    def __init__(self, rule, grid, low=0.0015):
        super().__init__(4 * low, *GRIDS[grid], 90)
        self.rule = rule

    tidy = staticmethod(lambda h: h)

    def stir(self, kf, width=0.3):
        f = np.exp(-0.5 * (np.log(self.k / kf) / width) ** 2)
        self.F = f / (self.w @ f)

    def th(self, E):
        self.rule.memory(self, E)
        return self.rule.theta(self)

    def steady(self, lE=None, tol=1e-5):
        k, n, dt = self.k, len(self.k), 0.1 if lE is None else 1e3
        if lE is None:
            lE = np.log(1.7 * k ** (-5 / 3) * np.exp(-5 * k) * np.minimum(1, (k / k[0] / 4) ** 4) + 1e-60)
        for turn in range(120):
            th, old = self.th(np.exp(lE)), lE.copy()
            for it in range(40):
                r, Jac = self.balance(lE, th, slope=True)
                scale = 1 / (k * np.exp(lE) * k ** (2 / 3))
                step = np.linalg.solve(np.eye(n) / dt - scale[:, None] * Jac, scale * r)
                step *= min(1, 0.7 / np.abs(step).max())
                lE = lE + step
                dt = min(dt * 3, 1e9)
                if np.abs(step).max() < 1e-7 and dt > 1e3:
                    break
            move = np.abs(lE - old).max()
            if move < tol:
                break
            dt = 1e3                                                     # no damping: a loss that goes as sqrt(E) shrinks the error fourfold each turn
        self.E, self.ok = np.exp(lE), move < tol
        self.balance(lE, self.th(self.E))
        return self


class Endless(Lagrangian):
    def __init__(self, rule, grid):
        super().__init__(0.004, *((90, 12, 10, 200) if grid == "fine" else (72, 9, 8, 140)), top=1000.0)       # a factor 1000 on both sides of the middle: some loss rates have slow tails
        self.rule, self.visc = rule, 0.0

    def tidy(self, h):
        """an endless range has rates k^(2/3): the value in the middle is used for all sizes, so the cut ends don't bend it.  A rule that solves for its own rate calls this inside its loop"""
        i = len(self.k) // 2
        return h[i] * (self.k / self.k[i]) ** (2 / 3)


def constant(rule, grid):
    b, Ko = Endless(rule, grid), 1.7
    for _ in range(12):
        E = Ko * b.k ** (-5 / 3)
        rule.memory(b, E)
        b.balance(np.log(E), rule.theta(b))
        i = len(b.k) // 2
        flux = -np.trapezoid((b.T * b.k)[:i], np.log(b.k[:i]))
        new = Ko * flux ** (-2 / 3)
        if abs(new / Ko - 1) < 1e-5:
            break
        Ko = new
    h = rule.half(b)
    return new, None if h is None else h[i] * b.k[i] ** (2 / 3)


# ---------------------------------------------------------------- exact demands
def even(b, at):
    """triads with three nearly equal sides, all near size at"""
    x = np.abs(np.log(np.stack([b.k[b.i], b.s, b.g]) / at)).max(0)
    return x < 0.25


def demands(rule):
    out = {}
    b = Bench(rule, "coarse")
    E = 1.7 * b.k ** (-5 / 3)
    rule.memory(b, 1e-14 * E); b.Phi = getattr(b, "Phi", None)
    v = b.k[b.i] ** 2 + b.s ** 2 + b.g ** 2
    keep = b.k[b.i] > 0.05
    keep &= b.s > 0.05
    out["A1"] = np.abs(rule.theta(b) * v - 1)[keep].max()
    for a in ("Phi", "h"):
        if hasattr(b, a):
            delattr(b, a)
    b.visc = 0.0
    watched, extra = 1.0, []
    pick = even(b, watched)
    calm = E * np.maximum(np.exp(-(watched / 12 / b.k) ** 2), 1e-9)          # next to nothing larger than about 12 times the watched size but what is put in
    rule.memory(b, calm); base = np.mean(1 / rule.theta(b)[pick])
    for far in (30, 300):
        put = np.exp(-0.5 * (np.log(b.k * far / watched) / 0.25) ** 2)
        for a in ("Phi", "h"):
            if hasattr(b, a):
                delattr(b, a)
        rule.memory(b, calm + 20 * put / (b.w @ put)); extra.append(np.mean(1 / rule.theta(b)[pick]) ** 2 - base ** 2)
    out["A2"] = extra[0] / max(extra[1], 1e-12 * extra[0])
    t0 = rule.theta(b)
    out["A4"] = (rule.out_of_step(b, 1 / t0) / t0)[pick].mean()
    if rule.loss_matrix is not None:
        K = np.array([(x, y, z) for x in range(-2, 3) for y in range(-2, 3) for z in range(-2, 3) if x or y or z], float)
        still = K[:, 0] == 0
        bed = np.zeros((len(K), 3, 3)); bed[still, 0, 0] = 1 / still.sum()
        ball = ws.proj(K) / 2 / len(K)
        rng = np.random.default_rng(3)
        X = rng.normal(size=(len(K), 3, 2)); mixed = ws.proj(K) @ X @ X.transpose(0, 2, 1) @ ws.proj(K)
        out["A5"] = np.abs(rule.loss_matrix(K, bed)[still]).max() / np.abs(rule.loss_matrix(K, ball)[still]).max()
        out["A6"] = min(np.linalg.eigvalsh(rule.loss_matrix(K, r)).min() / np.abs(rule.loss_matrix(K, r)).max() for r in (bed, ball, mixed))
    return out


def one_point(rule):
    """part D, open flows only: worst miss of the lumped time per family"""
    import turbmom_v2_memory_across_flows as flows
    worst = {}
    for name, region, TS, Tk, Tv, Ty, SS in flows.walls() + flows.shears():
        if np.isfinite(Tk):
            wall = name.startswith("channel")
            x = rule.lumped(SS, Tk / Tv, Tv / Ty if wall else np.nan) / Tk - 1
            tag = "D1" if wall else "D2"
            if abs(x) > abs(worst.get(tag, (0, ""))[0]):
                worst[tag] = (x, name + ", " + region)
    return worst


class Fifth(Rule):
    """control for part D: a fifth of the energy's life, a number read from these very flows"""
    lumped = staticmethod(lambda Sk_e, vv_k, y_: 0.19)


# ---------------------------------------------------------------- weak uniform shear
class Shear:
    """geometry of every triad once, averaged over the angle around k (8 points: exact for these tensors)"""
    N = 8

    def __init__(self, b):
        n = self.N
        a, c = b.s / b.k[b.i], b.g / b.k[b.i]
        mu = np.clip((1 + a * a - c * c) / (2 * a), -1, 1)
        f = 2 * np.pi * (np.arange(n) + 0.5) / n
        s = np.sqrt(1 - mu * mu)
        p = np.stack([np.outer(a * s, np.cos(f)), np.outer(a * s, np.sin(f)), np.repeat((a * mu)[:, None], n, 1)], -1).reshape(-1, 3)
        self.b, k = b, np.tile([0, 0, 1.0], (len(p), 1))
        self.vol = b.W * 2 * np.pi * b.s * b.g / b.k[b.i] * b.k[b.i] ** 2   # d3p, and two powers of the wave vector
        parts = [slice(i, i + 60000) for i in range(0, len(p), 60000)]
        out = [self.piece(k[q], p[q]) for q in parts]
        self.lin, self.sig, self.c0, self.iso = (np.concatenate([o[j] for o in out], -1).reshape(*out[0][j].shape[:-1], -1, n).mean(-1) for j in range(4))

    @staticmethod
    def channels(T):
        return T[:, 0, 0] + T[:, 1, 1], T[:, 0, 0] - T[:, 1, 1]

    @staticmethod
    def ex(k, p, q, Rp, Rq, Rk, gain=True, loss=True):
        """exchange at k = z, waiting time and k^2 left out (formulas of turbmom_v2_weak_shear.py)"""
        P, out = ws.proj(k[0]), 0
        for a, b, Ra, Rb in ((p, q, Rp, Rq), (q, p, Rq, Rp)):
            if gain:
                out = out + 2 * Ra * Rb[:, 2, 2][:, None, None] + 2 * Ra[:, :, 2, None] * Rb[:, 2, None, :]
            if loss:
                B = ws.proj(b)
                Rb_ = np.einsum("nal,nl->na", Ra, b)
                M = np.einsum("nac,nc->na", Ra, B[:, 2])[:, :, None] * b[:, None] + Rb_[:, :, None] * B[:, 2][:, None] \
                    + np.einsum("nac,nc->na", B, Ra[:, 2])[:, :, None] * b[:, None] + B * np.einsum("nl,nl->n", Ra[:, 2], b)[:, None, None]
                D = -P @ M @ P @ Rk
                out = out + D + D.transpose(0, 2, 1)
        return P @ out @ P

    def piece(self, k, p):
        q = k - p
        n = len(p)
        Pp, Pq, Pk, O = ws.proj(p), ws.proj(q), ws.proj(k), np.zeros((n, 3, 3))
        lin, sig, c0, iso = np.zeros((2, 12, n)), np.zeros((2, 3, 3, n)), np.zeros((2, 3, n)), np.zeros((3, n))
        waves = (k, p, q)
        unit = [x / tf.length(x)[:, None] for x in waves]
        W = [(Pk, O, O), (O, Pp, O), (O, O, Pq)]
        zero = [self.ex(k, p, q, Pp, Pq, O, loss=False), self.ex(k, p, q, O, Pq, Pk, gain=False), self.ex(k, p, q, Pp, O, Pk, gain=False)]      # r_p r_q, r_k r_q, r_k r_p
        iso[:] = [self.channels(z)[0] for z in zero]
        b0 = tf.coefficients(*waves)
        d = 1e-4
        for c, G in enumerate((AX, PL)):
            T1 = [2 * X @ G @ X for X in (Pk, Pp, Pq)]
            s = [np.einsum("ni,ij,nj->n", u, G, u) for u in unit]
            T2 = [X * y[:, None, None] for X, y in zip((Pk, Pp, Pq), s)]
            for j, T in enumerate((T1, T2)):
                terms = [self.ex(k, p, q, T[1], Pq, O, loss=False), self.ex(k, p, q, Pp, T[2], O, loss=False),            # A or B of p with r_q, of q with r_p
                         self.ex(k, p, q, T[1], O, Pk, gain=False), self.ex(k, p, q, O, T[2], Pk, gain=False),            # of p with r_k, of q with r_k
                         self.ex(k, p, q, Pp, O, T[0], gain=False), self.ex(k, p, q, O, Pq, T[0], gain=False)]            # of k with r_p, of k with r_q
                for m, x in enumerate(terms):
                    lin[c, 6 * j + m] = self.channels(x)[c]
            for j in range(3):
                z = self.channels(zero[j])[c]
                for m in range(3):
                    sig[c, j, m] = z * s[m]
            for sign in (d, -d):
                back = [tf.moved(x, G, -sign)[0] for x in waves]
                A = [tf.moved(x, G, sign)[1] for x in back]
                bb, R = tf.coefficients(*back), [ws.proj(x) for x in back]
                src = (np.einsum("nabc,njb,nkc->najk", bb[0], R[1], R[2]), np.einsum("nabc,nia,nkc->nibk", bb[1], R[0], R[2]), np.einsum("nabc,nia,njb->nijc", bb[2], R[0], R[1]))
                for j in range(3):
                    x = np.einsum("nabc,nibc->nai", b0[0], tf.turn(src[j], A))
                    c0[c, j] += self.channels(x + x.transpose(0, 2, 1))[c] / (2 * sign)
        return lin, sig, c0, iso

    def respond(self, E, rule, tilt=None):
        """force f and matrix M of dy/dt = f + M y, y = (A, B)/r, per unit S"""
        b, k = self.b, self.b.k
        n = len(k)
        lr = np.log(E / (4 * np.pi * k * k))
        r = np.exp(lr)
        slope = CubicSpline(np.log(k), lr)(np.log(k), 1)
        i, Is, Ig = b.i, b.Is, b.Ig
        rk, rp, rq = r[i], np.exp(Is @ lr), np.exp(Ig @ lr)
        th, age = rule.theta(b) * self.vol, rule.age(b) * self.vol
        prod = np.array([rp * rq, rk * rq, rk * rp])
        slopes = np.array([slope[i], Is @ slope, Ig @ slope])
        # which slopes belong to which product: (p, q), (k, q), (k, p)
        on = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
        T = np.zeros((2, 2 * n))
        rows = np.zeros((2, n, 2 * n))
        first = np.searchsorted(i, np.arange(n))
        gather = lambda x, M: np.add.reduceat(x[:, None] * M, first, 0)
        const = np.zeros((2, n))
        for c in range(2):
            X = NORM * np.einsum("jt,jt->t", prod, self.c0[c]) + np.einsum("jt,jm,mt,jmt->t", prod, on, slopes, self.sig[c])
            const[c] = np.bincount(i, age * X, n)
            for j in range(2):
                L = self.lin[c, 6 * j:6 * j + 6]
                rows[c, :, j * n:(j + 1) * n] = gather(th * rp * (L[0] * rq + L[2] * rk), Is) + gather(th * rq * (L[1] * rp + L[3] * rk), Ig) \
                    + np.diag(np.bincount(i, th * rk * (L[4] * rp + L[5] * rq), n))
            if tilt is not None:
                h, D = tilt
                z = np.einsum("jt,jmt->mt", prod, self.sig[c])
                w = rule.theta(b) * th
                const[c] -= np.bincount(i, w * (z[0] * h[i] + z[1] * (Is @ h) + z[2] * (Ig @ h)), n)
                rows[c] -= gather(w * z[0], np.eye(n)[i]) @ D + gather(w * z[1], Is) @ D + gather(w * z[2], Ig) @ D
        # channel values -> A, B:  plane = 4 A,  axial = -2 A + 2 B
        A, B = rows[1] / 4, rows[0] / 2 + rows[1] / 4
        fA, fB = const[1] / 4, const[0] / 2 + const[1] / 4
        M = np.concatenate([A / r[:, None], B / r[:, None]]) - 2 * np.diag(np.tile(k * k, 2)) * b.visc
        f = np.concatenate([fA / r - 1, fB / r + slope])
        return f, M, r

    def after(self, f, M, t):
        n = len(f)
        Z = np.zeros((n + 1, n + 1)); Z[:n, :n], Z[:n, n] = M, f
        return expm(Z * t)[:n, n]

    def numbers(self, f, M, r, St, S):
        b, n = self.b, len(r)
        y = self.after(f, M, St / (S * TAU))
        A, B = y[:n] * r, y[n:] * r
        w = 4 * np.pi * b.k ** 2 * b.k ** (7 / 3) / 15
        x = np.arange(4, 17) * ETA
        at = lambda v: CubicSpline(np.log(b.k), v)(np.log(x)).mean()
        return -at(w * (7 * A - B)), -at(w * (B - A))


def norm():
    """the two older programs count the exchange with different factors: ratio at zero order, per triad"""
    rng = np.random.default_rng(5)
    p = rng.normal(size=(50, 3)); k = np.tile([0, 0, 1.0], (50, 1)); q = k - p
    P = [c * ws.proj(x) for c, x in zip((1.0, 0.4, 2.3), (k, p, q))]          # unequal: equal energies cancel exactly
    a = Shear.ex(k, p, q, P[1], P[2], P[0])
    b = tf.read(tf.coefficients(k, p, q), tf.source(tf.coefficients(k, p, q), P))[0]
    x = (a * b).sum((1, 2)) / (b * b).sum((1, 2))
    assert np.abs(a - x[:, None, None] * b).max() < 1e-10 * np.abs(a).max() and np.ptp(x) < 1e-9, "older programs disagree at zero order"
    return x.mean()


NORM = norm()


def geometry_check():
    """linear part against turbmom_v2_weak_shear.exchange, exact motion against turbmom_v2_timed_family_shear.first_order, same triads, power law"""
    class Few:
        k, i = np.array([1.0]), np.zeros(40, int)
        rng = np.random.default_rng(6)
        s = rng.uniform(0.3, 1.5, 40)
        g = np.maximum(s, abs(1 - s)) + rng.uniform(0.05, 0.95, 40) * (1 + s - np.maximum(s, abs(1 - s)))
        W = np.ones(40)
    b = Few()
    S = Shear(b)
    n = Shear.N
    a, c = b.s, b.g
    mu = (1 + a * a - c * c) / (2 * a); f = 2 * np.pi * (np.arange(n) + 0.5) / n; s = np.sqrt(1 - mu * mu)
    p = np.stack([np.outer(a * s, np.cos(f)), np.outer(a * s, np.sin(f)), np.repeat((a * mu)[:, None], n, 1)], -1).reshape(-1, 3)
    k = np.tile([0, 0, 1.0], (len(p), 1))
    e1 = e2 = 0
    rk, rp, rq = 1, a ** (-11 / 3), c ** (-11 / 3)
    dp, dq = a ** (-13 / 3), c ** (-13 / 3)
    for ch, G in enumerate((AX, PL)):
        for j, v in enumerate(((1.0, 0.0), (0.0, 1.0))):
            val = []
            for eps in (1e-3, -1e-3):
                T = np.array([ws.exchange(ws.State(4 * np.pi, 1 / 3, G, *v, 0.0, eps), x[None], np.ones(1)) for x in p])
                H = 1 + tf.length(p) ** (2 / 3) + tf.length(k - p) ** (2 / 3)
                val.append(Shear.channels(T)[ch] * H / 3)
            old = ((val[0] - val[1]) / 2e-3).reshape(-1, n).mean(1)
            L = S.lin[ch, 6 * j:6 * j + 6]
            new = L[0] * dp * rq + L[1] * dq * rp + L[2] * dp * rk + L[3] * dq * rk + L[4] * rp + L[5] * rq
            e1 = max(e1, np.abs(new - old).max() / np.abs(old).max())
        old = Shear.channels(tf.first_order((k, p, k - p), G)[0][0][0])[ch].reshape(-1, n).mean(1) * NORM
        prod = np.array([rp * rq, rk * rq, rk * rp])
        on = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
        new = NORM * np.einsum("jt,jt->t", prod, S.c0[ch]) - 11 / 3 * np.einsum("jt,jm,jmt->t", prod, on, S.sig[ch])
        e2 = max(e2, np.abs(new - old).max() / np.abs(old).max())
    turn = Shear.channels(tf.first_order((k, p, k - p), tf.SHAPES["turning"])[0][0][0])
    e3 = max(np.abs(x.reshape(-1, n).mean(1)).max() for x in turn) * abs(NORM) / np.abs(old).max()
    return e1, e2, e3


class Plain(Rate):
    name = "k^(2/3)"

    def rate(self, box, E):
        return box.k ** (2 / 3)


def assembly_check():
    """all triads summed, power law, one size in the middle: against the two older programs, which go to an endless range on their own grid"""
    b = Endless(Plain(), "fine")
    E = 4 * np.pi * b.k ** (-5 / 3)
    b.rule.memory(b, E)
    sh = Shear(b)
    f, M, r = sh.respond(E, b.rule)
    j = len(b.k) // 2
    k, n = b.k[j], len(b.k)
    p, w = ws.grid(64)
    w = w * (tf.length(p) > b.k[0] / k) * (tf.length(np.array([0, 0, 1.0]) - p) < b.k[-1] / k)          # same sizes on both sides: the largest swirls count, as (size)^(2/3)
    off = []
    for v in ((1.0, 0.0), (0.0, 1.0)):
        T = [(ws.exchange(ws.State(4 * np.pi, 1.0, G, *v, 0.0, 1e-3), p, w) - ws.exchange(ws.State(4 * np.pi, 1.0, G, *v, 0.0, -1e-3), p, w)) / 2e-3 for G in (AX, PL)]
        a, c = T[0][0, 0] + T[0][1, 1], T[1][0, 0] - T[1][1, 1]
        old = np.array([c / 4, a / 2 + c / 4])                             # at k = 1; lopsided part k^(-13/3), exchange k^(-11/3)
        y = np.concatenate([v[0] * b.k ** (-2 / 3), v[1] * b.k ** (-2 / 3)])
        off.append(np.abs((M @ y)[[j, j + n]] - old).max() / np.abs(old).max())
    a, c = (tf.summed(48, x)[0] * NORM for x in ("axial", "plane"))
    old = np.array([c / 4, a / 2 + c / 4])
    slope = -11 / 3
    new = np.array([f[j] + 1, f[j + n] - slope])
    return max(off), np.abs(new / old - 1).max()


# ---------------------------------------------------------------- all of it
def job(a):
    rule, what, grid = a
    t = time.time()
    if what == "endless":
        out = constant(rule, grid)
    elif what == "demands":
        out = demands(rule)
    else:
        b = Bench(rule, grid)
        kf, lE = 0.0070, None
        for _ in range(5):                                               # rough states until the stirring size is right, then the converged one
            b.stir(kf); b.steady(lE, 1e-2)
            R, lE = b.numbers()["R"], np.log(b.E)
            if abs(R / RL - 1) < 0.02 or not b.ok:
                break
            kf = max(kf * (R / RL) ** 1.5, 0.004)
        b.steady(lE)
        out = b.numbers()
        out["edge"] = kf <= 0.004
        if b.ok:
            sh = Shear(b)
            for tag, tilt in (("held", None), ("changed", rule.tilt(b, b.E))):
                if tag == "held" or tilt is not None:
                    f, M, r = sh.respond(b.E, rule, tilt)
                    out[tag] = [sh.numbers(f, M, r, *x) for x in ((2, SHEAR), (1, SHEAR), (2, 2 * SHEAR), (1, 2 * SHEAR))]
    return out, time.time() - t


def say(tag, text, ok):
    print("  %-3s %-92s %s" % (tag, text, ok if isinstance(ok, str) else "holds" if ok else "FAILS"))


def lump(worst, say):
    for tag, band in (("D1", 0.10), ("D2", 0.15)):
        say(tag, "lumped stress time, worst miss %+.0f%% (%s), asked within %.0f%%" % (100 * worst[tag][0], worst[tag][1], 100 * band), abs(worst[tag][0]) < band)


def show(rule, res):
    d, (Kc, _), (Kf, half), c, f = (res[x][0] for x in (("demands", "coarse"), ("endless", "coarse"), ("endless", "fine"), ("box", "coarse"), ("box", "fine")))
    print("%s%s" % (rule.name, "   [has a fitted number: control only]" if rule.fitted else ""))
    say("A1", "viscosity alone: triad time off by %.0e" % d["A1"], d["A1"] < 1e-3)
    say("A2", "extra loss from swirls 30 times larger over that from 300 times larger: %.3g" % d["A2"], d["A2"] > 10)
    say("A3", "transfer sums to %.4f and %.4f of the stirring" % (c["T"], f["T"]), max(abs(c["T"]), abs(f["T"])) < 0.01)
    say("A4", "triad time of waves out of step at w = 1/theta: %.2f of its value in step" % d["A4"], d["A4"] < 1)
    for t, text, good in (("A5", "bed of streaks on motion uniform along it, over a round bed: %.0e", lambda x: x < 1e-10), ("A6", "lowest loss over largest, three states: %.0e", lambda x: x > -1e-12)):
        say(t, text % d[t] if t in d else "loss not given as a matrix", good(d[t]) if t in d else "no answer")
    grid = lambda x, y: abs(x / y - 1) < 0.02
    say("B1", "Ko %.3f (coarse %.3f), asked 1.45 to 1.79; old house mark 1.5 to 1.7: %s" % (Kf, Kc, "inside" if 1.5 <= Kf <= 1.7 else "outside"), 1.45 <= Kf <= 1.79 if grid(Kc, Kf) else "not converged")
    steady = c["steady"] and f["steady"]
    say("B2", "-S %.3f (coarse %.3f) at R_lambda %.0f, asked 0.52 to 0.62" % (f["S"], c["S"], f["R"]), "not steady" if not steady else "wrong R_lambda" if abs(f["R"] - RL) > 15 else 0.52 <= f["S"] <= 0.62 if grid(c["S"], f["S"]) else "not converged")
    say("B3", "time to a half %s e^(-1/3) k^(-2/3); simulation 1.1 (response), 0.90 (correlation), by eye" % ("-" if half is None else "%.2f" % half), "reported")
    for tag in ("held", "changed"):
        if tag in f and tag in c:
            for j, (t, text, lo, hi) in enumerate((("C1", "momentum -E12/xi", 0.44, 0.76), ("C2", "by direction -Eii12/2xi", 0.12, 0.28))):
                x, y = f[tag][0][j], c[tag][0][j]
                say(t, "%s, memory %s: %.3f (coarse %.3f), asked %.2f to %.2f" % (text, tag, x, y, lo, hi), lo <= x <= hi if grid(y, x) else "not converged")
            say("C3", "same at (S t, S) = (1, 0.5), (2, 1), (1, 1): " + "  ".join("%.2f %.2f" % x for x in f[tag][1:]), "reported")
    if rule.lumped is None:
        say("D", "lumped stress time", "no answer")
    else:
        lump(one_point(rule), say)
    return {"Ko": Kf, "S": f["S"], "A2": d["A2"], "C": f.get("held")}


def run(*rules):
    jobs = [(r, w, g) for w, g in (("box", "fine"), ("box", "coarse"), ("endless", "fine"), ("endless", "coarse"), ("demands", "coarse")) for r in rules]
    with ProcessPoolExecutor(4) as ex:
        out = list(ex.map(job, jobs, chunksize=1))
    got = {}
    for r in rules:
        got[r.name] = show(r, {(w, g): o for (q, w, g), o in zip(jobs, out) if q is r})
    return got


if __name__ == "__main__":
    e = geometry_check()
    print("first-order exchange against the older programs: linear part %.0e, exact motion %.0e; pure turning %.0e:" % e, "holds" if e[0] < 1e-6 and e[1] < 1e-2 and e[2] < 1e-6 else "FAILS")
    e = assembly_check()
    print("the same with all triads summed: linear part off by %.1f%%, exact motion by %.1f%%, asked 2%%:" % (100 * e[0], 100 * e[1]), "holds" if max(e) < 0.02 else "FAILS")
    got = run(Kaneda(), Size(), Classical())
    carried = demands(Carried())["A2"]                                     # control for one demand only
    print("a fifth of k/e   [fitted: control for part D only]")
    lump(one_point(Fifth()), say)
    print("the program against known answers")
    for n, Ko, S, tol in (("Kaneda's theory", 1.72, 0.61, 0.01), ("fifth form", 2.029, 0.682, 0.01), ("classical, number fitted", 1.62, 0.510, 0.02)):
        x = got[n]
        print("  %-26s Ko %.3f (known %.2f)  -S %.3f (known %.2f):" % (n, x["Ko"], Ko, x["S"], S), "holds" if abs(x["Ko"] / Ko - 1) < tol and abs(x["S"] / S - 1) < 0.02 else "FAILS")
    print("  loss by plain carrying must fail A2: ratio %.2f, asked above 10:" % carried, "holds" if carried < 10 else "FAILS")
