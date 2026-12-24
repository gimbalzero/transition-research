"""Launder-Sharma on the free-shear similarity flows of the 1-D benchmark (reports/turbmom_ops/b1d/baseline_ke.md
section 5).  Without walls f_mu = f_2 = 1 and D = E = 0: the standard k-epsilon with Launder-Sharma's constants.

The frozen free-shear solver turbmom.b1d_free (it lives on its own branch: import this module from a checkout that has
it) is reused unchanged.  Importing this module makes its `Layer(flow, "ke", ...)` build the subclass below and its
`FreeRun` give "ke" its ambient values; every other model gets the frozen behaviour.  Grid, momentum, continuity, Newton
iteration, ambient sequence, domain rule and grid refinement are the frozen ones.  eps is held in the slot the frozen
code calls "w", so that its positivity, damping and acceptance rules apply to it.
"""
from __future__ import annotations

import numpy as np

from . import b1d_free
MODEL = "ke"
# as turbmom.b1d_ke (not imported: the free solver's branch carries an older b1d, which that module does not fit)
CMU, C1, C2, SK, SE = 0.09, 1.44, 1.92, 1.0, 1.3
RES_LIMIT, RES_FLOOR = 1e-4, 1e-6       # the residual condition of the wall code (baseline_ke.md section 10)
POSITIVE = 1e-300       # the guard below which residual() and eddy() would act on k or eps
RESIDUALS = []          # (intervals, scaled residual, non-positive nodes) of every full solve past the frozen tests
_Layer, _Run = b1d_free.Layer, b1d_free.FreeRun


class KELayer(_Layer):
    def __init__(self, flow, model, half_width, n):
        super().__init__(flow, "kw", half_width, n)          # names f, (F), k, w
        self.model = model

    def eddy(self, U, df):
        if self.frozen is not None:
            return np.full(self.n, self.frozen)
        return CMU * U["k"] ** 2 / np.maximum(U["w"], 1e-300)

    def decay(self, U, g):
        """(ck, ce, a): the similarity convection terms of k and eps moved to the right, and the advection speed."""
        x, m, p, f = self.x, self.m, self.p, U["f"]
        if self.kind == "jet":
            a = p * np.where(x != 0, U["F"] / (np.where(x != 0, x, 1.0) ** m), 0.0)
            return 2 * p * f, (3 * p + 1) * f, a
        if self.kind == "wake":
            S = g["S"]
            return S * 2 * (m + 1) + 0 * x, S * (3 * m + 4) + 0 * x, S * x
        return 0 * x, f, U["F"].copy()

    def residual(self, U, g, edge):
        names = self.names
        self.names = [v for v in names if v in ("f", "F")]
        try:
            mean = super().residual(U, g, edge)            # momentum and continuity, with this class's eddy()
        finally:
            self.names = names
        k, e = U["k"], np.maximum(U["w"], 1e-300)
        kk = np.maximum(k, 1e-300)
        df = self.central(U["f"])
        nut = self.eddy(U, df)
        ck, ce, a = self.decay(U, g)
        P = nut * df**2
        rk = self.diffusion(nut / SK, k) + P - e + ck * k + a * self.upwind(k, a)
        re = self.diffusion(nut / SE, e) + (C1 * P - C2 * e) * e / kk + ce * e + a * self.upwind(e, a)
        for name, r, value in (("k", rk, edge.k), ("w", re, edge.omega)):
            r[-1] = value - U[name][-1]
            if self.kind == "mixing":
                r[0] = value - U[name][0]
        return np.column_stack([mean, rk, re])

    # ---- the residual condition of its own: no Jacobian, no step size -------------------------------------------
    def _faces(self, gam, f):
        """sizes of the two face fluxes a diffusion term is the difference of, per node."""
        x, h, m = self.x, self.h, self.m
        xf = 0.5 * (x[1:] + x[:-1])
        flux = np.abs((np.abs(xf) if m else 1.0) * 0.5 * (gam[1:] + gam[:-1]) * np.diff(f) / h)
        out = np.zeros_like(f)
        out[1:-1] = (flux[1:] + flux[:-1]) / h / (np.abs(x[1:-1]) ** m if m else 1.0)
        if self.kind != "mixing":
            out[0] = (m + 1) * 0.5 * (gam[0] + gam[1]) * 2 * abs(f[1] - f[0]) / h**2
        return out

    def _momentum_sizes(self, U, g, nut, a):
        x, h, m, f = self.x, self.h, self.m, U["f"]
        if self.kind == "mixing":
            return self._faces(nut, f) + np.abs(a * self.upwind(f, a))
        xf = 0.5 * (x[1:] + x[:-1])                       # the balance of Layer.balance, term by term
        ff = np.r_[1.5 * f[1:-1] - 0.5 * f[2:], 0.5 * (f[-1] + f[-2])]
        if self.kind == "jet":
            x0, df, F = x[:-1], np.diff(f), U["F"]
            half = (f[:-1] * (x0 * h / 2 + h * h / 8) + df / h * (x0 * h * h / 8 + h**3 / 24)) if m else \
                f[:-1] * h / 2 + df * h / 8
            A = self.p * (F[:-1] + half)
        else:
            A = g["S"] * xf ** (m + 1)
        size = np.abs((xf**m) * 0.5 * (nut[1:] + nut[:-1]) * np.diff(f) / h) + np.abs(A * ff)
        volume = x[:-1] ** m * h
        volume[0] = (h / 2) ** (m + 1) / (m + 1)
        return np.r_[1.0, (np.r_[0.0, size[:-1]] + size) / volume]        # row 0: the normalisation

    def term_residual(self, U, g, edge):
        """the largest |residual| / (sum of the sizes of its own terms), node by node, over every equation; a floor of
        RES_FLOOR times the equation's largest scale covers places where every term vanishes; a boundary row is
        measured against the largest value of its field; the wake's constraint as it stands."""
        R = self.residual(U, g, edge)
        sizes = self.term_sizes(U, g)
        worst = 0.0
        for i, name in enumerate(self.names):
            s = sizes[name] + RES_FLOOR * np.max(sizes[name])
            for end in self.boundary_rows(name):
                s[end] = np.max(np.abs(U[name])) + 1e-30
            worst = max(worst, float(np.max(np.abs(R[:, i]) / np.where(s > 0, s, 1.0))))
        if self.gnames:
            worst = max(worst, abs(self.constraint(U, g)[0]))
        return worst if np.isfinite(worst) else np.inf

    def boundary_rows(self, name):
        mix = self.kind == "mixing"
        if name == "F" or (name == "f" and not mix):          # jets and wakes: row 0 normalises f, the rest balance
            return []
        return [-1, 0] if mix else [-1]

    def term_sizes(self, U, g):
        """per equation and node the sum of the sizes of its terms (a diffusion term: its two face fluxes)."""
        f, k, e = U["f"], U["k"], np.maximum(U["w"], 1e-300)
        df = self.central(f)
        nut = self.eddy(U, df)
        ck, ce, a = self.decay(U, g)
        P, kk = nut * df**2, np.maximum(k, 1e-300)
        mix = self.kind == "mixing"
        sizes = {"f": self._momentum_sizes(U, g, nut, U["F"] if mix else a),
                 "k": self._faces(nut / SK, k) + P + e + np.abs(ck * k) + np.abs(a * self.upwind(k, a)),
                 "w": self._faces(nut / SE, e) + (C1 * P + C2 * e) * e / kk + np.abs(ce * e)
                      + np.abs(a * self.upwind(e, a))}
        if "F" in self.names:
            x, h, m, F, j = self.x, self.h, self.m, U["F"], self.mid
            y = (np.abs(x) ** m if m else 1.0) * f
            cell = np.abs(0.5 * (y[1:] + y[:-1]) * h)
            if m:
                cell = np.abs(h * (f[:-1] * (2 * x[:-1] + x[1:]) + f[1:] * (x[:-1] + 2 * x[1:])) / 6)
            step = np.abs(F[1:]) + np.abs(F[:-1]) + cell
            size = np.zeros(self.n)
            size[j] = np.max(np.abs(F))
            size[j + 1:] = step[j:]
            size[:j] = step[:j]
            sizes["F"] = size
        return sizes

    def non_positive(self, U):
        """interior nodes where k or eps is not above the guard (SPEC section 11, 2026-12-23: valid states only)."""
        bad = ~(U["k"] > POSITIVE) | ~(U["w"] > POSITIVE)
        for end in self.boundary_rows("k"):
            bad[end] = False
        return int(np.sum(bad))

    def newton(self, U, g, edge, tol=1e-8, maxit=1500, cfl=1.0, freeze=(), source=None, damp=False, check_only=False):
        ok, it = super().newton(U, g, edge, tol=tol, maxit=maxit, cfl=cfl, freeze=freeze, source=source, damp=damp,
                                check_only=check_only)
        if ok and not freeze and source is None:
            value = self.term_residual(U, g, edge)
            count = self.non_positive(U)
            RESIDUALS.append((self.n - 1, value, count))
            ok = value <= RES_LIMIT and count == 0
        return ok, it

    def start(self, mult):
        model, self.model = self.model, "kw"
        try:
            U, g, edge = super().start(mult)               # k and omega = k / nu_t as SPEC section 4
        finally:
            self.model = model
        U["w"] = CMU * U["k"] * U["w"]                     # eps = Cmu k omega = Cmu k^2 / nu_t
        return U, g, b1d_free.Edge(omega=CMU * edge.k * edge.omega, k=edge.k, nt=edge.nt)

    def march(self, U, g, edge, steps=6000, stop=1e-3, relax=1.0, dtmax=100.0):
        """the frozen march (momentum with nu_t held, then the turbulence variables, implicit Euler) written for k and
        eps.  A path only."""
        x, n = self.x, self.n
        jet, wake, mix = self.kind == "jet", self.kind == "wake", self.kind == "mixing"
        floor = dict(k=edge.k, w=edge.omega)
        ends = [n - 1] + ([0] if mix else [])
        for name in ("k", "w"):
            U[name] = U[name].copy()
            U[name][ends] = floor[name]
        dt = 0.05
        for it in range(steps):
            old = {k: v.copy() for k, v in U.items()}, dict(g)
            self.frozen = self.eddy(U, self.central(U["f"]))
            self.newton(U, g, edge, tol=1e-9, maxit=3 if wake else 1, cfl=0.2 if mix and it < 20 else 1e12,
                        freeze=("k", "w"))
            self.frozen = None
            f = U["f"]
            df = self.central(f)
            mass = np.ones(n) if wake else np.maximum(f, 0) + 0.01
            ck, ce, a = self.decay(U, g)
            k, e = U["k"], np.maximum(U["w"], 1e-300)
            kk = np.maximum(k, 1e-300)
            nut = self.eddy(U, df)
            P = nut * df**2
            new = dict(
                k=self._march(nut / SK, a, e / kk + mass / dt + np.maximum(-ck, 0),
                              P + np.maximum(ck, 0) * k + mass / dt * k, [(i, edge.k) for i in ends]),
                w=self._march(nut / SE, a, C2 * e / kk + mass / dt + np.maximum(-ce, 0),
                              C1 * P * e / kk + np.maximum(ce, 0) * e + mass / dt * e, [(i, edge.omega) for i in ends]))
            change = 0.0
            for name, v in new.items():
                if not np.all(np.isfinite(v)):
                    change = np.inf
                    break
                size = np.maximum(U[name], floor[name]) + 1e-3 * np.max(U[name])
                change = max(change, float(np.max(np.abs(v - U[name]) / size)))
            if not (change <= 0.5 and np.all(np.isfinite(U["f"]))):
                for name, v in old[0].items():
                    U[name] = v
                g.update(old[1])
                dt *= 0.5
                if dt < 1e-14:
                    return False
                continue
            for name, v in new.items():
                U[name] = np.maximum(U[name] + relax * (v - U[name]), 0.5 * floor[name])
            if change < stop * min(dt, 1.0) and dt >= min(1.0, dtmax):
                return True
            dt = min(dt * 1.2, dtmax)
        return False


class KEFreeRun(_Run):
    def edge_values(self, layer, U, j):
        edge = super().edge_values(layer, U, j)
        if self.model != MODEL:
            return edge
        return b1d_free.Edge(omega=CMU * edge.k * edge.omega, k=edge.k, nt=edge.nt)


def _layer(flow, model, half_width, n):
    return (KELayer if model == MODEL else _Layer)(flow, model, half_width, n)


b1d_free.Layer = _layer
b1d_free.FreeRun = KEFreeRun
