"""principle-pt2 in SU2, route (a): SU2 chunks alternate with the D87 evaluator (src/turbmom/pt2.py) which writes the
mixing length l into the restart column Nu_Tilde, where patch 0003 reads it (mu_t = rho l^2 |S|, KIND_TURB_MODEL=
USER_ALGEBRAIC, USER_ALGEBRAIC_LENGTH_SLOT= YES; build: tools/su2_build_source.sh /opt/su2pt2 with CPU_ARCH=haswell).

    python tools/su2_pt2_run.py --case channel550|zpg --dim 2|3 --grid G1|G2 [--chunk 500] [--cfl 50]
                                [--relax-l 1.0] [--su2 /opt/su2pt2/patched-haswell] [--rundir DIR] [--out DIR]

Cross-check of the implementation only (derivation D87, requirement R11); not a scored row, no held-out case. Frozen set
principle-c1 (kappa 0.401, A 25.2, p 0.639, q 0.352, c 1.118), g* = 2/3; nothing is chosen or fitted here.
Cases (units rho = 1):
  channel550  Re_tau = 550, h = 1, slab 4 cells in x over L = 1 (3-D: 4 cells in z over 1, symmetry sides), walls at y = 0
              and 2, KIND_STREAMWISE_PERIODIC= PRESSURE_DROP with Delta p = L (u_tau = 1), nu = 1/550. Grids as the v8
              wall rows (reports/turbmom_ops/v8/plan.md section 3): 64 / 128 cells per half, first cell y1+ = 0.5 / 0.25 (G2 nests G1).
              Start: the 1-D principle solution (sigma.parallel) interpolated onto the nodes. Read: U_b, C_f = 2/U_b^2.
  zpg         the ZPG plate of the v8 plan (nu = 1, U_e = 1, x in [0, 3e6] from the Re_theta 677 inflow, y in [0, 2e5],
              first cell 10, x geometric from 1500; G1 192 x 96, G2 384 x 192 nested), no-slip wall, MARKER_FAR on top,
              pressure outlet, velocity inlet with SPECIFIED_INLET_PROFILE (DNS u of the in-house inflow, v = 0).
              Read: C_f(Re_theta) at the nine scored stations. Start: the inflow profile at every x.
Per chunk: SU2 runs --chunk iterations from the last restart; the driver reads U, V, P (and, in 3-D, the z-average after
checking w = 0 and no z-variation), builds the field with SU2's own Green-Gauss gradient (pt2.field_from_nodes: f = (U.grad)U +
grad P - body, body = Delta p / L), evaluates l, relaxes it (l <- l + relax (l_new - l)), writes it into Nu_Tilde and
continues. Stop: channel: the read-out changed < 1e-7 relative over the chunk AND l changed < 1e-6 (relative to its maximum);
plate: C_f(x) at every wall node changed < 1e-6 relative over the chunk (the ambient l toggles at noise level, see
reports/turbmom_ops/pt2_implement.md) and the domain reaches past Re_theta 4061; else --maxiter (NOT CONVERGED). Resumable (state.json), safe under tools/run_resumable.sh. Writes <out>/pt2_<case>_<dim>d_<grid>.csv
(+ _prof.csv for the channel, _curve.csv for the plate, _track.csv) and prints DONE.
"""
import argparse
import csv
import json
import math
import os
import shutil
import subprocess
import sys
import time

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))
from turbmom import pt2, rans1d  # noqa: E402
from turbmom import sigma as SG  # noqa: E402

OUT = os.path.join(ROOT, "reports/turbmom_ops/pt2_su2")
RE_TAU, L_SLAB, NX_SLAB, NZ = 550.0, 1.0, 4, 4
LX, HY, DX1, Y1_PLATE, W_PLATE = 3.0e6, 2.0e5, 1500.0, 10.0, 8000.0
ZPG_RT = [1006.534, 1420.96, 2000.703, 2536.827, 3031.843, 3273.634, 3626.304, 3969.154, 4061.378]
STOP_PLATE = 1e-6
CONSTANTS = "principle-c1: kappa 0.401, A 25.2, p 0.639, q 0.352, c 1.118; g* 2/3"


# ----------------------------------------------------------------------------------------------- meshes
def geometric(first, n, total):
    """n cells from 0 to total, first cell `first`, constant ratio (v8 mesh tool's rule)."""
    if abs(first * n - total) < 1e-12 * total:
        return np.linspace(0.0, total, n + 1)
    f = lambda r: first * (r ** n - 1.0) / (r - 1.0) - total  # noqa: E731
    lo, hi = (1.0 + 1e-12, 2.0) if first * n < total else (1e-6, 1.0 - 1e-12)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        lo, hi = (lo, mid) if f(mid) > 0 else (mid, hi)
    r = 0.5 * (lo + hi)
    y = np.concatenate([[0.0], first * np.cumsum(r ** np.arange(n))])
    return y * (total / y[-1])


def refine(y):
    """Split every cell at its geometric midpoint (the nested G2 of a geometric G1)."""
    d = np.diff(y); r = np.ones_like(d); r[1:] = d[1:] / d[:-1]; r[0] = r[1] if len(r) > 1 else 1.0
    s = np.sqrt(r); mids = y[:-1] + d / (1.0 + s)
    z = np.empty(2 * len(y) - 1); z[0::2] = y; z[1::2] = mids
    return z


def slab_xy(grid):
    h = geometric(0.5 / RE_TAU, 64, 1.0)
    h = h if grid == "G1" else refine(h)
    return np.linspace(0.0, L_SLAB, NX_SLAB + 1), np.concatenate([h, 2.0 - h[-2::-1]])


def plate_xy(grid):
    x, y = geometric(DX1, 192, LX), geometric(Y1_PLATE, 96, HY)
    return (x, y) if grid == "G1" else (refine(x), refine(y))


def write_mesh(path, x, y, z, tags):
    """Structured quad (z None) or hex mesh in SU2 native format; node order i fastest, then j, then k."""
    ni, nj = len(x), len(y)
    nk = 1 if z is None else len(z)
    pid = lambda i, j, k=0: (k * nj + j) * ni + i  # noqa: E731
    pts = [(x[i], y[j]) if z is None else (x[i], y[j], z[k]) for k in range(nk) for j in range(nj) for i in range(ni)]
    if z is None:
        el = [(9, (pid(i, j), pid(i + 1, j), pid(i + 1, j + 1), pid(i, j + 1))) for j in range(nj - 1) for i in range(ni - 1)]
        faces = {"ilo": [(3, (pid(0, j + 1), pid(0, j))) for j in range(nj - 1)],
                 "ihi": [(3, (pid(ni - 1, j), pid(ni - 1, j + 1))) for j in range(nj - 1)],
                 "jlo": [(3, (pid(i, 0), pid(i + 1, 0))) for i in range(ni - 1)],
                 "jhi": [(3, (pid(i + 1, nj - 1), pid(i, nj - 1))) for i in range(ni - 1)]}
    else:
        el = [(12, (pid(i, j, k), pid(i + 1, j, k), pid(i + 1, j + 1, k), pid(i, j + 1, k), pid(i, j, k + 1),
                    pid(i + 1, j, k + 1), pid(i + 1, j + 1, k + 1), pid(i, j + 1, k + 1)))
              for k in range(nk - 1) for j in range(nj - 1) for i in range(ni - 1)]
        q = lambda a, b, c, d: (9, (a, b, c, d))  # noqa: E731
        faces = {
            "ilo": [q(pid(0, j, k), pid(0, j, k + 1), pid(0, j + 1, k + 1), pid(0, j + 1, k)) for k in range(nk - 1) for j in range(nj - 1)],
            "ihi": [q(pid(ni - 1, j, k), pid(ni - 1, j + 1, k), pid(ni - 1, j + 1, k + 1), pid(ni - 1, j, k + 1)) for k in range(nk - 1) for j in range(nj - 1)],
            "jlo": [q(pid(i, 0, k), pid(i + 1, 0, k), pid(i + 1, 0, k + 1), pid(i, 0, k + 1)) for k in range(nk - 1) for i in range(ni - 1)],
            "jhi": [q(pid(i, nj - 1, k), pid(i, nj - 1, k + 1), pid(i + 1, nj - 1, k + 1), pid(i + 1, nj - 1, k)) for k in range(nk - 1) for i in range(ni - 1)],
            "klo": [q(pid(i, j, 0), pid(i, j + 1, 0), pid(i + 1, j + 1, 0), pid(i + 1, j, 0)) for j in range(nj - 1) for i in range(ni - 1)],
            "khi": [q(pid(i, j, nk - 1), pid(i + 1, j, nk - 1), pid(i + 1, j + 1, nk - 1), pid(i, j + 1, nk - 1)) for j in range(nj - 1) for i in range(ni - 1)]}
    mk = {tags[k]: v for k, v in faces.items() if k in tags}
    with open(path, "w") as f:
        f.write(f"NDIME= {2 if z is None else 3}\nNELEM= {len(el)}\n")
        for k, (t, nd) in enumerate(el):
            f.write(f"{t} {' '.join(map(str, nd))} {k}\n")
        f.write(f"NPOIN= {len(pts)}\n")
        for k, p in enumerate(pts):
            f.write(" ".join(f"{c:.17g}" for c in p) + f" {k}\n")
        f.write(f"NMARK= {len(mk)}\n")
        for tag, e in mk.items():
            f.write(f"MARKER_TAG= {tag}\nMARKER_ELEMS= {len(e)}\n")
            for t, nd in e:
                f.write(f"{t} {' '.join(map(str, nd))}\n")
    return dict(cells=len(el), nodes=len(pts))


# ----------------------------------------------------------------------------------------------- restart i/o
def read_restart(path):
    b = open(path, "rb").read()
    hdr = np.frombuffer(b[:20], dtype="<i4")
    nf, npt = int(hdr[1]), int(hdr[2])
    names = [b[20 + 33 * k:53 + 33 * k].split(b"\0")[0].decode() for k in range(nf)]
    off = 20 + 33 * nf
    return names, np.frombuffer(b[off:off + 8 * nf * npt], dtype="<f8").reshape(npt, nf).copy(), b


def write_restart(path, b, names, d):
    nf = len(names); npt = d.shape[0]; off = 20 + 33 * nf
    with open(path, "wb") as fo:
        fo.write(b[:off]); fo.write(d.astype("<f8").tobytes()); fo.write(b[off + 8 * nf * npt:])


def read_csv(path):
    rows = list(csv.reader(open(path)))
    head = [h.strip().strip('"') for h in rows[0]]
    return [dict(zip(head, (v.strip() for v in r))) for r in rows[1:] if r]


# ----------------------------------------------------------------------------------------------- cases
class Case:
    def __init__(self, name, dim, grid):
        self.name, self.dim, self.grid = name, dim, grid
        if name == "channel550":
            self.x, self.y = slab_xy(grid)
            self.nu = 1.0 / RE_TAU
            self.dpL = 1.0
            self.sides = dict(left="periodic", right="periodic", bottom="wall", top="wall")
            self.walls = [[(-L_SLAB, 0.0), (2 * L_SLAB, 0.0)], [(-L_SLAB, 2.0), (2 * L_SLAB, 2.0)]]
            self.z = np.linspace(0.0, 1.0, NZ + 1) if dim == 3 else None
        elif name == "zpg":
            self.x, self.y = plate_xy(grid)
            self.nu = 1.0
            self.dpL = 0.0
            self.sides = dict(left="stream", right="stream", bottom="wall", top="stream")
            self.walls = [[(self.x[0], 0.0), (self.x[-1], 0.0)]]
            self.z = np.linspace(0.0, W_PLATE, NZ + 1) if dim == 3 else None
        else:
            raise ValueError(name)

    def mesh(self, path):
        tags = dict(ilo="inlet", ihi="outlet", jlo="lower", jhi="upper", klo="front", khi="back")
        if self.name == "zpg":
            tags = dict(ilo="inlet", ihi="outlet", jlo="wall", jhi="farfield", klo="front", khi="back")
        return write_mesh(path, self.x, self.y, self.z, tags)

    def config(self, mesh, chunk, cfl, restart_in, relax_mut):
        slot = f"""KIND_TURB_MODEL= USER_ALGEBRAIC
USER_ALGEBRAIC_LENGTH_SLOT= YES
USER_ALGEBRAIC_RELAX= {relax_mut}
% rule principle-pt2 (D87), {CONSTANTS}; the mixing length l is the Nu_Tilde column written by tools/su2_pt2_run.py
FREESTREAM_NU_FACTOR= 0.0"""
        common = f"""SOLVER= INC_RANS
{slot}
RESTART_SOL= {"YES" if restart_in else "NO"}
SOLUTION_FILENAME= {restart_in or "restart_none.dat"}
INC_DENSITY_MODEL= CONSTANT
INC_DENSITY_INIT= 1.0
INC_ENERGY_EQUATION= NO
INC_NONDIM= DIMENSIONAL
INC_DENSITY_REF= 1.0
INC_VELOCITY_REF= 1.0
VISCOSITY_MODEL= CONSTANT_VISCOSITY
MU_CONSTANT= {self.nu!r}
REF_LENGTH= 1.0
REF_AREA= 1.0
NUM_METHOD_GRAD= GREEN_GAUSS
CFL_NUMBER= {cfl}
CFL_ADAPT= NO
ITER= {chunk}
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
MESH_FILENAME= {mesh}
MESH_FORMAT= SU2
RESTART_FILENAME= restart.dat
TABULAR_FORMAT= CSV
CONV_FILENAME= history
SURFACE_FILENAME= surface_flow
OUTPUT_FILES= RESTART, SURFACE_CSV
VOLUME_OUTPUT= COORDINATES, SOLUTION, PRIMITIVE
WRT_RESTART_COMPACT= NO
OUTPUT_WRT_FREQ= {chunk}
OUTPUT_PRECISION= 15
SCREEN_WRT_FREQ_INNER= 200
"""
        if self.name == "channel550":
            L = L_SLAB
            sym = "MARKER_SYM= ( front, back )\n" if self.dim == 3 else ""
            return (f"% written by tools/su2_pt2_run.py\n{common}INC_VELOCITY_INIT= ( 20.0, 0.0, 0.0 )\n"
                    f"KIND_STREAMWISE_PERIODIC= PRESSURE_DROP\nSTREAMWISE_PERIODIC_PRESSURE_DROP= {self.dpL * L!r}\n"
                    f"MARKER_PERIODIC= ( inlet, outlet, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, {L!r}, 0.0, 0.0 )\n"
                    f"MARKER_HEATFLUX= ( lower, 0.0, upper, 0.0 )\n{sym}MARKER_PLOTTING= ( lower, upper )\n"
                    f"MARKER_MONITORING= ( lower, upper )\nHISTORY_OUTPUT= ITER RMS_RES AERO_COEFF STREAMWISE_PERIODIC\n")
        sym = "MARKER_SYM= ( front, back )\n" if self.dim == 3 else ""
        return (f"% written by tools/su2_pt2_run.py\n{common}INC_VELOCITY_INIT= ( 1.0, 0.0, 0.0 )\n"
                f"MARKER_HEATFLUX= ( wall, 0.0 )\nMARKER_FAR= ( farfield )\n{sym}INC_INLET_TYPE= VELOCITY_INLET\n"
                f"MARKER_INLET= ( inlet, 300.0, 1.0, 1.0, 0.0, 0.0 )\nSPECIFIED_INLET_PROFILE= YES\nINLET_FILENAME= inlet.dat\n"
                f"INC_OUTLET_TYPE= PRESSURE_OUTLET\nMARKER_OUTLET= ( outlet, 0.0 )\nMARKER_PLOTTING= ( wall )\n"
                f"MARKER_MONITORING= ( wall )\nHISTORY_OUTPUT= ITER RMS_RES AERO_COEFF\n")

    # ---- initial state (fields on the node grid, index [i, j])
    def initial(self):
        ni, nj = len(self.x), len(self.y)
        if self.name == "channel550":
            yp = rans1d.grid(RE_TAU)
            s = SG.parallel(yp, 1 - yp / RE_TAU, 1.0, "symmetry", None, closure="principle")
            yw = np.minimum(self.y, 2.0 - self.y) * RE_TAU
            u1 = np.interp(yw, yp, s["U"])
            return np.tile(u1, (ni, 1)), np.zeros((ni, nj)), np.zeros((ni, nj))
        # the inflow profile stretched with the 1-D march's momentum thickness theta(x) (only a start; the same device as
        # the v8 wall rows' plate start)
        from turbmom import scorecard as SC
        _, yy, u0, _, _, _ = SC._zpg_inflow()
        xr, thr, _ = plate_reference()
        sx = np.interp(self.x, xr, thr) / thr[0]
        U = np.array([np.interp(self.y / sx[i], yy, u0, right=u0[-1]) for i in range(ni)])
        U[:, 0] = 0.0
        return U, np.zeros((ni, nj)), np.zeros((ni, nj))

    def write_inlet(self, path):
        u = inflow_profile(self.y)
        zs = np.linspace(0.0, W_PLATE, NZ + 1) if self.dim == 3 else [None]
        ncol = (2 if self.dim == 2 else 3) + 2 + (2 if self.dim == 2 else 3) + 1
        lines = ["NMARK= 1", "MARKER_TAG= inlet", f"NROW={len(self.y) * len(zs)}", f"NCOL={ncol}"]
        for z in zs:
            for j in range(len(self.y)):
                c = [0.0, self.y[j]] + ([z] if self.dim == 3 else []) + [300.0, u[j], 1.0, 0.0] + ([0.0] if self.dim == 3 else [])
                c += [0.0]                                       # the (untransported) Nu_Tilde slot: 0 at the inlet
                lines.append("\t".join(f"{v:.17e}" for v in c))
        open(path, "w").write("\n".join(lines) + "\n")


def plate_reference():
    """The 1-D answer of the same rule on the same inflow: sigma.march with closure 'principle' and the lobe edge anchor
    (D86 item 9', the 1-D reduction of principle-pt2; scorecard model `principle_lea`), dx_frac 0.02 as the scorecard's
    full ZPG march. Returns x, Re_theta, C_f along the march."""
    from turbmom import scorecard as SC
    _, y, u0, _, _, _ = SC._zpg_inflow()
    h, _ = SG.march(y, u0, 1e12, "wall", 1.0, dx_frac=0.02, stop=lambda r: r is not None and r["theta"] > 4100,
                    closure="principle", const={"edge_anchor": "lobe"})
    return (np.array([r["x"] for r in h]), np.array([r["theta"] for r in h]), np.array([2 * r["tw"] for r in h]))


def inflow_profile(y):
    """DNS u of the in-house Re_theta 677 inflow (scorecard._zpg_inflow), U_e = 1, y in nu/U_e, on the plate's y nodes."""
    from turbmom import scorecard as SC
    _, yy, u0, _, _, _ = SC._zpg_inflow()
    u = np.interp(y, yy, u0, right=u0[-1]); u[0] = 0.0
    return u


# ----------------------------------------------------------------------------------------------- field <-> restart
def grid_index(case, d, names):
    """Map restart rows to (i, j, k) of the structured mesh by coordinates; returns index arrays."""
    col = {n: k for k, n in enumerate(names)}
    x, y = d[:, col["x"]], d[:, col["y"]]
    ix = np.abs(case.x[None, :] - x[:, None]).argmin(1)
    jy = np.abs(case.y[None, :] - y[:, None]).argmin(1)
    if case.dim == 3:
        kz = np.abs(case.z[None, :] - d[:, col["z"]][:, None]).argmin(1)
    else:
        kz = np.zeros(len(x), int)
    return ix, jy, kz


def to_grid(case, d, names, key, idx):
    ix, jy, kz = idx
    nk = 1 if case.dim == 2 else len(case.z)
    a = np.full((len(case.x), len(case.y), nk), np.nan)
    a[ix, jy, kz] = d[:, names.index(key)]
    return a


def evaluate_l(case, d, names, idx):
    """l on every node from the restart's fields; returns l (restart row order), diagnostics."""
    U3, V3, P3 = (to_grid(case, d, names, k, idx) for k in ("Velocity_x", "Velocity_y", "Pressure"))
    dev = 0.0
    if case.dim == 3:
        W3 = to_grid(case, d, names, "Velocity_z", idx)
        U, V, dev = pt2.extruded_section(U3, V3, W3, np.zeros(0))
        P = P3.mean(axis=2)
        dev = max(dev, float(np.max(np.abs(P3 - P3.mean(axis=2, keepdims=True)))) / max(float(np.max(np.abs(P))), 1e-300))
    else:
        U, V, P = U3[..., 0], V3[..., 0], P3[..., 0]
    F = pt2.field_from_nodes(case.x, case.y, U, V, P, case.nu, case.sides, case.walls, body=(case.dpL, 0.0),
                             periodic_x=(case.name == "channel550"), sampler="mesh")
    nodes = [(i, j) for i in range(len(case.x)) for j in range(1, len(case.y) - 1)]
    lv, diag = pt2.evaluate(F, nodes)
    L2 = np.zeros((len(case.x), len(case.y)))
    for (i, j), v in zip(nodes, lv):
        L2[i, j] = v
    ix, jy, kz = idx
    return L2[ix, jy], dict(dev=dev, F=F, diag=diag, nodes=nodes)


# ----------------------------------------------------------------------------------------------- readouts
def readout_channel(case, rundir, names, d, idx):
    U = to_grid(case, d, names, "Velocity_x", idx)
    u = U.mean(axis=(0, 2)) if case.dim == 3 else U[..., 0].mean(axis=0)
    ub = float(np.trapezoid(u, case.y) / (case.y[-1] - case.y[0]))
    nonu = float(np.max(np.abs(U - U.mean(axis=2, keepdims=True)))) if case.dim == 3 else 0.0
    surf = read_csv(os.path.join(rundir, "surface_flow.csv"))
    tw = [0.5 * 20.0 ** 2 * float(s["Skin_Friction_Coefficient_x"]) for s in surf]    # tau/(1/2 U_init^2), U_init = 20
    return dict(ub=ub, tau_w=float(np.mean(tw)), nonuniform=nonu, prof=np.c_[case.y, u])


def readout_plate(case, rundir, names, d, idx):
    U = to_grid(case, d, names, "Velocity_x", idx)
    u = U.mean(axis=2)
    nonu = float(np.max(np.abs(U - U.mean(axis=2, keepdims=True)))) if case.dim == 3 else 0.0
    ue = u[:, -1]
    th = np.array([np.trapezoid((u[i] / ue[i]) * (1 - u[i] / ue[i]), case.y) for i in range(len(case.x))])
    tw = {}
    for s in read_csv(os.path.join(rundir, "surface_flow.csv")):
        tw.setdefault(round(float(s["x"]), 6), []).append(0.5 * float(s["Skin_Friction_Coefficient_x"]))
    cf = 2 * np.array([np.mean(tw[round(float(xx), 6)]) for xx in case.x]) / ue ** 2
    ok = case.x > 0
    st = [float(np.interp(r, th[ok], cf[ok])) for r in ZPG_RT]
    return dict(x=case.x, theta=th, cf=cf, ue=ue, st=st, nonuniform=nonu, theta_end=float(th[-1]), ub=st[-1])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--case", required=True, choices=["channel550", "zpg"])
    ap.add_argument("--dim", type=int, choices=[2, 3], required=True)
    ap.add_argument("--grid", choices=["G1", "G2"], required=True)
    ap.add_argument("--chunk", type=int, default=500)
    ap.add_argument("--maxiter", type=int, default=30000)
    ap.add_argument("--cfl", type=float, default=50.0)
    ap.add_argument("--relax-l", type=float, default=1.0)
    ap.add_argument("--relax-mut", type=float, default=1.0)
    ap.add_argument("--init-from", default=None, help="rundir of the converged nested coarser grid (plate): start from its solution")
    ap.add_argument("--init-unconverged", action="store_true", help="accept --init-from a run that ended at maxiter (its read-out is then stated stable in the log)")
    ap.add_argument("--su2", default="/opt/su2pt2/patched-haswell")
    ap.add_argument("--rundir", default=None)
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args()
    case = Case(a.case, a.dim, a.grid)
    tag = f"pt2_{a.case}_{a.dim}d_{a.grid}"
    rundir = os.path.abspath(a.rundir or os.path.join(ROOT, "runs/pt2_su2", tag))
    os.makedirs(rundir, exist_ok=True)
    mesh = os.path.join(rundir, "mesh.su2")
    minfo = case.mesh(mesh)
    if a.case == "zpg":
        case.write_inlet(os.path.join(rundir, "inlet.dat"))
    su2 = os.path.join(a.su2, "bin", "SU2_CFD"); env = dict(os.environ, OMP_NUM_THREADS="1")
    statef = os.path.join(rundir, "state.json")
    st = json.load(open(statef)) if os.path.exists(statef) else dict(
        iter=0, wall=0.0, eval_s=0.0, track=[], converged=None, chunk=a.chunk, cfl=a.cfl, relax_l=a.relax_l, relax_mut=a.relax_mut)
    if (st["chunk"], st["cfl"], st["relax_l"], st["relax_mut"]) != (a.chunk, a.cfl, a.relax_l, a.relax_mut):
        sys.exit("state.json was made with other chunk/cfl/relax settings; refusing to mix")
    run = lambda rin, n: subprocess.run([su2, "run.cfg"], cwd=rundir, env=env, stdout=open(os.path.join(rundir, f"su2_{n}.log"), "w"), stderr=subprocess.STDOUT)  # noqa: E731
    if not st["iter"] and not os.path.exists(os.path.join(rundir, "init.dat")):
        open(os.path.join(rundir, "run.cfg"), "w").write(case.config(mesh, 1, a.cfl, None, a.relax_mut))
        if run(None, "template").returncode:
            sys.exit(f"SU2 template run failed; see {rundir}/su2_template.log")
        names, d, b = read_restart(os.path.join(rundir, "restart.dat"))
        idx = grid_index(case, d, names)
        U0, V0, P0 = case.initial()
        if a.init_from:                                   # nested coarser solution, bilinear in (x, y)
            cst = json.load(open(os.path.join(a.init_from, "state.json")))
            if not ((cst["converged"] or "").startswith("S") or a.init_unconverged):
                sys.exit("--init-from needs a converged run")
            cn, cd, _ = read_restart(os.path.join(a.init_from, f"restart_{cst['iter']}.dat"))
            cc = Case(a.case, a.dim, "G1")
            cidx = grid_index(cc, cd, cn)
            for nm, tgt in (("Velocity_x", U0), ("Velocity_y", V0), ("Pressure", P0)):
                g = to_grid(cc, cd, cn, nm, cidx)[..., 0]
                t1 = np.array([np.interp(case.y, cc.y, g[i]) for i in range(len(cc.x))])       # (cx, ny)
                tgt[:] = np.array([np.interp(case.x, cc.x, t1[:, j]) for j in range(len(case.y))]).T
        ix, jy, kz = idx
        d[:, names.index("Velocity_x")] = U0[ix, jy]; d[:, names.index("Velocity_y")] = V0[ix, jy]
        d[:, names.index("Pressure")] = P0[ix, jy]
        if "Velocity_z" in names:
            d[:, names.index("Velocity_z")] = 0.0
        d[:, names.index("Nu_Tilde")] = 0.0
        write_restart(os.path.join(rundir, "tmp.dat"), b, names, d)
        t0 = time.time()
        l0, info = evaluate_l(case, d, names, idx)
        d[:, names.index("Nu_Tilde")] = l0
        write_restart(os.path.join(rundir, "init.dat"), b, names, d)
        st["eval_s"] += time.time() - t0
    while st["converged"] is None:
        rin = f"restart_{st['iter']}.dat" if st["iter"] else "init.dat"
        open(os.path.join(rundir, "run.cfg"), "w").write(case.config(mesh, a.chunk, a.cfl, rin, a.relax_mut))
        for f in ("history.csv", "surface_flow.csv", "restart.dat"):
            if os.path.exists(os.path.join(rundir, f)):
                os.remove(os.path.join(rundir, f))
        t0 = time.time()
        if run(rin, f"{st['iter']:06d}").returncode:
            sys.exit(f"SU2 failed; see {rundir}/su2_{st['iter']:06d}.log")
        dt = time.time() - t0
        hist = read_csv(os.path.join(rundir, "history.csv"))
        rp = [float(h["rms[P]"]) for h in hist]
        if not all(math.isfinite(v) for v in rp):
            sys.exit("non-finite residual")
        names, d, b = read_restart(os.path.join(rundir, "restart.dat"))
        idx = grid_index(case, d, names)
        ro = (readout_channel if a.case == "channel550" else readout_plate)(case, rundir, names, d, idx)
        t1 = time.time()
        lnew, info = evaluate_l(case, d, names, idx)
        ev = time.time() - t1
        lold = d[:, names.index("Nu_Tilde")].copy()
        dl = float(np.max(np.abs(lnew - lold)) / max(float(np.max(lnew)), 1e-300))
        d[:, names.index("Nu_Tilde")] = lold + a.relax_l * (lnew - lold)
        # |S| check: SU2's mu_t (the Eddy_Viscosity column) against rho l^2 |S| with our WLS gradient
        smu = float("nan")
        if "Eddy_Viscosity" in names and a.dim == 2:
            F = info["F"]; ii, jj, _ = idx
            S2 = 2 * (F.Ux ** 2 + F.Vy ** 2) + (F.Uy + F.Vx) ** 2
            mu = d[:, names.index("Eddy_Viscosity")]
            pred = lold ** 2 * np.sqrt(S2[ii, jj]); m = pred > 1e-3 * pred.max()
            smu = float(np.max(np.abs(mu[m] / pred[m] - 1.0)))
        it = st["iter"] + len(hist)
        key = ro["ub"]
        prev = st["track"][-1]["ro"] if st["track"] else None
        dcf = None
        if a.case == "zpg":                      # plate: C_f(x) at every wall node, as the v8 plate rows' stop test
            m = ro["x"] > 0
            cpf = os.path.join(rundir, "cf_prev.npy")
            if os.path.exists(cpf):
                dcf = float(np.max(np.abs(ro["cf"][m] / np.load(cpf)[m] - 1.0)))
            np.save(cpf, ro["cf"])
        row = dict(iter=it, rms_p=rp[-1], ro=key, dl=dl, dcf=dcf, mu_t_check=smu, dev=info["dev"], wall_s=dt, eval_s=ev)
        st["track"].append(row)
        shutil.copyfile(os.path.join(rundir, "restart.dat"), os.path.join(rundir, f"restart_{it}.dat"))
        write_restart(os.path.join(rundir, f"restart_{it}.dat"), b, names, d)       # carries the next l
        old = st["iter"]; st["iter"], st["wall"], st["eval_s"] = it, st["wall"] + dt, st["eval_s"] + ev
        if a.case == "zpg":
            # the ambient (outside the layer) l is read from noise-level shear and toggles between refreshes (nu_t there is
            # < 1e-2 nu), so the plate's test is on the flow: C_f(x) at every wall node changed less than STOP_PLATE over a
            # chunk, with the domain reaching past Re_theta 4061
            if dcf is not None and len(hist) == a.chunk and dcf < STOP_PLATE and ro["theta_end"] > ZPG_RT[-1]:
                st["converged"] = f"S2: C_f(x) max relative change < {STOP_PLATE:g} over the last {a.chunk} iterations"
            elif it >= a.maxiter:
                st["converged"] = f"NOT CONVERGED: maxiter {a.maxiter} reached"
        elif prev is not None and len(hist) == a.chunk and abs(key - prev) < 1e-7 * abs(key) and dl < 1e-6:
            st["converged"] = f"S2: read-out change < 1e-7 over {a.chunk} iterations and l change {dl:.1e} < 1e-6"
        elif it >= a.maxiter:
            st["converged"] = f"NOT CONVERGED: maxiter {a.maxiter} reached"
        json.dump(st, open(statef + ".tmp", "w"), indent=1); os.replace(statef + ".tmp", statef)
        np.save(os.path.join(rundir, "lfinal.npy"), lnew)
        if old and os.path.exists(os.path.join(rundir, f"restart_{old}.dat")):
            os.remove(os.path.join(rundir, f"restart_{old}.dat"))
        print(f"iter {it} rms[P] {rp[-1]:.2f} readout {key:.10g} dl {dl:.2e}" + (f" dcf {dcf:.2e}" if dcf is not None else "") + f" mu_t check {smu:.1e} ({dt:.0f} s + {ev:.0f} s eval)", flush=True)
    # final read-out on the last restart (the l written into it is the one SU2 last ran with)
    names, d, b = read_restart(os.path.join(rundir, f"restart_{st['iter']}.dat"))
    idx = grid_index(case, d, names)
    ro = (readout_channel if a.case == "channel550" else readout_plate)(case, rundir, names, d, idx)
    os.makedirs(a.out, exist_ok=True)
    base = os.path.join(a.out, tag)
    with open(base + ".csv", "w", newline="") as f:
        w = csv.writer(f)
        if a.case == "channel550":
            w.writerow(["case", "dim", "grid", "cells", "ny", "iterations", "stop", "ub", "cf", "tau_w", "nonuniform", "wall_s", "eval_s", "constants"])
            w.writerow([a.case, a.dim, a.grid, minfo["cells"], len(case.y) - 1, st["iter"], st["converged"], repr(ro["ub"]),
                        repr(2 / ro["ub"] ** 2), repr(ro["tau_w"]), repr(ro["nonuniform"]), round(st["wall"], 1), round(st["eval_s"], 1), CONSTANTS])
        else:
            w.writerow(["case", "dim", "grid", "cells", "iterations", "stop", "Re_theta", "cf", "nonuniform", "theta_end", "wall_s", "eval_s", "constants"])
            for rt, c in zip(ZPG_RT, ro["st"]):
                w.writerow([a.case, a.dim, a.grid, minfo["cells"], st["iter"], st["converged"], rt, repr(c), repr(ro["nonuniform"]),
                            repr(ro["theta_end"]), round(st["wall"], 1), round(st["eval_s"], 1), CONSTANTS])
    with open(base + "_track.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(st["track"][0])); w.writeheader()
        for t in st["track"]:
            w.writerow({k: (repr(v) if isinstance(v, float) else v) for k, v in t.items()})
    lcol = d[:, names.index("Nu_Tilde")]
    if a.case == "channel550":
        with open(base + "_prof.csv", "w", newline="") as f:
            w = csv.writer(f); w.writerow(["y", "u", "l"])
            ix, jy, kz = idx; m = (ix == 0) & (kz == 0)
            o = np.argsort(case.y[jy[m]])
            for yy, uu, ll in zip(case.y[jy[m]][o], d[m, names.index("Velocity_x")][o], lcol[m][o]):
                w.writerow([repr(float(yy)), repr(float(uu)), repr(float(ll))])
    else:
        with open(base + "_curve.csv", "w", newline="") as f:
            w = csv.writer(f); w.writerow(["x", "Re_theta", "cf"])
            for i in range(0, len(ro["x"]), 2):
                w.writerow([repr(float(ro["x"][i])), repr(float(ro["theta"][i])), repr(float(ro["cf"][i]))])
    print(f"DONE {tag}: {st['converged']}; " + (f"U_b {ro['ub']:.10g} C_f {2 / ro['ub'] ** 2:.8g}" if a.case == "channel550" else f"cf {[round(c, 7) for c in ro['st']]}"))


if __name__ == "__main__":
    main()
