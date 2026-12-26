"""A direct search for a steady state of form 1c: Newton on the steady equations, its linear systems by GMRES.  Method, words and lines: reports/turbmom_ops/push/bench/direct_search.md.
Unknowns are U and R; the memory is worked out anew from them at every evaluation, also inside the derivative.  No pseudo time, no mixing, no hold: nothing in the equation is changed.
Held during one Newton solve: in each block and wave the number of largest motions of the present R that are kept; then renewed.  The cut set of the cap is never held.
No word is given from a balance with the set held: words are read from the unmodified program, which finds its own set (ruling, judge/push_direct_search_gate.md, conditions 1 to 11)."""
import numpy as np

from . import v2_bench as B
from . import v2_bench_cap
from .v2_bench_cap import Cap
from .v2_bench_run import Run, cap_tight

cap_tight.tight = True


class Lost(Exception):
    """a trial state on which the residual isn't defined with the set held: a kept motion has all but vanished"""


class HeldCap(Cap):
    """the cap on a given number of motions per block and wave, the largest ones, in place of all above the border"""
    def __init__(self, R, border, pool=None, count=None):
        super().__init__(R, border, pool)
        self.count = np.zeros((2, R.shape[1]), int)
        for (s, w), e in self.e.items():
            self.count[s, w] = len(e)
        if count is None or np.array_equal(count, self.count):
            return
        for (s, w) in self.e:
            e, v = np.linalg.eigh(R[s, w])
            k = count[s, w]
            top = max(e[-1], 1e-300)
            if k and e[-k] < 1e-3 * border * top:
                raise Lost
            self.e[s, w], self.V[s, w] = e[len(e) - k:] / top, v[:, len(e) - k:]
        self.count = np.array(count)


class Memory(B.Form1c):
    """form 1c's memory in a steady state.  whole: a birth enters as 1, not as the projector on the motions above the border.  count: the set held, None: all above the border"""
    def __init__(self, border=1e-6, pool=None, whole=False):
        super().__init__(True, border, pool)
        self.whole, self.count, self.seen = whole, None, None

    def make(self, R):
        if not getattr(v2_bench_cap.one, "tight", False):
            raise RuntimeError("the derivative needs the tight cap solver: v2_bench_cap.one = v2_bench_run.cap_tight before the workers start")
        cap = HeldCap(R, self.border, self.pool, self.count)
        self.seen = cap.count
        return cap


class Newton:
    """LINEAR, MOST, HALVE, STEPS, RENEW: the one setting of condition 4 and 3.  force: a given force on the mean flow (coefficients), for made-up steady states only"""
    LINEAR, MOST, HALVE, STEPS, RENEW, EPS = 0.1, 40, 6, 15, 5, 1e-6
    GOAL = 1e-5                                                          # end of one Newton solve, in the norm of `dot`; no word hangs on it

    def __init__(self, ch, memory, s, Q=0, force=0, tell=None, clock=None):
        self.ch, self.memory, self.s, self.Q, self.force, self.tell, self.clock = ch, memory, s, Q, force, tell or (lambda *a: None), clock or (lambda: False)
        self.evaluations = 0

    def balance(self, U, R):
        """the steady equations' left sides, and the evaluation they came from"""
        self.evaluations += 1
        ev = B.evaluate(self.ch, self.memory, U, R, self.s)
        dR, dU = B.residual(self.ch, ev, U, R, self.Q)
        dR[:, 0] = 0
        return (dU + self.force, dR), ev

    def scale(self, U, R):
        """every block and wave in units of its own size, weighted by the number of waves it stands for; the mean flow in its own.  Held during one Newton step"""
        tr = np.abs(np.einsum("swaa->sw", R))
        size = np.sqrt(self.ch.mult / self.ch.mult.sum()) / (tr + 1e-12 * max(tr.max(), 1e-300))
        size[:, 0] = 0
        self.size, self.us = size[..., None, None], 1 / max(np.linalg.norm(U), 1e-300)

    def dot(self, a, b):
        return float(self.us ** 2 * a[0] @ b[0] + (self.size ** 2 * (a[1].conj() * b[1]).real).sum())

    def norm(self, a):
        return self.dot(a, a) ** 0.5

    def prepare(self, U, R, ev):
        """guide: one linear solve per wave with loss held and gain left out, no time step; then the mean flow's answer, with the swirls' quick answer to shear in it.
        It leaves out that the memory answers the averages through the cap.  Where several motions are cut that answer is stiff (a small change of a nearly empty motion moves the cap by order one) and GMRES needs
        many directions.  A guide with every wave's own answer in it was tried: the stiff part went, but a direction cost thirty times as much (direct_search.md)"""
        ch = self.ch
        L, still = ch.linear(U), dict(ev, F=np.zeros_like(ev["F"]))
        du, uv = ch.dphi @ U, ch.stress(R)
        uv = np.r_[uv, -uv[::-1]]
        nt = np.clip(-uv * du / (du ** 2 + 1e-3 * (du ** 2).max() + 1e-300), 0, None)[:ch.nh]
        nt = np.maximum.accumulate(nt)
        A = np.diag(ch.nu * ch.mu) + (ch.dphi.T * (ch.w * np.r_[nt, nt[::-1]])) @ ch.dphi

        def guide(r):
            """approximately minus the inverse of the derivative, times r"""
            dR, _ = B.solve_waves(L, still, np.zeros_like(R), 1e12, r[1], tol=1e-3, threads=ch.threads)
            dR[:, 0] = 0
            return np.linalg.solve(A, ch.push(dR) + r[0]), dR
        return guide

    def slope(self, x, F, z, eps=None):
        """the derivative of the balance along z: one-sided difference of the whole balance, memory and cap anew, the kept set held.  Size: eps of the state"""
        e = (eps or self.EPS) * self.norm(x) / max(self.norm(z), 1e-300)
        G, _ = self.balance(x[0] + e * z[0], x[1] + e * z[1])
        return (G[0] - F[0]) / e, (G[1] - F[1]) / e

    def direction(self, x, F, ev):
        """GMRES with the guide inside; returns the step, the share of the balance it leaves by the linear model, and the number of directions"""
        guide = self.prepare(*x, ev)
        b = self.norm(F)
        q, z = [tuple(-a / b for a in F)], []
        H = np.zeros((self.MOST + 1, self.MOST))
        for m in range(self.MOST):
            z.append(guide(tuple(-a for a in q[-1])))
            v = self.slope(x, F, z[-1])
            for _ in range(2):
                for i, qi in enumerate(q):
                    c = self.dot(qi, v)
                    H[i, m] += c
                    v = tuple(a - c * y for a, y in zip(v, qi))
            H[m + 1, m] = self.norm(v)
            e = np.zeros(m + 2)
            e[0] = b
            c = np.linalg.lstsq(H[:m + 2, :m + 1], e, rcond=1e-14)[0]
            left = np.linalg.norm(H[:m + 2, :m + 1] @ c - e) / b
            if left < self.LINEAR or H[m + 1, m] < 1e-13 * b:
                break
            q.append(tuple(a / H[m + 1, m] for a in v))
        return tuple(sum(a * y[k] for a, y in zip(c, z)) for k in (0, 1)), float(left), m + 1

    def numbers(self, x):
        """bulk velocity, energy, largest <uv>.  Only their relative changes leave this class"""
        ch = self.ch
        return np.array([(ch.phi.T @ ch.w) @ x[0] / 2, ch.total(x[1]), np.abs(ch.stress(x[1])).max()])

    def step(self, x, F, ev):
        """one Newton step with the set held.  Returns x, F, ev, why it stopped (None: it didn't), notes on the step"""
        self.scale(*x)
        f = self.norm(F)
        try:
            d, left, m = self.direction(x, F, ev)
        except Lost:                                                     # a kept motion so near zero that the derivative itself isn't defined
            d, left, m = None, np.inf, 0
        note = dict(before=f, left=left, directions=m, length=0.0, moved=np.inf, after=f)
        if not left < self.LINEAR:
            return x, F, ev, "linear solve", note
        for k in range(self.HALVE + 1):
            a = 0.5 ** k
            R = x[1] + a * d[1]
            y = x[0] + a * d[0], (R + B.herm(R)) / 2
            try:
                G, ew = self.balance(*y)
                g = self.norm(G)
            except (Lost, np.linalg.LinAlgError):
                continue
            if g < f:
                note.update(length=a, after=g, moved=float(np.abs(self.numbers(y) / self.numbers(x) - 1).max()))
                return y, G, ew, None, note
        return x, F, ev, "step", note

    def solve(self, U=None, R=None, keep=None, st=None):
        """keep(state) is called after every step; solve(st=state) goes on from it bit-identically.  Returns U, R and what `word` needs"""
        if st:
            x, count, n = (st["U"], st["R"]), st["count"], dict(st["n"])
        else:
            x, count, n = (np.array(U), np.array(R)), None, dict(steps=0, renewed=0, directions=0, last=None, both=[])
        why = None
        while True:
            if count is None:                                            # the unmodified program at this state; the set it finds is held from here on
                self.memory.count = None
                F, ev = self.balance(*x)
                self.scale(*x)
                free, count = self.norm(F), self.memory.seen.copy()
                if n["steps"]:
                    n["both"].append((n["last"]["after"], free, int(np.abs(count - n["set"]).sum())))
                    self.tell("set renewed: balance held %.1e, unmodified %.1e; motions that came or went %d" % n["both"][-1])
                if free < self.GOAL and n["steps"]:
                    why = None                                           # the unmodified balance is what counts
                    break
                if why == "step" and n["both"][-1][2]:                   # a solve that ended at the edge of its set: goes on with the renewed one, if that is another
                    why = None
                if why:
                    break
                if n["renewed"] >= self.RENEW:
                    why = "set still changing"
                    break
                n["renewed"] += bool(n["steps"])
            else:
                self.memory.count = count
                F, ev = self.balance(*x)
            n["set"] = count
            self.memory.count = count
            while why is None:
                self.scale(*x)
                if n["steps"] and self.norm(F) < self.GOAL:
                    break
                if n["steps"] >= self.STEPS:
                    why = "evaluations"
                elif self.clock():
                    why = "clock"
                else:
                    x, F, ev, why, note = self.step(x, F, ev)
                    n["steps"], n["directions"], n["last"] = n["steps"] + 1, n["directions"] + note["directions"], note
                    self.tell("step %2d  balance %.2e -> %.2e  length %.3f  directions %2d, left %.0e%s" % (n["steps"], note["before"], note["after"], note["length"], note["directions"], note["left"], "  STOPS: " + why if why else ""))
                    if keep and why is None:
                        keep(dict(U=x[0], R=x[1], count=count, n=dict(n, both=list(n["both"]))))
            count = None
        self.memory.count = None
        return *x, dict(n, why=why)

    def word(self, U, R, n, point=True):
        """condition 5, first line that fits, from the unmodified program.  point=False, small cases only: the point-by-point momentum line is left out, which no state of 12 modes can meet.  Returns the word and the measures; bulk_ goes to the row guard and nowhere else"""
        self.memory.count = None
        run = Run(self.ch, self.memory, self.s, {}, self.Q)
        ev = B.evaluate(self.ch, self.memory, U, R, self.s)
        m = run.measure(ev, self.ch.linear(U), U, R)
        last = n["last"] or dict(length=0, left=1, moved=np.inf)
        full = last["length"] == 1 and last["left"] < self.LINEAR and last["moved"] < 1e-3
        finite = all(np.isfinite(m[k]) for k in ("rate", "budget", "momentum", "own_momentum", "energy", "share", "lowest", "own"))
        q = m if point else dict(m, momentum=0.0)
        lines = run.close(q) and run.close(q, 0.1)
        if m["uncertified"] or not finite:
            word = "didn't count"
        elif m["share"] < 0.01:
            word = "laminar"
        elif lines and full and n["why"] is None:
            word = "converged but negative" if m["lowest"] < -1e-4 or m["own"] < -1e-2 else "converged" if m["share"] > 0.1 else "converged, weak swirls"
        else:
            word = "stopped: " + (n["why"] or "lines")                   # "lines": the solve ended, but the unmodified program doesn't meet every line
        return word, m


def drift(ch, R, old, dt, apart):
    """three moments `apart` units from each other, the last one now, from the averages of the births: p, the later change over the earlier one along it; the cosine between the two; the later change over R.
    One slow motion only if the cosine is near 1; then its rate is -ln(p)/apart, and what is left to go is the later change times p/(1 - p)"""
    k = int(round(apart / dt))
    a, b = old[k - 1] - old[2 * k - 1], R - old[k - 1]                   # old[j - 1]: born j steps ago
    dot = lambda x, y: float((ch.mult[:, None, None] * (x.conj() * y).real).sum())
    return dict(p=dot(a, b) / dot(a, a), cosine=dot(a, b) / (dot(a, a) * dot(b, b)) ** 0.5, change=(dot(b, b) / dot(R, R)) ** 0.5, d=b)


def apart(ch, X, Y):
    """size of X - Y over the size of Y; size: the sizes of all eigenvalues, waves weighted as in the energy"""
    size = lambda A: float((ch.mult * np.abs(np.linalg.eigvalsh(A)).sum(-1)).sum())
    return size(X - Y) / size(Y)
