#!/usr/bin/env python3
"""Helpers for the SU2 patch checks (patches 0004 Coriolis source and 0005 transpiration wall).

Everything is dimensionless-by-convention: rho = 1, INC_NONDIM= DIMENSIONAL, constant viscosity mu = nu.  The 2-D slab
is one wall-normal column of NX cells, streamwise periodic, optionally rotated by theta in the (x, y) plane.
Names here do not clash with tools/b1d_su2.py (another branch)."""
import math
import os
import subprocess
from pathlib import Path

import numpy as np

SU2 = os.environ.get("SU2_PATCHED", "/opt/su2/patched-haswell/bin/SU2_CFD")        # patches 0001-0005
SU2_BASE = os.environ.get("SU2_BASE", "/opt/su2/patched-upto-0003-haswell/bin/SU2_CFD")    # patches 0001-0003 only
NX = 4


def geometric_nodes(ny, H, beta):
    """ny cells on [0, H]; beta = 0 uniform, else clustered at y = 0 (halving s-cells refines the same family)."""
    s = np.arange(ny + 1) / ny
    return H * s if beta == 0 else H * (np.exp(beta * s) - 1.0) / (np.exp(beta) - 1.0)


def two_wall_nodes(ny, h, beta):
    """ny cells on [0, 2h], clustered at both walls (beta = 0 uniform); ny even."""
    s = np.arange(ny + 1) / ny
    if beta == 0:
        return 2 * h * s
    return h * (1.0 + np.tanh(beta * (2 * s - 1)) / np.tanh(beta))


def write_mesh(path, y, dx, theta=0.0, top="hi"):
    """Quad slab NX x (len(y)-1), markers lo, hi, inlet, outlet (periodic pair), rotated by theta (rad)."""
    ny = len(y) - 1
    x = np.arange(NX + 1) * dx
    c, s = math.cos(theta), math.sin(theta)
    idx = lambda i, j: j * (NX + 1) + i
    pts = [(c * xx - s * yy, s * xx + c * yy) for yy in y for xx in x]
    el = [(idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1)) for j in range(ny) for i in range(NX)]
    L = [f"NDIME= 2", f"NELEM= {len(el)}"] + [f"9 {a} {b} {c_} {d} {k}" for k, (a, b, c_, d) in enumerate(el)]
    L += [f"NPOIN= {len(pts)}"] + [f"{p[0]:.15g} {p[1]:.15g} {k}" for k, p in enumerate(pts)]
    mk = [("lo", [(idx(i, 0), idx(i + 1, 0)) for i in range(NX)]),
          ("hi", [(idx(i + 1, ny), idx(i, ny)) for i in range(NX)]),
          ("inlet", [(idx(0, j + 1), idx(0, j)) for j in range(ny)]),
          ("outlet", [(idx(NX, j), idx(NX, j + 1)) for j in range(ny)])]
    L.append(f"NMARK= {len(mk)}")
    for name, segs in mk:
        L += [f"MARKER_TAG= {name}", f"MARKER_ELEMS= {len(segs)}"] + [f"3 {a} {b}" for a, b in segs]
    Path(path).write_text("\n".join(L) + "\n")


def write_cfg(path, *, model="LAMINAR", nu, mesh, dx, theta=0.0, dp=None, massflow=None, uinit=1.0, iters=3000, cfl=1000.0,
              coriolis=None, coriolis_abs=None, transp=None, walls=("lo", "hi"), inlet_top=None, sa_rot=False,
              extra=(), conv=-11, restart_sol=False):
    """coriolis: Omega_z (rad/s) or None; transp: {marker: v_n into flow}; inlet_top: (marker, U, v) velocity inlet;
    dp: pressure drop over one period (force per volume x translation length); massflow: target rho*U_b*A."""
    turb = {"LAMINAR": ["KIND_TURB_MODEL= NONE"], "SA": ["KIND_TURB_MODEL= SA"] + (["SA_OPTIONS= ROTATION"] if sa_rot else []),
            "SST": ["KIND_TURB_MODEL= SST", "SST_OPTIONS= V1994m, VORTICITY"],
            "KW2006": ["KIND_TURB_MODEL= KW2006", "KW2006_KLIM= YES"]}[model]
    solver = "INC_NAVIER_STOKES" if model == "LAMINAR" else "INC_RANS"
    L = dx * NX
    tr = f"{L * math.cos(theta):.15g}, {L * math.sin(theta):.15g}, 0.0"
    lines = [f"SOLVER= {solver}"] + turb + [
        "INC_DENSITY_MODEL= CONSTANT", "INC_DENSITY_INIT= 1.0", "INC_ENERGY_EQUATION= NO",
        f"INC_VELOCITY_INIT= ( {uinit * math.cos(theta):.12g}, {uinit * math.sin(theta):.12g}, 0.0 )",
        "INC_NONDIM= DIMENSIONAL", "INC_DENSITY_REF= 1.0", "INC_VELOCITY_REF= 1.0", "INC_TEMPERATURE_INIT= 288.15",
        "VISCOSITY_MODEL= CONSTANT_VISCOSITY", f"MU_CONSTANT= {nu:.15g}"]
    if dp is not None:
        lines += ["KIND_STREAMWISE_PERIODIC= PRESSURE_DROP", f"STREAMWISE_PERIODIC_PRESSURE_DROP= {dp:.15g}"]
    if massflow is not None:
        lines += ["KIND_STREAMWISE_PERIODIC= MASSFLOW", f"STREAMWISE_PERIODIC_MASSFLOW= {massflow:.15g}"]
    if coriolis is not None:
        lines += ["INC_CORIOLIS= YES", f"INC_CORIOLIS_VECTOR= ( 0.0, 0.0, {coriolis:.15g} )"]
        if coriolis_abs is not None:
            lines.append(f"SA_ROT_FRAME_VORTICITY= {'ABSOLUTE' if coriolis_abs else 'RELATIVE'}")
    plain = [w for w in walls if not (transp and w in transp)]
    if plain:
        lines.append("MARKER_HEATFLUX= ( " + ", ".join(f"{m}, 0.0" for m in plain) + " )")
    if transp:
        lines.append("MARKER_TRANSPIRATION= ( " + ", ".join(f"{m}, {v:.15g}" for m, v in transp.items()) + " )")
    if inlet_top:
        m, U, v = inlet_top
        mag = math.hypot(U, v)
        lines += ["INC_INLET_TYPE= VELOCITY_INLET", f"MARKER_INLET= ( {m}, 288.15, {mag:.15g}, {U / mag:.15g}, {v / mag:.15g}, 0.0 )"]
        if model != "LAMINAR":
            lines.append(f"MARKER_INLET_TURBULENT= ( {m}, 0.0 )")
    lines += [f"MARKER_PERIODIC= ( inlet, outlet, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, {tr} )",
              "MARKER_PLOTTING= ( " + ", ".join(walls) + " )", "MARKER_MONITORING= ( " + ", ".join(walls) + " )",
              "REF_LENGTH= 1.0", "REF_AREA= 1.0", "NUM_METHOD_GRAD= WEIGHTED_LEAST_SQUARES",
              f"CFL_NUMBER= {cfl}", "CFL_ADAPT= NO", f"ITER= {iters}", "LINEAR_SOLVER= FGMRES", "LINEAR_SOLVER_PREC= ILU",
              "LINEAR_SOLVER_ERROR= 1E-12", "LINEAR_SOLVER_ITER= 25", "CONV_NUM_METHOD_FLOW= FDS", "MUSCL_FLOW= YES",
              "SLOPE_LIMITER_FLOW= NONE", "TIME_DISCRE_FLOW= EULER_IMPLICIT", "CONV_NUM_METHOD_TURB= SCALAR_UPWIND",
              "MUSCL_TURB= NO", "TIME_DISCRE_TURB= EULER_IMPLICIT", "CONV_FIELD= RMS_PRESSURE", f"CONV_RESIDUAL_MINVAL= {conv}",
              f"MESH_FILENAME= {mesh}", "MESH_FORMAT= SU2", f"RESTART_SOL= {'YES' if restart_sol else 'NO'}",
              "READ_BINARY_RESTART= NO", "SOLUTION_FILENAME= restart.csv", "RESTART_FILENAME= restart.csv",
              "OUTPUT_FILES= RESTART_ASCII, SURFACE_CSV", "TABULAR_FORMAT= CSV", "CONV_FILENAME= history",
              "SURFACE_FILENAME= surface", "OUTPUT_PRECISION= 15", "SCREEN_WRT_FREQ_INNER= 1000",
              "HISTORY_OUTPUT= ITER RMS_RES"] + list(extra)
    Path(path).write_text("\n".join(lines) + "\n")


def run(workdir, binary=None, cfg="run.cfg"):
    with open(Path(workdir) / "su2.log", "w") as lg:
        r = subprocess.run([binary or SU2, cfg], cwd=workdir, stdout=lg, stderr=subprocess.STDOUT,
                           env=dict(os.environ, OMP_NUM_THREADS="1"))
    return r.returncode


def table(path):
    rows = [l.split(",") for l in Path(path).read_text().splitlines() if l.strip()]
    head = [h.strip().strip('"') for h in rows[0]]
    return head, np.array([[float(v) for v in r] for r in rows[1:]])


def profile(path, theta=0.0):
    """Restart columns averaged over the NX columns at each wall-normal level; returns s (wall-normal coordinate in the
    rotated frame), u (streamwise component along e = (cos th, sin th)), n (wall-normal velocity), p."""
    h, a = table(path)
    x, y = a[:, h.index("x")], a[:, h.index("y")]
    c, s = math.cos(theta), math.sin(theta)
    sn = -s * x + c * y
    ux, uy = a[:, h.index("Velocity_x")], a[:, h.index("Velocity_y")]
    key = np.round(sn, 9)
    lev, inv = np.unique(key, return_inverse=True)
    cnt = np.bincount(inv)
    avg = lambda q: np.bincount(inv, weights=q) / cnt
    return dict(s=avg(sn), u=avg(c * ux + s * uy), n=avg(-s * ux + c * uy), p=avg(a[:, h.index("Pressure")]))


def quad_wall_slope(s, u, side):
    """du/dn at a wall (n into the fluid) from the quadratic through the wall node and the next two nodes."""
    if side == "lo":
        d, du = s[:3] - s[0], u[:3] - u[0]
        sign = 1.0
    else:
        d, du = s[-1] - s[-3:][::-1], u[-3:][::-1] - u[-1]
        sign = 1.0
    A = np.array([[d[1], d[1] ** 2], [d[2], d[2] ** 2]])
    a_, _ = np.linalg.solve(A, du[1:3])
    return sign * a_


def order(errs, ratio=2.0):
    return [math.log(errs[i] / errs[i + 1]) / math.log(ratio) for i in range(len(errs) - 1)]
