"""Shared set-up for the NASA TMR NACA 4412 runs (case 2DN44) of the curvilinear solver (imported, not a log script).

Case (data/tmr_naca4412/README.md): NACA 4412 (sharp trailing edge), chord 1, alpha = 13.87 deg, Re_c = 1.52e6,
fully turbulent SA-noft2 with nu~/nu = 3 in the free stream, TMR single-block C-grid (449x129; the 225x65 and
113x33 levels are every 2nd / 4th point), far field at 100 chords. Incompressible (rho = 1, U_inf = 1, p_inf = 0);
the references are compressible codes at M = 0.09.

Boundaries (src/turbmom/rans2d_airfoil.py): airfoil = viscous wall; wake cut = one-to-one connection (CUT); outer
boundary = far field (inflow faces: fixed velocity; outflow faces: fixed static pressure; chosen by the sign of
U_inf . n). With VORTEX = True the far-field velocity and pressure include a point vortex at the quarter chord
whose circulation follows the current lift (Gamma = C_L/2, relaxed by 0.2 per outer iteration).

Numerics (options of rans2d_curv.Solver; the defaults used by the hump, hill and channel scripts are unchanged):
  * dc_implicit, dc_kappa = 1/3: momentum convection by the unlimited kappa = 1/3 upwind-biased scheme (as CFL3D
    on this case), assembled in the matrix instead of a lagged deferred correction;
  * implicit_skew: the Rhie-Chow pressure-gradient term, the face pressure and face velocity skew corrections, the
    non-orthogonal diffusion and the nu_t transpose stress in the matrix instead of lagged (same discrete
    equations; the lagged forms diverge on the thin, skewed cells at the trailing edge and in the far wake);
  * p_extrap = "line": wall and inflow ghost pressure by linear extrapolation along the grid line (a fixed row of
    the ghost map instead of a lagged cell gradient);
  * linear solves: SuperLU factor reused for 20 outer iterations as the GMRES preconditioner (lin_tol 1e-8).
Start: uniform free stream; phase 1 first-order convection (150 iterations, pseudo-time CFL ramp 1.05^k up to 50,
Anderson depth 8 from iteration 50); phase 2 second order (CFL 50, Anderson 8) for a fixed number of outer
iterations (``N2``) or until the change falls below 1e-8. The iteration spread of each reported number over the last
100 iterations is logged.

Post-processing: C_L, C_D (pressure + viscous, chord 1, normal / parallel to the free stream); surface C_p and C_f
(C_f > 0 for flow towards the trailing edge); x_sep/c = first + to - zero of the upper-surface C_f downstream of
x/c = 0.3. References: CFL3D SA on the 897x257 grid (files in data/tmr_naca4412) and the forces on the TMR page.
"""
import os
import sys
import time
import warnings

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))
from turbmom import rans2d_airfoil as A  # noqa: E402
from turbmom import rans2d_curv as C  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "tmr_naca4412")
ALPHA = 13.87
NU = 1.0 / 1.52e6
LEVELS = {"113x33": 4, "225x65": 2, "449x129": 1}
REF = dict(CL=1.7210, CD=0.02861, CDp=0.02156, CDv=0.007042)          # CFL3D, TMR SA page, 897x257
REF_FUN3D = dict(CL=1.7170, CD=0.02947, CDp=0.02246, CDv=0.007006)
OPTS = dict(implicit_skew=True, p_extrap="line", dc_implicit=True, dc_kappa=1.0 / 3.0, lu_reuse=20,
            lin_tol=1e-8, lin_maxit=30, nut_relax=0.3)


def grid(name):
    X, Y = C.read_plot3d_2d(os.path.join(DATA, "n4412_449-129.p2dfmt.gz"))
    k = LEVELS[name]
    return X[::k, ::k], Y[::k, ::k]


def airfoil(name, vortex=True):
    X, Y = grid(name)
    ff = A.FarField(ALPHA, NU, vortex=vortex)
    return A.Airfoil(X, Y, ALPHA, NU, C.SA(cfl=3.0), farfield=ff, second_order=False, **OPTS)


def run(name, vortex=True, n1=150, n2=500, log=sys.stderr):
    """Converge one grid level from the free stream; returns the Airfoil, the iteration counts, the wall time
    and the per-iteration history (C_L, C_D, x_sep) of phase 2."""
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    af = airfoil(name, vortex)
    s = af.sol
    af.freestream_init()
    t = time.time()
    it1 = s.solve(iters=n1, tol=1e-6, cfl=lambda k: min(50.0, 1.05**k), anderson=8, anderson_start=50)
    s.second_order = True
    hist = []

    def mon(sol, it, res):
        f = af.forces()
        hist.append((f["CL"], f["CD"], af.separation()["xsep"]))
        if it % 50 == 0:
            print(f"  [{name}] it {it} dvel {res[0]:.2e} dturb {res[1]:.2e} CL {f['CL']:.4f} xsep {hist[-1][2]:.4f}"
                  f" {time.time() - t:.0f} s", file=log, flush=True)
    it2 = s.solve(iters=n2, tol=1e-8, cfl=50.0, anderson=8, monitor=mon)
    dt = time.time() - t
    print(f"[{name}] phase 1 {it1} it, phase 2 {it2} it, {dt:.0f} s, linear solves {s.lin_stats}", file=log)
    return af, (it1, it2), dt, np.array(hist)


def zero_crossings(x, f):
    k = np.flatnonzero(np.sign(f[1:]) != np.sign(f[:-1]))
    return x[k] - f[k] * (x[k + 1] - x[k]) / (f[k + 1] - f[k])


def cfl3d():
    cf = np.loadtxt(os.path.join(DATA, "n4412_cfl3d_cfupper_sa.dat"), skiprows=2)
    cp = np.loadtxt(os.path.join(DATA, "n4412_cfl3d_cp_sa.dat"), skiprows=2)
    m = cf[:, 0] > 0.3
    z = zero_crossings(cf[m, 0], cf[m, 1])
    # C_p file: one pass around the airfoil from the trailing edge; split at the leading edge (min x)
    k = int(np.argmin(cp[:, 0]))
    a, b = cp[:k + 1], cp[k:]
    up, lo = (a, b) if a[:, 1].mean() < b[:, 1].mean() else (b, a)
    return dict(cf=cf, cp_up=up[np.argsort(up[:, 0])], cp_lo=lo[np.argsort(lo[:, 0])], xsep=z[0])


def results(af, hist):
    f = af.forces()
    r = af.surface()
    up, lo = r["upper"], ~r["upper"]
    o_up, o_lo = np.argsort(r["x"][up]), np.argsort(r["x"][lo])
    tail = hist[-100:]
    spread = np.ptp(tail, axis=0) if len(tail) else np.full(3, np.nan)
    return dict(f=f, xsep=af.separation()["xsep"], x_up=r["x"][up][o_up], cp_up=r["cp"][up][o_up],
                cf_up=r["cf"][up][o_up], x_lo=r["x"][lo][o_lo], cp_lo=r["cp"][lo][o_lo],
                spread=dict(CL=spread[0], CD=spread[1], xsep=spread[2]), hist=af.sol.history[-1],
                gamma=af.ff.gamma)


STATIONS = (0.02, 0.1, 0.3, 0.5, 0.7, 0.9)


def report(name, r, ref, its, out=sys.stdout):
    f = r["f"]
    print(f"\n  grid {name}: iters phase 1 {its[0]}, iters phase 2 {its[1]}; final change dvel {r['hist'][0]:.1e},"
          f" dturb {r['hist'][1]:.1e}; vortex circulation {r['gamma']:.4f}", file=out)
    print(f"    C_L {f['CL']:.4f} (CFL3D {REF['CL']:.4f}, {f['CL'] / REF['CL'] - 1:+.2%}; FUN3D {REF_FUN3D['CL']:.4f})"
          f"  C_D {f['CD']:.5f} (CFL3D {REF['CD']:.5f}, {f['CD'] / REF['CD'] - 1:+.1%})"
          f"  C_Dp {f['CDp']:.5f} (CFL3D {REF['CDp']:.5f})  C_Dv {f['CDv']:.5f} (CFL3D {REF['CDv']:.6f})", file=out)
    print(f"    x_sep/c {r['xsep']:.4f} (CFL3D {ref['xsep']:.4f}, {r['xsep'] / ref['xsep'] - 1:+.2%})", file=out)
    sp = r["spread"]
    print(f"    iteration spread over the last 100 phase-2 iterations: C_L {sp['CL']:.1e}, C_D {sp['CD']:.1e},"
          f" x_sep {sp['xsep']:.1e}", file=out)
    print(f"    {'x/c':>5} {'C_p up':>8} {'CFL3D':>8} {'C_p low':>8} {'CFL3D':>8} {'C_f up':>9} {'CFL3D':>9}", file=out)
    for xs in STATIONS:
        print(f"    {xs:5.2f} {np.interp(xs, r['x_up'], r['cp_up']):8.4f} {np.interp(xs, *ref['cp_up'].T):8.4f}"
              f" {np.interp(xs, r['x_lo'], r['cp_lo']):8.4f} {np.interp(xs, *ref['cp_lo'].T):8.4f}"
              f" {np.interp(xs, r['x_up'], r['cf_up']):9.6f} {np.interp(xs, *ref['cf'].T):9.6f}", file=out)
