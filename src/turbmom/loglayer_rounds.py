"""Rounds to a steady state of E1 in the layer where height is the only size (reports/turbmom_ops/push/log-layer/plan.md).  Research code, screen-grade.

One round: from R the memory G (h, A, cap) and with it gain F and loss S are computed afresh; then, F, S and G held, R is renewed from
    (R - R_old) / dt = L R + R L^H + Y + Y^H + Q,     Y = int dtau [F + S R] G^H,
R implicit everywhere on the right.  dt is a pseudo time and Q a given push (zero for a closure).  A steady state doesn't depend on dt.
No step holds R up: negative averages are reported, never mended (condition C6)."""
import os
import time

import numpy as np
import scipy.linalg as sl

from .loglayer import herm

BANDS = np.r_[0, np.geomspace(0.05, 50, 13), 1e9]


class Lyapunov:
    """X -> solution of  A X + X A^H = X_given, by one Schur form"""

    def __init__(self, A):
        self.T, self.Q = sl.schur(A, output="complex")
        self.trsyl = sl.get_lapack_funcs("trsyl", (self.T, self.T))

    def __call__(self, B):
        X, s, info = self.trsyl(self.T, self.T, herm(self.Q) @ B @ self.Q, tranb="C")
        if info < 0:
            raise ValueError(info)
        X = self.Q @ (X / s) @ herm(self.Q)
        return (X + herm(X)) / 2


def gmres(op, b, pre, tol=1e-9, most=80):
    """right-preconditioned, for Hermitian matrices with the real inner product.  Returns x and the true relative residual"""
    dot = lambda a, c: np.vdot(a, c).real
    beta = np.sqrt(dot(b, b))
    if beta == 0:
        return b * 0, 0.0
    V, Z, H = [b / beta], [], np.zeros((most + 1, most))
    for j in range(most):
        Z.append(pre(V[j]))
        w = op(Z[j])
        for _ in range(2):
            for i, v in enumerate(V):
                c = dot(v, w)
                H[i, j] += c
                w = w - c * v
        H[j + 1, j] = np.sqrt(dot(w, w))
        rhs = np.zeros(j + 2)
        rhs[0] = beta
        y, *_ = np.linalg.lstsq(H[:j + 2, :j + 1], rhs, rcond=None)
        if np.linalg.norm(H[:j + 2, :j + 1] @ y - rhs) < tol * beta or H[j + 1, j] < 1e-14 * beta:
            break
        V.append(w / H[j + 1, j])
    x = sum(a * z for a, z in zip(y, Z))
    r = b - op(x)
    return x, np.sqrt(dot(r, r)) / beta


class Rounds:
    def __init__(self, X, memory, Q=None, save=None, say=print, htol=2e-3, hmost=12, hfew=None):
        """hfew: repetitions of h in a round on the way; a state is called settled only after h has been repeated to htol for that very R"""
        self.X, self.M, self.Q, self.save, self.say, self.htol, self.hmost, self.hfew = X, memory, Q, save, say, htol, hmost, hfew
        self.h, self.P = X.P.h, X.P
        h = self.h
        self.on = np.array([np.einsum("cya,y,cyb->ab", h.u.conj(), h.w * ((h.yf >= a) & (h.yf < b)), h.u, optimize=True) for a, b in zip(BANDS[:-1], BANDS[1:])])
        self.stress_on = []
        for a, b in zip(BANDS[:-1], BANDS[1:]):
            w = h.w * ((h.yf >= a) & (h.yf < b)) / h.yf
            self.stress_on.append([np.einsum("ya,y,yb->ab", h.u[c].conj(), w, h.u[1], optimize=True) for c in (0, 2)])

    # ---- one evaluation
    def evaluate(self, R, full=True):
        """memory, gain and loss belonging to R"""
        t = time.time()
        self.gap = self.M.settle(R, self.htol, self.hmost if full or not self.hfew else self.hfew)
        t1 = time.time()
        G = self.M.march(R)
        t2 = time.time()
        F, S = self.X(G, R)
        self.times = t1 - t, t2 - t1, time.time() - t2
        w, GH = self.X.ages.w, herm(G)
        gain = np.einsum("a,atmn,atnk->tmk", w, F, GH, optimize=True)
        SD = S if self.X.legs == 2 else None
        return gain, S * w[:, None, None, None], GH if SD is not None else self.X.D @ GH, G

    @staticmethod
    def loss(S, GH, R, t):
        return np.einsum("amn,nk,akl->ml", S[:, t], R, GH[:, t], optimize=True)

    def change(self, R, ev):
        """right side of E1, and gain (both halves), by direction"""
        gain, S, GH, _ = ev
        out = []
        for t in range(len(R)):
            Y = self.M.L[t] @ R[t] + gain[t] + self.loss(S, GH, R[t], t)
            out.append(Y + herm(Y) + (0 if self.Q is None else self.Q[t]))
        return np.array(out), gain + herm(gain)

    # ---- what is read off
    def stress(self, R):
        return sum(w * self.h.stress(r, t) for w, r, t in zip(self.P.W.wt, R, self.P.tin))

    def cells(self, Z):
        """energy of Z by direction and band of ky, with the weight of the direction: [direction, band]"""
        return np.einsum("t,tmn,bnm->tb", self.P.W.wt, Z, self.on, optimize=True).real

    def stress_cells(self, R):
        return np.array([[-w * np.einsum("ab,ba->", np.cos(t) * a - np.sin(t) * b, r).real for a, b in self.stress_on] for w, r, t in zip(self.P.W.wt, R, self.P.tin)])

    def measure(self, R, ev):
        """condition C8: residual of E1 with memory afresh, over production, and over a wave's own gross gain where it carries over 1% of the stress"""
        res, gain = self.change(R, ev)
        I, r, g, s = self.stress(R), self.cells(res), self.cells(gain), self.stress_cells(R)
        big = abs(s) > 0.01 * abs(I)
        low = [e[0] / e[-1] for e in (np.linalg.eigvalsh(a) for a in R)]
        G = ev[3]
        left = [np.trace(G[-1, t] @ R[t] @ herm(G[-1, t])).real / np.trace(R[t]).real for t in range(len(R))]
        return dict(I=I, total=abs(r).sum() / (2 * abs(I)), wave=float((abs(r[big]) / abs(g[big])).max()) if big.any() else np.inf, energy=self.cells(R).sum(), low=min(low), left=max(left),
                    sum=r.sum() / (2 * abs(I)), taken=float(np.max(self.M.share[-1])), bad=self.M.capped.bad if self.M.capped else 0)

    def slow_shear(self, ev, at):
        """c'(0): stress over b that the loss sets against the slow shear b/y of a wave that is long against the height y = at (k = 1).  The loss int dtau S u is d/dy of a stress T, in weak
        form <phi, int dtau S u> = - int phi' T dy.  With phi = 1 / (1 + (y/at)^4), int phi' dy = -1, and u = b ln(y/at) wherever phi changes, this is T / b averaged around `at`.
        [direction, (u, w)].  Positive: the eddies resist.  Holds only for cut << at << 1; a viscosity e y gives e"""
        return self.shear_loss(ev[1].sum(0), at)

    def shear_loss(self, S, at):
        h = self.h
        phi = 1 / (1 + (h.yf / at) ** 4)
        z = 0 * phi
        out = []
        for c in (0, 2):
            f = [np.stack([g if i == c else z for i in range(3)]) for g in (phi, np.log(h.yf / at) / (1 + (h.yf / at / 6) ** 4))]
            a, b = (h.coefficients(g) for g in f)
            out.append([(a.conj() @ s @ b).real for s in S])
        return np.array(out)

    def negative(self, R):
        """where the lowest motion of R lives: direction, lowest over largest eigenvalue, middle height, parts (u, v, w), and that value over the energy which R itself has at those heights"""
        out = []
        for t, r in enumerate(R):
            e, v = np.linalg.eigh(r)
            d = abs(np.einsum("cyn,n->cy", self.h.u, v[:, 0])) ** 2 * self.h.w
            own = np.einsum("cya,ab,cyb->y", self.h.u, r, self.h.u.conj(), optimize=True).real
            here = (d.sum(0) * own).sum()
            out.append(f"{self.P.tin[t]:.2f}: {e[0]/e[-1]:+.1e} at ky {np.exp((d.sum(0)*np.log(self.h.yf)).sum()):.3g} ({d[0].sum():.2f} {d[1].sum():.2f} {d[2].sum():.2f}), over local density {e[0]/here:+.1e}, lowest local energy {own.min()/own.max():+.1e}")
        return "; ".join(out)

    # ---- the renewal
    def renew(self, R, ev, dt):
        gain, S, GH, _ = ev
        out, worst = [], 0
        for t, r in enumerate(R):
            A = self.M.L[t] - np.eye(self.h.n) / (2 * dt)
            pre = Lyapunov(A)
            b = -(gain[t] + herm(gain[t]) + r / dt + (0 if self.Q is None else self.Q[t]))
            b = (b + herm(b)) / 2

            def op(x):
                y = A @ x + self.loss(S, GH, x, t)
                return y + herm(y)
            x, bad = gmres(op, b, pre)
            worst = max(worst, bad)
            out.append((x + herm(x)) / 2)
        self.linear = worst
        return np.array(out)

    def mixed(self, R, f, keep):
        """next R from the last `keep` rounds: the combination whose steps f = new - R cancel best (Anderson).  The steady states are those of the plain rounds; only the way there differs"""
        self.past.append((R, f))
        self.past = self.past[-keep - 1:]
        if len(self.past) < 2:
            return R + f
        dR, df = ([b[i] - a[i] for a, b in zip(self.past[:-1], self.past[1:])] for i in (0, 1))
        w = np.sqrt(self.P.W.wt)[:, None, None]
        A = np.array([[np.vdot(w * a, w * b).real for b in df] for a in df])
        g = np.linalg.lstsq(A + 1e-10 * np.trace(A) * np.eye(len(df)), np.array([np.vdot(w * a, w * f).real for a in df]), rcond=None)[0]
        return R + f - sum(c * (a + b) for c, a, b in zip(g, dR, df))

    # ---- the rounds of plan.md: only the memory is held; gain and loss are solved together
    def exchange(self, R, G):
        """gain and loss of R under a given memory, in the shape `change` takes"""
        F, S = self.X(G, R)
        w, GH = self.X.ages.w, herm(G)
        return np.einsum("a,atmn,atnk->tmk", w, F, GH, optimize=True), S * w[:, None, None, None], GH if self.X.legs == 2 else self.X.D @ GH, G

    def together(self, R, G, ev, tol=0.01, most=12, keep=6):
        """R with  0 = L R + R L^H + Y + Y^H + Q  under the held memory G: renewals with gain and loss formed anew from every trial R, combined over the last `keep`.
        tol: size of E1's right side, over that at the start of this call.  Returns R, how far it came, exchanges used"""
        size = lambda Z: np.sqrt(sum(w * np.vdot(z, z).real for w, z in zip(self.P.W.wt, Z)))
        start, self.past, best = size(self.change(R, ev)[0]), [], None
        for n in range(most):
            new = self.mixed(R, self.renew(R, ev, 1e12) - R, keep)
            ev = self.exchange(new, G)
            R, left = new, size(self.change(new, ev)[0]) / start
            if best is None or left < best[1]:
                best = R, left
            if left < tol:
                break
        return best[0], best[1], n + 1

    def follow_plan(self, R, most=40, stop=(0.005, 0.01, 0.005), tol=0.01, cap_from=0.01, inner=12, part=1.0):
        """part: share of each step taken (half where the cap makes the rounds swing).  rounds: memory of R, then gain and loss together under it.  cap_from: the cap is left out until the residual is below this share of production, then switched on for good (0: on from the start)"""
        hist, want = [], self.M.cap
        self.M.cap = want and not cap_from
        for n in range(most):
            t = time.time()
            ev = self.evaluate(R)
            m = self.measure(R, ev)
            hist.append(m["I"])
            still = len(hist) > 5 and max(abs(np.array(hist[-6:]) / m["I"] - 1)) < stop[2]
            self.say(f"round {n}, cap {'on' if self.M.cap else 'off'}: I {m['I']:.6f} energy {m['energy']:.5f} | off E1: {m['total']:.2e} of production, {m['wave']:.2e} of a wave's gain, sum {m['sum']:+.1e} | "
                     f"lowest/largest R {m['low']:+.1e}, left at last age {m['left']:.1e}, taken by cap {m['taken']:.3f}, uncertified {m['bad']}, h off {self.gap:.1e}")
            self.say("   lowest motions " + self.negative(R))
            if self.save:
                np.savez(self.save, R=R, h=self.M.h, I=hist, n=n)
            if want and not self.M.cap and m["total"] < cap_from:
                self.M.cap, hist = True, []
                continue
            if m["total"] < stop[0] and m["wave"] < stop[1] and still:
                return R, m, True
            new, left, used = self.together(R, ev[3], ev, tol, inner)
            R = R + part * (new - R)
            self.say(f"   gain and loss together: right side down to {left:.1e} in {used} exchanges, {time.time()-t:.0f} s")
        return R, m, False

    def run(self, R, most=60, dt=1.0, part=1.0, stop=(0.005, 0.01, 0.005), keep=0):
        """part: share of the renewal taken; keep: rounds combined (0: plain).  Saved after every round; a stopped run goes on from its last round (the past of `keep` starts anew)"""
        hist, n0, self.past = [], 0, []
        if self.save and os.path.exists(self.save):
            z = np.load(self.save, allow_pickle=False)
            R, self.M.h, hist, n0 = z["R"], z["h"], list(z["I"]), int(z["n"])
            self.say(f"goes on after round {n0}")
        for n in range(n0, most):
            ev = self.evaluate(R, full=n == 0)
            m = self.measure(R, ev)
            if m["total"] < stop[0] and m["wave"] < stop[1] and self.gap > self.htol:
                ev = self.evaluate(R)
                m = self.measure(R, ev)
            hist.append(m["I"])
            still = len(hist) > 5 and max(abs(np.array(hist[-6:]) / m["I"] - 1)) < stop[2]
            self.say(f"round {n}: I {m['I']:.6f} energy {m['energy']:.5f} | off E1: {m['total']:.2e} of production, {m['wave']:.2e} of a wave's gain, sum {m['sum']:+.1e} | lowest/largest R {m['low']:.1e}, "
                     f"left at last age {m['left']:.1e}, taken by cap {m['taken']:.3f}, uncertified {m['bad']}, h off {self.gap:.1e} | " + "s ".join(f"{a:.0f}" for a in self.times) + "s")
            if m["total"] < stop[0] and m["wave"] < stop[1] and still and self.gap < self.htol:
                return R, m, True
            new = self.renew(R, ev, dt)
            if self.linear > 1e-6:
                self.say(f"  linear system solved only to {self.linear:.1e}")
            R = self.mixed(R, part * (new - R), keep)
            if self.save:
                np.savez(self.save + ".tmp.npz", R=R, h=self.M.h, I=hist, n=n + 1)
                os.replace(self.save + ".tmp.npz", self.save)
        return R, m, False
