"""Following a steady state of a pair closure on the bench's channel while its stirring is changed (reports/turbmom_ops/push/fast-sum/follow/plan.md).  Research code, screen-grade.

State: mean flow U, averages R, strength q of a given stirring Q1 >= 0.   0 = L[U] R + h.c. + X(R; memory) + q Q1,   0 = drive + stress(R) - nu mu U.
One round: the memory G is computed from (U, R) and held; then U, R and q change together, gain and loss, mean flow and stress in one linear solve.
Either q is given, or the energy of the swirls is given and q is solved for: then a smallest q (a turning back) is an ordinary point of the path.
No hold, no mixing, no pseudo time: a state with negative averages stays as it is and is reported."""
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from .v2_bench import exchange, herm, solve_waves

sym = lambda A: A + herm(A)


class Step:
    """one step of length ds along a branch from (R0, q0) in the direction (tR, tq).  Length: change of R over the size of R0, and change of q over
    the supply at R0, squares added.  Neither q nor the energy is prescribed, so both may turn"""
    def __init__(self, R0, q0, tR, tq, ds, N, S):
        self.R0, self.q0, self.tR, self.tq, self.ds, self.N, self.S = R0, q0, tR, tq, ds, N, S

    def part(self, f, dR, dq):
        return f.dot(self.tR, dR) / self.N ** 2 + self.tq * dq / self.S ** 2

    def gone(self, f, R, q):
        return self.part(f, R - self.R0, q - self.q0)


class Follow:
    def __init__(self, ch, memory, ages, weights, Q1, drift=None, Q0=None, fail=None, hidden=None, sway=None, joint=False, fine=None):
        """memory(ch, U, R, ages, info) -> G; drift(tau, U) -> age x mean speed on the half heights for a net spaced by ratio, or None"""
        self.ch, self.memory, self.s, self.w, self.Q1, self.drift = ch, memory, ages, weights, Q1, drift
        self.L0 = ch.linear(0 * ch.mu)
        self.sums = 0
        self.Q0 = 0 if Q0 is None else Q0                                    # a second, constant stirring: only for tests made up by hand
        self.hidden = hidden or (lambda e: (0.0, 0.0))                       # tests: a stirring c(E) Q1 that hangs on the swirls' own energy; returns c and dc/dE
        self.joint, self.fine = joint, fine                                  # joint: averages and stirring in one linear solve; fine: "two" for the two-sided difference of the gain, or a number for the one-sided step (None: 1e-3)
        self.sway = sway                                                     # largest change of the mean flow in one round, over its largest value; more is a failed solve
        self.fail = fail                                                     # tests: called at every round, may raise
        self.size = np.sqrt(ch.mult[None, :, None, None])

    def dot(self, a, b):
        return float((np.conj(a * self.size) * (b * self.size)).sum().real)

    def partners(self, X, G, U):
        self.sums += 1
        call = lambda q: self.ch.partners(q[0] @ X, q[0]) if self.drift is None else self.ch.partners(q[0] @ X, q[0], self.drift(q[1], U))
        with ThreadPoolExecutor(self.ch.threads) as ex:
            out = list(ex.map(call, zip(G, self.s)))
        return np.array([a for a, _ in out]), np.array([b for _, b in out])

    def look(self, U, R, q):
        """everything that belongs to a state: memory, F, S and what is left of both balances"""
        ch, info = self.ch, {}
        G = self.memory(ch, U, R, self.s, info)
        F, S = self.partners(R, G, U)
        ev = dict(G=G, F=F, S=S, w=self.w, info=info)
        L = ch.linear(U)
        res = sym(L @ R) + exchange(ev, R) + (q + self.hidden(ch.total(R))[0]) * self.Q1 + self.Q0
        res[:, 0] = 0
        return ev, L, res, ch.push(R) - ch.nu * ch.mu * U

    def round(self, U, R, q, energy=None, tol=0.01, most=30, seen=None, along=None):
        """one round from (U, R, q); energy: prescribed swirl energy (q is then solved for); along: a Step (q, energy and state are all solved for).  seen: look(U, R, q) if already there"""
        ch, dot = self.ch, self.dot
        ev, L, res, rm = seen or self.look(U, R, q)
        base = ch.push(0 * R)
        e0, slope = np.sqrt(ch.total(R @ R)), self.hidden(ch.total(R))[1]

        def flow(d):                                                         # change of the mean flow that a change d of the averages brings
            return (ch.push(d) - base) / (ch.nu * ch.mu)

        def linear(d):
            e = (self.fine if isinstance(self.fine, float) else 1e-3) * e0 / max(np.sqrt(ch.total(d @ d)), 1e-300)
            F1, S1 = self.partners(R + e * d, ev["G"], U)
            if self.fine == "two":                                               # F is quadratic and S linear in the averages: this is exact
                F2, _ = self.partners(R - e * d, ev["G"], U)
                F1 = ev["F"] + (F1 - F2) / 2
            out = L @ d + (ch.linear(flow(d)) - self.L0) @ R
            for wj, G, F, S, Fp, Sp in zip(self.w, ev["G"], ev["F"], ev["S"], F1, S1):
                out = out + wj * ((Fp - F) / e + (S if self.fine == "two" else Sp) @ d + (Sp - S) @ R / e) @ herm(G)
            out = sym(out) + slope * ch.total(d) * self.Q1
            out[:, 0] = 0
            return out
        guide = lambda b: solve_waves(L, dict(ev, F=0 * ev["F"]), np.zeros_like(R), 1e12, b, tol=1e-3, threads=ch.threads)[0]

        def solve(b):
            """d with linear(d) = -b"""
            beta = np.sqrt(dot(b, b))
            V, Z, H = [-b / beta], [], np.zeros((most + 1, most))
            for m in range(most):
                Z.append(guide(-V[-1]))
                v = linear(Z[-1])
                for i, a in enumerate(V):
                    H[i, m] = dot(a, v)
                    v = v - H[i, m] * a
                H[m + 1, m] = np.sqrt(dot(v, v))
                V.append(v / (H[m + 1, m] + 1e-300))
                g = np.zeros(m + 2)
                g[0] = beta
                y = np.linalg.lstsq(H[: m + 2, : m + 1], g, rcond=None)[0]
                left = np.linalg.norm(H[: m + 2, : m + 1] @ y - g) / beta
                if left < tol:
                    break
            d = sum(a * z for a, z in zip(y, Z))
            return (d + herm(d)) / 2, m + 1, left
        self.last = linear                                                   # for checks

        def together(b, row, own, gap):
            """d and dq with linear(d) + dq Q1 = -b and row(d) + own dq = gap, in one solve.  The line of the length is scaled to the size of the others"""
            zq = guide(self.Q1)                                                  # what the guide says the stirring does, up to its sign: linear(zq) = -Q1, nearly
            cz = row(zq)
            k = np.sqrt(dot(self.Q1, self.Q1)) / (abs(own) + abs(cz))
            den = own + cz
            den = np.copysign(max(abs(den), 0.1 * (abs(own) + abs(cz))), den)

            def first(r, rho):
                a = guide(-r)
                t = (rho / k - row(a)) / den
                return a + t * zq, t
            inner = lambda x, y: dot(x[0], y[0]) + x[1] * y[1]
            beta = self.beta = np.sqrt(dot(b, b) + (k * gap) ** 2)
            V, Z, H = [(-b / beta, k * gap / beta)], [], np.zeros((most + 1, most))
            for m in range(most):
                Z.append(first(*V[-1]))
                d, t = Z[-1]
                v = linear(d) + t * self.Q1, k * (row(d) + own * t)
                for i, a in enumerate(V):
                    H[i, m] = inner(a, v)
                    v = v[0] - H[i, m] * a[0], v[1] - H[i, m] * a[1]
                H[m + 1, m] = np.sqrt(inner(v, v))
                V.append((v[0] / (H[m + 1, m] + 1e-300), v[1] / (H[m + 1, m] + 1e-300)))
                g = np.zeros(m + 2)
                g[0] = beta
                y = np.linalg.lstsq(H[: m + 2, : m + 1], g, rcond=None)[0]
                left = np.linalg.norm(H[: m + 2, : m + 1] @ y - g) / beta
                if left < tol:
                    break
            d = sum(a * z[0] for a, z in zip(y, Z))
            return (d + herm(d)) / 2, float(sum(a * z[1] for a, z in zip(y, Z))), m + 1, left
        U0 = rm / (ch.nu * ch.mu)                                            # the mean flow's own miss goes in at once
        res = res + sym((ch.linear(U0) - self.L0) @ R)
        if self.joint and (energy is not None or along is not None):
            if energy is not None:
                a, dq, n, l1 = together(res, ch.total, 0.0, energy - ch.total(R))
            else:
                a, dq, n, l1 = together(res, lambda d: along.part(self, d, 0.0), along.part(self, 0 * R, 1.0), along.ds - along.gone(self, R, q))
            return U + U0 + flow(a), R + a, q + dq, dict(inner=n, left=l1)
        a, n, l1 = solve(res)
        dq = 0.0
        if energy is not None:
            b, n2, l2 = solve(self.Q1)
            dq = (energy - ch.total(R) - ch.total(a)) / ch.total(b)
            a, n, l1 = a + dq * b, n + n2, max(l1, l2)
        elif along is not None:
            b, n2, l2 = solve(self.Q1)
            dq = (along.ds - along.gone(self, R, q) - along.part(self, a, 0.0)) / along.part(self, b, 1.0)
            a, n, l1 = a + dq * b, n + n2, max(l1, l2)
        return U + U0 + flow(a), R + a, q + dq, dict(inner=n, left=l1)

    def measure(self, U, R, q, seen):
        """residuals over what is supplied, from the state itself; lowest average; no profile, friction or bulk number"""
        ch, (ev, L, res, rm) = self.ch, seen
        rate = lambda A: float((ch.mult * np.abs(np.linalg.eigvalsh(A)).sum((0, -1))).sum() / 2)
        uv, w, du = ch.stress(R), ch.w[: ch.nh], (ch.dphi @ U)[: ch.nh]
        make, stir = float(-2 * (w * uv * du).sum()), float(q * ch.total(self.Q1))
        e = np.linalg.eigvalsh(R[:, 1:])
        top = np.maximum(e[..., -1], 1e-300)
        t = ch.mult[1:] * np.einsum("swaa->w", R[:, 1:]).real
        big = t > 1e-4 * t.sum()                                              # plan.md: a wave's own line counts where the wave holds over 1e-4 of the energy
        return dict(rate=rate(res) / max(abs(make) + abs(stir), 1e-300), mean=float(np.abs(rm).max() / np.abs(ch.push(0 * R)).max()), energy=float(ch.total(R)), q=float(q), share=float(np.abs(uv).max()),
                    stirred=stir / max(abs(make) + abs(stir), 1e-300), lowest=float(min((e[..., 0] / top)[:, big].min(), 0)) if big.any() else 0.0, lowest_all=float(min(e.min() / e.max(), 0)), uncertified=ev["info"].get("uncertified", 0),
                    maps=ev["info"].get("maps", 0), cuts=max(ev["info"].get("cuts", [0]), default=0))

    def settle(self, U, R, q, energy=None, line=1e-3, most=30, tell=None, along=None):
        """rounds until both residuals are below `line`; returns the state, its measure, and whether it got there.
        Any exception, a number that isn't finite, or a linear solve that leaves more than 0.1 is a failed solve: (.., False), with the reason"""
        m = dict(rate=float("nan"), mean=float("nan"), energy=float("nan"), n=0, why="")
        try:
            for n in range(most):
                if self.fail:
                    self.fail()
                seen = self.look(U, R, q)
                m = dict(self.measure(U, R, q, seen), n=n, why="")
                if tell:
                    tell(m)
                if not np.isfinite([m["rate"], m["mean"], m["energy"], q]).all() or m["energy"] > 1e4 or m["energy"] < 0:
                    return U, R, q, dict(m, why="numbers out of bounds"), False
                if m["rate"] < line and m["mean"] < line and (energy is None or abs(m["energy"] / energy - 1) < line) and (along is None or abs(along.gone(self, R, q) / along.ds - 1) < 1e-2):
                    return U, R, q, m, True
                U1 = U
                U, R, q, got = self.round(U, R, q, energy, seen=seen, along=along)
                if self.sway and np.abs(self.ch.phi @ (U - U1)).max() > self.sway * np.abs(self.ch.phi @ U1).max():
                    return U, R, q, dict(m, why="mean flow moved too far in one round"), False
                if not np.isfinite(got["left"]) or got["left"] > 0.1:
                    return U, R, q, dict(m, why="linear solve left %.2f" % got["left"]), False
        except (KeyboardInterrupt, SystemExit):
            raise
        except Exception as x:                                               # the kind of error only: its text isn't printed
            return U, R, q, dict(m, why=type(x).__name__), False
        return U, R, q, dict(m, why="rounds used up"), False
