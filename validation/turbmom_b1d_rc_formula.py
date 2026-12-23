"""S-A-RC / SST-RC, check of the reduction and of the switch-off (baseline_rc.md sections 4 and 6).

1. N of the closed form (b1d_rc.invariants) and of the matrix form (common.tensors) against the published tensor
   formula with every derivative, DS/Dt included, taken by finite differences of the 3-D Cartesian velocity field.
   Pass: |difference| < 1e-6 of the largest |N|.
2. Outside `corrected()` the solver is the frozen one; inside it, straight flows and the pipe at rest give fields
   bit-identical to the frozen solver's.
"""
import numpy as np

from turbmom_b1d_rc_common import CASES, assert_not_a_row, tensors
from turbmom_b1d_solver_common import solver_tag
from turbmom import b1d, b1d_rc

H = 1e-3


def d1(f, x, j):
    e = np.zeros(3)
    e[j] = H
    return (8 * (f(x + e) - f(x - e)) - (f(x + 2 * e) - f(x - 2 * e))) / (12 * H)


def cartesian(vel, x, Om):
    """(S^2, w^2, N) at the point x, everything by differences of the Cartesian velocity field."""
    def grad(y):
        return np.stack([d1(vel, y, j) for j in range(3)], axis=1)              # [i, j] = du_i/dx_j

    def strain(y):
        L = grad(y)
        return 0.5 * (L + L.T)

    L = grad(x)
    S = 0.5 * (L + L.T)
    eps = np.zeros((3, 3, 3))
    for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        eps[i, j, k], eps[i, k, j] = 1, -1
    Omv = np.array([0.0, 0.0, Om])
    w = 0.5 * (L - L.T) + np.einsum("mji,m->ij", eps, Omv)
    u = vel(x)
    T = sum(u[k] * d1(strain, x, k) for k in range(3))
    T = T + np.einsum("imn,jn,m->ij", eps, S, Omv) + np.einsum("jmn,in,m->ij", eps, S, Omv)
    return 2 * np.sum(S * S), 2 * np.sum(w * w), 2 * np.einsum("ik,jk,ij->", w, S, T)


def flows():
    """(name, Cartesian velocity, frame rotation, point(r), closed-form arguments(r), local matrix arguments(r))."""
    U = lambda r: 1.1 - 0.8 * r**2 + 0.3 * np.sin(2 * r)
    dU = lambda r: -1.6 * r + 0.6 * np.cos(2 * r)
    w = lambda r: 0.4 * r + 0.7 * np.sin(1.7 * r)
    dw = lambda r: 0.4 + 1.19 * np.cos(1.7 * r)
    zero = lambda r: 0 * r

    def swirl(axial, azim):
        def vel(x):
            r = np.hypot(x[0], x[1])
            return np.array([-azim(r) * x[1] / r, azim(r) * x[0] / r, axial(r)])
        return vel

    def cyl(axial_d, azim, azim_d, Om):
        closed = lambda r: (False, axial_d(r), azim_d(r) - azim(r) / r, azim_d(r) + azim(r) / r, azim(r) / r, Om)
        local = lambda r: ({(1, 0): azim_d(r), (0, 1): -azim(r) / r, (2, 0): axial_d(r)}, azim(r) / r, Om)
        return closed, local

    point = lambda r: np.array([r * np.cos(0.7), r * np.sin(0.7), 0.3])
    for name, axial, axial_d, azim, azim_d, Om in (("curved channel", zero, zero, w, dw, 0.0),
                                                   ("rotating pipe, moving swirl", U, dU, w, dw, 0.8),
                                                   ("rotating pipe, solid body", U, dU, zero, zero, 0.8)):
        closed, local = cyl(axial_d, azim, azim_d, Om)
        yield name, swirl(axial, azim), Om, point, closed, local
    vel = lambda x: np.array([U(x[1]), 0.0, 0.0])
    yield ("spanwise-rotating channel", vel, 0.6, lambda y: np.array([0.2, y, 0.1]),
           lambda y: (True, dU(y), 0 * y, 0 * y, 0 * y, 0.6), lambda y: ({(0, 1): dU(y)}, 0 * y, 0.6))


def main():
    print("S-A-RC / SST-RC: reduction of N and switch-off" + solver_tag("b1d_rc"))
    bad = 0
    r = np.linspace(0.35, 1.9, 40)
    for name, vel, Om, point, closed, local in flows():
        ref = np.array([cartesian(vel, point(v), Om) for v in r])
        S, w, N = b1d_rc.invariants(*closed(r))
        grad, turn, om = local(r)
        S2m, w2m, Nm = tensors(r.shape, float, grad, turn, om)
        scale = np.abs(ref[:, 2]).max()
        for label, got in (("closed form", (S**2, w**2, N)), ("matrix form", (S2m, w2m, Nm))):
            err = [float(np.abs(got[i] - ref[:, i]).max() / np.abs(ref[:, i]).max()) for i in range(3)]
            ok = max(err) < 1e-6
            bad += not ok
            print(f"{name:28s} {label:12s} max |N| {scale:8.3f}  differences below 1e-6: {'PASS' if ok else 'FAIL'}")
    same = dict(channel=dict(flow="channel", Re_tau=700, utau=1.0), pipe=dict(flow="pipe", Re_b=60000, utau=0.05),
                annulus=dict(flow="annulus", alpha=0.3, R_b=8000, utau=0.06),
                pipe_at_rest=dict(flow="rotating_pipe", Re_b=50000, N=0.0, utau=0.05))
    original = (b1d.Problem, b1d.setup, b1d.outputs)
    for name, case in same.items():
        if case["flow"] == "rotating_pipe":
            assert_not_a_row(case)
        for model in b1d_rc.MODELS:
            a = b1d.refine(b1d.setup(case), model, 400, n0=200)
            with b1d_rc.corrected():
                b = b1d.refine(b1d.setup(case), model, 400, n0=200)
            ok = a.converged and b.converged and all(np.array_equal(a.F[k], b.F[k]) for k in a.F)
            bad += not ok
            diff = max(float(np.abs(a.F[k] - b.F[k]).max() / max(np.abs(a.F[k]).max(), 1.0)) for k in a.F)
            print(f"{name:14s} {model:4s} bit-identical fields with the correction on: {'PASS' if ok else 'FAIL'}"
                  + ("" if ok else f" (largest difference {diff:.0e}: round-off swirl at the axis makes r* noise there)"))
    ok = (b1d.Problem, b1d.setup, b1d.outputs) == original
    bad += not ok
    print(f"frozen solver restored after the block: {'PASS' if ok else 'FAIL'}")
    case = CASES["curved_channel"]
    a = b1d.refine(b1d.setup(case), "sa", 200, n0=200)
    with b1d_rc.corrected():
        b = b1d.refine(b1d.setup(case), "sa", 200, n0=200)
    ok = not np.array_equal(a.F["nt"], b.F["nt"])
    bad += not ok
    print(f"curved channel: the block changes the fields: {'PASS' if ok else 'FAIL'}")
    print(f"failed: {bad}")


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
