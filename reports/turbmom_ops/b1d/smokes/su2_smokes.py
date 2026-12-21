#!/usr/bin/env python3
"""B1D feasibility smokes (a)-(c), design section 7.  Each run only decides whether a path works; no number from a
smoke is a result or enters any score.  Laminar or one-equation runs on tiny 2-D slabs, SU2 8.5.0 (conda-forge build).

    python -I su2_smokes.py WORKDIR SU2_CFD a|b|c
"""
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

H = 1.0   # half height; the slab is 0 <= y <= 2H, 0 <= x <= L


def write_mesh(path, nx=4, ny=80, L=1.0, stretch=2.2):
    s = np.linspace(-1, 1, ny + 1)
    y = H * (1 + np.tanh(stretch * s) / math.tanh(stretch))
    x = np.linspace(0, L, nx + 1)
    pts = [(xx, yy) for yy in y for xx in x]
    idx = lambda i, j: j * (nx + 1) + i
    el = [(idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1)) for j in range(ny) for i in range(nx)]
    lines = ["NDIME= 2", f"NELEM= {len(el)}"]
    lines += [f"9 {a} {b} {c} {d} {k}" for k, (a, b, c, d) in enumerate(el)]
    lines += [f"NPOIN= {len(pts)}"] + [f"{p[0]:.12g} {p[1]:.12g} {k}" for k, p in enumerate(pts)]
    lines += ["NMARK= 4",
              "MARKER_TAG= lower", f"MARKER_ELEMS= {nx}"] + [f"3 {idx(i, 0)} {idx(i + 1, 0)}" for i in range(nx)] + \
             ["MARKER_TAG= upper", f"MARKER_ELEMS= {nx}"] + [f"3 {idx(i + 1, ny)} {idx(i, ny)}" for i in range(nx)] + \
             ["MARKER_TAG= inlet", f"MARKER_ELEMS= {ny}"] + [f"3 {idx(0, j + 1)} {idx(0, j)}" for j in range(ny)] + \
             ["MARKER_TAG= outlet", f"MARKER_ELEMS= {ny}"] + [f"3 {idx(nx, j)} {idx(nx, j + 1)}" for j in range(ny)]
    Path(path).write_text("\n".join(lines) + "\n")
    return pts


def read_restart(path):
    rows = [l.split(",") for l in Path(path).read_text().splitlines()]
    head = [h.strip().strip('"') for h in rows[0]]
    a = np.array([[float(v) for v in r] for r in rows[1:]])
    return head, a


def profile(head, a, name, xsel=None):
    ix, iy, ic = head.index("x"), head.index("y"), head.index(name)
    xs = a[:, ix]
    x0 = np.unique(np.round(xs, 9))[0] if xsel is None else xsel
    m = np.isclose(xs, x0)
    o = np.argsort(a[m, iy])
    return a[m, iy][o], a[m, ic][o]


INC_COMMON = """SOLVER= {solver}
{turb}
INC_DENSITY_MODEL= CONSTANT
INC_DENSITY_INIT= 1.0
INC_ENERGY_EQUATION= NO
INC_VELOCITY_INIT= ( {u0}, 0.0, 0.0 )
INC_NONDIM= DIMENSIONAL
INC_DENSITY_REF= 1.0
INC_VELOCITY_REF= 1.0
VISCOSITY_MODEL= CONSTANT_VISCOSITY
MU_CONSTANT= {nu}
KIND_STREAMWISE_PERIODIC= PRESSURE_DROP
STREAMWISE_PERIODIC_PRESSURE_DROP= {dp}
MARKER_PERIODIC= ( inlet, outlet, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, {L}, 0.0, 0.0 )
{bc}
{extra}
REF_LENGTH= 1.0
REF_AREA= 1.0
NUM_METHOD_GRAD= WEIGHTED_LEAST_SQUARES
CFL_NUMBER= {cfl}
CFL_ADAPT= NO
ITER= {iters}
LINEAR_SOLVER= FGMRES
LINEAR_SOLVER_PREC= ILU
LINEAR_SOLVER_ERROR= 1E-12
LINEAR_SOLVER_ITER= 25
CONV_NUM_METHOD_FLOW= FDS
MUSCL_FLOW= YES
SLOPE_LIMITER_FLOW= NONE
TIME_DISCRE_FLOW= EULER_IMPLICIT
CONV_NUM_METHOD_TURB= SCALAR_UPWIND
MUSCL_TURB= NO
TIME_DISCRE_TURB= EULER_IMPLICIT
CONV_FIELD= RMS_PRESSURE
CONV_RESIDUAL_MINVAL= -30
MESH_FILENAME= mesh.su2
MESH_FORMAT= SU2
RESTART_SOL= {restart}
SOLUTION_FILENAME= solution.csv
RESTART_FILENAME= restart.csv
OUTPUT_FILES= RESTART_ASCII
TABULAR_FORMAT= CSV
CONV_FILENAME= history
OUTPUT_PRECISION= 12
SCREEN_WRT_FREQ_INNER= 100
HISTORY_OUTPUT= ITER RMS_RES
"""


def run(work, su2, cfg, name):
    p = subprocess.run([su2, name], cwd=work, capture_output=True, text=True)
    (Path(work) / (name + ".out")).write_text(p.stdout + p.stderr)
    return p


def tail(work, name, n=6):
    t = (Path(work) / (name + ".out")).read_text().splitlines()
    return "\n".join(t[-n:])


def smoke_a(work, su2):
    """Spanwise rotation (axis z) with streamwise periodicity, laminar Poiseuille, axis at x0 = 0 and x0 = L/2."""
    L, nu, G, Om = 1.0, 0.1, 1.0, 1.0
    print("(a) laminar Poiseuille channel, nu = 0.1, -dp/dx = 1, spanwise rotation Omega_z = 1, L = 1")
    ub_exact = G * (2 * H) ** 2 / (12 * nu)
    for tag, x0, grid in (("norot", None, None), ("x0_0", 0.0, 0), ("x0_half", 0.5, 0)):
        d = Path(work) / f"a_{tag}"
        d.mkdir(parents=True, exist_ok=True)
        write_mesh(d / "mesh.su2", L=L)
        extra = "" if x0 is None else f"GRID_MOVEMENT= ROTATING_FRAME\nMOTION_ORIGIN= ( {x0}, {H}, 0.0 )\nROTATION_RATE= ( 0.0, 0.0, {Om} )"
        cfg = INC_COMMON.format(solver="INC_NAVIER_STOKES", turb="", u0=ub_exact, nu=nu, dp=G * L, L=L,
                                bc="MARKER_HEATFLUX= ( lower, 0.0, upper, 0.0 )\nMARKER_PLOTTING= ( lower, upper )\nMARKER_MONITORING= ( lower, upper )",
                                extra=extra, cfl=20, iters=1500, restart="NO")
        (d / "a.cfg").write_text(cfg)
        p = run(d, su2, None, "a.cfg")
        print(f"  [{tag}] exit {p.returncode}; last lines:\n" + "\n".join("      " + l for l in tail(d, 'a.cfg', 3).splitlines()))
        if (d / "restart.csv").exists():
            head, a = read_restart(d / "restart.csv")
            y, u = profile(head, a, "Velocity_x")
            ex = G / (2 * nu) * y * (2 * H - y)
            _, v = profile(head, a, "Velocity_y")
            _, pr = profile(head, a, "Pressure")
            ub = np.trapezoid(u, y) / (2 * H)
            err = np.max(np.abs(u - ex)) / ex.max()
            tauw = nu * (u[1] - u[0]) / (y[1] - y[0])
            dpdy = np.gradient(pr, y)
            print(f"      U_b {ub:.5f} (laminar exact {ub_exact:.5f}); max |u - exact|/u_max = {err:.2e}; max |v| = {np.max(np.abs(v)):.2e}; "
                  f"wall shear (first cell) {tauw:.4f} (exact {G * H:.4f})")
            print(f"      first/last cell u = {u[0]:.4f}, {u[-1]:.4f}; v = {v[0]:.4f}, {v[-1]:.4f}  (a channel at rest in the rotating frame has all four ~ 0)")
            if x0 is not None:
                print(f"      cross-stream dp/dy / (-2 Omega u) at mid-height = {np.interp(H, y, dpdy) / (-2 * Om * np.interp(H, y, u)):.4f} "
                      f"(1 if the Coriolis term acts on this velocity; 0 if it is absent)")


def smoke_b(work, su2):
    """Compressible isothermal-wall channel, constant body force, periodic markers (laminar, M_b ~ 1.5)."""
    print("(b) compressible NAVIER_STOKES, isothermal walls, BODY_FORCE_VECTOR, MARKER_PERIODIC (laminar, restarted from the laminar Poiseuille profile of each force, dimensional)")
    d = Path(work) / "b"
    d.mkdir(parents=True, exist_ok=True)
    pts = write_mesh(d / "mesh.su2", L=1.0, ny=96)
    mu, T0, p0, R = 1.8e-5, 300.0, 101325.0, 287.058
    c0 = math.sqrt(1.4 * R * T0)
    res = []
    for M0, fx in ((0.29, 0.0054), (0.29, 0.0108), (1.5, 0.028)):   # M0 only labels the case; the restart sets the field
        cfgs = f"""SOLVER= NAVIER_STOKES
KIND_TURB_MODEL= NONE
REF_DIMENSIONALIZATION= DIMENSIONAL
INIT_OPTION= TD_CONDITIONS
FREESTREAM_OPTION= TEMPERATURE_FS
MACH_NUMBER= {M0}
AOA= 0.0
FREESTREAM_TEMPERATURE= {T0}
FREESTREAM_PRESSURE= {p0}
FLUID_MODEL= IDEAL_GAS
GAMMA_VALUE= 1.4
GAS_CONSTANT= {R}
VISCOSITY_MODEL= CONSTANT_VISCOSITY
MU_CONSTANT= {mu}
CONDUCTIVITY_MODEL= CONSTANT_PRANDTL
PRANDTL_LAM= 0.72
MARKER_ISOTHERMAL= ( lower, {T0}, upper, {T0} )
MARKER_PERIODIC= ( inlet, outlet, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0 )
BODY_FORCE= YES
BODY_FORCE_VECTOR= ( {fx}, 0.0, 0.0 )
MARKER_PLOTTING= ( lower, upper )
MARKER_MONITORING= ( lower, upper )
NUM_METHOD_GRAD= WEIGHTED_LEAST_SQUARES
CFL_NUMBER= 5
CFL_ADAPT= YES
CFL_ADAPT_PARAM= ( 0.5, 1.2, 1.0, 200.0 )
ITER= 6000
LINEAR_SOLVER= FGMRES
LINEAR_SOLVER_PREC= ILU
LINEAR_SOLVER_ERROR= 1E-10
LINEAR_SOLVER_ITER= 10
CONV_NUM_METHOD_FLOW= ROE
MUSCL_FLOW= YES
SLOPE_LIMITER_FLOW= NONE
TIME_DISCRE_FLOW= EULER_IMPLICIT
MESH_FILENAME= mesh.su2
MESH_FORMAT= SU2
RESTART_FILENAME= restart.csv
OUTPUT_FILES= RESTART_ASCII
CONV_FILENAME= history
OUTPUT_PRECISION= 12
SCREEN_WRT_FREQ_INNER= 2000
CONV_FIELD= RMS_MOMENTUM-X
CONV_RESIDUAL_MINVAL= -30
"""
        # start from the laminar Poiseuille profile of this force (uniform T and p), so the steady solve starts near its answer
        rho0 = p0 / (R * T0)
        rows = ['"PointID","x","y","Density","Momentum_x","Momentum_y","Energy"']
        for k, (xx, yy) in enumerate(pts):
            uu = fx / (2 * mu) * yy * (2 * H - yy)
            rows.append(f"{k}, {xx:.12e}, {yy:.12e}, {rho0:.12e}, {rho0 * uu:.12e}, 0.0, {p0 / 0.4 + 0.5 * rho0 * uu * uu:.12e}")
        (d / "init.csv").write_text("\n".join(rows) + "\n")
        cfgs = cfgs.replace("RESTART_FILENAME= restart.csv", "RESTART_SOL= YES\nREAD_BINARY_RESTART= NO\nSOLUTION_FILENAME= init.csv\nRESTART_FILENAME= restart.csv")
        (d / "b.cfg").write_text(cfgs)
        p = run(d, su2, None, "b.cfg")
        hist = [l for l in (d / "b.cfg.out").read_text().splitlines() if l.startswith("|") and l.split("|")[1].strip().isdigit()]
        print(f"  [initial M {M0}, body force {fx}] exit {p.returncode}; screen: {hist[0].strip()}  ...  {hist[-1].strip()}")
        if (d / "restart.csv").exists():
            head, a = read_restart(d / "restart.csv")
            y, mx = profile(head, a, "Momentum_x")
            _, rho = profile(head, a, "Density")
            u = mx / rho
            tau = mu * (u[1] - u[0]) / (y[1] - y[0])
            ub = np.trapezoid(mx, y) / np.trapezoid(rho, y)
            print(f"      u_b {ub:.2f} m/s (initial {M0 * c0:.2f}); bulk Mach {ub / c0:.3f}; sum of wall shears 2 tau_w {2 * tau:.5g}; "
                  f"f_x * 2H (force per unit volume) {fx * 2 * H:.5g}; ratio {2 * tau / (fx * 2 * H):.4f}; "
                  f"integral rho f_x dy (per unit mass reading) {fx * np.trapezoid(rho, y):.5g}")
            res.append((fx, ub))
    if len(res) >= 2:
        print(f"  at initial M 0.29 the bulk velocity responds to the force: {res[0][1]:.2f} -> {res[1][1]:.2f} m/s (doubling f): a constant-mass-flow row needs an outer loop on f_x")


def smoke_c(work, su2):
    """Transpiration: velocity-inlet markers as injection (lower) and suction (upper) walls, laminar exact solution; then SA and SST."""
    L, nu, G, v0 = 1.0, 0.1, 1.0, 0.1
    d = Path(work) / "c"
    d.mkdir(parents=True, exist_ok=True)
    write_mesh(d / "mesh.su2", L=L)
    print("(c) transpiration markers: lower = velocity inlet (+y, v0, blowing), upper = velocity inlet with velocity +y (suction: the fluid leaves), periodic in x")
    ex_B = -2 * H * G / (v0 * (math.exp(2 * H * v0 / nu) - 1))
    tau_i = nu * G / v0 + ex_B * v0
    y_ = lambda y: G / v0 * y + ex_B * (math.exp(v0 * y / nu) - 1)
    tau_s = nu * (G / v0 + ex_B * v0 / nu * math.exp(2 * H * v0 / nu))
    cfg = INC_COMMON.format(solver="INC_NAVIER_STOKES", turb="", u0=1.0, nu=nu, dp=G * L, L=L,
                            bc=f"INC_INLET_TYPE= VELOCITY_INLET VELOCITY_INLET\nMARKER_INLET= ( lower, 300.0, {v0}, 0.0, 1.0, 0.0, upper, 300.0, {v0}, 0.0, 1.0, 0.0 )\n"
                               "MARKER_PLOTTING= ( lower, upper )\nMARKER_MONITORING= ( lower, upper )",
                            extra="", cfl=20, iters=1500, restart="NO")
    (d / "c1.cfg").write_text(cfg)
    p = run(d, su2, None, "c1.cfg")
    print(f"  [laminar] exit {p.returncode}; last lines:\n" + "\n".join("      " + l for l in tail(d, 'c1.cfg', 3).splitlines()))
    if (d / "restart.csv").exists():
        head, a = read_restart(d / "restart.csv")
        y, u = profile(head, a, "Velocity_x")
        _, v = profile(head, a, "Velocity_y")
        ex = np.array([y_(t) for t in y])
        print(f"      max |u - exact|/u_max = {np.max(np.abs(u - ex)) / ex.max():.2e}; v at mid-height {np.interp(H, y, v):.5f} (v0 = {v0}); "
              f"v at the walls {v[0]:.5f}, {v[-1]:.5f}")
        ubx = np.trapezoid(ex, y) / (2 * H)
        print(f"      tangential velocity in the first cell at the markers: u = {u[0]:.4f} (blowing), {u[-1]:.4f} (suction); exact 0 and 0 "
              f"(no-slip not enforced); U_b = {np.trapezoid(u, y) / (2 * H):.4f} vs exact {ubx:.4f}")
        tw_i = nu * (u[1] - u[0]) / (y[1] - y[0])
        tw_s = nu * (u[-1] - u[-2]) / (y[-1] - y[-2])
        print(f"      wall shear injection {tw_i:.4f} (exact {tau_i:.4f}); suction {tw_s:.4f} (exact {tau_s:.4f})")
    for model, tag in (("SA", "c2"), ("SST", "c3")):
        if model == "SA":
            turb = "KIND_TURB_MODEL= SA\nSA_OPTIONS= NONE\nFREESTREAM_NU_FACTOR= 3.0\nMARKER_INLET_TURBULENT= ( lower, 0.0, upper, 0.0 )"
        else:
            turb = ("KIND_TURB_MODEL= SST\nSST_OPTIONS= V1994m, VORTICITY\nFREESTREAM_TURBULENCEINTENSITY= 0.001\nFREESTREAM_TURB2LAMVISCRATIO= 1.0\n"
                    "MARKER_INLET_TURBULENT= ( lower, 0.0, 1.0, upper, 0.0, 1.0 )")
        nu_t = 1.0e-3
        cfg = INC_COMMON.format(solver="INC_RANS", turb=turb, u0=1.0, nu=nu_t, dp=1.0 * L, L=L,
                                bc=f"INC_INLET_TYPE= VELOCITY_INLET VELOCITY_INLET\nMARKER_INLET= ( lower, 300.0, 0.05, 0.0, 1.0, 0.0, upper, 300.0, 0.05, 0.0, 1.0, 0.0 )\n"
                                   "MARKER_PLOTTING= ( lower, upper )\nMARKER_MONITORING= ( lower, upper )",
                                extra="", cfl=5, iters=800, restart="NO")
        (d / f"{tag}.cfg").write_text(cfg)
        p = run(d, su2, None, f"{tag}.cfg")
        print(f"  [{model}, nu {nu_t}, v0 0.05] exit {p.returncode}; last lines:\n" + "\n".join("      " + l for l in tail(d, f'{tag}.cfg', 3).splitlines()))
        if (d / "restart.csv").exists() and p.returncode == 0:
            head, a = read_restart(d / "restart.csv")
            names = [h for h in head if h in ("Nu_Tilde", "Turb_Kin_Energy", "Omega", "Eddy_Viscosity", "Velocity_x", "Velocity_y")]
            for nme in names:
                yy, ff = profile(head, a, nme)
                print(f"      {nme}: first cell {ff[0]:.4g}, mid {np.interp(H, yy, ff):.4g}, last cell {ff[-1]:.4g}")
        (d / "restart.csv").unlink(missing_ok=True)


if __name__ == "__main__":
    work, su2, which = sys.argv[1], sys.argv[2], sys.argv[3]
    {"a": smoke_a, "b": smoke_b, "c": smoke_c}[which](work, su2)
