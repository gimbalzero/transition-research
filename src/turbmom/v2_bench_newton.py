"""A direct search for a steady state of form 1c: Newton on the steady equations, its linear systems by GMRES.  Method, words and lines: reports/turbmom_ops/push/bench/direct_search.md.
Unknowns are U and R; the memory is worked out anew from them at every evaluation, also inside the derivative.  No pseudo time, no mixing, no hold: nothing in the equation is changed.
The set of motions above the border is held during one Newton solve (its size per block and wave) and then renewed, since a motion that crosses the border makes the residual jump."""
import numpy as np

from . import v2_bench as B
from .v2_bench_cap import Cap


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
        cap = HeldCap(R, self.border, self.pool, self.count)
        self.seen = cap.count
        return cap


class Newton:
    """tell: one line a step.  Never given to it: bulk velocity"""
    def __init__(self, ch, memory, s, Q=0, eps=1e-7, most=30, tell=None):
        self.ch, self.memory, self.s, self.Q, self.eps, self.most, self.tell = ch, memory, s, Q, eps, most, tell or (lambda *a: None)
        self.find = B.Search(ch, memory, s, Q)
        self.evaluations = 0

    def balance(self, U, R):
        """the steady equations' left sides, and the evaluation they came from"""
        self.evaluations += 1
        ev = B.evaluate(self.ch, self.memory, U, R, self.s)
        dR, dU = B.residual(self.ch, ev, U, R, self.Q)
        dR[:, 0] = 0
        return (dU, dR), ev

    def scale(self, U, R):
        """every block and wave in units of its own size, weighted by the number of waves it stands for; the mean flow in its own.  Held during one Newton step"""
        tr = np.abs(np.einsum("swaa->sw", R))
        floor = 1e-12 * max(tr.max(), 1e-300)
        size = np.sqrt(self.ch.mult / self.ch.mult.sum()) / (tr + floor)
        size[:, 0] = 0
        self.size, self.us = size[..., None, None], 1 / max(np.linalg.norm(U), 1e-300)

    def dot(self, a, b):
        return float(self.us ** 2 * a[0] @ b[0] + (self.size ** 2 * (a[1].conj() * b[1]).real).sum())

    def norm(self, a):
        return self.dot(a, a) ** 0.5

    def prepare(self, U, R, ev):
        """guide: one linear solve per wave with loss held and gain left out, no time step; then the mean flow's answer, with the swirls' quick answer to shear in it"""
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
        """the derivative of the balance along z, memory and all, with the kept set held"""
        e = (eps or self.eps) / max(self.norm(z), 1e-300)
        G, _ = self.balance(x[0] + e * z[0], x[1] + e * z[1])
        return (G[0] - F[0]) / e, (G[1] - F[1]) / e

    def direction(self, x, F, ev, tol):
        """GMRES with the guide inside; returns the step, the share of the balance it leaves by the linear model, and the number of directions"""
        guide = self.prepare(*x, ev)
        b = self.norm(F)
        q, z = [tuple(-a / b for a in F)], []
        H = np.zeros((self.most + 1, self.most))
        for m in range(self.most):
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
            if left < tol or H[m + 1, m] < 1e-13 * b:
                break
            q.append(tuple(a / H[m + 1, m] for a in v))
        return tuple(sum(a * y[k] for a, y in zip(c, z)) for k in (0, 1)), left, m + 1

    def solve(self, U, R, goal=1e-9, steps=20, sets=6, small=1e-6, keep=None, st=None):
        """returns U, R, word, notes.  Words of the search only: 'still' (balance below goal of its waves' own rate, kept set unchanged), 'laminar', 'stopped: ...', 'out of steps'.
        The lines of the plan are read afterwards, on the state itself.  small: energy over that of the start below which the swirls are called gone.
        keep(state) is called after every step; solve(..., st=state) goes on from it bit-identically"""
        if st:
            x, first, notes, held = (st["U"], st["R"]), st["first"], dict(st["notes"]), st["count"]
        else:
            x, first, notes, held = (np.array(U), np.array(R)), self.ch.total(R), dict(steps=0, sets=0, directions=0), None
        self.memory.count = held
        F, ev = self.balance(*x)
        while notes["sets"] < sets + (held is not None):
            count = self.memory.count = self.memory.seen.copy() if held is None else held
            notes["sets"] += held is None
            held = None
            why = None
            while notes["steps"] < steps:
                self.scale(*x)
                f = self.norm(F)
                if f < goal:
                    why = "still"
                    break
                d, left, m = self.direction(x, F, ev, min(0.1, max(0.5 * f, 1e-3)))
                notes["steps"] += 1
                notes["directions"] += m
                a = 1.0
                while a > 1e-3:
                    y = x[0] + a * d[0], x[1] + a * d[1]
                    y = y[0], (y[1] + B.herm(y[1])) / 2
                    try:
                        G, ew = self.balance(*y)
                        g = self.norm(G)
                    except (Lost, np.linalg.LinAlgError):
                        g = np.inf
                    if g < (1 - 1e-2 * a) * f:
                        break
                    a /= 2
                else:
                    why = "stopped: no step makes the balance better"
                    break
                x, F, ev = y, G, ew
                energy = self.ch.total(x[1])
                self.tell("step %2d  set %d  balance %.2e -> %.2e  length %.3f  directions %2d, left %.0e  energy over the start's %.4f  most cuts %d  maps without certificate %d" % (
                    notes["steps"], notes["sets"], f, g, a, m, left, energy / first, max(ev["info"]["cuts"], default=0), ev["info"]["uncertified"]))
                if keep:
                    keep(dict(U=x[0], R=x[1], first=first, notes=dict(notes), count=count))
                if abs(energy) < small * first:
                    return *x, "laminar", notes
            self.memory.count = None
            F, ev = self.balance(*x)
            notes["changed"] = int(np.abs(self.memory.seen - count).sum())
            self.scale(*x)
            notes["balance"] = self.norm(F)
            if why is None:
                return *x, "out of steps", notes
            if notes["changed"] == 0 or notes["balance"] < goal:
                return *x, why, notes
        return *x, "stopped: the set of kept motions goes on changing", notes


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


def lines(ch, memory, s, U, R, Q=0):
    """the state read by the lines of plan.md, section 3: residuals, and which lines they meet.  bulk_ goes to the row guard and nowhere else"""
    from .v2_bench_run import Run
    ev, run = B.evaluate(ch, memory, U, R, s), Run(ch, memory, s, {}, Q)
    m = run.measure(ev, ch.linear(U), U, R)
    m["first"], m["tenfold"] = run.close(m), run.close(m, 0.1)
    m["possible"] = m["lowest"] >= -1e-4 and m["own"] >= -1e-2
    return m
