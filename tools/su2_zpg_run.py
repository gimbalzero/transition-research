"""The v8 ZPG boundary-layer row in SU2 (INC_RANS, 2-D plate or its 3-D extrusion; reports/turbmom_ops/v8/plan.md).

    python tools/su2_zpg_run.py --model sa|kw06 --dim 2|3 --grid G1|G2 [--chunk 1000] [--maxiter 30000] [--cfl 1000]
                                [--init-from RUNDIR] [--su2 /opt/su2/patched-haswell] [--rundir DIR] [--out DIR]

Case (units nu = 1, U_e = 1, rho = 1): the plate of tools/su2_mesh_wall.py (x in [0, 3e6] from the Re_theta 677
inflow plane, height 2e5 = the in-house bl.make_grid height), no-slip wall, MARKER_FAR on top (U = 1), pressure outlet
p = 0, velocity inlet with SPECIFIED_INLET_PROFILE from reports/turbmom_ops/v8/su2_wall/zpg_inflow.csv (written by
tools/v8_inhouse_wall.py --zpg): DNS u (v = 0), S-A nu~ or k-omega (k, omega) of the in-house inflow, interpolated
linearly in y to the mesh's inlet nodes.  3-D: 4 cells in z, symmetry sides.  Free stream: S-A nu~ = 3 nu
(FREESTREAM_NU_FACTOR, as bl.march's nu_inf); k-omega k = 1e-8 U^2 and nu_t = 1e-3 nu (as sigma.march's kinf and
nutinf_rel).  Models and numerics as tools/su2_wall_run.py.
Initial field (only a start): the inflow profile stretched with the in-house momentum thickness theta(x) of the same
model (u(y theta0/theta), nu~ and nu_t times theta/theta0, k unchanged, omega = k/nu_t), or with --init-from the
converged nested coarser grid's restart, interpolated (log for omega).
Read-out per x column: U_e = u at the top node, theta = int (u/U_e)(1 - u/U_e) dy, C_f = 2 tau_w / U_e^2 (tau_w from
SU2's surface output, which is tau_w/(1/2 U_init^2) with U_init = 1); C_f(Re_theta) interpolated at the 9 scored
stations.  Stop: C_f(x) at every wall node changed by less than 1e-7 relative over a chunk and the domain reaches
past Re_theta 4061 (S2), or --maxiter (NOT CONVERGED).  (No residual test: the initial field is not a solution, so
its first residual is not a peak to count orders from.)  Chunked and resumable as tools/su2_wall_run.py.  Writes
<out>/<model>_zpg_<dim>d_<grid>.csv (stations), _curve.csv (every 2nd x column), _track.csv; prints DONE.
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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import su2_mesh_wall as M   # noqa: E402
from su2_wall_run import OUT, ROOT, read_csv, read_restart   # noqa: E402

ZPG_RT = [1006.534, 1420.96, 2000.703, 2536.827, 3031.843, 3273.634, 3626.304, 3969.154, 4061.378]


def inflow():
    rows = list(csv.DictReader(open(os.path.join(OUT, "zpg_inflow.csv"))))
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0]}


def inhouse_theta(model):
    rows = [r for r in csv.DictReader(open(os.path.join(OUT, "inhouse_zpg_curve.csv")))
            if r["model"] == model and r["variant"] == ("scorecard" if model == "sa" else "matched")]
    return np.array([float(r["x"]) for r in rows]), np.array([float(r["Re_theta"]) for r in rows])


def config(model, dim, mesh, chunk, cfl, restart_in):
    turb = {"sa": "KIND_TURB_MODEL= SA\nSA_OPTIONS= NONE\nFREESTREAM_NU_FACTOR= 3.0",
            "kw06": ("KIND_TURB_MODEL= KW2006\nKW2006_KLIM= NO\n"
                     f"FREESTREAM_TURBULENCEINTENSITY= {math.sqrt(2e-8 / 3):.12g}\nFREESTREAM_TURB2LAMVISCRATIO= 0.001")}[model]
    sym = "MARKER_SYM= ( front, back )" if dim == 3 else ""
    return f"""% written by tools/su2_zpg_run.py (reports/turbmom_ops/v8/plan.md)
SOLVER= INC_RANS
{turb}
RESTART_SOL= {"YES" if restart_in else "NO"}
SOLUTION_FILENAME= {restart_in or "restart_none.dat"}
INC_DENSITY_MODEL= CONSTANT
INC_DENSITY_INIT= 1.0
INC_ENERGY_EQUATION= NO
INC_VELOCITY_INIT= ( 1.0, 0.0, 0.0 )
INC_NONDIM= DIMENSIONAL
VISCOSITY_MODEL= CONSTANT_VISCOSITY
MU_CONSTANT= 1.0
MARKER_HEATFLUX= ( wall, 0.0 )
MARKER_FAR= ( farfield )
{sym}
INC_INLET_TYPE= VELOCITY_INLET
MARKER_INLET= ( inlet, 300.0, 1.0, 1.0, 0.0, 0.0 )
SPECIFIED_INLET_PROFILE= YES
INLET_FILENAME= inlet.dat
INC_OUTLET_TYPE= PRESSURE_OUTLET
MARKER_OUTLET= ( outlet, 0.0 )
MARKER_PLOTTING= ( wall )
MARKER_MONITORING= ( wall )
REF_LENGTH= 1.0
REF_AREA= 1.0
NUM_METHOD_GRAD= WEIGHTED_LEAST_SQUARES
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
HISTORY_OUTPUT= ITER RMS_RES AERO_COEFF
"""


def write_inlet(model, dim, grid, path):
    x, y = M.plate_xy(grid)
    f = inflow()
    zs = np.linspace(0.0, M.W_PLATE, M.NZ + 1) if dim == 3 else [None]
    turb = [np.interp(y, f["y"], f["nu_tilde"])] if model == "sa" else \
        [np.interp(y, f["y"], f["k"]), np.exp(np.interp(y, f["y"], np.log(f["omega"])))]
    if model == "sa":
        turb[0][-1] = 3.0                                   # the free-stream nu~ at the top node, as bl.march
    u = np.interp(y, f["y"], f["u"])
    ncol = (2 if dim == 2 else 3) + 2 + (2 if dim == 2 else 3) + len(turb)
    lines = ["NMARK= 1", "MARKER_TAG= inlet", f"NROW={len(y) * len(zs)}", f"NCOL={ncol}"]
    for z in zs:
        for j in range(len(y)):
            c = [0.0, y[j]] + ([z] if dim == 3 else []) + [300.0, u[j], 1.0, 0.0] + ([0.0] if dim == 3 else [])
            c += [t[j] for t in turb]
            lines.append("\t".join(f"{v:.17e}" for v in c))
    open(path, "w").write("\n".join(lines) + "\n")


def init_restart(model, dim, grid, template, out, coarse=None):
    """Overwrite the solution fields of a 1-iteration restart (template) with the initial field."""
    b = open(template, "rb").read()
    hdr = np.frombuffer(b[:20], dtype="<i4")
    nf, npt = int(hdr[1]), int(hdr[2])
    names, d = read_restart(template)
    d = d.copy()
    ix = {n: k for k, n in enumerate(names)}
    x, y = M.plate_xy(grid)
    ni, nj = len(x), len(y)
    nk = d.shape[0] // (ni * nj)
    tf = ["Nu_Tilde"] if model == "sa" else ["Turb_Kin_Energy", "Omega"]
    flds = ["Pressure", "Velocity_x", "Velocity_y"] + (["Velocity_z"] if dim == 3 else []) + tf
    if coarse is None:
        f = inflow()
        xt, tht = inhouse_theta(model)
        th = np.interp(x, xt, tht)
        s = th / th[0]
        X = {}
        Y = y[None, :] / s[:, None]                         # (ni, nj): stretched coordinate
        X["Velocity_x"] = np.interp(Y, f["y"], f["u"])
        X["Velocity_y"] = 0.0 * Y
        X["Pressure"] = 0.0 * Y
        if dim == 3:
            X["Velocity_z"] = 0.0 * Y
        if model == "sa":
            X["Nu_Tilde"] = np.maximum(np.interp(Y, f["y"], f["nu_tilde"]) * s[:, None], 3.0)
        else:
            k = np.interp(Y, f["y"], f["k"])
            nut = np.maximum(np.interp(Y, f["y"], f["nu_t_dns"]) * s[:, None], 1e-3)
            X["Turb_Kin_Energy"] = np.maximum(k, 1e-8)
            X["Omega"] = np.maximum(X["Turb_Kin_Energy"] / nut, 1e-5)
        for n in flds:
            v = np.broadcast_to(X[n].T[None, :, :], (nk, nj, ni)).reshape(-1)
            d[:, ix[n]] = v
    else:
        cn, cd = read_restart(coarse)
        cx = {n: k for k, n in enumerate(cn)}
        gx, gy = M.plate_xy("G1")
        ci, cj = len(gx), len(gy)
        ck = cd.shape[0] // (ci * cj)
        for n in flds:
            v = cd[:, cx[n]].reshape(ck, cj, ci)[0]
            if n == "Omega":
                v = np.log(v)
            a = np.array([np.interp(x, gx, v[j]) for j in range(cj)])            # (cj, ni)
            a = np.array([np.interp(y, gy, a[:, i]) for i in range(ni)]).T       # (nj, ni)
            if n == "Omega":
                a = np.exp(a)
            d[:, ix[n]] = np.broadcast_to(a[None], (nk, nj, ni)).reshape(-1)
    with open(out, "wb") as fo:
        fo.write(b[:20 + 33 * nf])
        fo.write(d.astype("<f8").tobytes())
        fo.write(b[20 + 33 * nf + 8 * nf * npt:])


def readout(dim, grid, rundir):
    names, d = read_restart(os.path.join(rundir, "restart.dat"))
    col = {n: d[:, k] for k, n in enumerate(names)}
    x, y = M.plate_xy(grid)
    ni, nj = len(x), len(y)
    nk = d.shape[0] // (ni * nj)
    U = col["Velocity_x"].reshape(nk, nj, ni)
    nonu = float(np.max(np.abs(U - U.mean(axis=0)[None])))
    u = U.mean(axis=0)
    ue = u[-1]
    th = np.array([np.trapezoid((u[:, i] / ue[i]) * (1 - u[:, i] / ue[i]), y) for i in range(ni)])
    surf = read_csv(os.path.join(rundir, "surface_flow.csv"))
    tw = {}
    for s in surf:
        tw.setdefault(round(float(s["x"]), 6), []).append(0.5 * float(s["Skin_Friction_Coefficient_x"]))
    tws = np.array([np.mean(tw[round(float(xx), 6)]) for xx in x])
    cf = 2 * tws / ue ** 2
    ok = x > 0
    st = [float(np.interp(r, th[ok], cf[ok])) for r in ZPG_RT]
    return dict(x=x, theta=th, cf=cf, ue=ue, st=st, nonuniform=nonu, ue_max_dev=float(np.max(np.abs(ue - 1.0))),
                theta_end=float(th[-1]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True, choices=["sa", "kw06"])
    ap.add_argument("--dim", type=int, choices=[2, 3], required=True)
    ap.add_argument("--grid", choices=["G1", "G2"], required=True)
    ap.add_argument("--chunk", type=int, default=1000)
    ap.add_argument("--maxiter", type=int, default=30000)
    ap.add_argument("--cfl", type=float, default=1000.0)
    ap.add_argument("--init-from", default=None)
    ap.add_argument("--su2", default="/opt/su2/patched-haswell")
    ap.add_argument("--rundir", default=None)
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args()
    tag = f"{a.model}_zpg_{a.dim}d_{a.grid}"
    rundir = os.path.abspath(a.rundir or os.path.join(ROOT, "runs/v8_su2_wall", tag))
    os.makedirs(rundir, exist_ok=True)
    mesh = os.path.join(rundir, "mesh.su2")
    minfo = M.plate(a.grid, a.dim, mesh)
    write_inlet(a.model, a.dim, a.grid, os.path.join(rundir, "inlet.dat"))
    su2 = os.path.join(a.su2, "bin", "SU2_CFD")
    env = dict(os.environ, OMP_NUM_THREADS="1")
    statef = os.path.join(rundir, "state.json")
    st = json.load(open(statef)) if os.path.exists(statef) else {
        "iter": 0, "wall": 0.0, "track": [], "p0": None, "converged": None, "chunk": a.chunk, "cfl": a.cfl,
        "init_from": a.init_from}
    if st["chunk"] != a.chunk or st["cfl"] != a.cfl:
        sys.exit("state.json was made with another chunk or cfl; refusing to mix")
    if st["iter"]:
        print(f"resumed from {rundir}/restart_{st['iter']}.dat at iteration {st['iter']}", flush=True)
    if not st["iter"] and not os.path.exists(os.path.join(rundir, "init.dat")):
        open(os.path.join(rundir, "run.cfg"), "w").write(config(a.model, a.dim, mesh, 1, a.cfl, None))
        with open(os.path.join(rundir, "su2_template.log"), "w") as lg:
            r = subprocess.run([su2, "run.cfg"], cwd=rundir, stdout=lg, stderr=subprocess.STDOUT, env=env)
        if r.returncode:
            sys.exit(f"SU2 template run failed; see {rundir}/su2_template.log")
        coarse = None
        if a.init_from:
            cst = json.load(open(os.path.join(a.init_from, "state.json")))
            if not (cst["converged"] or "").startswith("S"):
                sys.exit("--init-from needs a converged run")
            coarse = os.path.join(a.init_from, f"restart_{cst['iter']}.dat")
        init_restart(a.model, a.dim, a.grid, os.path.join(rundir, "restart.dat"), os.path.join(rundir, "init.dat"), coarse)
    while st["converged"] is None:
        rin = f"restart_{st['iter']}.dat" if st["iter"] else "init.dat"
        open(os.path.join(rundir, "run.cfg"), "w").write(config(a.model, a.dim, mesh, a.chunk, a.cfl, rin))
        for f in ("history.csv", "surface_flow.csv", "restart.dat"):
            if os.path.exists(os.path.join(rundir, f)):
                os.remove(os.path.join(rundir, f))
        t0 = time.time()
        with open(os.path.join(rundir, f"su2_{st['iter']:06d}.log"), "w") as lg:
            r = subprocess.run([su2, "run.cfg"], cwd=rundir, stdout=lg, stderr=subprocess.STDOUT, env=env)
        dt = time.time() - t0
        if r.returncode != 0:
            sys.exit(f"SU2 failed (exit {r.returncode}); see {rundir}/su2_{st['iter']:06d}.log")
        hist = read_csv(os.path.join(rundir, "history.csv"))
        rp = [float(h["rms[P]"]) for h in hist]
        if not all(math.isfinite(v) for v in rp):
            sys.exit("non-finite residual")
        ro = readout(a.dim, a.grid, rundir)
        it = st["iter"] + len(hist)
        st["p0"] = max(rp + ([st["p0"]] if st["p0"] is not None else []))
        row = {"iter": it, "rms_p": rp[-1], "cf_4061": ro["st"][-1], "cf_1007": ro["st"][0],
               "theta_end": ro["theta_end"], "wall_s": dt}
        dcf = None
        if os.path.exists(os.path.join(rundir, "cf_prev.npy")):
            cp = np.load(os.path.join(rundir, "cf_prev.npy"))
            m = ro["x"] > 0
            dcf = float(np.max(np.abs(ro["cf"][m] / cp[m] - 1.0)))
        row["dcf_max"] = dcf
        np.save(os.path.join(rundir, "cf_prev.npy"), ro["cf"])
        st["track"].append(row)
        shutil.copyfile(os.path.join(rundir, "restart.dat"), os.path.join(rundir, f"restart_{it}.dat"))
        old = st["iter"]
        st["iter"], st["wall"] = it, st["wall"] + dt
        # S2 only: the start is not a solution, so the first residual is not a useful peak (plan.md, Deviations)
        if dcf is not None and len(hist) == a.chunk and dcf < 1e-7 and ro["theta_end"] > ZPG_RT[-1]:
            st["converged"] = f"S2: C_f(x) max relative change < 1e-7 over the last {a.chunk} iterations"
        elif it >= a.maxiter:
            st["converged"] = f"NOT CONVERGED: maxiter {a.maxiter} reached"
        json.dump(st, open(statef + ".tmp", "w"), indent=1)
        os.replace(statef + ".tmp", statef)
        if old and os.path.exists(os.path.join(rundir, f"restart_{old}.dat")):
            os.remove(os.path.join(rundir, f"restart_{old}.dat"))
        print(f"iter {it} rms[P] {rp[-1]:.3f} cf(1007) {ro['st'][0]:.8g} cf(4061) {ro['st'][-1]:.8g} "
              f"theta_end {ro['theta_end']:.1f} ({dt:.0f} s)", flush=True)
    ro = readout(a.dim, a.grid, rundir)
    os.makedirs(a.out, exist_ok=True)
    base = os.path.join(a.out, tag)
    with open(base + ".csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "dim", "grid", "cells", "iterations", "stop", "init_from", "rms_p_peak", "rms_p_final",
                    "Re_theta", "cf", "ue_max_dev", "nonuniform", "theta_end", "wall_s"])
        for rt, c in zip(ZPG_RT, ro["st"]):
            w.writerow([a.model, a.dim, a.grid, minfo["cells"], st["iter"], st["converged"],
                        os.path.basename(st["init_from"]) if st["init_from"] else "", repr(st["p0"]),
                        repr(st["track"][-1]["rms_p"]), rt, repr(c), repr(ro["ue_max_dev"]), repr(ro["nonuniform"]),
                        repr(ro["theta_end"]), round(st["wall"], 1)])
    with open(base + "_curve.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["x", "Re_theta", "cf", "ue"])
        for i in range(0, len(ro["x"]), 2):
            w.writerow([repr(float(ro["x"][i])), repr(float(ro["theta"][i])), repr(float(ro["cf"][i])),
                        repr(float(ro["ue"][i]))])
    with open(base + "_track.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(st["track"][0]))
        w.writeheader()
        for t in st["track"]:
            w.writerow({k: (repr(v) if isinstance(v, float) else v) for k, v in t.items()})
    print(f"DONE {tag}: {st['converged']}; cf at stations {[round(c, 7) for c in ro['st']]}")


if __name__ == "__main__":
    main()
