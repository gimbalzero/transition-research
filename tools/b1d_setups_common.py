#!/usr/bin/env python3
"""Shared helpers for the B1D setups that had no approved SU2 path (rotating pipe, curved channel, sink flow).

Grids, SU2 config text, run and restart-file reading. No turbulence model is chosen here. Everything is in SU2's
dimensional nondimensionalisation with rho = 1 and reference values 1, so the solver's units are the case's units.
"""
import math
import os
import subprocess
from pathlib import Path

import numpy as np

SU2 = os.environ.get("B1D_SU2", "/opt/su2/patched-haswell/bin/SU2_CFD")
RATIO = 1.15
CAP_FRAC = 0.02

TURB = {
    "LAMINAR": ["KIND_TURB_MODEL= NONE"],
    "SA": ["KIND_TURB_MODEL= SA", "SA_OPTIONS= WITHFT2", "FREESTREAM_NU_FACTOR= 3.0"],
    "KW2006": ["KIND_TURB_MODEL= KW2006", "KW2006_KLIM= YES"],
    "SST": ["KIND_TURB_MODEL= SST", "SST_OPTIONS= V1994m, VORTICITY"],
}


def fmt(v):
    return f"{v:.15g}"


# ------------------------------------------------------------------------------------------------ wall-normal grids
def march(d1, length, cap, ratio=RATIO):
    """Node offsets from a wall: 0, d1, ..., with spacing growing by `ratio` up to `cap`, until reaching `length`."""
    pts, s = [0.0], d1
    while pts[-1] < length:
        pts.append(pts[-1] + s)
        s = min(s * ratio, cap)
    return pts, s


def two_wall_offsets(L, d1, cap):
    """G1 nodes on [0, L] refined at both ends by the section 19 rule; uniform filler in the middle."""
    a, sa = march(d1, L / 2, cap)
    a = a[:-1]
    b = [L - v for v in a]
    gap = b[-1] - a[-1]
    n = max(1, int(round(gap / min(sa, cap))))
    mid = [a[-1] + gap * k / n for k in range(1, n)]
    return np.array(a + mid + b[::-1])


def one_wall_offsets(L, d1, cap):
    """G1 nodes on [0, L] refined at the end 0 only; uniform cap spacing afterwards, the last cell merged to fit."""
    pts, s = [0.0], d1
    while pts[-1] + s < L - 0.5 * s:
        pts.append(pts[-1] + s)
        s = min(s * RATIO, cap)
    pts.append(L)
    return np.array(pts)


def refine(y):
    """G(n+1): every wall-normal cell halved."""
    y = np.asarray(y, float)
    out = np.empty(2 * len(y) - 1)
    out[::2] = y
    out[1::2] = 0.5 * (y[:-1] + y[1:])
    return out


def levels(g1, level):
    y = g1
    for _ in range(level - 1):
        y = refine(y)
    return y


# ------------------------------------------------------------------------------------------------ meshes
def _write(path, ndim, pts, elems, markers):
    """pts: (N, ndim); elems: list of (vtk_type, node ids); markers: list of (name, [(vtk_type, ids)])."""
    L = [f"NDIME= {ndim}", f"NELEM= {len(elems)}"]
    L += [f"{t} " + " ".join(map(str, c)) + f" {k}" for k, (t, c) in enumerate(elems)]
    L += [f"NPOIN= {len(pts)}"]
    L += [" ".join(f"{v:.16g}" for v in p) + f" {k}" for k, p in enumerate(pts)]
    L.append(f"NMARK= {len(markers)}")
    for name, faces in markers:
        L += [f"MARKER_TAG= {name}", f"MARKER_ELEMS= {len(faces)}"]
        L += [f"{t} " + " ".join(map(str, c)) for t, c in faces]
    Path(path).write_text("\n".join(L) + "\n")


def mesh_structured_2d(path, xy, markers=("bottom", "top", "left", "right")):
    """Quad mesh from node array xy[j, i] (j = first marker pair direction, i = second). markers: names for
    j = 0, j = last, i = 0, i = last."""
    nj, ni = xy.shape[0], xy.shape[1]
    idx = lambda i, j: j * ni + i
    pts = xy.reshape(nj * ni, 2)
    el = [(9, (idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1))) for j in range(nj - 1) for i in range(ni - 1)]
    mk = [(markers[0], [(3, (idx(i, 0), idx(i + 1, 0))) for i in range(ni - 1)]),
          (markers[1], [(3, (idx(i + 1, nj - 1), idx(i, nj - 1))) for i in range(ni - 1)]),
          (markers[2], [(3, (idx(0, j + 1), idx(0, j))) for j in range(nj - 1)]),
          (markers[3], [(3, (idx(ni - 1, j), idx(ni - 1, j + 1))) for j in range(nj - 1)])]
    _write(path, 2, pts, el, mk)


def mesh_wedge(path, r, x, wedge_deg, n_theta):
    """wedge_deg = 360 gives a full pipe (no azimuthal faces, the seam nodes are shared). 3-D wedge about the x axis: nodes r (radial), x (axial), n_theta azimuthal cells over wedge_deg degrees.
    r[0] > 0 gives an inner surface "inner"; r[0] = 0 gives prisms at the axis. Markers: wall (r = R),
    inner, slo, shi (the two azimuthal faces), inlet, outlet."""
    r, x = np.asarray(r, float), np.asarray(x, float)
    nr, nx, nt = len(r) - 1, len(x) - 1, n_theta
    th = np.radians(wedge_deg) * (np.arange(nt + 1) / nt - 0.5)
    hole = r[0] > 0
    full = abs(wedge_deg - 360.0) < 1e-9
    ids = {}
    pts = []

    def add(key, p):
        if key not in ids:
            ids[key] = len(pts)
            pts.append(p)
        return ids[key]

    def node(i, j, k):     # i axial, j radial, k azimuthal; axis nodes are shared over k
        if full:
            k = k % nt
        key = (i, j, 0 if (not hole and j == 0) else k)
        return add(key, (x[i], r[j] * math.cos(th[k]), r[j] * math.sin(th[k])))

    el = []
    for k in range(nt):
        for j in range(nr):
            for i in range(nx):
                if not hole and j == 0:
                    el.append((13, (node(i, 0, k), node(i, 1, k), node(i, 1, k + 1),
                                    node(i + 1, 0, k), node(i + 1, 1, k), node(i + 1, 1, k + 1))))
                else:
                    el.append((12, (node(i, j, k), node(i, j + 1, k), node(i, j + 1, k + 1), node(i, j, k + 1),
                                    node(i + 1, j, k), node(i + 1, j + 1, k), node(i + 1, j + 1, k + 1),
                                    node(i + 1, j, k + 1))))
    quad = lambda a, b, c, d: (9, (a, b, c, d))
    mk = [("wall", [quad(node(i, nr, k), node(i + 1, nr, k), node(i + 1, nr, k + 1), node(i, nr, k + 1))
                    for k in range(nt) for i in range(nx)])]
    if hole:
        mk.append(("inner", [quad(node(i, 0, k), node(i, 0, k + 1), node(i + 1, 0, k + 1), node(i + 1, 0, k))
                             for k in range(nt) for i in range(nx)]))
    for name, k in (() if full else (("slo", 0), ("shi", nt))):
        faces = []
        for j in range(nr):
            for i in range(nx):
                if not hole and j == 0:
                    faces.append(quad(node(i, 0, k), node(i + 1, 0, k), node(i + 1, 1, k), node(i, 1, k)))
                else:
                    faces.append(quad(node(i, j, k), node(i + 1, j, k), node(i + 1, j + 1, k), node(i, j + 1, k)))
        mk.append((name, faces))
    for name, i in (("inlet", 0), ("outlet", nx)):
        faces = []
        for k in range(nt):
            for j in range(nr):
                if not hole and j == 0:
                    faces.append((5, (node(i, 0, k), node(i, 1, k), node(i, 1, k + 1))))
                else:
                    faces.append(quad(node(i, j, k), node(i, j + 1, k), node(i, j + 1, k + 1), node(i, j, k + 1)))
        mk.append((name, faces))
    _write(path, 3, np.array(pts), el, mk)


# ------------------------------------------------------------------------------------------------ config and run
def base_cfg(model, nu, *, iters, cfl, restart, conv=-13, uinit=(1.0, 0.0, 0.0), solver=None):
    s = solver or ("INC_NAVIER_STOKES" if model == "LAMINAR" else "INC_RANS")
    L = [f"SOLVER= {s}"] + TURB[model] + [
        "INC_DENSITY_MODEL= CONSTANT", "INC_DENSITY_INIT= 1.0", "INC_ENERGY_EQUATION= NO",
        f"INC_VELOCITY_INIT= ( {fmt(uinit[0])}, {fmt(uinit[1])}, {fmt(uinit[2])} )",
        "INC_NONDIM= DIMENSIONAL", "INC_DENSITY_REF= 1.0", "INC_VELOCITY_REF= 1.0", "INC_TEMPERATURE_INIT= 288.15",
        "VISCOSITY_MODEL= CONSTANT_VISCOSITY", f"MU_CONSTANT= {fmt(nu)}",
        "REF_LENGTH= 1.0", "REF_AREA= 1.0", "NUM_METHOD_GRAD= WEIGHTED_LEAST_SQUARES",
        f"CFL_NUMBER= {fmt(cfl)}", "CFL_ADAPT= NO", f"ITER= {iters}", "LINEAR_SOLVER= FGMRES",
        "LINEAR_SOLVER_PREC= ILU", "LINEAR_SOLVER_ERROR= 1E-12", "LINEAR_SOLVER_ITER= 25", "CONV_NUM_METHOD_FLOW= FDS",
        "MUSCL_FLOW= YES", "SLOPE_LIMITER_FLOW= NONE", "TIME_DISCRE_FLOW= EULER_IMPLICIT",
        "CONV_NUM_METHOD_TURB= SCALAR_UPWIND", "MUSCL_TURB= NO", "TIME_DISCRE_TURB= EULER_IMPLICIT",
        "CONV_FIELD= RMS_PRESSURE", f"CONV_RESIDUAL_MINVAL= {conv}", "MESH_FORMAT= SU2",
        f"RESTART_SOL= {'YES' if restart else 'NO'}", "READ_BINARY_RESTART= NO", "SOLUTION_FILENAME= restart.csv",
        "RESTART_FILENAME= restart.csv", "OUTPUT_FILES= RESTART_ASCII, SURFACE_CSV", "TABULAR_FORMAT= CSV",
        "CONV_FILENAME= history", "SURFACE_FILENAME= surface", "OUTPUT_PRECISION= 15",
        "SCREEN_WRT_FREQ_INNER= 1000", "HISTORY_OUTPUT= ITER RMS_RES"]
    return L


def run(workdir, lines, cfg="run.cfg", log="su2.log", binary=None):
    Path(workdir, cfg).write_text("\n".join(lines) + "\n")
    with open(Path(workdir) / log, "w") as lg:
        r = subprocess.run([binary or SU2, cfg], cwd=workdir, stdout=lg, stderr=subprocess.STDOUT,
                           env=dict(os.environ, OMP_NUM_THREADS="1"))
    if r.returncode != 0:
        tail = "\n".join(Path(workdir, log).read_text(errors="replace").splitlines()[-30:])
        raise RuntimeError(f"SU2 failed (exit {r.returncode}) in {workdir}:\n{tail}")


def restart(workdir, name="restart.csv"):
    rows = [l.split(",") for l in Path(workdir, name).read_text().splitlines() if l.strip()]
    head = [h.strip().strip('"') for h in rows[0]]
    a = np.array([[float(v) for v in r] for r in rows[1:]])
    return {h: a[:, i] for i, h in enumerate(head)}


def last_residual(workdir):
    rows = [l for l in Path(workdir, "history.csv").read_text().splitlines() if l.strip()]
    head = [h.strip().strip('"') for h in rows[0].split(",")]
    vals = [float(v) for v in rows[-1].split(",")]
    return dict(zip(head, vals))


def by_level(key, *cols, tol=1e-9):
    """Average columns over all nodes sharing a key value (rounded to tol)."""
    k = np.round(np.asarray(key) / tol) * tol
    lev, inv = np.unique(k, return_inverse=True)
    cnt = np.bincount(inv)
    return [lev] + [np.bincount(inv, weights=c) / cnt for c in cols]


def order(errs, ratio=2.0):
    return [math.log(abs(errs[i]) / abs(errs[i + 1])) / math.log(ratio) for i in range(len(errs) - 1)]
