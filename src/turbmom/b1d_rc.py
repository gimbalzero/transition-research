"""Rotation / curvature side columns of the 1-D benchmark: S-A-RC and SST-RC (SST-VRC) on family F3.

Equations, constants, choices and the reduction to the three flows: reports/turbmom_ops/b1d/baseline_rc.md.
The frozen solver (b1d.py) is used unchanged: `corrected()` swaps its Problem, setup and outputs for the length of a
`with` block, adds (fr1 - 1) times the production to the residual, and restores them.  Not thread-safe.

    with b1d_rc.corrected():
        b1d.records(case, "sa", 1.0, limits)          # or b1d_rows_map.run_case(case, rows, "sst")
"""
from __future__ import annotations

from contextlib import contextmanager

import numpy as np

from . import b1d, b1d_rows_map

CONSTANTS = {"sa": (1.0, 12.0, 1.0), "sst": (1.0, 2.0, 1.0)}      # c_r1, c_r2, c_r3
MODELS = ("sa", "sst")
FLOWS_FULL_WIDTH = ("rotating_channel",)
_Problem, _setup, _outputs, _splu = b1d.Problem, b1d.setup, b1d.outputs, b1d.splu
if not isinstance(_Problem, type):                    # b1d_ke was imported first and put its dispatcher there
    from . import b1d_ke
    _Problem = b1d_ke._Frozen


def invariants(planar, a, s, q, om, Om):
    """(S, w, N) of the three fully developed flows (baseline_rc.md section 4).  planar: a = dU/dy, rotation Om
    spanwise.  Otherwise a = du/dr axial, s = r d(w/r)/dr, q = s + 2 w/r, om = w/r, rotation Om about the axis."""
    if planar:
        Q = 2 * Om - a
        return np.abs(a), np.abs(Q), Om * Q * a**2
    Q = q + 2 * Om
    G = om + Om
    return np.sqrt(a**2 + s**2), np.sqrt(a**2 + Q**2), G * (Q * s**2 + a**2 * (3 * s + Q) / 4)


def factor(model, S, w, N, omega=None):
    """f_r1 (S-A, unlimited; SST, clipped to 0..1.25).  omega: specific dissipation (SST)."""
    c1, c2, c3 = CONSTANTS[model]
    total = S + w
    rr = np.where(total > 0, 2 * S / np.where(total > 0, total, 1.0), 1.0)          # 2 r*/(1 + r*)
    nz = N != 0
    if model == "sa":
        D2 = 0.5 * (S**2 + w**2)
        arg = np.where(nz, N / np.where(nz, D2, 1.0) ** 2, 0.0)
    else:
        with np.errstate(over="ignore"):
            D = np.sqrt(np.maximum(S**2, 0.09 * omega**2))
        use = nz & (w > 0)
        arg = np.where(use, N / np.where(use, w, 1.0) / np.where(use, D, 1.0) / np.where(use, D, 1.0)
                       / np.where(use, D, 1.0), 0.0)
    f = (1 + c1) * rr * (1 - c3 * np.arctan(c2 * arg)) - c1
    return f if model == "sa" else np.clip(f, 0.0, 1.25)


class RCProblem(_Problem):
    def __init__(self, su, model, n):
        if model not in MODELS + ("lam",):
            raise ValueError(f"no rotation/curvature correction is defined here for model {model!r}")
        if su.ks:
            raise ValueError("rotation/curvature columns are for family F3 (smooth walls) only")
        super().__init__(su, model, n)

    def kinematics(self, F):
        """(S, w, N) at the nodes, with the same discrete derivatives as `rates`."""
        su, x = self.su, self.x
        zero = np.zeros(self.n)
        a = self.grad(F["u"], self.symflag(("sym", "free"))) if "u" in su.mom else zero
        s, om = zero, zero
        if "w" in su.mom:
            om = F["w"] / np.where(x > 0, x, 1.0)
            if x[0] == 0:
                om[0] = om[1]
            s = x * self.grad(om, self.symflag(("sym",)))
        planar = su.m == 0
        return invariants(planar, a, s, s + 2 * om, om, getattr(su, "frame", 0.0))

    def fr1(self, F):
        S, w, N = self.kinematics(F)
        omega = None
        if self.model == "sst":
            omega = np.maximum(F["p"], 1e-60) ** -2
        return factor(self.model, S, w, N, omega)

    def residual(self, F, g):
        R = super().residual(F, g)
        if self.model == "lam":
            return R
        su = self.su
        rho, mu = self.properties(F, g)
        S, W = self.rates(F)                                   # relative frame, as the base model
        mut, aux = self.eddy(F, rho, mu, S, W)
        if self.frozen is not None:
            mut = self.frozen
        inner = np.ones(self.n, bool)                          # rows that are not boundary conditions
        for end, i in ((0, 0), (1, -1)):
            if su.bc[end] in ("wall", "free", "far"):
                inner[i] = False
        extra = np.where(inner, self.fr1(F) - 1.0, 0.0)
        col = self.names.index
        if self.model == "sa":
            nt, d, chi, fv1 = F["nt"], aux["d"], aux["chi"], aux["fv1"]
            Sbar = nt * (1 - chi / (1 + chi * fv1)) / (b1d.KAP**2 * d**2)
            c2, c3 = 0.7, 0.9
            with np.errstate(divide="ignore", invalid="ignore"):
                alt = W + W * (c2**2 * W + c3 * Sbar) / ((c3 - 2 * c2) * W - Sbar)
            St = np.where(Sbar >= -c2 * W, W + Sbar, np.where(np.isfinite(alt), alt, 0.0))
            St = np.maximum(St, 1e-10)
            R[:, col("nt")] += np.where(inner, extra * b1d.CB1 * St * nt, 0.0)
        else:
            k, p, om, F1 = F["k"], aux["p"], aux["om"], aux["F1"]
            with np.errstate(over="ignore", invalid="ignore"):
                Pk = np.minimum(mut * W**2, 20 * b1d.BSTAR * rho * om * k)
                Pw = (F1 * b1d.AL1 + (1 - F1) * b1d.AL2) * rho * W**2
                R[:, col("k")] += np.where(inner, extra * Pk, 0.0)
                R[:, col("p")] += np.where(inner, -0.5 * p**3 * extra * Pw, 0.0)
        return R


def guarded_splu(A, *args, **kw):
    """SuperLU, with the two breakdowns it met on a side column (baseline_rc.md section 10) reported as a singular
    matrix, which the frozen solver already handles as a failed iteration: a matrix with a non-finite entry (not
    handed to SuperLU at all) and SuperLU's "failed to factorize matrix".  Any other error is passed on."""
    if not np.isfinite(A.data).all():
        raise RuntimeError("matrix treated as singular: non-finite entries")
    try:
        return _splu(A, *args, **kw)
    except RuntimeError as exc:
        if "failed to factorize matrix" in str(exc):
            raise RuntimeError(f"matrix treated as singular: {exc}") from exc
        raise


def rc_setup(case, inertial=False, **over):
    if inertial:
        raise ValueError("no inertial-frame side value for the rotation/curvature columns")
    f = case["flow"]
    su = _setup(case, f in FLOWS_FULL_WIDTH, **over)
    su.vort_shift = 0.0                                        # production keeps the relative vorticity
    su.frame = case["Ro"] / 2 if f == "rotating_channel" else case["N"] if f == "rotating_pipe" else 0.0
    return su


def rc_outputs(case, sol, inertial=False):
    return _outputs(case, sol, inertial or case["flow"] in FLOWS_FULL_WIDTH)        # two walls, two Re_tau


@contextmanager
def corrected():
    """the frozen solver with the correction, for the length of the block."""
    before = b1d.Problem, b1d.setup, b1d.outputs, b1d.splu
    b1d.Problem, b1d.setup, b1d.outputs, b1d.splu = RCProblem, rc_setup, rc_outputs, guarded_splu
    try:
        yield
    finally:
        b1d.Problem, b1d.setup, b1d.outputs, b1d.splu = before


def run_case(case, rows, model, **kw):
    """b1d_rows_map.run_case with the correction (for the coordinator's side columns; rows of family F3 only)."""
    if any(r["family"] != "F3" for r in rows):
        raise ValueError("family F3 only")
    with corrected():
        return b1d_rows_map.run_case(case, rows, model, **kw)
