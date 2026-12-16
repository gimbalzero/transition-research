"""Result 114: one cell of the separated-flow reference table per process (helper module, no log).

A cell is (case, model, grid): case step / hill / hump, model sa (Spalart-Allmaras SA-noft2) or kw (Wilcox k-omega
2006, stress limiter on). Settings are those frozen in reports/turbmom_results/R114.md, copied from
tools/unfinished/scorecard_sep_unfinished.py, with the step on the DEFAULT linear solver (no rans2d_fast). Each cell
runs as a list of stages through turbmom.rans2d_ckpt, so it resumes exactly after a container restart when started
by tools/run_resumable.sh (CKPT=1 / RESUME=1). Without those variables (verify_logs) it runs from the start in one go.

Result lines go to stdout (the cell's .log); progress, timings, resume lines and state hashes go to stderr (the run
record validation/turbmom_sep_runs/<cell>.out).
"""
import hashlib
import os
import re
import sys
import time
import warnings

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "src"))
from turbmom import rans2d as R  # noqa: E402
from turbmom import rans2d_curv as C  # noqa: E402
from turbmom import rans2d_ckpt as K  # noqa: E402
import turbmom_rans2d_backstep as B  # noqa: E402
import turbmom_rans2d_curv_hump_common as HU  # noqa: E402
import turbmom_rans2d_curv_hill_common as HI  # noqa: E402

TOL = 1e-8
CKDIR = os.path.join(HERE, "turbmom_sep_ckpt")
RUNDIR = os.path.join(HERE, "turbmom_sep_runs")
# k-omega iteration recipe, the same for every case (iteration path only): turbulence pseudo-time CFL, nu_t
# relaxation, momentum pseudo-time CFL, iteration cap per solve. Start: the converged S-A solution on the same grid.
KW_CFL, KW_RELAX, KW_MCFL, KW_ITERS = 1.0, 0.3, 50.0, 4000
STEP_MACH, HUMP_MACH = 0.128, 0.1
HILL_GRIDS = {"96": (96, 64, 2e-3), "192": (192, 128, 1e-3)}
HUMP_GRIDS = {"205": "205x55", "409": "409x109"}
CASE_NAME = {"step": "backward-facing step", "hill": "periodic hill", "hump": "NASA hump"}
MODEL_NAME = {"sa": "S-A", "kw": "k-w 2006"}

# cell -> (start-state cell or None, coarse k-omega cell whose stop test gates this primary cell, or None)
CELLS = {
    "step_sa_l3": (None, None), "step_sa_l2": (None, None),
    "step_kw_l3": ("step_sa_l3", None), "step_kw_l2": ("step_sa_l2", "step_kw_l3"),
    "hill_sa_96": (None, None), "hill_sa_192": ("hill_sa_96", None),
    "hill_kw_96": ("hill_sa_96", None), "hill_kw_192": ("hill_sa_192", "hill_kw_96"),
    "hump_sa_205": (None, None), "hump_sa_409": ("hump_sa_205", None),
    "hump_kw_205": ("hump_sa_205", None), "hump_kw_409": ("hump_sa_409", "hump_kw_205"),
}
FAIL = (RuntimeError, FloatingPointError, ValueError, np.linalg.LinAlgError)


def err(*a):
    print(*a, file=sys.stderr, flush=True)


def tmr_kw_freestream(mach, re_per_length):
    """TMR free-stream values for two-equation models (U_inf = 1): k = 9e-9 a^2, omega = 1e-6 rho a^2 / mu."""
    a2 = 1.0 / mach**2
    return 9e-9 * a2, 1e-6 * a2 * re_per_length


def kw_start(sa, kw, w_floor):
    """k-omega start state from a converged S-A solution on the same grid (iteration path only): u, v, p copied;
    omega = sqrt(S^2/beta*) floored at w_floor; k = nu_t(S-A) omega."""
    g = sa.grads()
    nut = sa.closure.nut(sa, sa.st, g)
    w = np.maximum(np.sqrt(np.maximum(g["S2"], 0.0) / 0.09), w_floor)
    k = np.maximum(nut * w, 1e-20)
    kw.set_state(np.concatenate([sa.u, sa.v, sa.p, k.ravel(), w.ravel()]))


def nonfinite_monitor(s, it, res):
    """rans2d does not stop on a non-finite state; stop at once instead of iterating NaN to the cap (reads only)."""
    if not (np.isfinite(res[0]) and np.isfinite(res[1])):
        raise FloatingPointError(f"non-finite state at outer iteration {it}")


def noop(*a):
    return None


# ------------------------------------------------------------------------------------------------ step
def step_geometry(level):
    xf = np.loadtxt(os.path.join(B.DATA, f"grid_{level}levdn_x.txt"))
    yf = np.loadtxt(os.path.join(B.DATA, f"grid_{level}levdn_y.txt"))
    xf = xf[np.searchsorted(xf, B.X0 - 1e-9):]
    xc, yc = 0.5 * (xf[1:] + xf[:-1]), 0.5 * (yf[1:] + yf[:-1])
    return xf, yf, xc, yc


def step_solver(level, model):
    """As turbmom_rans2d_backstep.run (S-A) on the default linear solver; k-omega with the recipe."""
    xf, yf, xc, yc = step_geometry(level)
    nu = 1.0 / B.RE
    nx, ny = len(xf) - 1, len(yf) - 1
    solid = (xc[:, None] < 0) & (yc[None, :] < 1)
    k0, w0 = tmr_kw_freestream(STEP_MACH, B.RE)
    if model == "sa":
        scal, closure, relax = {"nut": np.full(ny, 3 * nu)}, R.SA(cfl=3.0), 0.3
    else:
        scal, closure, relax = {"k": np.full(ny, k0), "w": np.full(ny, w0)}, R.KOmega2006(cfl=KW_CFL), KW_RELAX
    W = R.Side(np.where(yc > 1, R.INLET, R.WALL), np.where(yc > 1, 1.0, 0.0), np.zeros(ny), scal)
    return R.Solver(xf, yf, nu, W=W, E=R.Side.uniform(ny, R.OUTLET), S=R.Side.uniform(nx, R.WALL),
                    N=R.Side.uniform(nx, R.WALL), solid=solid, closure=closure, nut_relax=relax)


def step_stages(model, start, verbose=200, cap=4000):
    def pre(s, d):
        d.update(it=0, caps_ok=True)
        if model == "kw":
            kw_start(start(), s, tmr_kw_freestream(STEP_MACH, B.RE)[1])

    def args(d):
        return dict(iters=cap, tol=TOL, anderson=8, cfl=50.0 if model == "sa" else KW_MCFL, verbose=verbose,
                    monitor=nonfinite_monitor)

    def post(s, d, n):
        d["it"] += n
        d["caps_ok"] &= n < cap
    return [(pre, args, post)]


def step_results(s, level, d):
    xf, yf, xc, yc = step_geometry(level)
    cf = 2 * s.wall_shear("S")
    m = xc > 0
    z = B.zeros(xc[m], cf[m])
    xr = [x for x in z if 0.5 < x < 30]
    finite = bool(np.all(np.isfinite(cf)))
    return dict(value=max(xr) if xr and finite else float("nan"), zeros=z[:6], finite=finite,
                grid=f"{s.nx}x{s.ny}")


# ------------------------------------------------------------------------------------------------ hill
def hill_solver(g, model, lu_reuse=10):
    nx, ny, dy1 = HILL_GRIDS[g] if isinstance(g, str) else g
    X, Y = HI.grid(nx, ny, dy1)
    closure = C.SA(cfl=3.0) if model == "sa" else C.KOmega2006(cfl=KW_CFL)
    return C.Solver(X, Y, nu=1.0 / HI.RE, S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.WALL),
                    periodic_x=True, fx=0.0075, closure=closure, nut_relax=0.3 if model == "sa" else KW_RELAX,
                    lu_reuse=lu_reuse, lin_tol=1e-10)


def inject(sc, sf):
    """Coarse solution into the next finer nested grid (each coarse cell covers 2 x 2 fine cells)."""
    out = []
    for a in [sc.u, sc.v, sc.p] + [sc.st[n].ravel() for n in sc.closure.names]:
        a = a.reshape(sc.nx, sc.ny)
        out.append(np.repeat(np.repeat(a, 2, 0), 2, 1).ravel())
    return np.concatenate(out)


def hill_stages(model, start, verbose=100, cap=None, rounds=12):
    """turbmom_rans2d_curv_hill_common.run as stages: start, then up to `rounds` body-force rounds (rescale by
    U_b^-2 between solves at tol 1e-6; the round after |U_b - 1| < 1e-5 solves at 1e-8 and ends the loop)."""
    cap = cap or (3000 if model == "sa" else KW_ITERS)

    def pre0(s, d):
        d.update(it=0, caps_ok=True, loop_ok=False, done=False, cold=start is None)
        if model == "kw":
            sa = start()
            s.fx = sa.fx
            kw_start(sa, s, 1e-3)
        elif start is None:
            s.u[:] = 1.0
            s.set_state(s.get_state())
        else:
            sa = start()
            s.fx = sa.fx
            s.set_state(inject(sa, s))

    def make_round(k):
        def pre(s, d):
            if d["done"]:
                return
            d["last"] = bool(abs(HI.bulk(s) - 1.0) < 1e-5 and k > 0)
            d["first"] = bool(model == "sa" and d["cold"] and k == 0)
            if model == "sa" and not d["first"]:
                s.closure.cfl, s.nut_relax = 10.0, 0.5

        def args(d):
            if d["done"]:
                return None
            tol = TOL if d["last"] else 1e-6
            if model == "sa":
                return dict(iters=cap, tol=tol, cfl=(lambda q: min(50.0, 1.05**q)) if d["first"] else 50.0,
                            anderson=8, anderson_start=100 if d["first"] else 0, verbose=verbose)
            return dict(iters=cap, tol=tol, cfl=KW_MCFL, anderson=8, verbose=verbose)

        def post(s, d, n):
            if d["done"]:
                return
            d["it"] += n
            d["caps_ok"] &= n < cap
            err(f"  [hill {s.nx}x{s.ny} {model} round {k}] body force {s.fx:.6f} -> U_b {HI.bulk(s):.6f}, {n} it")
            if d["last"]:
                d["loop_ok"] = d["done"] = True
            else:
                s.fx *= HI.bulk(s) ** -2
        return (pre, args, post)
    return [(pre0, noop, noop)] + [make_round(k) for k in range(rounds)]


# ------------------------------------------------------------------------------------------------ hump
def hump_solver(name, model):
    X, Y = HU.grid(name)
    nx, ny = X.shape[0] - 1, X.shape[1] - 1
    if model == "sa":
        scal, closure = dict(nut=3 * HU.NU), C.SA(cfl=3.0)
    else:
        k0, w0 = tmr_kw_freestream(HUMP_MACH, 1.0 / HU.NU)
        scal, closure = dict(k=k0, w=w0), C.KOmega2006(cfl=KW_CFL)
    return C.Solver(X, Y, nu=HU.NU, W=C.CSide.uniform(ny, C.INLET, u=1.0, p0=HU.P0, **scal),
                    E=C.CSide.uniform(ny, C.OUTLET), S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.SYM),
                    closure=closure, nut_relax=0.3 if model == "sa" else KW_RELAX, p0_relax=0.0, lu_reuse=10,
                    lin_tol=1e-10)


def hump_stages(model, start, verbose=50, caps=(1500, 2000), kw_cap=None):
    """S-A: turbmom_rans2d_curv_hump_common.run (phase 1 from uniform flow to 1e-6, or prolongation of the coarser
    S-A solution; phase 2 to 1e-8). k-omega: start from the S-A solution on the same grid, one solve."""
    cap1, cap2 = caps

    def pre1(s, d):
        d.update(it=0, caps_ok=True)
        if model == "sa" and start is None:
            s.u[:] = 1.0
            s.set_state(s.get_state())
        elif model == "sa":
            HU.prolong(start(), s)
        else:
            sa = start()
            for cu, cv, ci, gi, n, p0 in s._p0in:             # inflow speed from the S-A solution
                s.muvp.slots[cu], s.muvp.slots[cv] = sa.muvp.slots[cu], sa.muvp.slots[cv]
            kw_start(sa, s, tmr_kw_freestream(HUMP_MACH, 1.0 / HU.NU)[1])

    def args1(d):
        if model == "sa" and start is None:
            return dict(iters=cap1, tol=1e-6, cfl=lambda k: min(50.0, 1.05**k), anderson=8, anderson_start=100,
                        verbose=verbose)
        return None

    def post1(s, d, n):
        d["it"] += n
        if model == "sa" and start is None:
            d["caps_ok"] &= n < cap1

    def pre2(s, d):
        s.p0_relax = 0.1
        if model == "sa":
            s.closure.cfl, s.nut_relax = 10.0, 0.5

    cap = cap2 if model == "sa" else (kw_cap or KW_ITERS)

    def args2(d):
        return dict(iters=cap, tol=TOL, cfl=50.0 if model == "sa" else KW_MCFL, anderson=8, verbose=verbose)

    def post2(s, d, n):
        d["it"] += n
        d["caps_ok"] &= n < cap
    return [(pre1, args1, post1), (pre2, args2, post2)]


# ------------------------------------------------------------------------------------------------ cells
def parse(cell):
    case, model, grid = cell.split("_")
    return case, model, grid.lstrip("l")


def build(cell, start):
    case, model, grid = parse(cell)
    if case == "step":
        return (lambda: step_solver(grid, model)), step_stages(model, start)
    if case == "hill":
        return (lambda: hill_solver(grid, model)), hill_stages(model, start)
    return (lambda: hump_solver(HUMP_GRIDS[grid], model)), hump_stages(model, start)


def final_path(cell):
    return os.path.join(CKDIR, f"{cell}.final.pkl")


def recorded_hash(cell):
    p = os.path.join(RUNDIR, f"{cell}.out")
    if not os.path.exists(p):
        return None
    m = re.findall(r"final state file sha256 ([0-9a-f]{64})", open(p).read())
    return m[-1] if m else None


def solve_cell(cell, save_final, ckpt_on=None):
    """Run one cell (checkpoints and resume as CKPT / RESUME say, unless ckpt_on is given). Returns (solver or None,
    driver dict, failure text or None)."""
    dep = CELLS[cell][0]
    start = None
    if dep is not None:
        cache = {}

        def start():
            if "s" not in cache:
                cache["s"] = load_dep(dep)
            return cache["s"]
    make, stages = build(cell, start)
    ck = K.Checkpoint(os.path.join(CKDIR, f"{cell}.ckpt.pkl"), save=ckpt_on, resume=ckpt_on)
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    t = time.time()
    try:
        s, d = K.run_stages(make, stages, ck)
    except FAIL as e:
        err(f"[{cell}] failed after {time.time() - t:.0f} s: {type(e).__name__}: {e}")
        return None, ck.drv, f"diverged ({type(e).__name__}: {e})"
    err(f"[{cell}] {d.get('it')} it in this process chain, {time.time() - t:.0f} s")
    if save_final:
        os.makedirs(CKDIR, exist_ok=True)
        blob = K._dump_solver(s)
        tmp = final_path(cell) + ".tmp"
        with open(tmp, "wb") as f:
            f.write(blob)
        os.replace(tmp, final_path(cell))
        err(f"final state file sha256 {hashlib.sha256(blob).hexdigest()}")
    return s, d, None


def load_dep(dep):
    """The dependency's final state, from its local file only when the file's SHA-256 equals the one in that cell's
    run record; otherwise recomputed in this process (verify_logs replays always recompute)."""
    p, h = final_path(dep), recorded_hash(dep)
    if h is not None and os.path.exists(p):
        blob = open(p, "rb").read()
        if hashlib.sha256(blob).hexdigest() == h:
            err(f"start state: {dep} from {p} (sha256 matches its run record)")
            return K._load_solver(blob)
    err(f"start state: {dep} recomputed in this process")
    s, d, fail = solve_cell(dep, save_final=False, ckpt_on=False)
    if s is None:
        raise RuntimeError(f"start-state cell {dep} failed: {fail}")
    return s


def gate_ok(gate):
    """True if the coarse k-omega cell's committed log says its stop test was met."""
    p = os.path.join(HERE, f"turbmom_sep_{gate}.log")
    return os.path.exists(p) and "stop test met: yes" in open(p).read()


def describe(cell):
    case, model, grid = parse(cell)
    if case == "step":
        g = f"TMR level {grid}, rans2d with the default linear solver"
    elif case == "hill":
        g = f"{HILL_GRIDS[grid][0]}x{HILL_GRIDS[grid][1]} algebraic grid, rans2d_curv"
    else:
        g = f"TMR {HUMP_GRIDS[grid]}, rans2d_curv"
    dep, gate = CELLS[cell]
    st = "uniform flow" if dep is None else f"final state of cell {dep}"
    return f"{CASE_NAME[case]}, {MODEL_NAME[model]}, {g}; start: {st}" + (
        f"; run only if cell {gate} met its stop test" if gate else "")


def y1plus(s, case, grid):
    """First-cell centre distance in wall units along the lower wall: (max, median). Step: floor x > 0. Hill and
    hump: the whole lower wall (curvilinear: nearest-wall distance of the first cell row). Printed only (judge C4)."""
    if case == "step":
        xf, yf, xc, yc = step_geometry(grid)
        tau = s.wall_shear("S")[xc > 0]
        y1 = 0.5 * s.dy[0] * np.ones_like(tau)
    else:
        tau = s.wall_shear("S")[2]
        y1 = np.asarray(s.wall_dist).reshape(s.nx, s.ny)[:, 0]
    yp = y1 * np.sqrt(np.abs(tau)) / s.nu
    return float(np.max(yp)), float(np.median(yp))


def main(cell):
    case, model, grid = parse(cell)
    print(f"R114 cell {cell}: {describe(cell)}")
    gate = CELLS[cell][1]
    if gate is not None and not gate_ok(gate):
        print(f"status: not attempted (cell {gate} did not meet its stop test)")
        print("stop test met: no")
        return
    s, d, fail = solve_cell(cell, save_final=os.environ.get("CKPT") == "1")
    if fail is not None:
        print(f"status: {fail}")
        print("stop test met: no")
        return
    hist = s.history[-1]
    if case == "step":
        r = step_results(s, grid, d)
        print(f"grid {r['grid']}  value x_r/H {r['value']:.4f}")
        print("floor wall-shear sign changes x/H: " + " ".join(f"{z:.3f}" for z in r["zeros"]))
        stop = d["caps_ok"] and hist[0] < TOL and hist[1] < TOL and r["finite"]
    elif case == "hill":
        r = HI.results(s)
        finite = bool(np.all(np.isfinite(r["cf"])))
        print(f"grid {s.nx}x{s.ny}  value x_reat/H {r['reat']:.4f}  x_sep/H {r['sep']:.4f}")
        print("wall-shear zeros x/H: " + " ".join(f"{z:.3f}" for z in r["zeros"]))
        print(f"U_b {r['ub']:.6f}  body force {r['fx']:.6f}  body-force loop ended on its own test: "
              f"{'yes' if d['loop_ok'] else 'no'}")
        stop = d["loop_ok"] and d["caps_ok"] and hist[0] < TOL and hist[1] < TOL and finite
    else:
        r = HU.results(s)
        finite = bool(np.all(np.isfinite(r["cf"])))
        print(f"grid {s.nx}x{s.ny}  value L_b/c {r['reat'] - r['sep']:.4f}  x_sep/c {r['sep']:.4f}"
              f"  x_reat/c {r['reat']:.4f}")
        print(f"C_f sign changes in 0.3-1.6: {r['nzero']}  inflow speed {r['uin']:.4f}")
        stop = d["caps_ok"] and hist[0] < TOL and hist[1] < TOL and finite
    ymax, ymed = y1plus(s, case, grid)
    print(f"first-cell y1+ on the lower wall: max {ymax:.3f}  median {ymed:.3f}")
    print(f"status: ok  iters {d['it']}  final dvel {hist[0]:.1e}  dturb {hist[1]:.1e}")
    print(f"stop test met: {'yes' if stop else 'no'}")
