"""Shared set-up for the NASA TMR 2-D wall-mounted hump runs of the curvilinear solver (imported, not a log script).

Case (TMR 2DWMH, no plenum; data/tmr_hump/README.md): Glauert-Goldschmied hump, chord c = 1, Re_c = 936,000,
TMR grid "hump2newtop_noplenumZ" (409x109; the 205x55 and 103x28 levels are exactly every 2nd / 4th point).
Boundaries as in the TMR neutral map file: bottom (j = 1) viscous wall over the whole length (from the inflow plane
x = -6.39 to the outflow x = 4), top (contoured to mimic the end-plate blockage) slip wall, inflow at total
pressure, outflow at static pressure. CFL3D's inflow Pt/p_inf = 1.0070 is the free-stream total pressure at
M = 0.1 and its outflow p/p_inf = 0.99962 is 0.0543 free-stream dynamic pressures below p_inf; incompressibly
(U_inf = 1, rho = 1, p_out = 0) the outlet-core speed of an isentropic core is U = 1.02765 (from the compressible
relations at M = 0.1), so the inflow total pressure is p0 = U^2 / 2 = 0.52803 and the free-stream static pressure
is p_inf = p0 - 1/2. C_p = (p - p_inf) / (1/2), C_f = tau_w / (1/2). SA-noft2 with nu~/nu = 3 at the inflow (TMR).

Start-up: uniform u = 1, nu~ = 3 nu; phase 1 with a fixed inflow speed 1.0 (pseudo-time CFL ramp 1.05^k up to 50,
Anderson depth 8 from iteration 100) until the iteration change is below 1e-6; phase 2 switches the total-pressure
inflow on (speed relaxed by p0_relax = 0.1 per iteration; SA pseudo-time CFL 10 and nu_t relaxation 0.5 instead
of 3 and 0.3) and iterates to 1e-8 (rans2d's convergence measure). The finer
grid starts from the coarser solution (injection: each coarse cell covers 2 x 2 fine cells). Linear solves: LU factor
reused for up to 10 outer iterations as the preconditioner of GMRES (relative residual 1e-10); same fixed point.
"""
import os
import sys
import time
import warnings

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import rans2d_curv as C  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "tmr_hump")
NU = 1.0 / 936000.0
U_OUT = 1.02765
P0 = 0.5 * U_OUT**2
P_INF = P0 - 0.5
LEVELS = {"103x28": 4, "205x55": 2, "409x109": 1}


def grid(name):
    X, Y = C.read_plot3d_2d(os.path.join(DATA, "hump2newtop_noplenumZ409x109.p2dfmt.gz"))
    k = LEVELS[name]
    return X[::k, ::k], Y[::k, ::k]


def solver(name, p0_relax=0.0):
    X, Y = grid(name)
    nx, ny = X.shape[0] - 1, X.shape[1] - 1
    return C.Solver(X, Y, nu=NU, W=C.CSide.uniform(ny, C.INLET, u=1.0, p0=P0, nut=3 * NU),
                    E=C.CSide.uniform(ny, C.OUTLET), S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.SYM),
                    closure=C.SA(cfl=3.0), nut_relax=0.3, p0_relax=p0_relax, lu_reuse=10, lin_tol=1e-10)


def prolong(sc, sf):
    """Inject a coarse solution into the next finer (nested) grid; the inflow speed is copied too."""
    nxc, nyc = sc.nx, sc.ny
    out = []
    for a in (sc.u, sc.v, sc.p, sc.st["nut"].ravel()):
        a = a.reshape(nxc, nyc)
        out.append(np.repeat(np.repeat(a, 2, 0), 2, 1).ravel())
    q = sc.muvp.slots[0] / 2.0              # inflow speed (vertical inflow plane, outward normal -x)
    for cu, cv, ci, gi, n, p0 in sf._p0in:
        sf.muvp.slots[cu], sf.muvp.slots[cv] = -2 * q * n[0], -2 * q * n[1]
    sf.set_state(np.concatenate(out))


def run(name, start=None, log=sys.stderr):
    """Converge one grid level; returns the solver, total iterations and wall time (s)."""
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    s = solver(name, p0_relax=0.0)
    t = time.time()
    if start is None:
        s.u[:] = 1.0
        s.set_state(s.get_state())
        it1 = s.solve(iters=1500, tol=1e-6, cfl=lambda k: min(50.0, 1.05**k), anderson=8, anderson_start=100,
                      verbose=50)
    else:
        prolong(start, s)
        it1 = 0
    s.p0_relax = 0.1
    s.closure.cfl, s.nut_relax = 10.0, 0.5          # warm phase: larger SA pseudo-time step
    it2 = s.solve(iters=2000, tol=1e-8, cfl=50.0, anderson=8, verbose=50)
    dt = time.time() - t
    print(f"[{name}] phase 1 {it1} it, phase 2 {it2} it, {dt:.0f} s, {dt / max(it1 + it2, 1):.2f} s/it,"
          f" linear solves {s.lin_stats}", file=log)
    return s, it1 + it2, dt


def zero_crossings(x, f):
    k = np.flatnonzero(np.sign(f[1:]) != np.sign(f[:-1]))
    return x[k] - f[k] * (x[k + 1] - x[k]) / (f[k + 1] - f[k])


def results(s):
    x, _, tau = s.wall_shear("S")
    cf = 2.0 * tau
    xp, pw = s.wall_pressure("S")
    cp = (pw - P_INF) / 0.5
    m = (x > 0.3) & (x < 1.6)
    z = zero_crossings(x[m], cf[m])
    zl = zero_crossings(x[(x > -0.1) & (x < 0.1)], cf[(x > -0.1) & (x < 0.1)])
    return dict(x=x, cf=cf, cp=cp, sep=z[0] if len(z) else np.nan, reat=z[-1] if len(z) else np.nan,
                nzero=len(z), le_bubble=zl, uin=s.muvp.slots[0] / 2.0, hist=s.history[-1])


def cfl3d():
    cf = np.loadtxt(os.path.join(DATA, "nasahump_cfl3d_cf_noplenum_sa.dat"), skiprows=3)
    cp = np.loadtxt(os.path.join(DATA, "nasahump_cfl3d_cp_noplenum_sa.dat"), skiprows=4)
    cp[:, 1] += 0.015                     # undo the -0.015 display shift stated in the file header
    m = (cf[:, 0] > 0.3) & (cf[:, 0] < 1.6)
    z = zero_crossings(cf[m, 0], cf[m, 1])
    return dict(cf=cf, cp=cp, sep=z[0], reat=z[-1])


def report(name, r, ref, out=sys.stdout):
    print(f"\n  grid {name}: inflow speed {r['uin']:.4f}; final change dvel {r['hist'][0]:.1e}, nu~ {r['hist'][1]:.1e}",
          file=out)
    print(f"    separation x/c {r['sep']:.4f} (CFL3D {ref['sep']:.4f}, {r['sep'] / ref['sep'] - 1:+.2%});"
          f" reattachment x/c {r['reat']:.4f} (CFL3D {ref['reat']:.4f}, {r['reat'] / ref['reat'] - 1:+.2%});"
          f" C_f sign changes in 0.3-1.6: {r['nzero']}", file=out)
    print(f"    {'x/c':>6} {'C_f':>9} {'C_f CFL3D':>9} {'C_p':>7} {'C_p CFL3D':>9}", file=out)
    for xs in (-2.14, -1.0, 0.0, 0.25, 0.5, 0.65, 0.8, 1.0, 1.2, 1.5, 2.0):
        cf = np.interp(xs, r["x"], r["cf"])
        cfr = np.interp(xs, ref["cf"][:, 0], ref["cf"][:, 1])
        cp = np.interp(xs, r["x"], r["cp"])
        cpr = np.interp(xs, ref["cp"][:, 0], ref["cp"][:, 1])
        print(f"    {xs:6.2f} {cf:9.6f} {cfr:9.6f} {cp:7.4f} {cpr:9.4f}", file=out)
