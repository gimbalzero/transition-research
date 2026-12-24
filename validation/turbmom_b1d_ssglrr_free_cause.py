"""SSG/LRR-omega, free shear: why the manufactured solutions failed, and the checks redone with plain Newton.

Run:  python validation/turbmom_b1d_ssglrr_free_cause.py
No row is solved: every case is a made-up field with its source, or a constant eddy viscosity with no turbulence model.
No S of the model is computed. The manufactured sources and fields are those of turbmom_b1d_ssglrr_layers_mms.py, the
solver is src/turbmom/b1d_ssglrr_layers.py unchanged. Pass lines of b1d/solver_verification_plan.md: (a) |S/S_exact - 1|
<= 1e-4; (b) n = 100, 200, 400, 800, max error / max field < 1e-3 at 800 and order >= 1.8 for every unknown.
"""
import os
import sys

import numpy as np
from scipy.integrate import solve_bvp
from scipy.sparse.linalg import splu

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.dirname(__file__))
import turbmom_b1d_ssglrr_layers_mms as M  # noqa: E402
from turbmom import b1d_ssglrr_layers as L  # noqa: E402

FLOWS = ("plane_jet", "round_jet", "plane_wake", "round_wake", "mixing_r03")
NAMES = ("f", "F", "r11", "r22", "r33", "r12", "om")


class _Got(Exception):
    pass


def made(flow, n):
    """(problem with its source, exact fields) of the manufactured case on n cells."""
    box, solve, report = {}, L.FreeShear.solve, M.report

    def take(self, q, **kw):
        if self.n == n:
            box["p"], box["q"] = self, q.copy()
            raise _Got
        return q, dict(converged=True)

    L.FreeShear.solve, M.report = take, lambda *a: True
    try:
        M.free(flow, grids=(n,))
    except _Got:
        pass
    finally:
        L.FreeShear.solve, M.report = solve, report
    return box["p"], box["q"]


def newton(p, q, max_iter=30, tol=1e-10):
    """Undamped Newton, the global unknown bordered as in Problem.solve. (q, converged, iterations)."""
    q = q.copy()
    for it in range(1, max_iter + 1):
        sc = p.scale(q)
        r = p.residual(q)
        lu = splu((-p.jacobian(q, r, sc)).tocsc())
        dq = lu.solve(r.ravel())
        dg = np.zeros(p.g.size)
        if p.g.size:
            B, E, D, C0 = p.borders(q, r, sc)
            X = lu.solve(B)
            dg = np.linalg.solve(D + E @ X, -C0 - E @ dq)
            dq = dq + X @ dg
        dq = dq.reshape(q.shape)
        q = q + dq
        p.g = p.g + dg
        change = float(np.max(np.abs(dq) / (np.abs(q) + 100 * sc)))
        if not np.isfinite(change) or change > 1e6:
            break
        if change < tol:
            return q, True, it
    return q, False, it


def perturbed(flow, q, sign):
    """a start 2 % off the made fields, differently in every unknown."""
    n, nv = q.shape
    s = (np.arange(n) + 0.5) / n
    wave = np.stack([np.sin(np.pi * (j % 3 + 1) * s + 0.4 * j) for j in range(nv)], axis=1)
    out = q * (1 + sign * 0.02 * wave)
    if flow.endswith("wake"):
        out[:, 1] = 0.0
    return out


def jacobian_check(flow, n=50):
    """coloured one-sided differences against a dense central difference: largest mismatch relative to the row."""
    p, q = made(flow, n)
    sc = p.scale(q)
    J = p.jacobian(q, p.residual(q), sc).toarray()
    D = np.zeros_like(J)
    flat, h = q.ravel(), 1e-7 * np.maximum(np.abs(q), sc).ravel()
    for i in range(q.size):
        a, b = flat.copy(), flat.copy()
        a[i] += h[i]
        b[i] -= h[i]
        D[:, i] = (p.residual(a.reshape(q.shape)) - p.residual(b.reshape(q.shape))).ravel() / (2 * h[i])
    mismatch = np.max(np.abs(D - J) / (np.abs(D).max(axis=1, keepdims=True) + 1e-300))
    ev = np.linalg.eigvals(D) if not p.g.size else np.zeros(0)
    return float(mismatch), int(np.sum(ev.real > 1e-8)), (float(ev.real.max()) if ev.size else None)


def manufactured(flow):
    errs, lines, ok = [], [], True
    for n in (100, 200, 400, 800):
        out = []
        for sign in (1, -1):
            p, ex = made(flow, n)
            q, conv, its = newton(p, perturbed(flow, ex, sign))
            res = np.abs(p.residual(q)).max(axis=0)
            e = M.relative(q, ex) + ([abs(p.g[0] / 0.3 - 1)] if p.g.size else [])
            out.append((q, conv, its, res, e))
        (q1, c1, i1, res1, e1), (q2, c2, i2, res2, e2) = out
        two = max(M.relative(q1, q2))
        errs.append(e1)
        ok &= c1 and c2 and two < 1e-6
        lines.append("    n %3d: two starts %s/%s (%d, %d its), difference %.0e, largest node residual by equation %s" % (
            n, "converged" if c1 else "FAILED", "converged" if c2 else "FAILED", i1, i2, two,
            " ".join("%.0e" % v for v in np.maximum(res1, res2))))
    errs = np.array(errs)
    order = np.log2(errs[-2] / errs[-1])
    names = [x for x in NAMES if not (x == "F" and flow.endswith("wake"))] + (["S0"] if flow.endswith("wake") else [])
    ok &= bool(errs[-1].max() < 1e-3 and order.min() >= 1.8)
    print("  %-11s %s  " % (flow, "pass" if ok else "FAIL")
          + " ".join("%s %.1e/%.2f" % (nm, e, o) for nm, e, o in zip(names, errs[-1], order)), flush=True)
    print("\n".join(lines), flush=True)
    return ok


class Constant(L.FreeShear):
    """momentum with a constant eddy viscosity g and no turbulence model: the stress slots are held at fixed numbers."""

    def residual(self, q):
        q0 = q.copy()
        q0[:, 5] = 0.0
        res = super().residual(q0)
        for j in (2, 3, 4, 6):
            res[:, j] = q[:, j] - 1.0
        if self.kind == "mixing":
            res[:-1, 5] = -q[:-1, 5]
            res[-1, 5] = -q[-1, 5]
        else:
            res[1:, 0] = -q[:-1, 5]
            res[-1, 5] = -q[-1, 5]
        return res


def exact_S(flow, g):
    """(S, half-width of the domain)."""
    kind, m, r = L.FREE[flow]
    if kind == "jet":
        S = 2 * np.sqrt(g) * np.arccosh(np.sqrt(2)) if m == 0 else np.sqrt(8 * g * (np.sqrt(2) - 1))
        return S, (12 if m == 0 else 40) * S
    if kind == "wake":
        return 2 * g * np.log(2), 6.0
    lo, hi, W = r / (1 - r), 1 / (1 - r), 12 * np.sqrt(g)
    x = np.linspace(-W, W, 401)
    y0 = np.array([x * (lo + hi) / 2, lo + 0.5 * (1 + np.tanh(x / np.sqrt(g))),
                   0.5 / np.sqrt(g) / np.cosh(x / np.sqrt(g))**2])

    def rhs(t, y):
        return np.array([y[1], y[2], -y[0] * y[2] / g])

    def bc(a, b):
        return np.array([a[1] - lo, b[1] - hi, 0.0])

    # F(0) = 0 sits inside the interval: two segments, both mapped to [0, 1], joined at the middle
    def rhs2(t, y):
        return np.vstack([rhs(t, y[:3]) * -W, rhs(t, y[3:]) * W])

    def bc2(a, b):
        return np.array([b[1] - lo, b[4] - hi, a[0], a[3], a[1] - a[4], a[2] - a[5]])

    t = np.linspace(0, 1, 201)
    guess = np.vstack([[np.interp(-W * t, x, v) for v in y0], [np.interp(W * t, x, v) for v in y0]])
    sol = solve_bvp(rhs2, bc2, t, guess, tol=1e-10, max_nodes=200000)
    assert sol.success, sol.message
    xx = np.linspace(-W, W, 200001)
    ff = np.where(xx < 0, sol.sol(np.abs(xx) / W)[1], sol.sol(np.abs(xx) / W)[4])
    w = np.interp(lo + 0.9, ff, xx) - np.interp(lo + 0.1, ff, xx)
    return (1 + r) / (2 * (1 - r)) * w, W


def second_solution(flow="round_wake"):
    """the start 2 % off against the start at the made fields: which solution each reaches, and how each converges."""
    fine = {}
    for label, size in (("from the made fields", 0.0), ("0.2 % off", 0.1), ("2 % off", 1.0)):
        errs, sols = [], []
        for n in (100, 200, 400, 800):
            p, ex = made(flow, n)
            q, conv, _ = newton(p, ex if size == 0 else perturbed(flow, ex, size))
            errs.append(max(M.relative(q, ex)))
            sols.append(np.stack([np.interp(made(flow, 100)[0].xc, p.xc, q[:, j]) for j in (0, 2, 3, 4, 6)], axis=1))
        step = [max(M.relative(sols[i], sols[i + 1])) for i in range(3)]
        print("  %-21s error against the made fields %s; change under doubling %s" % (
            label, " ".join("%.1e" % v for v in errs), " ".join("%.1e" % v for v in step)), flush=True)
        fine[label] = errs
    return fine


def constant_viscosity(flow, g=0.01):
    """refined from 800 cells until within the pass line, at most to 6400."""
    errs = []
    for n in (800, 1600, 3200, 6400):
        errs.append(_constant(flow, g, n))
        if errs[-1][0] and errs[-1][1] <= 1e-4:
            break
    conv, err = errs[-1]
    ok = conv and err <= 1e-4
    print("  %-11s %s  |S/S_exact - 1| on 800, 1600, ... cells: %s" % (flow, "pass" if ok else "FAIL",
                                                                  " ".join("%.1e" % e for _, e in errs)), flush=True)
    return ok


def _constant(flow, g, n):
    S, W = exact_S(flow, g)
    p = Constant(flow, n, W, (1.0, 0.05))
    p.nu_path = g
    q = p.start(1)
    if p.kind == "wake":
        p.g = np.array([1.5 * S])
    q[:, 2:5] = q[:, 6:7] = 1.0
    q[:, 5] = 0.0
    q, conv, its = newton(p, q)
    return conv, abs(p.measure(q)[0] / S - 1)


if __name__ == "__main__":
    np.seterr(all="ignore")
    print("1. Jacobian (50 cells, made fields): mismatch; eigenvalues of positive real part (the wakes are bordered: "
          "not formed)")
    for flow in FLOWS:
        mm, npos, top = jacobian_check(flow)
        print("  %-11s mismatch %.1e%s" % (flow, mm, "" if top is None else
                                           "; %d eigenvalues with positive real part, largest %.2g" % (npos, top)))
    print("2. the solver's damped iteration from the exact made fields, 100 cells")
    for flow in FLOWS:
        p, ex = made(flow, 100)
        _, info = p.solve(ex, tol=1e-10, max_iter=200)
        print("  %-11s %s" % (flow, "converged" if info["converged"] else "did not converge"), flush=True)
    print("3. manufactured solutions by undamped Newton from two starts 2 % off (error on 800 cells / order 400-800)")
    ok = [manufactured(flow) for flow in FLOWS]
    print("  passed %d of %d" % (sum(ok), len(ok)))
    print("3b. round wake: start dependence (largest error of any unknown)")
    second_solution()
    print("4. constant eddy viscosity against the exact similarity solution")
    ok = [constant_viscosity(flow) for flow in FLOWS]
    print("  passed %d of %d" % (sum(ok), len(ok)))
