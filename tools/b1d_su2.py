#!/usr/bin/env python3
"""B1D reference-model runs in SU2 (design sections 6, 7, 17, 18, 19): grids, configs, drivers, extraction.

Scope of this file (stage three): the three REFERENCE models (S-A, k-omega 2006 with klim, SST-Vm) on the frozen B1D
rows of families F1, F2 and F6.  No rule of ours is run.  Dimensionless runs (rho = 1); the SU2 build is the patched
8.5.0 of tools/su2_build_source.sh (patches 0001, 0002; 0003 for the k-omega axisymmetric terms, see STATE.md).

    python tools/b1d_su2.py grids   [--rows F1,F2,F6]        write the grid files and their y+ check, per row
    python tools/b1d_su2.py run ROW MODEL GRID [--dim 2|3]   one run
    python tools/b1d_su2.py laminar                          the laminar exact checks (committed log)

Grids (design 19 N1, A2.1):
  * planar flows: 2-D slab, 4 streamwise cells (cell width = the half height, so L = 4 half heights, same on every grid); 3-D: 4 periodic
    spanwise cells of the same width.
  * pipe and annulus: 2-D AXISYMMETRIC (y = radius); 3-D: a 5 degree wedge, 4 azimuthal cells, rotational periodic sides.
  * G1: first cell height = nu/u_tau (y+ = 1 at the top face of the first cell, u_tau from the row's reference centre),
    ratio exactly 1.15 until the spacing reaches 2% of the half height (radius), then uniform. G2 halves every
    wall-normal cell of G1, G3 halves G2.
"""
import gzip
import json
import shutil
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SU2 = os.environ.get("B1D_SU2", "/opt/su2/patched-haswell/bin/SU2_CFD")
RATIO = 1.15
CAP_FRAC = 0.02
NSTREAM = 4
LIN_ITER = 25
NSPAN = 4   # spanwise (planar) or azimuthal (wedge) cells
WEDGE_DEG = 5.0

# ------------------------------------------------------------------------------------------------------ grids


def _march(start, sign, d1, cap, ymid):
    pts, s = [start], d1
    while True:
        nxt = pts[-1] + sign * s
        if sign * (nxt - ymid) >= 0:
            return pts, s
        pts.append(nxt)
        s = min(s * RATIO, cap)


def wall_normal_nodes(y0, y1, d_lo, d_hi, cap):
    """G1 nodes between y0 and y1. d_lo/d_hi: first cell height at that end, None = no refinement (uniform cap)."""
    ymid = 0.5 * (y0 + y1)
    L, sL = _march(y0, +1, cap if d_lo is None else d_lo, cap, ymid)
    R, sR = _march(y1, -1, cap if d_hi is None else d_hi, cap, ymid)
    gap = R[-1] - L[-1]
    n = max(1, int(round(gap / (0.5 * (sL + sR)))))
    mid = [L[-1] + gap * k / n for k in range(1, n)]
    return np.array(L + mid + R[::-1])


def refine(y):
    """Halve every wall-normal cell (G1 -> G2 -> G3)."""
    out = np.empty(2 * len(y) - 1)
    out[0::2] = y
    out[1::2] = 0.5 * (y[1:] + y[:-1])
    return out


def grid_nodes(spec, level):
    y = wall_normal_nodes(spec["y0"], spec["y1"], spec["d_lo"], spec["d_hi"], CAP_FRAC * spec["Lref"])
    for _ in range(level - 1):
        y = refine(y)
    return y


def _fmt(v):
    return f"{v:.15g}"


def write_mesh(path, y, spec, dim=2):
    """SU2 mesh of one wall-normal column of 4 cells (2-D), extruded (3-D planar) or wedge (3-D axisymmetric).
    Markers: lo, hi (wall or sym), inlet/outlet (periodic, translation L in x), and for 3-D sides zlo/zhi."""
    ny = len(y) - 1
    dx = spec["Lref"]
    nx = NSTREAM
    L = nx * dx
    x = np.linspace(0.0, L, nx + 1)
    lines = []
    if dim == 2:
        idx = lambda i, j: j * (nx + 1) + i
        pts = [(xx, yy) for yy in y for xx in x]
        el = [(idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1)) for j in range(ny) for i in range(nx)]
        lines += ["NDIME= 2", f"NELEM= {len(el)}"] + [f"9 {a} {b} {c} {d} {k}" for k, (a, b, c, d) in enumerate(el)]
        lines += [f"NPOIN= {len(pts)}"] + [f"{_fmt(p[0])} {_fmt(p[1])} {k}" for k, p in enumerate(pts)]
        mk = [("lo", [(idx(i, 0), idx(i + 1, 0)) for i in range(nx)]),
              ("hi", [(idx(i + 1, ny), idx(i, ny)) for i in range(nx)]),
              ("inlet", [(idx(0, j + 1), idx(0, j)) for j in range(ny)]),
              ("outlet", [(idx(nx, j), idx(nx, j + 1)) for j in range(ny)])]
        lines.append(f"NMARK= {len(mk)}")
        for name, segs in mk:
            lines += [f"MARKER_TAG= {name}", f"MARKER_ELEMS= {len(segs)}"] + [f"3 {a} {b}" for a, b in segs]
    else:
        axis0 = bool(spec["axisym"]) and abs(y[0]) < 1e-14
        nz = 1 if axis0 else NSPAN   # pipe wedge: 1 azimuthal cell of 5 deg (STATE.md deviation D2)
        wedge = bool(spec["axisym"])
        axis_row = wedge and abs(y[0]) < 1e-14
        th = np.radians(WEDGE_DEG) * np.arange(nz + 1) / nz if wedge else None
        zs = np.linspace(0.0, L, nz + 1)
        ids, pts = {}, []

        def node(i, j, k):
            kk = 0 if (wedge and j == 0 and axis_row) else k
            key = (i, j, kk)
            if key not in ids:
                ids[key] = len(pts)
                pts.append((x[i], y[j] * math.cos(th[kk]), y[j] * math.sin(th[kk])) if wedge else (x[i], y[j], zs[kk]))
            return ids[key]

        el, B = [], {n: [] for n in ("lo", "hi", "inlet", "outlet", "zlo", "zhi")}
        for j in range(ny):
            ax = axis_row and j == 0
            for k in range(nz):
                for i in range(nx):
                    if ax:   # prism at the axis: triangle (axis, r1@k, r1@k+1) extruded in x
                        el.append((13, (node(i, 0, 0), node(i, 1, k + 1), node(i, 1, k),
                                        node(i + 1, 0, 0), node(i + 1, 1, k + 1), node(i + 1, 1, k))))
                    else:
                        el.append((12, (node(i, j, k), node(i + 1, j, k), node(i + 1, j + 1, k), node(i, j + 1, k),
                                        node(i, j, k + 1), node(i + 1, j, k + 1), node(i + 1, j + 1, k + 1),
                                        node(i, j + 1, k + 1))))
        for k in range(nz):
            for i in range(nx):
                if not axis_row:
                    B["lo"].append((9, (node(i, 0, k), node(i, 0, k + 1), node(i + 1, 0, k + 1), node(i + 1, 0, k))))
                B["hi"].append((9, (node(i, ny, k), node(i + 1, ny, k), node(i + 1, ny, k + 1), node(i, ny, k + 1))))
        for j in range(ny):
            ax = axis_row and j == 0
            for k in range(nz):
                if ax:
                    B["inlet"].append((5, (node(0, 0, 0), node(0, 1, k), node(0, 1, k + 1))))
                    B["outlet"].append((5, (node(nx, 0, 0), node(nx, 1, k + 1), node(nx, 1, k))))
                else:
                    B["inlet"].append((9, (node(0, j, k), node(0, j, k + 1), node(0, j + 1, k + 1), node(0, j + 1, k))))
                    B["outlet"].append((9, (node(nx, j, k), node(nx, j + 1, k), node(nx, j + 1, k + 1), node(nx, j, k + 1))))
            for i in range(nx):
                B["zlo"].append((9, (node(i, j, 0), node(i + 1, j, 0), node(i + 1, j + 1, 0), node(i, j + 1, 0))))
                B["zhi"].append((9, (node(i, j, nz), node(i, j + 1, nz), node(i + 1, j + 1, nz), node(i + 1, j, nz))))
        lines += ["NDIME= 3", f"NELEM= {len(el)}"] + [f"{t} " + " ".join(map(str, e)) + f" {k}" for k, (t, e) in enumerate(el)]
        lines += [f"NPOIN= {len(pts)}"] + [f"{_fmt(p[0])} {_fmt(p[1])} {_fmt(p[2])} {k}" for k, p in enumerate(pts)]
        mk = [(n, sg) for n, sg in B.items() if sg]
        lines.append(f"NMARK= {len(mk)}")
        for name, segs in mk:
            lines += [f"MARKER_TAG= {name}", f"MARKER_ELEMS= {len(segs)}"] + [f"{t} " + " ".join(map(str, e)) for t, e in segs]
    text = "\n".join(lines) + "\n"
    if str(path).endswith(".gz"):
        with gzip.GzipFile(path, "wb", mtime=0) as f:
            f.write(text.encode())
    else:
        Path(path).write_text(text)
    return L


def read_mesh_text(path):
    p = str(path)
    return gzip.open(p, "rt").read() if p.endswith(".gz") else Path(p).read_text()



# ------------------------------------------------------------------------------------------------------ configs

TURB = {
    "SA": ("KIND_TURB_MODEL= SA\nSA_OPTIONS= WITHFT2\nFREESTREAM_NU_FACTOR= 3.0", None),
    "KW2006": ("KIND_TURB_MODEL= KW2006\nKW2006_KLIM= YES\nFREESTREAM_TURB2LAMVISCRATIO= 0.009", "tu"),
    "SST": ("KIND_TURB_MODEL= SST\nSST_OPTIONS= V1994m, VORTICITY\nFREESTREAM_TURB2LAMVISCRATIO= 0.009", "tu"),
    "LAMINAR": ("KIND_TURB_MODEL= NONE", None),
}
K_OVER_U2 = 2.25e-7      # design 6: k_inf / U_ref^2 (TMR 9e-9 a^2 at M 0.2)
TU_FS = math.sqrt(K_OVER_U2 / 1.5)   # SU2 k = 1.5 (U Tu)^2


def write_cfg_inc(path, model, mesh, *, nu, dp, uref, iters, cfl, restart, axisym, wall_vel=None, dim=2,
                  periodic_pairs="", markers=None, extra="", conv=-12, force=None):
    """Incompressible (INC_RANS / INC_NAVIER_STOKES) streamwise-periodic slab. rho = 1. dp = pressure drop over the
    period (= force per volume x L).  wall_vel: {marker: u}."""
    turb, tu = TURB[model]
    solver = "INC_NAVIER_STOKES" if model == "LAMINAR" else "INC_RANS"
    mk = markers or {"wall": ["lo", "hi"], "sym": []}
    lines = [f"SOLVER= {solver}", turb]
    if tu:
        lines.append(f"FREESTREAM_TURBULENCEINTENSITY= {TU_FS:.10g}")
    lines += [
        "INC_DENSITY_MODEL= CONSTANT", "INC_DENSITY_INIT= 1.0", "INC_ENERGY_EQUATION= NO",
        f"INC_VELOCITY_INIT= ( {uref:.12g}, 0.0, 0.0 )", "INC_NONDIM= DIMENSIONAL", "INC_DENSITY_REF= 1.0",
        "INC_VELOCITY_REF= 1.0", "INC_TEMPERATURE_INIT= 288.15", "VISCOSITY_MODEL= CONSTANT_VISCOSITY",
        f"MU_CONSTANT= {nu:.15g}",
    ]
    if force is None:    # force = (f, L): body force f per volume (axisymmetric: SU2 forbids streamwise periodicity there)
        lines += ["KIND_STREAMWISE_PERIODIC= PRESSURE_DROP", f"STREAMWISE_PERIODIC_PRESSURE_DROP= {dp:.15g}"]
    else:
        lines += ["BODY_FORCE= YES", f"BODY_FORCE_VECTOR= ( {force:.15g}, 0.0, 0.0 )"]
    if axisym:
        lines.append("AXISYMMETRIC= YES")
    if wall_vel:
        names = [m for m in wall_vel]
        lines += [f"MARKER_MOVING= ( {', '.join(names)} )",
                  "SURFACE_MOVEMENT= " + ", ".join(["MOVING_WALL"] * len(names)),
                  "SURFACE_TRANSLATION_RATE= " + ", ".join(f"{wall_vel[m]:.15g}, 0.0, 0.0" for m in names)]
    walls = mk["wall"]
    lines += ["MARKER_HEATFLUX= ( " + ", ".join(f"{m}, 0.0" for m in walls) + " )"]
    if mk["sym"]:
        lines.append("MARKER_SYM= ( " + ", ".join(mk["sym"]) + " )")
    lines += [periodic_pairs or "MARKER_PERIODIC= ( inlet, outlet, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, %.15g, 0.0, 0.0 )" % 0.0,
              "MARKER_PLOTTING= ( " + ", ".join(walls) + " )", "MARKER_MONITORING= ( " + ", ".join(walls) + " )",
              "REF_LENGTH= 1.0", "REF_AREA= 1.0", "NUM_METHOD_GRAD= WEIGHTED_LEAST_SQUARES",
              f"CFL_NUMBER= {cfl}", "CFL_ADAPT= NO", f"ITER= {iters}", "LINEAR_SOLVER= FGMRES",
              "LINEAR_SOLVER_PREC= ILU", "LINEAR_SOLVER_ERROR= 1E-12", f"LINEAR_SOLVER_ITER= {LIN_ITER}", "CONV_NUM_METHOD_FLOW= FDS", "MUSCL_FLOW= YES",
              "SLOPE_LIMITER_FLOW= NONE", "TIME_DISCRE_FLOW= EULER_IMPLICIT", "CONV_NUM_METHOD_TURB= SCALAR_UPWIND",
              "MUSCL_TURB= NO", "TIME_DISCRE_TURB= EULER_IMPLICIT", "CONV_FIELD= RMS_PRESSURE",
              f"CONV_RESIDUAL_MINVAL= {conv}", f"MESH_FILENAME= {mesh}", "MESH_FORMAT= SU2",
              f"RESTART_SOL= {'YES' if restart else 'NO'}", "READ_BINARY_RESTART= NO", "SOLUTION_FILENAME= restart.csv",
              "RESTART_FILENAME= restart.csv", "OUTPUT_FILES= RESTART_ASCII, SURFACE_CSV", "TABULAR_FORMAT= CSV",
              "CONV_FILENAME= history", "SURFACE_FILENAME= surface", "OUTPUT_PRECISION= 12",
              "SCREEN_WRT_FREQ_INNER= 1000", "HISTORY_OUTPUT= ITER RMS_RES", extra]
    Path(path).write_text("\n".join(l for l in lines if l is not None) + "\n")


def run_su2(workdir, cfg="run.cfg", log="su2.log"):
    with open(Path(workdir) / log, "w") as lg:
        r = subprocess.run([SU2, cfg], cwd=workdir, stdout=lg, stderr=subprocess.STDOUT,
                           env=dict(os.environ, OMP_NUM_THREADS="1"))
    return r.returncode


def read_csv_table(path):
    rows = [l.split(",") for l in Path(path).read_text().splitlines() if l.strip()]
    head = [h.strip().strip('"') for h in rows[0]]
    return head, np.array([[float(v) for v in r] for r in rows[1:]])



def periodic_string(spec, dim, L, wedge_sign=+1.0):
    s = f"MARKER_PERIODIC= ( inlet, outlet, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, {L:.15g}, 0.0, 0.0"
    if dim == 3:
        if spec["axisym"] and spec["lo"] == "axis":
            pass            # pipe wedge: symmetry side planes (see write_mesh)
        elif spec["axisym"]:
            s += f", zlo, zhi, 0.0, 0.0, 0.0, {wedge_sign * WEDGE_DEG:.15g}, 0.0, 0.0, 0.0, 0.0, 0.0"
        else:
            s += f", zlo, zhi, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, {L:.15g}"
    return s + " )"


def profile(path, names=("Velocity_x",), wedge=False):
    """Streamwise (and spanwise / azimuthal) average of a restart file at each distinct y (radius, wedge: hypot(y, z))."""
    h, a = read_csv_table(path)
    y = a[:, h.index("y")]
    yy = np.hypot(y, a[:, h.index("z")]) if wedge else y
    key = np.round(yy, 10)
    uy, inv = np.unique(key, return_inverse=True)
    cnt = np.bincount(inv)
    out = {"y": np.bincount(inv, weights=yy) / cnt}
    for n in names:
        out[n] = np.bincount(inv, weights=a[:, h.index(n)]) / cnt
    return out


def wall_shear(y, u, nu, uwall, side):
    """tau/rho of the wall: nu d(u - u_wall)/dn from the quadratic through (wall, first node, second node), n = distance
    from the wall into the fluid; positive when the fluid is faster than the wall (the wall drags it back)."""
    if side == "lo":
        d, du = y[:3] - y[0], u[:3] - uwall
    else:
        d, du = y[-1] - y[-3:][::-1], u[-3:][::-1] - uwall
    A = np.array([[d[1], d[1] ** 2], [d[2], d[2] ** 2]])
    a_, _ = np.linalg.solve(A, du[1:3])
    return nu * a_


def bulk(y, u, axisym):
    w = y if axisym else np.ones_like(y)
    return np.trapezoid(u * w, y) / np.trapezoid(w, y)



# ------------------------------------------------------------------------------------------------------ row specs

ROWS = ROOT / "reports/turbmom_ops/b1d/rows.json"
WORK = Path(os.environ.get("B1D_WORK", "/tmp/b1d_runs"))
GRIDDIR = ROOT / "reports/turbmom_ops/b1d/grids"
RESDIR = ROOT / "reports/turbmom_ops/b1d/runs"
MODELS = ("SA", "KW2006", "SST")
CORENFLOS_NU, CORENFLOS_DELTA = 1.5e-5, 14.85e-3


def load_rows(families=("F1", "F2", "F6")):
    d = json.loads(ROWS.read_text())
    return [r for r in d["rows"] if r["family"] in families]


def _row_by_id(rows, rid):
    return next(r for r in rows if r["row_id"] == rid)


def build_specs(rows=None):
    """Run specifications (one per physical run; several rows can share one run) from the frozen rows.json.
    Units: rho = 1, half height / radius / gap-half scale Lref; each run records how every row's T1 is read."""
    rows = rows or load_rows()
    specs = {}

    def add(sid, **kw):
        sp = specs.setdefault(sid, dict(id=sid, rows={}, kind="inc", wall_vel={}, force=None, ub_target=None, axisym=False,
                                        lo="wall", hi="wall", theta=None))
        sp.update({k: v for k, v in kw.items() if k != "row"})
        if "row" in kw:
            sp["rows"][kw["row"][0]] = kw["row"][1]
        return sp

    byid = {r["row_id"]: r for r in rows}
    for r in rows:
        rid, fl = r["row_id"], r["flow"]
        ci, pa = r["case_inputs"], r["parameters"]
        c = r["value_centre"]
        if fl == "channel":
            Re = ci["Re_tau"]
            # mirror-symmetric: run the half channel with a symmetry plane at the centreline (deviation D6)
            add(rid, flow=fl, y0=0.0, y1=1.0, Lref=1.0, nu=1.0 / Re, force=1.0, hi="sym", d_lo=1.0 / Re, d_hi=None,
                ub_est=c, row=(rid, "Ub_plus"), u_ref=c)
        elif fl == "open_channel":
            Re = ci["Re_b"]
            add(rid, flow=fl, y0=0.0, y1=1.0, Lref=1.0, nu=1.0 / Re, ub_target=1.0, hi="sym", d_lo=(1.0 / Re) * c, d_hi=None,
                ub_est=1.0, row=(rid, "Ub_plus"), u_ref=1.0, g_est=1.0 / c ** 2)
        elif fl == "pipe":
            Re = ci["Re_D"] if "Re_D" in ci else ci["Re_b"]
            if r["quantity"] == "lambda":
                utau = math.sqrt(c / 8.0)
                q = "lambda"
            else:
                utau = 1.0 / c
                q = "Ub_plus"
            nu = 2.0 / Re
            add(rid, flow=fl, y0=0.0, y1=1.0, Lref=1.0, nu=nu, ub_target=1.0, axisym=True, lo="axis", d_lo=None,
                d_hi=nu / utau, ub_est=1.0, row=(rid, q), u_ref=1.0, g_est=2.0 * utau ** 2)
        elif fl == "annulus_axial":
            a = pa["alpha"]
            sid = f"annulus_axial.alpha{a:g}"
            ri = pa["r_i_over_gap"]
            nu = 1.0 / ci["R_b"]
            ci_row = byid[f"annulus_axial.Cf_i.alpha{a:g}"]["value_centre"]
            co_row = byid[f"annulus_axial.Cf_o.alpha{a:g}"]["value_centre"]
            q = "Cf_inner" if ".Cf_i." in rid else "Cf_outer"
            add(sid, flow=fl, y0=ri, y1=ri + 1.0, Lref=0.5, nu=nu, ub_target=1.0, axisym=True,
                d_lo=nu / math.sqrt(ci_row / 2), d_hi=nu / math.sqrt(co_row / 2), ub_est=1.0, row=(rid, q), u_ref=1.0,
                g_est=(ci_row / 2 * ri + co_row / 2 * (ri + 1.0)) * 2.0 / ((ri + 1.0) ** 2 - ri ** 2))
        elif fl == "couette":
            Re = ci["Re_c"]
            utau = math.sqrt(c / 2.0)
            add(rid, flow=fl, y0=0.0, y1=2.0, Lref=1.0, nu=1.0 / Re, force=0.0, wall_vel={"lo": -1.0, "hi": 1.0},
                d_lo=1.0 / Re / utau, d_hi=1.0 / Re / utau, ub_est=0.0, row=(rid, "Cf_couette"), u_ref=1.0)
        elif fl == "couette_poiseuille":
            grp = rid.split(".")[0]
            if grp == "cp_kkh":
                case = rid.split(".")[-1]
                sid = f"cp_kkh.{case}"
                Re = ci["Uw_delta_over_nu"]
                rtf, rtm = pa["Retau_fixed"], pa["Retau_moving"]
                q = "Retau_fixed" if ".Retau_fixed." in rid else "Retau_moving"
                add(sid, flow=fl, y0=0.0, y1=2.0, Lref=1.0, nu=1.0 / Re, force=ci["minus_dP_dx_delta_over_rhoUw2"],
                    wall_vel={"lo": 0.0, "hi": 1.0}, d_lo=1.0 / max(rtf, rtm), d_hi=1.0 / max(rtf, rtm), ub_est=0.5,
                    row=(rid, q), u_ref=1.0)
            elif grp == "cp_cpqs":
                case = rid.split(".")[-1]
                sid = f"cp_cpqs.{case}"
                Re = ci["Re_Uw_h_over_nu"]
                rt = c
                add(sid, flow=fl, y0=0.0, y1=2.0, Lref=1.0, nu=1.0 / Re, force=ci["P"], wall_vel={"lo": -1.0, "hi": 1.0},
                    d_lo=1.0 / rt, d_hi=1.0 / rt, ub_est=0.0, row=(rid, "Retau_fpg"), u_ref=1.0)
            elif grp == "cp_corenflos":
                case = pa["case"]
                sid = f"cp_corenflos.{case}"
                Rq, Rw = ci["Re_q"], ci["Re_w"]
                nu = 2.0 / Rq
                rt_ref = max(_corenflos_retau(case, "m"), _corenflos_retau(case, "f"))
                q = "Retau_fixed" if ".Retau_fixed." in rid else "Retau_moving"
                add(sid, flow=fl, y0=0.0, y1=2.0, Lref=1.0, nu=nu, ub_target=1.0, additive_ctrl=True, wall_vel={"lo": Rw / Rq, "hi": 0.0},
                    d_lo=1.0 / rt_ref, d_hi=1.0 / rt_ref, ub_est=1.0, row=(rid, q), u_ref=max(1.0, Rw / Rq),
                    g_est=0.5 * ((_corenflos_retau(case, "f") * nu / 2.0) ** 2 + (_corenflos_retau(case, "m") * nu / 2.0) ** 2))
            elif grp == "cp_cheng":
                Re = ci["Re"]
                th0 = pa["theta_c_deg"]
                add(rid, flow=fl, y0=0.0, y1=2.0, Lref=1.0, nu=1.0 / Re, theta=th0, Re=Re, additive_ctrl=True, d_lo=1.0 / c, d_hi=1.0 / c,
                    ub_est=1.0, row=(rid, "Retau_top"), u_ref=1.0, g_est=0.5 * (c / Re) ** 2)
        elif fl in ("compressible_channel", "compressible_pipe"):
            add(rid, flow=fl, kind="comp", row=(rid, "Cf_comp"), params=pa, c=c)
    return specs


def _corenflos_retau(case, wall):
    f = ROOT / "data/couette_poiseuille_corenflos/corenflos_cases.dat"
    for ln in f.read_text().splitlines():
        t = ln.split()
        if t and not t[0].startswith("#") and t[0] == case:
            ut = float(t[5] if wall == "f" else t[4])
            return ut * CORENFLOS_DELTA / CORENFLOS_NU
    raise KeyError(case)



# ------------------------------------------------------------------------------------------------------ drivers

TURB_NAMES = {"SA": ("Nu_Tilde",), "KW2006": ("Turb_Kin_Energy", "Omega"), "SST": ("Turb_Kin_Energy", "Omega"), "LAMINAR": ()}


def spec_markers(sp, dim=2):
    """SU2 marker names by role: lo/hi are wall or sym (axis, free surface)."""
    wall = [m for m, kind in (("lo", sp["lo"]), ("hi", sp["hi"])) if kind == "wall"]
    sym = [m for m, kind in (("lo", sp["lo"]), ("hi", sp["hi"])) if kind in ("sym", "axis") and not (dim == 3 and kind == "axis")]
    if dim == 3 and sp["axisym"] and sp["lo"] == "axis":
        sym += ["zlo", "zhi"]
    return {"wall": wall, "sym": sym}


def mesh_path(sp, level, dim):
    return GRIDDIR / sp["id"] / (f"G{level}.su2.gz" if dim == 2 else f"G{level}_3d.su2.gz")


def y_nodes(sp, level):
    d_lo = sp["d_lo"] if sp["lo"] == "wall" else None
    d_hi = sp["d_hi"] if sp["hi"] == "wall" else None
    cap = CAP_FRAC * sp["Lref"]
    d_lo = None if d_lo is None else min(d_lo, cap)
    d_hi = None if d_hi is None else min(d_hi, cap)
    y = wall_normal_nodes(sp["y0"], sp["y1"], d_lo, d_hi, cap)
    for _ in range(level - 1):
        y = refine(y)
    return y


def ic_profile(sp, y, ub, wall_vel):
    """Initial u(y): linear between the wall velocities plus a 1/7 power-law shape carrying the rest of the flow rate."""
    y0, y1 = sp["y0"], sp["y1"]
    ulo = wall_vel.get("lo", 0.0)
    uhi = wall_vel.get("hi", 0.0)
    ulin = ulo + (uhi - ulo) * (y - y0) / (y1 - y0)
    dl = np.where(sp["lo"] == "wall", y - y0, 1e9) if sp["lo"] == "wall" else np.full_like(y, 1e9)
    dh = (y1 - y) if sp["hi"] == "wall" else np.full_like(y, 1e9)
    d = np.minimum(dl, dh)
    dm = 0.5 * (y1 - y0) if (sp["lo"] == "wall" and sp["hi"] == "wall") else (y1 - y0)
    shape = np.clip(d / dm, 0, 1) ** (1.0 / 7.0)
    w = y if sp["axisym"] else np.ones_like(y)
    ulin_b = np.trapezoid(ulin * w, y) / np.trapezoid(w, y)
    sh_b = np.trapezoid(shape * w, y) / np.trapezoid(w, y)
    return ulin + (ub - ulin_b) * shape / max(sh_b, 1e-12)


def write_restart(template, out, y_new_profile):
    """Copy a restart file replacing columns by name using a {name: array over y} dict (interpolated against y)."""
    lines = Path(template).read_text().splitlines()
    head = [h.strip().strip('"') for h in lines[0].split(",")]
    a = np.array([[float(v) for v in l.split(",")] for l in lines[1:]])
    yc = a[:, head.index("y")]
    if "z" in head and y_new_profile.get("wedge"):
        yc = np.hypot(yc, a[:, head.index("z")])
    yp = y_new_profile["y"]
    for n, arr in y_new_profile.items():
        if n in ("y", "wedge") or n not in head:
            continue
        a[:, head.index(n)] = np.interp(yc, yp, arr)
    with open(out, "w") as f:
        f.write(lines[0] + "\n")
        for row in a:
            f.write(", ".join(f"{v:.15e}" if i else f"{int(v)}" for i, v in enumerate(row)) + "\n")


class RunResult(dict):
    pass


def evaluate(sp, wd, dim):
    """Profiles and integral quantities from restart.csv in wd."""
    names = ["Velocity_x"] + [n for n in TURB_NAMES[wd_model(wd)] if True]
    pr = profile(Path(wd) / "restart.csv", names + (["Eddy_Viscosity"] if False else []), wedge=(dim == 3 and sp["axisym"]))
    y, u = pr["y"], pr["Velocity_x"]
    wv = sp["wall_vel"]
    nu = sp["nu"]
    out = {"ub": bulk(y, u, sp["axisym"])}
    if sp["lo"] == "wall":
        out["tau_lo"] = wall_shear(y, u, nu, wv.get("lo", 0.0), "lo")
    if sp["hi"] == "wall":
        out["tau_hi"] = wall_shear(y, u, nu, wv.get("hi", 0.0), "hi")
    return out, pr


def wd_model(wd):
    return json.loads((Path(wd) / "meta.json").read_text())["model"]


def momentum_balance(sp, G, out):
    """(sum of wall forces)/(driving force) - 1 per unit length, planar or axisymmetric."""
    y0, y1 = sp["y0"], sp["y1"]
    if sp["axisym"]:
        drive = G * (y1 ** 2 - y0 ** 2) / 2.0
        wall = (out.get("tau_lo", 0.0) * y0 if sp["lo"] == "wall" else 0.0) + (out.get("tau_hi", 0.0) * y1 if sp["hi"] == "wall" else 0.0)
    else:
        drive = G * (y1 - y0)
        wall = out.get("tau_lo", 0.0) + out.get("tau_hi", 0.0)
    if drive != 0:
        return wall / drive - 1.0
    return (out.get("tau_lo", 0.0) + out.get("tau_hi", 0.0)) / (abs(out.get("tau_lo", 0.0)) + abs(out.get("tau_hi", 0.0)) + 1e-300)   # Couette: net force


def solve(sp, model, level, dim=2, wd=None, init=None, G=None, max_chunks=100, chunk=1000, cfl=1000.0, tol=5e-4,
          theta_ctrl=None, fix_force=False, log=print):
    """Drive one run to convergence. Returns (result dict, profile dict).  Pressure-driven (force) rows keep G fixed;
    ub_target rows adjust G (a controller on log G) until U_b is within 2e-5 of the target and nothing drifts."""
    wd = Path(wd or WORK / sp["id"] / f"{model}_G{level}_{dim}d")
    wd.mkdir(parents=True, exist_ok=True)
    (wd / "meta.json").write_text(json.dumps({"model": model, "level": level, "dim": dim, "id": sp["id"]}))
    if dim == 3:
        max_chunks = min(max_chunks, 16)
        cfl = min(cfl, 0.5)      # 3-D slabs (cell width = half height) diverge at CFL >~ 1 for high Re; the start is the converged 2-D profile
    mesh = wd / "mesh.su2"
    mp = mesh_path(sp, level, dim)
    mesh.write_text(read_mesh_text(mp))
    L = NSTREAM * sp["Lref"]
    mk = spec_markers(sp, dim)
    wv = dict(sp["wall_vel"])
    wv = {k: v for k, v in wv.items() if sp[k] == "wall"}
    axisym2d = sp["axisym"] and dim == 2
    G0 = sp["force"] if sp["force"] is not None else None
    if G is not None:
        G0 = G
    if G0 is None:       # ub target: guess from the wall-shear estimate of the row's centre
        G0 = sp.get("g_est", 1.0)
    uref = sp["u_ref"]
    # driving: 2-D axisymmetric uses a body force (SU2 forbids streamwise periodicity there); everything else pressure drop
    use_force = axisym2d
    Gc = G0

    def cfg(restart, iters, Gc, cfl_c=None):
        write_cfg_inc(wd / "run.cfg", model, "mesh.su2", nu=sp["nu"], dp=Gc * L, uref=uref, iters=iters, cfl=cfl_c or cfl,
                      restart=restart, axisym=axisym2d, wall_vel=wv or None, markers=mk,
                      periodic_pairs=periodic_string(sp, dim, L), force=(Gc if use_force else None), conv=-14)

    # template restart (1 iteration) then the initial condition
    cfg(False, 1, Gc)
    if run_su2(wd) != 0:
        raise RuntimeError("SU2 failed at the template step: " + (wd / "su2.log").read_text()[-600:])
    if init is None:
        y = y_nodes(sp, level)
        prof = {"y": y, "Velocity_x": ic_profile(sp, y, sp["ub_est"], wv), "wedge": dim == 3 and sp["axisym"]}
    else:
        prof = dict(init)
        prof["wedge"] = dim == 3 and sp["axisym"]
    write_restart(wd / "restart.csv", wd / "restart.csv", prof)
    hist, prev, drifts, series, okh = [], None, [], [], []
    ub_t = sp["ub_target"]
    cfl_cap = cfl
    for ic in range(max_chunks):
        shutil.copy(wd / "restart.csv", wd / "restart.prev")
        for attempt in range(10):
            # start-up ramp (cold start: 10 x 2.5^k; warm start from a nearby solution: cap/30 x 3^k);
            # a diverged chunk is repeated at a third of the CFL
            cfl_c = min(cfl_cap, 10.0 * 2.5 ** ic) if init is None else min(cfl_cap, max(min(10.0, cfl_cap), cfl_cap / 30.0) * 3.0 ** ic)
            cfg(True, chunk, Gc, cfl_c)
            rc = run_su2(wd)
            if rc == 0:
                break
            if "diverged" not in (wd / "su2.log").read_text()[-600:] or attempt == 9:
                raise RuntimeError("SU2 failed: " + (wd / "su2.log").read_text()[-800:])
            shutil.copy(wd / "restart.prev", wd / "restart.csv")
            cfl_cap = max(0.02, cfl_c / 3.0)
        out, pr = evaluate(sp, wd, dim)
        out["G"] = Gc
        if ub_t is not None and sp["theta"] is None and not fix_force:
            ratio = ub_t / out["ub"]
        else:
            ratio = 1.0
        hist.append(out)
        tau_ref = [v for k, v in out.items() if k.startswith("tau_")]
        drift = None
        if prev is not None:
            drift = max(abs(out["ub"] - prev["ub"]) / sp["u_ref"],
                        max(abs(out[k] / prev[k] - 1) for k in out if k.startswith("tau_") and abs(prev[k]) > 1e-14))
        log(f"  [{sp['id']} {model} G{level} {dim}d] chunk {ic}: Ub {out['ub']:.8g} G {Gc:.8g} " +
            " ".join(f"{k} {v:.6g}" for k, v in out.items() if k.startswith("tau_")) + f" drift {drift}")
        ok_ub = (ub_t is None) or fix_force or abs(ratio - 1.0) < 1e-3      # target flow rate to 0.1% (A2.3 asks 0.1% for F6); Cf varies as Re^-0.2: effect < 3e-4
        drifts.append(drift)
        est = None
        if drift is not None and len(drifts) >= 3 and drifts[-2]:
            rho = min(max(drift / drifts[-2], 0.0), 0.995)
            est = drift * rho / (1.0 - rho)       # remaining error if the decay stays geometric
        if drift is not None and ok_ub and (drift < tol / 5.0 or (drift < 1e-4 and est is not None and est < tol)):
            break
        # geometric (Aitken) extrapolation of the slow pseudo-time decay: with the force frozen for four chunks and a stable
        # ratio of successive changes (0.1 < r < 0.985, drifting by < 0.04), the limit x + d r / (1 - r) is reported
        keys = ["ub"] + [k for k in out if k.startswith("tau_")]
        okh.append(ok_ub)
        series.append([out[k] for k in keys])
        if len(series) >= 5 and all(okh[-4:]) and theta_ctrl is None:
            S = np.array(series[-5:])
            D = np.diff(S, axis=0)
            if np.all(np.abs(D[:-1]) > 0):
                r = D[1:] / D[:-1]
                scale = np.array([sp["u_ref"]] + [max(abs(v), 1e-12) for v in S[-1, 1:]])
                if (np.all((r[-1] > 0.1) & (r[-1] < 0.985)) and np.all(np.abs(r[-1] - r[-2]) < 0.04)
                        and np.all(np.abs(r[-2] - r[-3]) < 0.06)):
                    xinf = S[-1] + D[-1] * r[-1] / (1.0 - r[-1])
                    if np.all(np.abs(xinf - S[-1]) / scale < 5e-3):
                        for k, v, v0 in zip(keys, xinf, S[-1]):
                            out["raw_" + k] = float(v0)
                            out[k] = float(v)
                        out["aitken"] = True
                        break
        if ub_t is not None and sp["theta"] is None and not ok_ub and not fix_force:
            if sp.get("additive_ctrl"):
                # Couette-dominated flow rate: the force can change sign, so step it additively with the turbulent sensitivity
                # dU_b/dG ~ L/(0.3 u_tau)  (nu_t ~ 0.1 u_tau L)
                ustar = math.sqrt(max(np.mean([abs(v) for k, v in out.items() if k.startswith("tau_")]), 1e-12))
                Gc = Gc + 0.5 * (ub_t - out["ub"]) * 0.3 * ustar / sp["Lref"]
            else:
                Gc = Gc * ratio ** 1.0        # U_b ~ G^0.55: gain 1 keeps the loop monotone (1.6 oscillated by +-0.2%); frozen inside 1e-3
        prev = out
    else:
        out["unconverged"] = True
    res = dict(out)
    res["chunks"] = len(hist)
    res["converged"] = not out.get("unconverged", False)
    res["momentum_balance"] = momentum_balance(sp, Gc, out)
    res["G"] = Gc
    res["history_tail"] = hist[-3:]
    return res, pr


def quantities(sp, res):
    """T1 values of every row in this run from the run's results (tau = drag of the wall per density)."""
    q = {}
    ub = res["ub"]
    walls = [res[k] for k in ("tau_lo", "tau_hi") if k in res]
    twall = sum(walls) / len(walls)                # channels: mean of the two walls; pipe/open channel: the one wall
    cp = sp["id"].startswith("cp_")
    for rid, kind in sp["rows"].items():
        if kind == "Ub_plus":
            q[rid] = ub / math.sqrt(twall)
        elif kind == "lambda":
            q[rid] = 8.0 * twall / ub ** 2
        elif kind == "Cf_inner":
            q[rid] = 2.0 * res["tau_lo"] / ub ** 2
        elif kind == "Cf_outer":
            q[rid] = 2.0 * res["tau_hi"] / ub ** 2
        elif kind == "Cf_couette":
            q[rid] = 2.0 * 0.5 * (abs(res["tau_lo"]) + abs(res["tau_hi"]))          # u_c = 1
        elif kind == "Retau_fixed":                   # KKH: lower wall fixed; Corenflos: upper wall fixed
            tw = res["tau_lo"] if sp["id"].startswith("cp_kkh") else res["tau_hi"]
            q[rid] = math.sqrt(abs(tw)) / sp["nu"]
        elif kind == "Retau_moving":                  # KKH: upper wall moving; Corenflos: lower wall moving
            tw = res["tau_hi"] if sp["id"].startswith("cp_kkh") else res["tau_lo"]
            q[rid] = math.sqrt(abs(tw)) / sp["nu"]
        elif kind == "Retau_fpg":
            q[rid] = math.sqrt(abs(res["tau_lo"])) / sp["nu"]
        elif kind == "Retau_top":
            q[rid] = math.sqrt(abs(res["tau_hi"])) / sp["nu"]
    return q


def ycheck(sp, y):
    """y+ of the top face of the first cell at each wall, from the row's reference u_tau (u_tau = nu / d1 by construction
    of the reference d1 = nu/u_tau, capped at 2% of the half height)."""
    out = {}
    cap = CAP_FRAC * sp["Lref"]
    for side, d, nodes in (("lo", sp["d_lo"], (y[1] - y[0])), ("hi", sp["d_hi"], (y[-1] - y[-2]))):
        if sp[side] != "wall":
            continue
        ut = sp["nu"] / d              # u_tau of the reference centre at this wall (d = nu/u_tau)
        out[side] = {"first_cell": float(nodes), "u_tau_ref": float(ut), "y_plus_top_face": float(nodes * ut / sp["nu"])}
    return out


def write_grids(sp, levels=(1, 2, 3), dim3=True):
    rec = {"id": sp["id"], "levels": {}}
    for lev in levels:
        y = y_nodes(sp, lev)
        path = mesh_path(sp, lev, 2)
        path.parent.mkdir(parents=True, exist_ok=True)
        write_mesh(path, y, sp, 2)
        r = np.diff(y)
        rec["levels"][f"G{lev}"] = {"cells": int(len(y) - 1), "y_check": ycheck(sp, y), "max_ratio": float(np.max(r[1:] / r[:-1])),
                                   "max_spacing_over_Lref": float(r.max() / sp["Lref"])}
        assert all(v["y_plus_top_face"] <= 1.0 + 1e-9 for v in rec["levels"][f"G{lev}"]["y_check"].values()) or lev > 1
    if dim3:
        write_mesh(mesh_path(sp, 1, 3), y_nodes(sp, 1), sp, 3)
    (mesh_path(sp, 1, 2).parent / "ycheck.json").write_text(json.dumps(rec, indent=1))
    return rec



# ------------------------------------------------------------------------------------------------------ F6 compressible

GAMMA, RGAS, T_W, PR_LAM = 1.4, 287.058, 300.0, {"compressible_channel": 0.72, "compressible_pipe": 0.71}
MU_REF, T_REF, S_SUTH = 1.716e-5, 273.15, 110.4


def mu_suth(T):
    return MU_REF * (T / T_REF) ** 1.5 * (T_REF + S_SUTH) / (T + S_SUTH)


def comp_setup(sp):
    """Dimensional air state of a compressible row: h (half height / radius) = 1 m, T_w = 300 K, Sutherland viscosity."""
    pa = sp["params"]
    Mb, Reb, Ret = pa["M_b"], pa["Re_b"], pa["Re_tau"]
    muw = mu_suth(T_W)
    cw = math.sqrt(GAMMA * RGAS * T_W)
    ub = Mb * cw
    rhob = Reb * muw / (2.0 * ub)               # Re_b = 2 rho_b u_b h / mu_w, h = 1
    cf = sp["c"]
    tau_est = 0.5 * cf * rhob * ub ** 2
    axis = sp["flow"] == "compressible_pipe"
    return dict(Mb=Mb, Reb=Reb, muw=muw, cw=cw, ub=ub, rhob=rhob, mflux=rhob * ub, tau_est=tau_est,
                f_est=(2.0 if axis else 1.0) * tau_est / rhob,   # SU2 BODY_FORCE_VECTOR is a force per unit MASS
                pb=rhob * RGAS * T_W, d1=1.0 / Ret, axis=axis)


def comp_spec(sp):
    st = comp_setup(sp)
    sp.update(dict(kind="comp", y0=0.0, y1=1.0, Lref=1.0, axisym=st["axis"],
                   lo=("axis" if st["axis"] else "wall"), hi=("wall" if st["axis"] else "sym"), d_lo=(None if st["axis"] else st["d1"]),
                   d_hi=(st["d1"] if st["axis"] else None), nu=st["muw"] / st["rhob"],
                   u_ref=st["ub"], ub_est=st["ub"], wall_vel={}, g_est=st["f_est"], mass_target=st["mflux"]))
    return sp


def write_cfg_comp(path, model, mesh, st, sp, *, force, iters, cfl, restart, dim, L, markers):
    turb, tu = TURB[model]
    lines = [f"SOLVER= {'NAVIER_STOKES' if model == 'LAMINAR' else 'RANS'}", turb]
    if tu:
        lines.append(f"FREESTREAM_TURBULENCEINTENSITY= {TU_FS:.10g}")
    lines += ["REF_DIMENSIONALIZATION= DIMENSIONAL", "INIT_OPTION= TD_CONDITIONS", "FREESTREAM_OPTION= TEMPERATURE_FS",
              f"MACH_NUMBER= {st['Mb']}", "AOA= 0.0", f"FREESTREAM_TEMPERATURE= {T_W}", f"FREESTREAM_PRESSURE= {st['pb']:.12g}",
              "FLUID_MODEL= IDEAL_GAS", f"GAMMA_VALUE= {GAMMA}", f"GAS_CONSTANT= {RGAS}", "VISCOSITY_MODEL= SUTHERLAND",
              f"MU_REF= {MU_REF}", f"MU_T_REF= {T_REF}", f"SUTHERLAND_CONSTANT= {S_SUTH}", "CONDUCTIVITY_MODEL= CONSTANT_PRANDTL",
              f"PRANDTL_LAM= {PR_LAM[sp['flow']]}", "PRANDTL_TURB= 0.9",
              "MARKER_ISOTHERMAL= ( " + ", ".join(f"{m}, {T_W}" for m in markers["wall"]) + " )"]
    if markers["sym"]:
        lines.append("MARKER_SYM= ( " + ", ".join(markers["sym"]) + " )")
    if dim == 2 and sp["axisym"]:
        lines.append("AXISYMMETRIC= YES")
    lines += [periodic_string(sp, dim, L), "BODY_FORCE= YES", f"BODY_FORCE_VECTOR= ( {force:.15g}, 0.0, 0.0 )",
              "MARKER_PLOTTING= ( " + ", ".join(markers["wall"]) + " )", "MARKER_MONITORING= ( " + ", ".join(markers["wall"]) + " )",
              "NUM_METHOD_GRAD= WEIGHTED_LEAST_SQUARES", f"CFL_NUMBER= {cfl}", "CFL_ADAPT= NO", f"ITER= {iters}",
              "LINEAR_SOLVER= FGMRES", "LINEAR_SOLVER_PREC= ILU", "LINEAR_SOLVER_ERROR= 1E-10", "LINEAR_SOLVER_ITER= 10",
              "CONV_NUM_METHOD_FLOW= ROE", "MUSCL_FLOW= YES", "SLOPE_LIMITER_FLOW= NONE", "TIME_DISCRE_FLOW= EULER_IMPLICIT",
              "CONV_NUM_METHOD_TURB= SCALAR_UPWIND", "MUSCL_TURB= NO", "TIME_DISCRE_TURB= EULER_IMPLICIT",
              "CONV_FIELD= RMS_DENSITY", "CONV_RESIDUAL_MINVAL= -14", f"MESH_FILENAME= {mesh}", "MESH_FORMAT= SU2",
              f"RESTART_SOL= {'YES' if restart else 'NO'}", "READ_BINARY_RESTART= NO", "SOLUTION_FILENAME= restart.csv",
              "RESTART_FILENAME= restart.csv", "OUTPUT_FILES= RESTART_ASCII", "TABULAR_FORMAT= CSV", "CONV_FILENAME= history",
              "OUTPUT_PRECISION= 12", "SCREEN_WRT_FREQ_INNER= 1000", "HISTORY_OUTPUT= ITER RMS_RES"]
    Path(path).write_text("\n".join(lines) + "\n")


def evaluate_comp(sp, st, wd, dim, F=None):
    names = ["Density", "Momentum_x", "Energy"]
    pr = profile(Path(wd) / "restart.csv", names, wedge=(dim == 3 and sp["axisym"]))
    y, rho, mx, E = pr["y"], pr["Density"], pr["Momentum_x"], pr["Energy"]
    u = mx / rho
    w = y if sp["axisym"] else np.ones_like(y)
    mflux = np.trapezoid(mx * w, y) / np.trapezoid(w, y)
    rhob = np.trapezoid(rho * w, y) / np.trapezoid(w, y)
    out = {"mflux": mflux, "rhob": rhob, "ub": mflux / rhob}
    tw = []
    for side in ("lo", "hi"):
        if sp[side] == "wall":
            tw.append(wall_shear(y, u, st["muw"], 0.0, side) / 1.0)    # tau = mu_w du/dn, returned as nu*du/dn with nu := mu_w
    out["tau_w_meas"] = float(np.mean(tw))                              # wall shear extrapolated from the first nodes
    if F is None:
        out["tau_w"] = out["tau_w_meas"]
    else:                      # steady-state momentum balance, exact for the converged discrete problem: F rho_b h = tau_w
        out["tau_w"] = F * rhob * (0.5 if sp["axisym"] else 1.0) * (sp["y1"] - (sp["y0"] if not sp["axisym"] else 0.0))
        out["balance_meas"] = out["tau_w_meas"] / out["tau_w"] - 1.0
    out["Cf"] = 2.0 * out["tau_w"] / (rhob * out["ub"] ** 2)
    return out, pr


def solve_comp(sp, model, level, dim=2, wd=None, init=None, F=None, max_chunks=120, chunk=2000, cfl=20.0, tol_cf=3e-4,
               tol_m=5e-4, gain=1.3, log=print):
    """Compressible row: body force F per volume, outer loop on F until the bulk mass flux is within tol_m of the
    target (A2.3: 0.1%) and Cf changes by less than tol_cf between loop passes."""
    st = comp_setup(sp)
    if dim == 3:
        cfl = min(cfl, 0.5)
    wd = Path(wd or WORK / sp["id"] / f"{model}_G{level}_{dim}d")
    wd.mkdir(parents=True, exist_ok=True)
    (wd / "meta.json").write_text(json.dumps({"model": model, "level": level, "dim": dim, "id": sp["id"]}))
    mesh = wd / "mesh.su2"
    mesh.write_text(read_mesh_text(mesh_path(sp, level, dim)))
    L = NSTREAM * sp["Lref"]
    mk = spec_markers(sp, dim)
    Fc = F if F is not None else st["f_est"]
    write_cfg_comp(wd / "run.cfg", model, "mesh.su2", st, sp, force=Fc, iters=1, cfl=cfl, restart=False, dim=dim, L=L, markers=mk)
    if run_su2(wd) != 0:
        raise RuntimeError("SU2 failed at the template step: " + (wd / "su2.log").read_text()[-600:])
    if init is None:
        y = y_nodes(sp, level)
        ushape = ic_profile(sp, y, st["ub"], {})
        rho = np.full_like(y, st["rhob"])
        p = st["pb"]
        prof = {"y": y, "Density": rho, "Momentum_x": rho * ushape, "Momentum_y": 0 * y,
                "Energy": p / (GAMMA - 1.0) + 0.5 * rho * ushape ** 2, "wedge": dim == 3 and sp["axisym"]}
    else:
        prof = dict(init)
        prof["wedge"] = dim == 3 and sp["axisym"]
    write_restart(wd / "restart.csv", wd / "restart.csv", prof)
    hist, prev = [], None
    for ic in range(max_chunks):
        write_cfg_comp(wd / "run.cfg", model, "mesh.su2", st, sp, force=Fc, iters=chunk, cfl=cfl, restart=True, dim=dim, L=L, markers=mk)
        if run_su2(wd) != 0:
            raise RuntimeError("SU2 failed: " + (wd / "su2.log").read_text()[-800:])
        out, pr = evaluate_comp(sp, st, wd, dim, F=Fc)
        out["F"] = Fc
        ratio = st["mflux"] / out["mflux"]
        hist.append(out)
        drift = None if prev is None else abs(out["Cf"] / prev["Cf"] - 1.0)
        log(f"  [{sp['id']} {model} G{level} {dim}d] chunk {ic}: mflux/target {out['mflux'] / st['mflux']:.6f} F {Fc:.6g} Cf {out['Cf']:.6g} drift {drift}")
        if drift is not None and drift < tol_cf and abs(ratio - 1.0) < tol_m:
            break
        Fc = Fc * ratio ** gain       # integral-type controller on the force; the fixed point is the mass flux target
        prev = out
    else:
        out["unconverged"] = True
    res = dict(out)
    res.update(chunks=len(hist), converged=not out.get("unconverged", False), F=Fc, history_tail=hist[-3:],
               momentum_balance=out.get("balance_meas"))
    return res, pr



def solve_cheng(sp, model, level, dim=2, init=None, log=print):
    """Cheng et al. (2023) zero-skin-friction Couette-Poiseuille: walls at 0 and 2 move at +-Uc, Re = sqrt(Re_c^2 + Re_M^2),
    flow rate (symmetric frame) Re_M nu/h. For the model, theta = atan(Re_M/Re_c) is the value at which the lower wall
    friction vanishes (the row's outcome): a secant on theta around the source's value, each step an inner U_b solve."""
    Re = sp["Re"]
    nu = sp["nu"]
    cache = {}

    def f(theta_deg, init_p):
        th = math.radians(theta_deg)
        sp2 = dict(sp, theta=None, wall_vel={"lo": math.cos(th), "hi": -math.cos(th)}, ub_target=math.sin(th),
                   u_ref=max(math.cos(th), math.sin(th)), ub_est=math.sin(th))
        # ub_target for the controller must not be zero; wall velocities enter the evaluation through sp2
        wd = WORK / sp["id"] / f"{model}_G{level}_{dim}d_th{theta_deg:.4f}"
        res, pr = solve(sp2, model, level, dim, wd=wd, init=init_p, log=log)
        cache[theta_deg] = (res, pr)
        # ratio of lower-wall to upper-wall friction: zero at the ZSF state
        return res["tau_lo"] / abs(res["tau_hi"]), res, pr

    t0 = sp["theta"]
    r0, res0, pr0 = f(t0, init)
    hist = [(t0, r0)]
    slope = sp.get("theta_slope")            # d(tau_lo/tau_hi)/d(theta) from the previous grid level, if known
    if abs(r0) < 5e-3:
        t1, r1, res1, pr1 = t0, r0, res0, pr0
    else:
        if slope:
            t1 = t0 - r0 / slope
        else:
            t1 = t0 - (1.0 if r0 > 0 else -1.0) * 0.5      # more pressure-driven flow (larger theta) raises tau_lo
        t1 = max(min(t1, t0 + 5.0), t0 - 5.0)
        r1, res1, pr1 = f(t1, pr0)
        hist.append((t1, r1))
    for it in range(12):
        if abs(r1) < 5e-3:
            break
        t2 = t1 - r1 * (t1 - t0) / (r1 - r0) if r1 != r0 else t1 + 0.1
        t2 = max(min(t2, t1 + 5.0), t1 - 5.0)
        t0, r0 = t1, r1
        t1 = t2
        r1, res1, pr1 = f(t1, pr1)
        hist.append((t1, r1))
        log(f"  [{sp['id']} {model} G{level}] theta {t1:.4f} deg: tau_lo/tau_hi {r1:+.4e}")
    res = dict(res1)
    res["theta_deg"] = t1
    res["zsf_residual"] = r1
    res["theta_history"] = hist
    if len(hist) >= 2 and hist[-1][0] != hist[-2][0]:
        res["theta_slope"] = (hist[-1][1] - hist[-2][1]) / (hist[-1][0] - hist[-2][0])
    res["converged"] = bool(res1["converged"] and abs(r1) < 5e-3)
    return res, pr1


# ------------------------------------------------------------------------------------------------------ units and batch

THREED_TOL = 0.005


def row_tol(rowinfo):
    """A2.2 relative tolerance min(2%, w/2) of one row."""
    return min(0.02, rowinfo["w"] / 2.0)


def comp_quantities(sp, res):
    return {rid: res["Cf"] for rid in sp["rows"]}


def run_level(sp, model, level, dim, init, log, cfl=None, tag=None):
    kw = {} if cfl is None else {"cfl": cfl}
    wd = None if tag is None else WORK / sp["id"] / f"{model}_G{level}_{dim}d_{tag}"
    if sp["kind"] == "comp":
        res, pr = solve_comp(sp, model, level, dim, init=init, log=log, **kw)
        return res, pr, comp_quantities(sp, res)
    if sp.get("theta") is not None:
        res, pr = solve_cheng(sp, model, level, dim, init=init, log=log)
    else:
        res, pr = solve(sp, model, level, dim, init=init, log=log, wd=wd, **kw)
    return res, pr, quantities(sp, res)


def run_unit(sid, model, log=print):
    """All levels of one (run, model): G1 and G2 in 2-D, G3 only if A1.1 needs it, then the 3-D G1 check. Writes the
    unit's JSON (and the scored grid's profile)."""
    specs = build_specs()
    sp = specs[sid]
    if sp["kind"] == "comp":
        comp_spec(sp)
    rows = {r["row_id"]: r for r in load_rows()}
    out_path = RESDIR / sid / f"{model}.json"
    if out_path.exists():
        return json.loads(out_path.read_text())
    tols = {rid: row_tol(rows[rid]) for rid in sp["rows"]}
    unit = {"id": sid, "model": model, "tolerances": tols, "levels": {}, "scored_grid": None}
    keep = ("y", "Velocity_x", "Density", "Momentum_x", "Energy") + TURB_NAMES[model]
    init, prev_q, profs = None, None, {}
    sp_lv = sp
    for level in (1, 2, 3):
        res, pr, q = run_level(sp_lv, model, level, 2, init, log)
        if sp.get("theta") is not None:      # next level starts at this level's zero-friction angle and slope
            sp_lv = dict(sp, theta=res["theta_deg"], theta_slope=res.get("theta_slope", sp_lv.get("theta_slope")))
        rec = {"quantities": {k: float(v) for k, v in q.items()}, "result": _clean(res)}
        unit["levels"][f"G{level}"] = rec
        profs[level] = {k: v for k, v in pr.items() if k in keep}
        init = dict(profs[level])
        if "Density" in init:
            init["Momentum_y"] = 0 * pr["y"]
        if prev_q is not None:
            rec["rel_diff_previous"] = {r: float(q[r] / prev_q[r] - 1.0) for r in sp["rows"]}
            rec["agrees_with_previous"] = bool(all(abs(rec["rel_diff_previous"][r]) <= tols[r] for r in sp["rows"]))
            if rec["agrees_with_previous"]:
                unit["scored_grid"] = f"G{level}"      # A1.1: G1-G2 agree -> G2 scored; else G2-G3 agree -> G3 scored
                break
        if level == 1:
            q_g1 = q
            prof_g1 = init
            # path check: a fresh G1 run from the initial condition at a lower CFL cap must reach the same numbers
            if sp["kind"] != "comp" and sp.get("theta") is None and sp["lo"] == "wall" and sp["hi"] == "wall":
                res_b, _, q_b = run_level(sp, model, 1, 2, None, log, cfl=30.0, tag="path")
                unit["path_check"] = {"quantities": {k: float(v) for k, v in q_b.items()},
                                      "rel_diff": {r: float(q_b[r] / q[r] - 1.0) for r in sp["rows"]}}
        prev_q = q
    sg = unit["scored_grid"]
    prof_out = profs[int(sg[1])] if sg else profs[max(profs)]
    (out_path.parent).mkdir(parents=True, exist_ok=True)
    (out_path.parent / f"{model}.profile.json").write_text(json.dumps({k: [float(x) for x in v] for k, v in prof_out.items()}))
    try:
        if sp["kind"] == "comp":
            res3, pr3, q3 = run_level(sp, model, 1, 3, prof_g1, log)
        else:
            # same driving force as the converged 2-D G1 (no flow-rate controller in 3-D): the check compares discretisations
            r1 = unit["levels"]["G1"]["result"]
            sp3 = sp
            if sp.get("theta") is not None:
                th = math.radians(r1["theta_deg"])
                sp3 = dict(sp, theta=None, wall_vel={"lo": math.cos(th), "hi": -math.cos(th)}, ub_target=None, ub_est=math.sin(th),
                           u_ref=max(math.cos(th), math.sin(th)))
            res3, pr3 = solve(sp3, model, 1, 3, init=prof_g1, G=r1["G"], fix_force=True, log=log)
            q3 = quantities(sp, res3)
        unit["threeD"] = {"quantities": {k: float(v) for k, v in q3.items()}, "result": _clean(res3),
                          "rel_diff_to_2d_G1": {r: float(q3[r] / q_g1[r] - 1.0) for r in sp["rows"]}}
        unit["threeD"]["ok"] = bool(all(abs(v) <= THREED_TOL for v in unit["threeD"]["rel_diff_to_2d_G1"].values()))
    except Exception as e:      # recorded, never hidden
        unit["threeD"] = {"error": str(e)[-600:], "ok": False}
    out_path.write_text(json.dumps(unit, indent=1))
    return unit


def _clean(res):
    return json.loads(json.dumps(res, default=float))



# ------------------------------------------------------------------------------------------------------ laminar exact checks

def _lam_inc(work, tag, sp, dim, nu, G, iters=6000, wall_vel=None):
    d = Path(work) / tag
    d.mkdir(parents=True, exist_ok=True)
    y = wall_normal_nodes(sp["y0"], sp["y1"], sp["d_lo"], sp["d_hi"], CAP_FRAC * sp["Lref"])
    L = write_mesh(d / "mesh.su2", y, sp, dim)
    mk = spec_markers(sp, dim)
    axisym2d = sp["axisym"] and dim == 2
    write_cfg_inc(d / "run.cfg", "LAMINAR", "mesh.su2", nu=nu, dp=G * L, uref=1.0, iters=iters, cfl=1000, restart=False,
                  axisym=axisym2d, wall_vel=wall_vel, markers=mk, periodic_pairs=periodic_string(sp, dim, L),
                  force=(G if axisym2d else None), conv=-14)
    if run_su2(d) != 0:
        raise RuntimeError((d / "su2.log").read_text()[-500:])
    pr = profile(d / "restart.csv", ("Velocity_x",), wedge=(dim == 3 and sp["axisym"]))
    return bulk(pr["y"], pr["Velocity_x"], sp["axisym"])


def _lam_comp(work, tag, sp, dim, f, Mb=0.3, iters=30000, cfl=5):
    d = Path(work) / tag
    d.mkdir(parents=True, exist_ok=True)
    y = wall_normal_nodes(sp["y0"], sp["y1"], sp["d_lo"], sp["d_hi"], CAP_FRAC * sp["Lref"])
    L = write_mesh(d / "mesh.su2", y, sp, dim)
    muw = mu_suth(T_W)
    cw = math.sqrt(GAMMA * RGAS * T_W)
    rho = 1.0
    st = dict(Mb=Mb, pb=rho * RGAS * T_W)
    spc = dict(sp, flow="compressible_channel")
    write_cfg_comp(d / "run.cfg", "LAMINAR", "mesh.su2", st, spc, force=f, iters=iters, cfl=cfl, restart=False, dim=dim, L=L,
                   markers=spec_markers(sp, dim))
    # start from the exact incompressible solution (a uniform start does not evolve: smoke b)
    if run_su2_template(d) != 0:
        raise RuntimeError((d / "su2.log").read_text()[-500:])
    yy = wall_normal_nodes(sp["y0"], sp["y1"], sp["d_lo"], sp["d_hi"], CAP_FRAC * sp["Lref"])
    nu = muw / rho
    if sp["axisym"]:
        u0 = f / (4 * nu) * (sp["y1"] ** 2 - yy ** 2)
    else:
        u0 = f / (2 * nu) * (yy - sp["y0"]) * (sp["y1"] - yy)
    prof = {"y": yy, "Density": np.full_like(yy, rho), "Momentum_x": rho * u0, "Momentum_y": 0 * yy,
            "Energy": st["pb"] / (GAMMA - 1.0) + 0.5 * rho * u0 ** 2, "wedge": dim == 3 and sp["axisym"]}
    write_restart(d / "restart.csv", d / "restart.csv", prof)
    write_cfg_comp(d / "run.cfg", "LAMINAR", "mesh.su2", st, spc, force=f, iters=iters, cfl=cfl, restart=True, dim=dim, L=L,
                   markers=spec_markers(sp, dim))
    if run_su2(d) != 0:
        raise RuntimeError((d / "su2.log").read_text()[-500:])
    pr = profile(d / "restart.csv", ("Density", "Momentum_x"), wedge=(dim == 3 and sp["axisym"]))
    w = pr["y"] if sp["axisym"] else np.ones_like(pr["y"])
    ub = np.trapezoid(pr["Momentum_x"] * w, pr["y"]) / np.trapezoid(pr["Density"] * w, pr["y"])
    return ub


def run_su2_template(d):
    """One iteration from scratch, to get the restart file layout of this mesh and configuration."""
    c = (Path(d) / "run.cfg").read_text()
    lines = [("ITER= 1" if l.startswith("ITER=") else "RESTART_SOL= NO" if l.startswith("RESTART_SOL=") else l) for l in c.splitlines()]
    (Path(d) / "run.cfg").write_text("\n".join(lines) + "\n")
    return run_su2(d)


def laminar_checks(work):
    """Laminar exact checks of the SU2 build and the grid conventions (design step 1; 0.1% criterion)."""
    out = []

    def rec(name, v, ex):
        out.append((name, v, ex, 100.0 * (v / ex - 1.0)))

    nu, G = 0.1, 1.0
    pl = dict(y0=0.0, y1=2.0, Lref=1.0, axisym=False, lo="wall", hi="wall", d_lo=0.02, d_hi=0.02)
    rec("plane Poiseuille, 2-D", _lam_inc(work, "pois2", pl, 2, nu, G), G / (3 * nu))
    rec("plane Poiseuille, 3-D extruded (4 spanwise cells)", _lam_inc(work, "pois3", pl, 3, nu, G, iters=9000), G / (3 * nu))
    rec("plane Couette (upper wall at 1, lower fixed), 2-D", _lam_inc(work, "couette2", pl, 2, nu, 0.0, wall_vel={"hi": 1.0}), 0.5)
    pp = dict(y0=0.0, y1=1.0, Lref=1.0, axisym=True, lo="axis", hi="wall", d_lo=None, d_hi=0.02)
    rec("Hagen-Poiseuille pipe, 2-D AXISYMMETRIC (body force)", _lam_inc(work, "pipe2", pp, 2, nu, G), G / (8 * nu))
    rec("Hagen-Poiseuille pipe, 3-D 5 deg wedge (1 cell, symmetry sides)", _lam_inc(work, "pipe3", pp, 3, nu, G, iters=9000), G / (8 * nu))
    ri, ro = 0.5, 1.0
    r = np.linspace(ri, ro, 400001)
    ua = G / (4 * nu) * ((ro ** 2 - r ** 2) + (ro ** 2 - ri ** 2) * np.log(r / ro) / np.log(ro / ri))
    ube = np.trapezoid(ua * r, r) / np.trapezoid(r, r)
    an = dict(y0=ri, y1=ro, Lref=0.5, axisym=True, lo="wall", hi="wall", d_lo=0.01, d_hi=0.01)
    rec("annulus r_i/r_o = 0.5, 2-D AXISYMMETRIC (body force)", _lam_inc(work, "ann2", an, 2, nu, G), ube)
    rec("annulus r_i/r_o = 0.5, 3-D 5 deg wedge (4 cells, rotational periodic)", _lam_inc(work, "ann3", an, 3, nu, G, iters=9000), ube)
    # compressible (low Mach, isothermal walls, body force): the laminar solution is the incompressible one to O(M^2)
    muw = mu_suth(T_W)
    cw = math.sqrt(GAMMA * RGAS * T_W)
    nuc = muw / 1.0                                 # rho = 1 kg/m3 initial state; SU2 body force is per unit mass
    f = 0.3 * cw * 3 * nuc                          # plane channel: u_b = f/(3 nu) = 0.3 c_w
    rec("compressible plane Poiseuille, M_b 0.3, body force, 2-D (O(M^2) heating: 0.5% criterion)", _lam_comp(work, "cpois2", dict(pl), 2, f, Mb=0.3), f / (3 * nuc))
    fp = 0.3 * cw * 8 * nuc
    rec("compressible Hagen-Poiseuille, M_b 0.3, 2-D AXISYMMETRIC, body force (O(M^2): 0.5% criterion)", _lam_comp(work, "cpipe2", pp, 2, fp, Mb=0.3), fp / (8 * nuc))
    return out


def cmd_grids(families):
    specs = build_specs(load_rows(tuple(families)))
    recs = {}
    for sid, sp in specs.items():
        if sp["kind"] == "comp":
            comp_spec(sp)
        recs[sid] = write_grids(sp)
    (GRIDDIR / "index.json").write_text(json.dumps({sid: {k: v["cells"] for k, v in r["levels"].items()} for sid, r in recs.items()}, indent=1))
    print(f"{len(recs)} runs, grids written under {GRIDDIR}")


def _unit_job(args):
    sid, model = args
    logf = WORK / "logs" / f"{sid}.{model}.log"
    logf.parent.mkdir(parents=True, exist_ok=True)
    with open(logf, "a") as lf:
        def log(msg):
            lf.write(msg + "\n")
            lf.flush()
        try:
            run_unit(sid, model, log=log)
            return sid, model, "ok"
        except Exception as e:
            log("FAILED: " + repr(e)[-800:])
            (RESDIR / sid).mkdir(parents=True, exist_ok=True)
            (RESDIR / sid / f"{model}.error.json").write_text(json.dumps({"id": sid, "model": model, "error": repr(e)[-1500:]}, indent=1))
            return sid, model, "FAILED"


def cmd_batch(prefix, workers):
    import concurrent.futures as cf
    specs = build_specs()
    order = ["channel", "open_channel", "couette", "pipe", "superpipe", "annulus", "cp_kkh", "cp_cpqs", "cp_corenflos", "cp_cheng",
             "compressible_channel", "compressible_pipe"]
    rank = lambda sid: next((i for i, o in enumerate(order) if sid.startswith(o)), len(order))
    jobs = [(sid, m) for sid in sorted(specs, key=lambda x: (rank(x), x)) if sid.startswith(prefix) for m in MODELS
            if not (RESDIR / sid / f"{m}.json").exists()]
    print(f"{len(jobs)} units to run, {workers} workers", flush=True)
    with cf.ProcessPoolExecutor(max_workers=workers) as ex:
        for sid, m, st in ex.map(_unit_job, jobs):
            print(f"{sid} {m} {st}", flush=True)
    print("DONE batch", flush=True)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["grids", "batch", "unit", "laminar"])
    ap.add_argument("--rows", default="F1,F2,F6")
    ap.add_argument("--prefix", default="")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--id")
    ap.add_argument("--model")
    a = ap.parse_args()
    if a.cmd == "grids":
        cmd_grids(a.rows.split(","))
    elif a.cmd == "batch":
        cmd_batch(a.prefix, a.workers)
    elif a.cmd == "unit":
        print(json.dumps(run_unit(a.id, a.model, log=print), indent=1)[:2000])
    elif a.cmd == "laminar":
        for n, v, e, err in laminar_checks(WORK / "laminar"):
            print(f"{n}: U_b {v:.6f} exact {e:.6f} err {err:+.4f}%")
