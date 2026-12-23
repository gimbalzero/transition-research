"""D91, checks of the rough-wall option on the omega frame in two codes.  WRITTEN, NOT RUN.  Published constants, no data, no row, no comparison with a measurement.
  python rough_frame_check.py build              builds the cases and prints them; nothing is solved
  python rough_frame_check.py run RULING         solves; RULING is the judge's report, which must hold the line "GO: rough_frame_check"
Lines, fixed before any solve:
  C1 cut.          A smooth solution cut at y = delta, with its OWN stresses and omega there and the wall's speed zero, must come back: U(y) - U(delta), all stresses, omega.
                   Largest difference over the largest value at most 0.05% on 800 cells.  Exact for any flow (E91.2), so a miss is a fault of the option.
  C2 manufactured. Fields that don't vanish on the wall, distance counted from the zero plane: order at least 1.8, error below 1e-3 (the page's own line for smooth walls).
  C3 the form.     Couette flow, both walls rough, wall values from the constant-stress layer: Delta U+ = U0+(delta+) at d+ 30, 100 and 300 within 0.02, the layer's own values.
  C4 two codes.    C3 and two channels: every output within 0.1%.  The second code gets its option from the entry's text alone, by another session; until then C4 is "not run".
  C5 smooth.       delta = 0 is the smooth code bit for bit."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
import b1d_row_guard as G  # noqa: E402
from turbmom import b1d_ssglrr as M  # noqa: E402

GO = "GO: rough_frame_check"
CUT = (("plane", dict(Re_tau=1500.0), 0.004), ("plane", dict(Re_tau=1500.0), 0.02), ("couette", dict(Re_c=7000.0), 0.01))      # delta over h
COUETTE = dict(Re_c=60000.0, ks_plus=(80.0, 300.0, 1000.0))
CHANNELS = (dict(Re_tau=1500.0, ks_over_h=0.06), dict(Re_tau=3400.0, ks_over_h=0.03))


class RoughSolver(M.Solver):
    """The lower wall's domain starts at y = delta; the blending's distance is counted from the zero plane.  Wall values go in through Case.wall_values."""

    def __init__(self, case, n, delta):
        super().__init__(case, n)
        if delta:
            assert case.lo == "wall" and case.hi != "wall" and case.geom == "plane"
            self.dist = self.yc - self.yf[0] + delta


def at(sol, q, y):
    """all nine unknowns at y, by a spline through the wall value and the cell values"""
    wall = np.zeros((1, q.shape[1]))
    return CubicSpline(np.r_[sol.yf[0], sol.yc], np.r_[wall, q])(y)


def smooth_case(problem, inputs):
    if problem == "plane":
        return M.channel(inputs["Re_tau"])
    return M.couette(inputs["Re_c"], 0.045)


def solved(case, n, delta=0.0, start=None):
    if start is None:
        _, s, q, info, _ = M.grid_sequence(case, 1.0, [n // 4, n // 2, n])[-1]
    else:
        s = RoughSolver(case, n, delta)
        q, info = s.solve(start(s.yc), tol=1e-9, max_iter=800)
    if not info["converged"]:
        raise RuntimeError("not converged")
    return s, q


def friction_velocity(s, q):
    """from the total stress on the lower wall: at y = delta the turbulence carries part of it.  Plane Couette flow only (constant stress), and smooth walls."""
    held = s.case.wall_values.get("lo")
    return float(np.sqrt(abs(s.wall_stress(q)[0][0] - (0.0 if held is None else held[5]))))


def cut_case(case, delta, wall):
    """the same flow from y = delta on, in the frame where the fluid at delta is at rest"""
    new = M.Case(**{**case.__dict__, "a": delta, "wall_values": {"lo": np.r_[0.0, 0.0, wall[2:]]}})
    if case.hi == "point":
        new.Uhi = (case.Uhi[0] - wall[0], 0.0)
    return new


def c1(guard, problem, inputs, delta, n=800):
    case = smooth_case(problem, inputs)
    with guard.solve(problem, **inputs) as g:
        s, q = solved(case, n)
        g.result(**(dict(Re_b=s.bulk(q) / case.nu) if problem == "plane" else {}))
    wall = at(s, q, delta)
    want = lambda y: at(s, q, y) - np.r_[wall[0], np.zeros(q.shape[1] - 1)]
    # The cut flow has the same equations as the smooth flow it came from, which the guard has just passed; its own numbers name no other flow.
    r, p = solved(cut_case(case, delta, wall), n, delta, start=want)
    top = np.abs(want(r.yc)).max(axis=0)
    err = np.abs(p - want(r.yc)).max(axis=0)[top > 0] / top[top > 0]
    print(f"C1 {problem} {inputs}, delta/h {delta}: largest difference {100 * err.max():.4f}%  {'held' if err.max() <= 5e-4 else 'MISSED'}")


def c2(n_list=(50, 100, 200, 400), nu=0.02, delta=0.05):
    import sympy as sp

    import turbmom_b1d_ssglrr_mms as mms
    y = mms.y
    t = (y - delta) * (2 - delta - y) + sp.Rational(1, 5)                      # even about y = 1; 0.2 on the wall
    k = t**2 * (1 + t / 5) * 4
    fields = [(t - sp.Rational(1, 5)) * (1 + t / 5), sp.Integer(0), 0.9 * k, 0.45 * k, 0.65 * k, -0.25 * k * (1 - y), sp.Integer(0), sp.Integer(0), sp.Rational(3, 2) * t]
    p = dict(cyl=False, nu=sp.Float(nu), omega=sp.Float(0), V=sp.Float(0), K=sp.Float(0), f=sp.Float(1))
    ops = [e.subs(sp.diff(mms.F1f, y), mms.F1d).subs(mms.F1f, mms.F1v) for e in mms.operator(fields, p)]
    fun = [sp.lambdify((y, mms.F1v, mms.F1d), e, "numpy", cse=True) for e in ops]
    exact = [sp.lambdify(y, e, "numpy") for e in fields]
    blend = mms.blending("sym", nu, fields, y)                                 # d = y: from the zero plane
    put = lambda fs, x, *a: np.stack([np.broadcast_to(np.asarray(f(x, *a), float), x.shape) for f in fs], axis=1)

    def source(x):
        h = 1e-6
        return -put(fun, x, blend(x), (blend(x + h) - blend(x - h)) / (2 * h))

    errors = []
    for n in n_list:
        case = M.Case("plane", delta, 1.0, "wall", "sym", nu=nu, f=1.0, stretch=1.5, source=source, wall_values={"lo": put(exact, np.array([delta]))[0]})
        s = RoughSolver(case, n, delta)
        q, info = s.solve(put(exact, s.yc), tol=1e-10, max_iter=100)
        want = put(exact, s.yc)
        errors.append([np.abs(q[:, g] - want[:, g]).max() / np.abs(want[:, g]).max() for g in mms.GROUPS] if info["converged"] else [np.nan] * 3)
    e = np.array(errors)
    order = np.log2(e[-2] / e[-1])
    print("C2 errors on the finest grid", e[-1], "order", order, "held" if np.all(order >= 1.8) and np.all(e[-1] < 1e-3) else "MISSED")


def c3(guard, n=800):
    """The constant-stress layer is the smooth Couette flow at a friction Reynolds number far above every delta+ used; it is the reference as well."""
    case = M.couette(COUETTE["Re_c"], 0.035)
    with guard.solve("couette", Re_c=COUETTE["Re_c"]) as g:
        s, q = solved(case, n)
        g.result()
    ut = friction_velocity(s, q)
    layer = lambda yp: at(s, q, yp * case.nu / ut) / np.r_[ut, ut, np.full(6, ut**2), np.sqrt(case.nu) / ut]
    kappa_b = log_law(s, q, ut, case.nu)
    print(f"C3 layer from Couette flow at Re_tau {ut / case.nu:.0f}; log law used for Delta U: kappa {kappa_b[0]:.4f}, B0 {kappa_b[1]:.3f}")
    for kp in COUETTE["ks_plus"]:
        want = np.log(kp) / kappa_b[0] + kappa_b[1] - 8.5
        lo, hi = 1e-3, 0.2 * ut / case.nu
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if layer(mid)[0] < want else (lo, mid)
        dp = 0.5 * (lo + hi)
        rough, u = None, ut
        for _ in range(30):                                                    # delta and the wall values follow the rough flow's own u_tau
            delta, scale = dp * case.nu / u, np.r_[u, u, np.full(6, u**2), np.sqrt(case.nu) / u]
            wall = layer(dp) * scale
            new = M.Case(**{**case.__dict__, "a": delta, "wall_values": {"lo": np.r_[0.0, 0.0, wall[2:]]}})
            with guard.solve("couette", Re_c=COUETTE["Re_c"]) as g:
                r, p = solved(new, n, delta, start=(lambda x, r0=rough: at(s, q, x) if r0 is None else at(*r0, x)))
                g.result()
            u_new, rough = friction_velocity(r, p), (r, p)
            if abs(u_new / u - 1) < 1e-8:
                break
            u = u_new
        miss = []
        for d in (30, 100, 300):
            got = layer(d)[0] - CubicSpline(np.r_[r.yf[0], r.yc], np.r_[0, p[:, 0]])(d * case.nu / u) / u
            miss.append(got - want)
        print(f"   k_s+ {kp:g}: delta+ {dp:.2f}, Delta U+ less the input at d+ 30, 100, 300: {np.round(miss, 4)}  {'held' if np.abs(miss).max() <= 0.02 else 'MISSED'}")


def near_wall_set(ll):
    """the near-wall constants of the solver under test, in the names of the log-layer algebra, which knows no C1*, C2 or C3*"""
    inner = {name: float(v[0]) for name, v in M.COEF.items()}
    if any(inner[name] for name in ("c1s", "c2", "c3s")):
        raise SystemExit("the log-layer algebra doesn't hold C1*, C2 or C3*: extend it before this check is used")
    return dict(ll.LRR, alpha=inner["al"], beta=inner["be"], sigma=inner["sig"], C1=inner["c1"], C3=inner["c3"], C4=inner["c4"], C5=inner["c5"], D=inner["d"])


def log_law(s, q, ut, nu):
    """kappa from the constants (constant stress, P = eps); B0 as the limit of U0 - ln(y)/kappa, whose approach is ln(y)/y (D91 section 5): read by extrapolation"""
    import turbmom_v2_inner_length_log as ll
    kappa = 1 / ll.base(near_wall_set(ll))[4]
    y = np.geomspace(150, 0.15 * ut / nu, 40)
    U = np.array([at(s, q, v * nu / ut)[0] for v in y]) / ut
    basis = np.stack([np.ones_like(y), np.log(y) / y, 1 / y], axis=1)
    return kappa, float(np.linalg.lstsq(basis, U - np.log(y) / kappa, rcond=None)[0][0])


def main(argv):
    guard = G.RowGuard("rough frame check")
    if argv[:1] == ["build"]:
        for problem, inputs, delta in CUT:
            guard._compare(problem, inputs, "before")
            case = smooth_case(problem, inputs)
            s = RoughSolver(cut_case(case, delta, np.r_[0.3, 0.0, 1, .5, .7, -.3, 0, 0, 0.1]), 100, delta)
            print(f"C1 {problem} {inputs}: first cell at {s.yc[0]:.5f}, distance used by the blending {s.dist[0]:.5f}")
        guard._compare("couette", dict(Re_c=COUETTE["Re_c"]), "before")
        for c in CHANNELS:
            guard._compare("rough_channel", c, "before")
        smooth = M.Solver(M.channel(1500.0), 100)
        print("C5 distance unchanged at delta = 0:", bool(np.array_equal(RoughSolver(M.channel(1500.0), 100, 0.0).dist, smooth.dist)))
        return
    if len(argv) != 2 or argv[0] != "run" or GO not in Path(argv[1]).read_text().splitlines():
        raise SystemExit("closed: needs the judge's report with the line '%s'" % GO)
    for case in CUT:
        c1(guard, *case)
    c2()
    c3(guard)
    print("C4 not run: the second code has no option yet.  Its cases:", json.dumps([COUETTE, *CHANNELS]))
    guard.close()


if __name__ == "__main__":
    main(sys.argv[1:])
