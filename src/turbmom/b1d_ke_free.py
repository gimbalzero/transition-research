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
