"""UNFINISHED (2026-12-11): moved out of validation/ because it has no log. Its only full run was killed after the
step and hill cases; see reports/turbmom_ops/scorecard_sep.md ("How to finish"). Split it into per-case validation
scripts with their own logs before any number from it is published.

Separated-flow benchmark rows (progress family "sep") scored for the REFERENCE models: Spalart-Allmaras (SA-noft2)
and Wilcox k-omega 2006. No project rule, no tuning: the bands are the frozen ones in
reports/turbmom_ops/progress_benchmark.json (family "sep", "targets"). Write-up: reports/turbmom_ops/scorecard_sep.md.

Cases (each on a primary and a coarse grid; the coarse grid is the grid check):
  backward-facing step  rans2d.py + rans2d_fast (eta 1e-3), Cartesian TMR set-up of
                        validation/turbmom_rans2d_backstep.py (Re_H 36000, inflow at x/H = -110); TMR level 2
                        (424x224, primary) and level 3 (212x112, coarse); momentum pseudo-time CFL 200.
  NASA hump             rans2d_curv.py on the TMR grids 409x109 (primary, started from the coarse solution) and
                        205x55 (coarse); set-up of validation/turbmom_rans2d_curv_hump_common.py (total-pressure
                        inflow, static-pressure outflow, slip top wall, Re_c 936000).
  periodic hill         rans2d_curv.py on the algebraic grid of validation/turbmom_rans2d_curv_hill_common.py,
                        192x128 (primary, started from the coarse solution) and 96x64 (coarse); Re_H 10595 with U_b
                        over the crest section brought to 1 by rescaling the body force.
  NACA 4412, cylinder   no solver (see the notes printed with the table).
The SA runs use exactly the settings of the published solver scripts (so their values reproduce those logs). The
k-omega runs use rans2d.KOmega2006 / rans2d_curv.KOmega2006 (stress limiter on; the curvilinear port matches rans2d
on a Cartesian channel to solver tolerance, validation/turbmom_rans2d_curv_komega_channel.log) on the same grids,
with the TMR free-stream values for two-equation models (k = 9e-9 a^2, omega = 1e-6 rho a^2/mu, i.e. mu_t/mu = 0.009)
at the TMR Mach number of each case. Each k-omega run starts from the converged SA solution on the same grid
(kw_start) and uses one iteration recipe for all cases (KW_* below: turbulence pseudo-time CFL 1, nu_t relaxation
0.3, momentum pseudo-time CFL 50, Anderson depth 8); started from uniform flow, the hump diverged in the start-up
phase and the step limit-cycled with the SA recipe. Start state and pseudo-time steps change the iteration path, not
the converged discrete solution. The k-omega primary grid is run only if the k-omega coarse run meets its stop test
(kw_pair); a diverged run (singular factor) is caught and reported without a value.

Stop test of every run: the solver's own exit test, i.e. the relative velocity change per outer iteration and the
relative change of the turbulence scalars both below 1e-8 before the iteration cap (step: 4000; hump: 1500 in the
start-up phase at 1e-6, 2000 in the final phase; hill: 3000 per solve; k-omega: 4000 per solve), and for the hill also the body-force loop
ending on its own test (|U_b - 1| < 1e-5 before the final tight solve) within its 12 rounds.

Usage: python tools/unfinished/scorecard_sep_unfinished.py [case ...]  (cases: step hump hill; default all). The full run
takes about 5.2 h on one core (measured 2026-12-11: step 2.2 h, hill 2.9 h; the hump was not reached). Split it per case before use; timings go to stderr.
"""
import os
import sys
import time
import warnings

import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "validation"))
sys.path.insert(0, os.path.join(ROOT, "src"))
from turbmom import rans2d as R  # noqa: E402
from turbmom import rans2d_curv as C  # noqa: E402
import turbmom_rans2d_backstep as B  # noqa: E402
import turbmom_rans2d_curv_hump_common as HU  # noqa: E402
import turbmom_rans2d_curv_hill_common as HI  # noqa: E402

TOL = 1e-8
MODELS = ("sa", "kw")
LABEL = {"sa": "S-A", "kw": "k-w 2006"}
# k-omega iteration recipe, the same for every case (iteration path only; the converged state does not depend on it):
# turbulence pseudo-time CFL, nu_t relaxation, momentum pseudo-time CFL, iteration cap per solve. Each k-omega run
# starts from the converged SA solution on the same grid (kw_start). SA keeps the published scripts' settings.
KW_CFL, KW_RELAX, KW_MCFL, KW_ITERS = 1.0, 0.3, 50.0, 4000


def tmr_kw_freestream(mach, re_per_length):
    """TMR free-stream values for two-equation models in units U_inf = 1, length = grid unit: k = 9e-9 a^2,
    omega = 1e-6 rho a^2 / mu (so mu_t/mu = 0.009)."""
    a2 = 1.0 / mach**2
    return 9e-9 * a2, 1e-6 * a2 * re_per_length


def kw_start(sa, kw, w_floor):
    """Start state of a k-omega run from a converged SA solution on the same grid: u, v, p copied; omega from local
    equilibrium of production and dissipation (P_k = nu_t S^2 = beta* k omega with nu_t = k/omega gives omega =
    sqrt(S^2/beta*)), floored at the free-stream value; k = nu_t(SA) omega. Iteration path only."""
    g = sa.grads()
    nut = sa.closure.nut(sa, sa.st, g)
    w = np.maximum(np.sqrt(np.maximum(g["S2"], 0.0) / 0.09), w_floor)
    k = np.maximum(nut * w, 1e-20)
    kw.set_state(np.concatenate([sa.u, sa.v, sa.p, k.ravel(), w.ravel()]))


def attempt(fn, *a, **k):
    """Run one solve; a diverged run (singular factor or non-finite state) returns (None, record without value)."""
    try:
        return fn(*a, **k)
    except (RuntimeError, FloatingPointError, ValueError, np.linalg.LinAlgError) as e:
        print(f"  [run failed: {type(e).__name__}: {e}]", file=sys.stderr)
        return None, dict(value=float("nan"), it=0, hist=(float("nan"), float("nan")), stop=False, grid="-",
                          failed=f"diverged ({type(e).__name__}: {e})")


def kw_pair(run_coarse, run_prim):
    """k-omega on the coarse grid first; the primary grid is attempted only if the coarse run meets its stop test
    (a non-converged or diverged coarse run already marks the cell *, and the primary grid costs 3-4x more)."""
    sc, coarse = attempt(run_coarse)
    if coarse["stop"]:
        _, prim = attempt(run_prim)
    else:
        prim = dict(value=float("nan"), it=0, hist=(float("nan"), float("nan")), stop=False, grid="-",
                    failed="not attempted: the coarse k-omega run did not meet its stop test")
    return dict(coarse=coarse, prim=prim)


def met(hist):
    return bool(hist[0] < TOL and hist[1] < TOL)


def verbose(n):
    return n if os.environ.get("SEP_VERBOSE") else False


# ------------------------------------------------------------------------------------------------ step
STEP_MACH = 0.128


def step_run(level, model, start=None):
    """The Cartesian TMR step of turbmom_rans2d_backstep.run with rans2d_fast and momentum CFL 200 (identical calls
    for SA, as turbmom_rans2d_backstep_l2.py); k-omega with the recipe above, started from the SA solution."""
    from turbmom import rans2d_fast
    xf = np.loadtxt(os.path.join(B.DATA, f"grid_{level}levdn_x.txt"))
    yf = np.loadtxt(os.path.join(B.DATA, f"grid_{level}levdn_y.txt"))
    xf = xf[np.searchsorted(xf, B.X0 - 1e-9):]
    nu = 1.0 / B.RE
    nx, ny = len(xf) - 1, len(yf) - 1
    xc, yc = 0.5 * (xf[1:] + xf[:-1]), 0.5 * (yf[1:] + yf[:-1])
    solid = (xc[:, None] < 0) & (yc[None, :] < 1)
    k0, w0 = tmr_kw_freestream(STEP_MACH, B.RE)
    if model == "sa":
        scal, closure, relax = {"nut": np.full(ny, 3 * nu)}, R.SA(cfl=3.0), 0.3
    else:
        scal, closure, relax = {"k": np.full(ny, k0), "w": np.full(ny, w0)}, R.KOmega2006(cfl=KW_CFL), KW_RELAX
    W = R.Side(np.where(yc > 1, R.INLET, R.WALL), np.where(yc > 1, 1.0, 0.0), np.zeros(ny), scal)
    s = R.Solver(xf, yf, nu, W=W, E=R.Side.uniform(ny, R.OUTLET), S=R.Side.uniform(nx, R.WALL),
                 N=R.Side.uniform(nx, R.WALL), solid=solid, closure=closure, nut_relax=relax)
    rans2d_fast.install(s, eta=1e-3)
    if start is not None:
        kw_start(start, s, w0)
    t = time.time()
    iters = 4000 if model == "sa" else KW_ITERS
    it = s.solve(iters=iters, tol=TOL, anderson=8, cfl=200.0 if model == "sa" else KW_MCFL, verbose=verbose(200))
    print(f"  [step level {level} {model}: {nx}x{ny}, {it} it, {time.time() - t:.0f} s]", file=sys.stderr)
    cf = 2 * s.wall_shear("S")
    m = xc > 0
    z = B.zeros(xc[m], cf[m])
    xr = [x for x in z if 0.5 < x < 30]
    finite = bool(np.all(np.isfinite(cf)))
    return s, dict(value=max(xr) if xr and finite else float("nan"), zeros=z[:6], it=it,
                   hist=s.history[-1], stop=met(s.history[-1]) and it < iters and finite, grid=f"{nx}x{ny}")


def case_step():
    out = {}
    sc, out_sc = step_run("3", "sa")
    sp_, out_sp = step_run("2", "sa")
    out["sa"] = dict(coarse=out_sc, prim=out_sp)
    out["kw"] = kw_pair(lambda: step_run("3", "kw", start=sc), lambda: step_run("2", "kw", start=sp_))
    return out


# ------------------------------------------------------------------------------------------------ hump
HUMP_MACH = 0.1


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


def hump_run(name, model, start=None):
    """SA: turbmom_rans2d_curv_hump_common.run (identical calls; start = the coarser SA solution or None).
    k-omega: start = the SA solution on the same grid; one phase with the total-pressure inflow, recipe above."""
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    s = hump_solver(name, model)
    t = time.time()
    ok1, it1 = True, 0
    if model == "sa":
        if start is None:
            s.u[:] = 1.0
            s.set_state(s.get_state())
            it1 = s.solve(iters=1500, tol=1e-6, cfl=lambda k: min(50.0, 1.05**k), anderson=8, anderson_start=100,
                          verbose=verbose(50))
            ok1 = it1 < 1500
        else:
            HU.prolong(start, s)
        s.p0_relax = 0.1
        s.closure.cfl, s.nut_relax = 10.0, 0.5
        cap = 2000
    else:
        for cu, cv, ci, gi, n, p0 in s._p0in:              # inflow speed from the SA solution
            s.muvp.slots[cu], s.muvp.slots[cv] = start.muvp.slots[cu], start.muvp.slots[cv]
        kw_start(start, s, tmr_kw_freestream(HUMP_MACH, 1.0 / HU.NU)[1])
        s.p0_relax = 0.1
        cap = KW_ITERS
    it2 = s.solve(iters=cap, tol=TOL, cfl=50.0 if model == "sa" else KW_MCFL, anderson=8, verbose=verbose(50))
    print(f"  [hump {name} {model}: phase 1 {it1} it, phase 2 {it2} it, {time.time() - t:.0f} s]", file=sys.stderr)
    r = HU.results(s)
    finite = bool(np.all(np.isfinite(r["cf"])))
    return s, dict(value=r["reat"] - r["sep"], sep=r["sep"], reat=r["reat"], nzero=r["nzero"], it=it1 + it2,
                   hist=s.history[-1], stop=ok1 and it2 < cap and met(s.history[-1]) and finite, grid=name,
                   uin=r["uin"])


def case_hump():
    sc, out_sc = hump_run("205x55", "sa")
    sp_, out_sp = hump_run("409x109", "sa", start=sc)
    return dict(sa=dict(coarse=out_sc, prim=out_sp),
                kw=kw_pair(lambda: hump_run("205x55", "kw", start=sc), lambda: hump_run("409x109", "kw", start=sp_)))


# ------------------------------------------------------------------------------------------------ hill
HILL_GRIDS = ((96, 64, 2e-3), (192, 128, 1e-3))


def inject(sc, sf):
    """Coarse solution into the next finer nested grid (each coarse cell covers 2 x 2 fine cells)."""
    out = []
    for a in [sc.u, sc.v, sc.p] + [sc.st[n].ravel() for n in sc.closure.names]:
        a = a.reshape(sc.nx, sc.ny)
        out.append(np.repeat(np.repeat(a, 2, 0), 2, 1).ravel())
    return np.concatenate(out)


def hill_run(nx, ny, dy1, model, start=None):
    """SA: turbmom_rans2d_curv_hill_common.run (identical calls; start = the coarser SA solution or None), also
    returning whether the body-force loop ended on its own test. k-omega: start = the SA solution on the same grid
    (same body force), then the same force loop with the recipe above."""
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    X, Y = HI.grid(nx, ny, dy1)
    nu = 1.0 / HI.RE
    closure = C.SA(cfl=3.0) if model == "sa" else C.KOmega2006(cfl=KW_CFL)
    s = C.Solver(X, Y, nu=nu, S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.WALL), periodic_x=True,
                 fx=0.0075, closure=closure, nut_relax=0.3 if model == "sa" else KW_RELAX, lu_reuse=10,
                 lin_tol=1e-10)
    if model == "kw":
        s.fx = start.fx
        kw_start(start, s, 1e-3)
    elif start is None:
        s.u[:] = 1.0
        s.set_state(s.get_state())
    else:
        s.fx = start.fx
        s.set_state(inject(start, s))
    t = time.time()
    it, loop_ok, caps_ok = 0, False, True
    cap = 3000 if model == "sa" else KW_ITERS
    for k in range(12):
        last = abs(HI.bulk(s) - 1.0) < 1e-5 and k > 0
        tol = TOL if last else 1e-6
        if model == "sa":
            first = start is None and k == 0
            if not first:
                s.closure.cfl, s.nut_relax = 10.0, 0.5
            n = s.solve(iters=cap, tol=tol, cfl=(lambda q: min(50.0, 1.05**q)) if first else 50.0,
                        anderson=8, anderson_start=100 if first else 0, verbose=verbose(100))
        else:
            n = s.solve(iters=cap, tol=tol, cfl=KW_MCFL, anderson=8, verbose=verbose(100))
        it += n
        caps_ok &= n < cap
        if last:
            loop_ok = True
            break
        s.fx *= HI.bulk(s) ** -2
    print(f"  [hill {nx}x{ny} {model}: {it} it, {time.time() - t:.0f} s, U_b {HI.bulk(s):.6f}]", file=sys.stderr)
    r = HI.results(s)
    finite = bool(np.all(np.isfinite(r["cf"])))
    return s, dict(value=r["reat"], sep=r["sep"], zeros=r["zeros"], ub=r["ub"], fx=r["fx"], it=it,
                   hist=s.history[-1], stop=loop_ok and caps_ok and met(s.history[-1]) and finite,
                   grid=f"{nx}x{ny}")


def case_hill():
    (nxa, nya, da), (nxb, nyb, db) = HILL_GRIDS
    sc, out_sc = hill_run(nxa, nya, da, "sa")
    sp_, out_sp = hill_run(nxb, nyb, db, "sa", start=sc)
    return dict(sa=dict(coarse=out_sc, prim=out_sp),
                kw=kw_pair(lambda: hill_run(nxa, nya, da, "kw", start=sc),
                           lambda: hill_run(nxb, nyb, db, "kw", start=sp_)))


# ------------------------------------------------------------------------------------------------ table
ROWS = [
    ("step", "backward-facing step x_r (Driver & Seegmiller, Re_H 36000)", "x_r/H", (6.0, 6.6), "TMR-verified"),
    ("hill", "periodic hill x_reat (Re_H 10595)", "x_reat/H", (4.4, 4.8), "no code ref."),
    ("hump", "NASA hump bubble length (Re_c 936000)", "L_b/c = x_reat - x_sep", (0.40, 0.49), "TMR-verified"),
    ("naca", "NACA 4412 x_sep (alpha 13.87 deg, Re 1.52e6)", "x_sep/c, upper surface", (0.78, 0.87), "no solver"),
    ("cyl", "circular cylinder L_r (Re_D 3900)", "L_r/D", (1.3, 1.6), "no solver"),
]
CASES = {"step": case_step, "hump": case_hump, "hill": case_hill}


def cell(res, band):
    if res is None:
        return "–"
    p, c = res["prim"], res["coarse"]
    v = p["value"]
    if not np.isfinite(v):
        return "no value *"
    s = f"{v:.3f}"
    if not (np.isfinite(c["value"]) and abs(v / c["value"] - 1) <= 0.02):
        s += "†"
    if not (p["stop"] and c["stop"]):
        s += "*"
    return s + (" ✓" if band[0] <= v <= band[1] else " ✗")


def fmt_run(r):
    if "failed" in r:
        return r["failed"]
    return (f"{r['grid']}: {r['value']:.4f} ({r['it']} it, final change {r['hist'][0]:.1e} / {r['hist'][1]:.1e},"
            f" stop test {'met' if r['stop'] else 'NOT met'})")


def main():
    want = sys.argv[1:] or ["step", "hill", "hump"]
    out = {}
    for key in ("step", "hill", "hump"):
        if key not in want:
            continue
        t = time.time()
        res = CASES[key]()
        for m in MODELS:
            out[(key, m)] = res[m]
        print(f"[{key} done in {time.time() - t:.0f} s]", file=sys.stderr)
    print("Separated-flow benchmark (family 'sep'): reference models on the frozen bands of"
          " reports/turbmom_ops/progress_benchmark.json")
    print("  S-A = Spalart-Allmaras SA-noft2; k-w 2006 = Wilcox (2006) k-omega with stress limiter; primary grid value")
    print("cell: value, * = a solver stop test was not met, † = primary and coarse differ by more than 2%,"
          " ✓/✗ = inside/outside the band; – = the model/solver cannot run the row (see notes)")
    print("Flag: TMR-verified = the solver reproduces the CFL3D SA solution of this case (rans2d.md, rans2d_curv.md);"
          " no code ref. = runs, no solver-vs-solver reference; no solver = cannot run")
    print()
    print(f"| Row | Quantity | Target | Flag | {LABEL['sa']} | {LABEL['kw']} |")
    print("|---|---|---|---|---|---|")
    for key, name, qty, band, flag in ROWS:
        cells = [cell(out.get((key, m)), band) if key in CASES and key in want else "–" for m in MODELS]
        print(f"| {name} | {qty} | {band[0]:.2f}-{band[1]:.2f} | {flag} | {cells[0]} | {cells[1]} |")
    print()
    print("Notes")
    for key, name, qty, band, flag in ROWS:
        if key not in CASES or key not in want:
            continue
        for m in MODELS:
            res = out[(key, m)]
            p, c = res["prim"], res["coarse"]
            ch = p["value"] / c["value"] - 1 if np.isfinite(p["value"]) and np.isfinite(c["value"]) else float("nan")
            print(f"  {name.split(' (')[0]}, {LABEL[m]}: primary {fmt_run(p)}; coarse {fmt_run(c)};"
                  f" grid change {ch:+.2%}")
            if key == "hump":
                for r in (r_ for r_ in (p, c) if "failed" not in r_):
                    print(f"      {r['grid']}: x_sep/c {r['sep']:.4f}, x_reat/c {r['reat']:.4f},"
                          f" C_f sign changes in 0.3-1.6: {r['nzero']}, inflow speed {r['uin']:.4f}")
            if key == "hill":
                for r in (r_ for r_ in (p, c) if "failed" not in r_):
                    print(f"      {r['grid']}: x_sep/H {r['sep']:.4f}, wall-shear zeros"
                          f" {' '.join(f'{z:.3f}' for z in r['zeros'])}, U_b {r['ub']:.6f}, body force {r['fx']:.6f}")
            if key == "step":
                for r in (r_ for r_ in (p, c) if "failed" not in r_):
                    print(f"      {r['grid']}: floor wall-shear sign changes x/H {' '.join(f'{z:.3f}' for z in r['zeros'])}")
    print("  NACA 4412 and circular cylinder: '–' for both models. rans2d is Cartesian (no curved walls); rans2d_curv is a")
    print("    single structured block without a C-grid branch cut or far-field boundary (needed for the airfoil) and is")
    print("    steady only (the cylinder's mean recirculation length is an average over vortex shedding: needs URANS or")
    print("    scale-resolving simulation). See reports/turbmom_ops/rans2d_curv.md.")
    print("  Step: Cartesian version of the TMR case (inflow at x/H = -110, incompressible; TMR runs M 0.128); the band is")
    print("    the experiment's (Driver & Seegmiller 1985), not the CFL3D value (SA 6.07 on the second-finest TMR grid).")
    print("  Hump: incompressible equivalent of CFL3D's boundary conditions (M 0.1); CFL3D SA on 817x217 gives x_sep/c")
    print("    0.6609, x_reat/c 1.2667, L_b/c 0.606 (data/tmr_hump).")
    print("  Hill: our own algebraic grid; no committed solver-vs-solver reference. Set-up checked against")
    print("    data/periodic_hill_breuer2009 (Re_H on the crest-section bulk velocity, ERCOFTAC polynomial contour,")
    print("    height 3.035H vs Krank et al. 3.036H, mass flow held by the body-force loop). Two-dimensional RANS.")
    print("  k-omega: Wilcox's omega = 6 nu/(beta d^2) held in the wall cells makes the solution depend on the first-cell")
    print("    height (rans2d.md, channel row 2b); the grids are those of the SA runs, not refined for k-omega.")


if __name__ == "__main__":
    main()
