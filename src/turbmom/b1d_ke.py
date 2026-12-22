"""Launder-Sharma (1974) low-Reynolds-number k-epsilon on the wall-bounded flows of the 1-D benchmark.

Statement of the model and its sources: reports/turbmom_ops/b1d/baseline_ke.md.  A comparison model, not one of SPEC
section 7's three reference models.

The frozen solver turbmom.b1d is reused unchanged: importing this module makes `b1d.Problem(su, "ke", n)` build the
subclass below (every other model name gets the frozen class), so b1d.solve, b1d.CaseRun and b1d.records serve "ke".
Grid, metric, momentum, energy, iteration, time march and the SPEC procedure are the frozen ones.

Two changes of path for this model (the answer is the same discrete equations' solution): the Jacobian is by central
differences, and the sink flow is marched with all unknowns coupled (KEProblem.march).

Unknowns: k, and eps (the source's effective dissipation, zero at a wall) under the name "p", which the frozen iteration
measures against its local value and keeps positive.  Every solve ends in the frozen Newton or march on the model's discrete equations.
"""
from __future__ import annotations

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu

from . import b1d

CMU, C1, C2, SK, SE = 0.09, 1.44, 1.92, 1.0, 1.3
MODEL = "ke"
_Frozen = b1d.Problem
# Sink flow only, numerical: k decays towards this (units of U_e^2) instead of zero, as omega does towards
# b1d.SINK_OMEGA_FLOOR; without it k and eps both run to zero in the free stream and no relative change settles
SINK_K_FLOOR = 1e-12
NO_ROUGH = "Launder-Sharma has no rough-wall condition: cannot run"


def f_mu(Re_t):
    return np.exp(-3.4 / (1 + Re_t / 50.0) ** 2)


def f_2(Re_t):
    return 1 - 0.3 * np.exp(-np.minimum(Re_t, 1e3) ** 2)


class KEProblem(_Frozen):
    """e_form: "normal" (the model, baseline_ke.md section 3) or "tensor" (all second derivatives; side option only)."""
    e_form = "normal"

    def __init__(self, su: b1d.Setup, model: str, n: int):
        if su.ks:
            raise NotImplementedError(NO_ROUGH)
        super().__init__(su, "kw", n)          # names "k" and "p"
        self.model = model

    def second(self, f):
        """f'' at the nodes.  At a symmetry end f is even (ghost node); at any other end the value is not used (the
        turbulence rows there are boundary conditions), except the Couette centre, where f - f_c is odd: 0."""
        out = np.zeros_like(f)
        h1, h2 = self.dx[:-1], self.dx[1:]
        out[1:-1] = 2 * ((f[2:] - f[1:-1]) / h2 - (f[1:-1] - f[:-2]) / h1) / (h1 + h2)
        if self.su.bc[0] == "sym":
            out[0] = 2 * (f[1] - f[0]) / self.dx[0] ** 2
        if self.su.bc[1] == "sym":
            out[-1] = 2 * (f[-2] - f[-1]) / self.dx[-1] ** 2
        return out

    def wall_term_square(self, F):
        """the square of the second derivative in E."""
        su, x = self.su, self.x
        total = np.zeros(self.n)
        if "u" in su.mom:
            d2 = self.second(F["u"])
            total += d2**2
            if su.m and self.e_form == "tensor":
                du = self.grad(F["u"], self.symflag(("sym",)))
                total += np.where(x > 0, du / np.where(x > 0, x, 1.0), d2) ** 2
        if "w" in su.mom:
            w = F["w"]
            d2 = self.second(w)
            if x[0] == 0:
                d2[0] = 0.0                                    # w is odd about the axis
            total += d2**2
            if self.e_form == "tensor":
                om = w / np.where(x > 0, x, 1.0)
                if x[0] == 0:
                    om[0] = om[1]
                total += 3 * self.grad(om, self.symflag(("sym",))) ** 2
        return total

    def jacobian(self, F, g, R0, vars_, central=False):
        """the frozen b1d.Problem.jacobian with two differences, both needed for this model: (1) always central, because
        E goes as u''^2 in an ill-conditioned system and one-sided quotients send Newton away from a solution; (2) the
        steps of k and eps in the sink flow are relative to the node's own value, because both run down by many decades
        in its free stream, where a step scaled with the field's maximum exceeds the value itself (elsewhere the frozen
        steps: a purely relative one is lost in round-off in the low-shear core of a Couette-Poiseuille flow)."""
        n, nv = self.n, self.nv
        rows, cols, vals = [], [], []
        idx = np.arange(n)
        for v in vars_:
            name = self.names[v]
            f = F[name]
            typ = max(np.max(np.abs(f)), 1.0 if name in ("u", "w", "th") else 1e-12)
            if name in ("k", "p") and self.su.sink:
                h = 1e-6 * np.abs(f)
                h = np.where(h > 0, h, 1e-9 * typ)            # a wall value
            elif name == "p":
                h = 1e-7 * (np.abs(f) + 1e-6 * typ + 1e-30)
            else:
                h = 1e-7 * (np.abs(f) + 1e-3 * typ + 1e-30)
            if name in ("k", "p") and self.su.V:
                # transpired flows only: never a step beyond the node's own value: next to a blown wall k is smaller than the step above, the
                # quotient then straddles k = 0 in eps^2 / k, Newton and the march cannot move that node, and the
                # small change passes for convergence.  Elsewhere k stays far above the step, and capping it loses the
                # quotient in round-off (the smooth channel no longer finished)
                h = np.where(np.abs(f) > 0, np.minimum(h, 1e-4 * np.abs(f)), h)
            for c in range(5):
                sel = idx[c::5]
                f1, f2 = f.copy(), f.copy()
                f1[sel] += h[sel]
                f2[sel] -= h[sel]
                hh = f1 - f2
                F1, F2 = dict(F), dict(F)
                F1[name], F2[name] = f1, f2
                dR = self.residual(F1, g) - self.residual(F2, g)
                for off in (-2, -1, 0, 1, 2):
                    i = sel + off
                    ok = (i >= 0) & (i < n)
                    i, j = i[ok], sel[ok]
                    for w in vars_:
                        rows.append(i * nv + w)
                        cols.append(j * nv + v)
                        vals.append(dR[i, w] / hh[j])
        N = n * nv
        cons = self.constraints(F, g)
        for q, gn in enumerate(self.gnames):
            g1, g2 = dict(g), dict(g)
            hg = 1e-7 * (abs(g[gn]) + 1e-6)
            g1[gn] += hg
            g2[gn] -= hg
            col = (self.residual(F, g1) - self.residual(F, g2)).ravel() / (2 * hg)
            nz = np.nonzero(col)[0]
            rows.append(nz)
            cols.append(np.full(nz.size, N + q))
            vals.append(col[nz])
        for p, (_, der) in enumerate(cons):
            for name, dv in der.items():
                if name in self.gnames:
                    rows.append(np.array([N + p]))
                    cols.append(np.array([N + self.gnames.index(name)]))
                    vals.append(np.array([dv]))
                else:
                    rows.append(np.full(n, N + p))
                    cols.append(idx * nv + self.names.index(name))
                    vals.append(dv)
        M = N + len(self.gnames)
        J = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(M, M))
        return J, np.array([c for c, _ in cons])

    def newton(self, F, g, *a, **kw):
        """the frozen iteration.  SuperLU's "failed to factorize" (a non-finite matrix from a runaway state) is a failed
        solve, like the singular matrix the frozen code already catches."""
        try:
            return super().newton(F, g, *a, **kw)
        except RuntimeError as exc:
            if "failed to factorize" not in str(exc):
                raise
            return False, 0

    def march(self, F, g, maxit=3000, tol=None):
        """the frozen march, except for the transpired flow (same reason, seen off-row) and the sink flow, where it does not reach a solution of this model (it splits
        momentum from turbulence and leaves the positive sources out of the implicit operator, and k and eps spike in
        the free stream).  There: implicit Euler on all unknowns together with the full Jacobian and a real time
        derivative; a step that changes an unknown by more than half is halved.  A path only."""
        if not (self.su.sink or self.su.V):
            return super().march(F, g, maxit, tol)
        n, nv = self.n, self.nv
        N = n * nv
        T = self.su.L / max(max(self.su.utau), 1e-12)
        dt = 1e-2 * T
        for _ in range(maxit):
            R = self.residual(F, g)
            J, cons = self.jacobian(F, g, R, list(range(nv)))
            mass = np.zeros(N + len(self.gnames))
            mass[:N] = np.where(J.diagonal()[:N] == -1.0, 0.0, 1.0 / dt)   # Dirichlet rows have no time derivative
            try:
                step = splu((sp.diags(mass) - J).tocsc()).solve(np.r_[R.ravel(), cons])
            except RuntimeError as exc:
                if not (b1d.numerical_failure(exc) or "failed to factorize" in str(exc)):
                    raise
                step = np.full(N + len(self.gnames), np.nan)
            d = step[:N].reshape(n, nv)
            new, worst = {}, 0.0
            for j, name in enumerate(self.names):
                f, v = F[name], F[name] + d[:, j]
                if name in ("u", "th"):
                    worst = max(worst, float(np.abs(d[:, j]).max()) / 0.2)
                else:
                    worst = max(worst, float((np.abs(d[:, j]) / (f + 1e-2 * f.max() + 1e-30)).max()))
                    v = np.where(v < 0.2 * f, 0.2 * f, v)
                new[name] = v
            if not (worst <= 0.5 and np.all(np.isfinite(step))):          # also a non-finite step
                dt *= 0.5
                if dt < 1e-12 * T:
                    return False
                continue
            old, gold = dict(F), dict(g)
            F.update(new)
            for q, gn in enumerate(self.gnames):
                g[gn] += step[N + q]
            if tol is None:
                if dt > 100 * T and worst < 1e-3:
                    return True
            elif dt > 100 * T and max(self.local_change(x, F, old) for x in self.names) < tol \
                    and all(abs(g[q] - gold[q]) <= tol * (abs(gold[q]) + 1e-12) for q in self.gnames):
                return True
            if worst < 0.1:
                dt *= 1.5
            elif worst < 0.25:
                dt *= 1.1
            dt = min(dt, 1e4 * T)
        return False

    def eddy(self, F, rho, mu, S, W):
        k = np.maximum(F["k"], 0.0)
        eps = np.maximum(F["p"], 1e-60)
        Re_t = rho * k**2 / (mu * eps)
        mut = rho * CMU * f_mu(Re_t) * k**2 / eps
        for end, i in ((0, 0), (1, -1)):
            # zero at a wall, exactly: k = eps = 0 there, and without this a difference quotient in the wall's k (with
            # eps = 0) puts an enormous mu_t at the wall into the Jacobian
            if self.su.bc[end] in ("wall", "free"):
                mut[i] = 0.0
        return mut, dict(Re_t=Re_t)

    def turbulence(self, R, F, rho, mu, mut):
        su = self.su
        k = np.maximum(F["k"], 0.0)
        kk = np.maximum(k, 1e-200)
        eps = np.maximum(F["p"], 1e-60)
        Re_t = rho * k**2 / (mu * eps)
        sym = self.symflag(("sym", "fixed"))
        S = self.rates(F)[0]
        P = mut * S**2
        D = 2 * mu * self.grad_sq(np.sqrt(k), sym)
        E = 2 * mu * mut / rho * self.wall_term_square(F)
        Rk = self.diffuse(mu + mut / SK, F["k"]) / self.vol + P - rho * eps - D
        Re = (self.diffuse(mu + mut / SE, F["p"]) / self.vol + C1 * P * eps / kk - C2 * f_2(Re_t) * rho * eps**2 / kk
              + E)
        if su.sink:
            Rk = Rk - 2 * F["u"] * (F["k"] - SINK_K_FLOOR)
            # SPEC's numerical floor on omega (b1d.SINK_OMEGA_FLOOR), written for eps = Cmu k omega: k decays as in
            # the k equation and omega towards the floor instead of zero
            Re = Re - 4 * F["u"] * F["p"] + 2 * F["u"] * CMU * F["k"] * b1d.SINK_OMEGA_FLOOR
        if su.V:
            Rk = Rk - self.convect(F["k"]) / self.vol
            Re = Re - self.convect(F["p"]) / self.vol
        R["k"], R["p"] = Rk, Re

    def _boundary(self, R, F, g, rho, mu, mue):
        self.turbulence(R, F, rho, mu, mue - mu)
        super()._boundary(R, F, g, rho, mu, mue)             # momentum and energy; it has no rows for model "ke"
        su = self.su
        for end, i in ((0, 0), (1, -1)):
            kind = su.bc[end]
            if kind in ("wall", "free"):
                R["k"][i] = -F["k"][i]
                R["p"][i] = -F["p"][i]
            elif kind == "far":
                R["k"][i] = su.kinf - F["k"][i]
                R["p"][i] = CMU * su.kinf * su.winf - F["p"][i]

    def start(self, mult):
        """SPEC section 4 step 4, with eps = Cmu k^2 / nu_t where the omega models take omega = k / nu_t."""
        su, x = self.su, self.x
        F, g = super().start(mult)
        d = self.d if not su.sink else x.copy()
        near0 = (x - su.x0) <= (su.x1 - x)
        if su.bc[0] not in ("wall", "free"):
            near0 = np.zeros(self.n, bool)
        if su.bc[1] not in ("wall", "free"):
            near0 = np.ones(self.n, bool)
        ut = np.where(near0, su.utau[0], su.utau[1])
        nut = mult * np.minimum(0.41 * ut * d, 0.09 * ut * su.L)
        d1 = su.nu / (mult * 0.41 * np.maximum(ut, 1e-12))            # where nu_t = nu
        k = ut**2 / 0.3 * np.minimum(1.0, (d / d1) ** 2)
        eps = np.where(nut > 0, CMU * k**2 / np.where(nut > 0, nut, 1.0), 0.0)
        if su.sink:
            out = x >= su.L
            k = np.where(out, su.kinf, k)
            eps = np.where(out, CMU * su.kinf * su.winf, eps)
        F["k"], F["p"] = k, eps
        return F, g


def _problem(su, model, n):
    return (KEProblem if model == MODEL else _Frozen)(su, model, n)


b1d.Problem = _problem

solve, refine, setup, outputs, records, CaseRun = b1d.solve, b1d.refine, b1d.setup, b1d.outputs, b1d.records, b1d.CaseRun
