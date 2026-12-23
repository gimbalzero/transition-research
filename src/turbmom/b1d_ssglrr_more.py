"""SSG/LRR-omega on the other wall flows of B1D (annulus, open channel, Couette-Poiseuille, injection/suction), built on
b1d_ssglrr.py without changing it. Domains, drives and outputs: reports/turbmom_ops/b1d/solver_equations.md section 6.
Used for the two-code checks at off-row parameters."""
import numpy as np

from . import b1d_ssglrr as m


class Cheng(m.Solver):
    """Stressed wall at y = 0, a shear-free wall at y = 2; the drive is fixed by sqrt(Re_c^2 + Re_M^2) = Re, that is
    (nu = 1/Re) by sqrt((U2/2)^2 + (mean u - U2/2)^2) = 1, U2 the shear-free wall's velocity."""

    def measure(self, q):
        w = self.dy / self.dy.sum()
        u2, mean = q[-1, 0], float(np.sum(w * q[:, 0]))
        a, b = 0.5 * u2, mean - 0.5 * u2
        value = float(np.hypot(a, b))
        grad = np.zeros((self.n, m.NV))
        grad[:, 0] = b / value * w
        grad[-1, 0] += 0.5 * (a - b) / value
        return value, grad


def build(flow, p, utau):
    """(case, solver class) of one flow at inputs p; utau only starts the iteration and clusters the grid."""
    kw = dict(utau=utau)
    if flow == "annulus":
        ri = p["alpha"] / (1 - p["alpha"])
        return m.Case("cyl", ri, ri + 1, "wall", "wall", nu=1.0 / p["R_b"], f=4 * utau**2, lref=0.5,
                      constraint=("area", 1, 1.0), stretch=m.stretch_for(utau * p["R_b"] / 2, n=200), **kw), m.Solver
    if flow == "open_channel":
        return m.Case("plane", 0.0, 1.0, "wall", "sym", nu=1.0 / p["Re_b"], f=utau**2, constraint=("area", 0, 1.0),
                      stretch=m.stretch_for(utau * p["Re_b"]), **kw), m.Solver
    if flow == "cp_kkh":
        return m.Case("plane", 0.0, 2.0, "wall", "wall", nu=1.0 / p["Re_w"], f=p["P"], Uhi=(1.0, 0.0),
                      stretch=m.stretch_for(utau * p["Re_w"], n=200), **kw), m.Solver
    if flow == "cp_flowrate":
        return m.Case("plane", 0.0, 1.0, "wall", "wall", nu=1.0 / p["Re_q"], f=2 * utau**2, lref=0.5,
                      Ulo=(p["Re_w"] / p["Re_q"], 0.0), constraint=("area", 0, 1.0),
                      stretch=m.stretch_for(utau * p["Re_q"] / 2, n=200), **kw), m.Solver
    if flow == "cp_cpqs":
        return m.Case("plane", -1.0, 1.0, "wall", "wall", nu=1.0 / p["Re"], f=p["P"], Ulo=(-1.0, 0.0),
                      Uhi=(1.0, 0.0), stretch=m.stretch_for(utau * p["Re"], n=200), **kw), m.Solver
    if flow == "cp_cheng":
        return m.Case("plane", 0.0, 2.0, "wall", "slip_wall", nu=1.0 / p["Re"], f=utau**2 / 2,
                      constraint=("area", 0, 1.0), stretch=m.stretch_for(utau * p["Re"], n=200), **kw), Cheng
    if flow == "injection":
        return m.Case("plane", 0.0, 2.0, "wall", "wall", nu=2.0 / p["Re_m"], f=utau**2, V=p["v_over_Um"],
                      constraint=("area", 0, 1.0), stretch=m.stretch_for(utau * p["Re_m"] / 2, n=200), **kw), m.Solver
    raise ValueError(flow)


def outputs(flow, sol, q):
    nu = sol.case.nu
    lo, hi = sol.wall_stress(q)
    comp = 1 if flow == "annulus" else 0
    t0 = lo[comp]
    t1 = hi[comp] if hi is not None else None
    ut = lambda t: float(np.sqrt(abs(t)))  # noqa: E731
    if flow == "annulus":
        return {"Cf_inner": 2 * abs(t0), "Cf_outer": 2 * abs(t1)}
    if flow == "open_channel":
        return {"Ub_plus": 1 / ut(t0)}
    if flow == "cp_kkh":
        return {"Retau_fixed": ut(t0) / nu, "Retau_moving": ut(t1) / nu}
    if flow == "cp_flowrate":                                  # the moving wall is at y = 0
        return {"Retau_fixed": ut(t1) * 0.5 / nu, "Retau_moving": ut(t0) * 0.5 / nu}
    if flow == "cp_cpqs":
        return {"Retau_fpg": ut(t0) / nu}
    if flow == "cp_cheng":
        return {"Retau_top": ut(t0) / nu}
    return {"Cf_blown": 2 * abs(t0), "Cf_suction": 2 * abs(t1)}


def refine(flow, p, utau, levels=(100, 200, 400, 800, 1600), factor=1):
    """[(n, outputs or None, wall stresses)] along one grid sequence (Newton, else march then Newton)."""
    out, q, n_from = [], None, None
    for n in levels:
        case, cls = build(flow, p, utau)
        sol = cls(case, n)
        q0 = sol.start(factor) if q is None else m.interpolate(case, q, n_from, n)
        qn, info = sol.solve(q0, max_iter=200)
        if not info["converged"]:
            mq, _ = sol.march(q0, max_iter=600)
            qn, info = sol.solve(mq, max_iter=200)
        if info["converged"]:
            q, n_from = qn, n
            tau = [None if t is None else t for t in sol.wall_stress(qn)]
            out.append((n, outputs(flow, sol, qn), tau))
        else:
            out.append((n, None, None))
    return out
