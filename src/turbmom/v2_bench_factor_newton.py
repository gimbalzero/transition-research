"""Newton for form 1c's steady balance in factors (v2_bench_factors.py).  Setting, words and conditions: reports/turbmom_ops/push/bench/factor_search_plan.md.  Unknowns: U, and for every wave a hermitian X, the change of R in every motion's own size, dR = A X A^H; the step itself is taken from the left, A -> exp(E) A, so R stays above zero.
The balance is measured in every motion's own size, A^-1 dR A^-H.  Outer derivative: one-sided difference of the whole balance.
Guide: every wave's own derivative exactly, partners, fading and mean flow held: its memory answers its averages through the cap, whose derivative is one small linear system a map."""
import numpy as np

from . import v2_bench as B
from . import v2_bench_factors as X
from .v2_bench_run import Run

herm = B.herm


def hermitian_basis(n):
    """orthonormal, real coefficients"""
    out = np.zeros((n * n, n, n), complex)
    m = 0
    for i in range(n):
        out[m, i, i], m = 1, m + 1
    for i in range(n):
        for j in range(i):
            out[m, i, j] = out[m, j, i] = 0.5 ** 0.5
            out[m + 1, i, j], out[m + 1, j, i], m = 1j * 0.5 ** 0.5, -1j * 0.5 ** 0.5, m + 2
    return out


def cap_slope(a, S, M):
    """the cap's derivative in the frame where R = diag(a^2): returns f(dR, dS) -> dM for many at once.  From Y V = 0, Y = R - M S M, M^-1 = 1 + V V^H, with the cut set as it is at this point"""
    n = len(a)
    Zi = np.linalg.inv(M)
    e, q = np.linalg.eigh((Zi + herm(Zi)) / 2 - np.eye(n))
    k = e > 1e-6
    if not k.any():
        return None
    V = q[:, k] * np.sqrt(e[k])
    m = V.shape[1]
    Y = np.diag(a ** 2) - M @ S @ M
    MS, Vs = M @ S, np.linalg.norm(V, axis=0)
    turn = lambda D: -M @ (D @ herm(V) + V @ herm(D)) @ M

    def left(D):
        dM = turn(D)
        g = herm(V) @ D
        return -(dM @ herm(MS) + MS @ dM) @ V + Y @ D + (V / Vs ** 2) @ (g - herm(g)) * a.min() ** 2           # the last term settles V's free turn
    unit = np.zeros((2 * n * m, n, m), complex)
    row, col = np.divmod(np.arange(n * m), m)
    unit[np.arange(n * m), row, col] = 1
    unit[n * m + np.arange(n * m), row, col] = 1j
    flat = lambda D: np.concatenate([D.real.reshape(len(D), -1), D.imag.reshape(len(D), -1)], 1)
    J = flat(left(unit)).T
    up = 1 / np.abs(J).max(1)
    side = 1 / np.abs(up[:, None] * J).max(0)
    Ji = side[:, None] * np.linalg.inv(up[:, None] * J * side) * up

    def f(dR, dS):
        d = -flat((dR - M @ dS @ M) @ V) @ Ji.T
        return turn((d[:, :n * m] + 1j * d[:, n * m:]).reshape(-1, n, m))
    return f


def own_inverse(job):
    """one block of one wave: the matrix of X -> A^-1 d(balance) A^-H with all else held, inverted.  In the frame where A is diag(a)"""
    A, L, w, F, S, E, Ms = job
    u, a, _ = np.linalg.svd(A)
    uh, n = herm(u), len(a)
    basis = hermitian_basis(n)
    A0, L = np.diag(a) + 0j, uh @ L @ u
    dA = A0 @ basis / 2
    dR = A0 @ basis @ A0
    dY = w[0] * (uh @ S[0] @ u @ (dA @ A0 + A0 @ herm(dA)))
    T, G, dT, dG = A0, np.eye(n) + 0j, dA, np.zeros_like(dA)
    for j, (e, M) in enumerate(zip(E, Ms), 1):
        e, M, f, s = uh @ e @ u, uh @ M @ u, uh @ F[j] @ u, uh @ S[j] @ u
        T, G, dT, dG = e @ T, e @ G, e @ dT, e @ dG
        slope = cap_slope(a, T @ herm(T), M)
        if slope is None:
            pass
        else:
            dS = dT @ herm(T)
            dM = slope(dR, dS + herm(dS))
            dT, dG = dM @ T + M @ dT, dM @ G + M @ dG
        T, G = M @ T, M @ G
        dY = dY + w[j] * (f @ herm(dG) + s @ (dA @ herm(T) + A0 @ herm(dT)))
    D = L @ dR + dY
    D = (D + herm(D)) / a[:, None] / a
    J = np.einsum("pab,qab->qp", D, basis.conj(), optimize=True).real
    return u, np.linalg.inv(J)


class TimeUp(Exception):
    pass


class Newton:
    LINEAR, MOST, HALVE, STEPS, EPS = 0.1, 40, 6, 30, 1e-6             # the one setting of factor_search_plan.md

    def __init__(self, ch, s, Q=0, force=0, cap=X.certified, pool=None, tell=None):
        self.ch, self.s, self.Q, self.force, self.cap, self.pool, self.tell = ch, s, Q, force, cap, pool, tell or (lambda *a: None)
        self.waves = [(p, w) for p in range(2) for w in range(1, ch.nw)]
        self.basis, self.evaluations = hermitian_basis(ch.n), 0

    def balance(self, U, A, keep=False):
        self.evaluations += 1
        return X.balance(self.ch, U, A, self.s, self.Q, self.force, self.cap, self.pool, keep)

    REACH = 0.5                                                          # the first trial of a step changes no motion by more than this share: beyond it the made-up states are absurd and the caps slow.  Only the road, not the end

    def turn(self, A, Y):
        """the hermitian E with E R + R E = A Y A^H: the same change as a change from the left.  E of two motions is their part of dR over the SUM of their energies, so weak motions follow strong ones by small E"""
        u, a, _ = np.linalg.svd(A)
        D = herm(u) @ A @ Y @ herm(A) @ u
        a2 = a ** 2
        return u @ (D / np.maximum(a2[..., :, None] + a2[..., None, :], 1e-300)) @ herm(u)

    def move(self, x, z, t):
        e, v = np.linalg.eigh(self.turn(x[1], z[1]))
        return x[0] + t * z[0], ((v * np.exp(t * e)[..., None, :]) @ herm(v)) @ x[1]

    def dot(self, a, b):
        return float(self.us ** 2 * a[0] @ b[0] + (self.wt * (a[1].conj() * b[1]).real.sum((-1, -2))).sum())

    def norm(self, a):
        return self.dot(a, a) ** 0.5

    # ---- reading a state: words of factor_search_plan.md, section (c), with the ruling's conditions 2, 5, 7
    OWN, POINT = 1e-2, True                                              # largest balance in a motion's own size, per unit time; POINT = False: small nets, the point-by-point momentum line is counted above its floor

    def read(self, x, b):
        """residuals and lines of this state, by the bench's own `measure`, and in every motion's own size.  bulk_ goes to the row guard and nowhere else"""
        ch = self.ch
        U, R = x[0], x[1] @ herm(x[1])
        L = ch.linear(U)
        LR = L @ R
        X_ = b["dR"] - LR - herm(LR) - self.Q
        X_[:, 0] = 0
        run = Run(ch, None, self.s, {}, self.Q)
        one = np.broadcast_to(np.eye(ch.n) + 0j, R.shape)
        m = run.measure(dict(w=np.ones(1), F=(X_ / 2)[None], S=np.zeros_like(R)[None], G=one[None], info={}), L, U, R)
        e = np.abs(np.linalg.eigvalsh((b["own"] + herm(b["own"])) / 2)).max(-1)
        e[:, 0] = 0
        at = np.unravel_index(e.argmax(), e.shape)
        q = m if self.POINT else dict(m, momentum=max(m["momentum"] - m["floor"], 0.0))
        m.update(own_size=float(e.max()), own_at=tuple(int(i) for i in at), lines=bool(run.close(q) and run.close(q, 0.1) and e.max() <= self.OWN), weakest=b["weakest"], cut=b["cert"]["cut"], bulk_=m["bulk_"])
        return m

    def word(self, m, n):
        """first line that fits.  Returns the word, and what else must be said with it"""
        last = n["last"]
        if not all(np.isfinite(m[k]) for k in ("rate", "budget", "momentum", "own_momentum", "energy", "share", "own_size")):
            return "didn't count", ""
        if m["share"] < 0.01:
            return "laminar", ""
        full = last is not None and last["length"] == 1 and last["left"] < self.LINEAR and last["moved"] < 1e-3
        good = m["lines"] and full
        past = n["weak"][-4:]                                            # the smallest share of every block, over the last three steps
        low = m["weakest"] < 1e-12
        falls = m["weakest"] < 0.1 * past[0] if len(past) > 1 else np.zeros_like(low)
        bad = np.argwhere(low | falls)
        if len(bad):
            return "not settled there", "blocks (mirror half, wave) %s; all other lines %s; ended by: %s" % (", ".join("(%d, %d)" % (p, w + 1) for p, w in bad), "met" if good else "NOT met", n["why"] or "nothing yet")
        if good:
            return ("converged" if m["share"] > 0.1 else "converged, weak swirls"), ""
        return "stopped: %s" % (n["why"] or "nothing yet"), ""

    def solve(self, U=None, A=None, st=None, keep=None, clock=None):
        """reads the words after every step and ends at the first 'converged' (or 'laminar').  keep(state) after every step; solve(st=state) goes on from it bit-identically.  clock(): True when time is up"""
        ch, clock = self.ch, clock or (lambda: False)
        if st:
            x, n = (st["U"], st["A"]), dict(st["n"])
        else:
            x, n = (np.array(U), np.array(A)), dict(steps=0, directions=0, uncertified=0, last=None, weak=[], why=None, evaluations=0)
        self.wt = np.broadcast_to(ch.mult / ch.mult.sum() / ch.n, (2, ch.nw))

        def end(word, more="", m=None):
            return x[0], x[1], dict(n, word=word, more=more, m=m)
        try:
            b = self.balance(*x, keep=True)
        except X.Uncertified:
            n["why"] = "uncertified caps"
            return end("didn't count", "a map of the first evaluation has no certificate")
        if not n["weak"]:
            n["weak"] = [b["weakest"]]
        m = self.read(x, b)
        while True:
            word, more = self.word(m, n)
            if n["steps"] and (word.startswith("converged") or word == "laminar"):
                return end(word, more, m)
            why = "steps used up" if n["steps"] >= self.STEPS else "clock" if clock() else None
            if why is None:
                try:
                    new, c, why, note = self.step(x, b, n, clock)
                except TimeUp:
                    why = "clock"
            if why:
                n["why"] = why
                return end(*self.word(m, n), m)
            now = self.read(new, c)
            note["moved"] = float(max(abs(now[k] / m[k] - 1) for k in ("bulk_", "energy", "share")))
            x, b, m = new, c, now
            n.update(steps=n["steps"] + 1, last=note, weak=(n["weak"] + [b["weakest"]])[-4:])
            self.tell("step %2d  balance %.2e -> %.2e  length %.3f  directions %2d, left %.0e, moved %.0e  own size %.1e in block (%d, %d)  rate %.1e budget %.1e%% own momentum %.1e  weakest motion %.0e  most cut %d" % (
                n["steps"], note["before"], note["after"], note["length"], note["directions"], note["left"], note["moved"], m["own_size"], *m["own_at"], m["rate"], 100 * m["budget"], m["own_momentum"], m["weakest"].min(), m["cut"]))
            if keep:
                keep(dict(U=x[0], A=x[1], n=dict(n)))

    def step(self, x, b, n, clock=lambda: False):
        """one Newton step.  Returns the new state, its balance, why it couldn't be made (None: it was), and notes"""
        self.us = 1 / np.linalg.norm(x[0])
        F = b["dU"], b["own"]
        f = self.norm(F)
        inv = np.zeros_like(x[1])
        inv[:, 1:] = np.linalg.inv(x[1][:, 1:])
        guide = self.prepare(x, b)
        q, z, H = [tuple(-a / f for a in F)], [], np.zeros((self.MOST + 1, self.MOST))
        for k in range(self.MOST):
            if clock():
                raise TimeUp
            z.append(guide(q[-1]))
            try:
                v = self.slope(x, b, inv, z[-1])
            except X.Uncertified:                                        # a kink so near that the difference can't be taken
                n["uncertified"] += 1
                return None, None, "uncertified caps", {}
            for _ in range(2):
                for i, qi in enumerate(q):
                    g = self.dot(qi, v)
                    H[i, k] += g
                    v = tuple(p - g * y for p, y in zip(v, qi))
            H[k + 1, k] = self.norm(v)
            rhs = np.zeros(k + 2)
            rhs[0] = f
            y = np.linalg.lstsq(H[:k + 2, :k + 1], rhs, rcond=1e-14)[0]
            left = float(np.linalg.norm(H[:k + 2, :k + 1] @ y - rhs) / f)
            if left < self.LINEAR:
                break
            q.append(tuple(p / H[k + 1, k] for p in v))
        n["directions"] += k + 1
        if not left < self.LINEAR:
            return None, None, "linear solve", {}
        d = tuple(sum(c * p[i] for c, p in zip(y, z)) for i in (0, 1))
        far = np.abs(np.linalg.eigvalsh(self.turn(x[1], d[1]))).max()
        first, caps = min(1.0, self.REACH / max(far, 1e-300)), 0
        for h in range(self.HALVE + 1):
            if clock():
                raise TimeUp
            t = first * 0.5 ** h
            trial = self.move(x, d, t)
            try:
                c = self.balance(*trial, keep=True)
            except X.Uncertified:                                        # no fallback to a looser cap: this trial is given up, and counted
                n["uncertified"], caps = n["uncertified"] + 1, caps + 1
                continue
            except np.linalg.LinAlgError:
                continue
            g = self.norm((c["dU"], c["own"]))
            if g < f:
                return trial, c, None, dict(before=f, after=g, length=t, left=left, directions=k + 1)
        return None, None, "uncertified caps" if caps == self.HALVE + 1 else "step", {}

    def slope(self, x, b, inv, z, eps=None):
        """the derivative of the balance along z: one-sided difference of the whole balance, memory and cap anew"""
        e = (eps or self.EPS) / max(self.norm(z), 1e-300)
        c = self.balance(*self.move(x, z, e))
        return (c["dU"] - b["dU"]) / e, inv @ (c["dR"] - b["dR"]) @ herm(inv) / e

    def prepare(self, x, b):
        ch, h = self.ch, b["hold"]
        jobs = [(x[1][k], h["L"][k], h["w"], [f[k] for f in h["F"]], [s[k] for s in h["S"]], [e[k] for e in h["E"]], [m[k] for m in h["M"]]) for k in self.waves]
        got = list((self.pool.map if self.pool else map)(own_inverse, jobs))
        frames = [herm(np.linalg.svd(x[1][k])[2]) for k in self.waves]           # A = u diag(a) vh: own = v (in the frame) vh
        du, uv = ch.dphi @ x[0], ch.stress(x[1] @ herm(x[1]))
        uv = np.r_[uv, -uv[::-1]]
        nt = np.clip(-uv * du / (du ** 2 + 1e-3 * (du ** 2).max() + 1e-300), 0, None)[:ch.nh]
        nt = np.maximum.accumulate(nt)
        A = np.diag(ch.nu * ch.mu) + (ch.dphi.T * (ch.w * np.r_[nt, nt[::-1]])) @ ch.dphi

        def guide(r):
            out = np.zeros_like(x[1])
            for k, (u, Ji), v in zip(self.waves, got, frames):
                c = np.einsum("ab,qab->q", herm(v) @ r[1][k] @ v, self.basis.conj()).real
                out[k] = -v @ np.einsum("q,qab->ab", Ji @ c, self.basis) @ herm(v)
            dR = x[1] @ out @ herm(x[1])
            return np.linalg.solve(A, ch.push(dR) - ch.push(0 * dR) + r[0]), out
        return guide
