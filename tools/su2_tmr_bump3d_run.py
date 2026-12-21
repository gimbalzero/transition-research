"""Run SU2 on the NASA TMR 3-D bump-in-channel (VERIF/3DB) and write a committed summary.

    python tools/su2_tmr_bump3d_run.py --model sa|sst|kw06 --level 9|17|33 [--chunk 500] [--maxiter 8000]
        [--cfl 50] [--su2 /opt/su2/patched-haswell] [--rundir DIR] [--out DIR] [--cost N]

Case (TMR bump3d.html): M = 0.2, Re = 3e6 on length 1, compressible RANS, adiabatic no-slip bump wall, symmetry on the
flat lower wall, the top (z = 5) and both sides (y = 0, -1), total-condition inflow (Pt/Pref = 1.02828, Tt/Tref =
1.008) 25 units upstream, static-pressure outflow 25 units downstream; reference area 1.5, reference length 1.
Models as in tools/su2_tmr_run.py (sa = SA with f_t2, nu~/nu = 3; sst = SST-Vm; kw06 = Wilcox2006-klim-m).
Numerics as tools/su2_tmr_run.py (Roe, 2nd-order MUSCL without limiter on the mean flow, first-order upwind on the
turbulence equations, implicit Euler, weighted least-squares gradients), serial (the SU2 build here has no MPI).
Mesh: tools/su2_tmr_bump3d_mesh.py from the TMR 2-D PLOT3D files.

Chunked and resumable like tools/su2_tmr_run.py. After every chunk it records C_D (SU2 force on the wall marker),
C_L, the viscous part C_D,v integrated from the surface Skin_Friction_Coefficient and the dual-cell areas, and
C_D,p = C_D - C_D,v. Stops when the frozen criteria in reports/turbmom_ops/plans/3d_baselines_plan.md hold.
--cost N runs N iterations only and prints seconds/iteration and peak memory (no convergence, nothing recorded).
"""
import argparse
import csv
import glob
import json
import math
import os
import re
import resource  # noqa: F401
import shutil
import subprocess
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import su2_tmr_run as T  # noqa: E402
import su2_tmr_bump3d_mesh as M  # noqa: E402

T.RE = 3.0e6      # TMR 3DB: Re = 3e6 on length 1; freestream(), the inlet total pressure and the outlet pressure follow it
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REF_AREA = 1.5


def config(model, mesh, chunk, cfl, restart_in):
    c = T.config(model, mesh, chunk, cfl, restart_in)
    c = c.replace("TMR VERIF/2DZP", "TMR VERIF/3DB")
    c = c.replace("REF_AREA= 2.0", f"REF_AREA= {REF_AREA}")
    c = c.replace("MARKER_FAR= ( farfield )\n", "")
    # Amendment 1 (plan section 9, JST selected by the coordinator 2026-12-21): central JST flux, Green-Gauss gradients, CFL adaptation
    c = c.replace("CONV_NUM_METHOD_FLOW= ROE", "CONV_NUM_METHOD_FLOW= JST").replace("MUSCL_FLOW= YES", "MUSCL_FLOW= NO")
    c = c.replace("WEIGHTED_LEAST_SQUARES", "GREEN_GAUSS").replace("CFL_ADAPT= NO", "CFL_ADAPT= YES")
    c += "JST_SENSOR_COEFF= ( 0.5, 0.02 )\nCFL_ADAPT_PARAM= ( 0.5, 1.5, 10.0, {CFLMAX} )\n"
    c = c.replace("LINEAR_SOLVER_ITER= 25", "LINEAR_SOLVER_ITER= 8")     # 3x cheaper per iteration; residual equals the lin25 one for ~3 iterations only (cost/README.md); retries: plan section 4
    return c


def read_csv(path):
    return T.read_csv(path)


def wall_forces(mesh_path, surf_path):
    """Viscous and pressure drag coefficients from the SU2 wall surface csv (x direction, reference area REF_AREA).
    Vertex dual area vector = 1/4 of the area vector of every wall quad that holds the vertex (mesh quads are outward from
    the fluid, i.e. into the wall). C_D,v = sum Cf_x |A_v| / S (SU2's Skin_Friction_Coefficient is per q_inf);
    C_D,p(check) = sum Cp A_v,x / S (force on the wall = +p times the outward-from-fluid area vector)."""
    rows = read_csv(surf_path)
    cf = {int(r["PointID"]): (float(r["Skin_Friction_Coefficient_x"]), float(r["Pressure_Coefficient"])) for r in rows}
    with open(mesh_path) as f:
        txt = f.read()
    lines = txt.split("\n")
    pn = int(re.search(r"NPOIN=\s*(\d+)", txt).group(1))
    ip = next(i for i, l in enumerate(lines) if l.startswith("NPOIN="))
    P = np.array([l.split()[:3] for l in lines[ip + 1: ip + 1 + pn]], dtype=float)
    im = next(i for i, l in enumerate(lines) if l.startswith("MARKER_TAG= wall"))
    ne = int(lines[im + 1].split("=")[1])
    Q = np.array([l.split()[1:5] for l in lines[im + 2: im + 2 + ne]], dtype=int)
    p4 = P[Q]
    A = 0.5 * np.cross(p4[:, 2] - p4[:, 0], p4[:, 3] - p4[:, 1])          # quad area vector
    acc = {}
    for q, a in zip(Q, A):
        for v in q:
            acc[int(v)] = acc.get(int(v), 0.0) + 0.25 * a
    cdv = sum(cf[v][0] * np.linalg.norm(a) for v, a in acc.items() if v in cf) / REF_AREA
    cdp = sum(cf[v][1] * a[0] for v, a in acc.items() if v in cf) / REF_AREA
    missing = sum(1 for v in acc if v not in cf)
    return cdv, cdp, missing


# plan section 4 + amendment 1: (start CFL, max CFL of the adaptation, LINEAR_SOLVER_ITER) per attempt
LADDER = [(50.0, 1000.0, 8), (20.0, 200.0, 8), (10.0, 50.0, 25)]
CAPS = {5: 30000, 9: 30000, 17: 20000, 33: 20000}   # amendment: iteration caps per level


def run_attempt(a, tag, mesh, adir, att, su2, env, ref_err):
    """One attempt from uniform flow with fixed CFL; chunked and resumable. Returns (status, state)."""
    cfl, cflmax, lin = LADDER[att]
    os.makedirs(adir, exist_ok=True)
    statef = os.path.join(adir, "state.json")
    st = json.load(open(statef)) if os.path.exists(statef) else {
        "iter": 0, "wall": 0.0, "track": [], "peak": None, "status": None, "cfl": cfl, "cflmax": cflmax, "lin": lin, "chunk": a.chunk}
    if st["status"]:
        return st["status"], st
    if st["iter"]:
        print(f"{tag} attempt {att + 1} resumed at iteration {st['iter']}", flush=True)
    while st["status"] is None:
        rin = f"restart_{st['iter']}.dat" if st["iter"] else None
        cfg = config(a.model, mesh, a.chunk, cfl, rin).replace("LINEAR_SOLVER_ITER= 8", f"LINEAR_SOLVER_ITER= {lin}").replace("{CFLMAX}", f"{cflmax:g}")
        open(os.path.join(adir, "run.cfg"), "w").write(cfg)
        for f in ("history.csv", "surface_flow.csv", "restart.dat"):
            if os.path.exists(os.path.join(adir, f)):
                os.remove(os.path.join(adir, f))
        t0 = time.time()
        with open(os.path.join(adir, f"su2_{st['iter']:06d}.log"), "w") as lg:
            r = subprocess.run([su2, "run.cfg"], cwd=adir, stdout=lg, stderr=subprocess.STDOUT, env=env)
        dt = time.time() - t0
        try:
            hist = read_csv(os.path.join(adir, "history.csv"))
            rho = [float(h["rms[Rho]"]) for h in hist]
            cd, cl = float(hist[-1]["CD"]), float(hist[-1]["CL"])
            ok = r.returncode == 0 and len(hist) > 0 and all(math.isfinite(v) for v in rho + [cd, cl])
        except Exception:
            ok = False
        if not ok:
            st["status"] = f"DIVERGED (exit {r.returncode}, non-finite or no history) at iteration {st['iter']}"
        else:
            cdv, cdp_int, missing = wall_forces(mesh, os.path.join(adir, "surface_flow.csv"))
            it = st["iter"] + len(hist)
            st["peak"] = max(rho + ([st["peak"]] if st["peak"] is not None else []))
            row = {"iter": it, "rms_rho": rho[-1], "cd": cd, "cl": cl, "cdv": cdv, "cdp": cd - cdv, "cdp_int": cdp_int,
                   "missing": missing, "wall_s": dt}
            prev = st["track"][-1] if st["track"] else None
            st["track"].append(row)
            shutil.copyfile(os.path.join(adir, "restart.dat"), os.path.join(adir, f"restart_{it}.dat"))
            shutil.copyfile(os.path.join(adir, "surface_flow.csv"), os.path.join(adir, "surface_last.csv"))
            old = st["iter"]
            st["iter"], st["wall"] = it, st["wall"] + dt
            drift = None
            if len(st["track"]) >= 3:                       # change over the last 1000 iterations (two chunks of 500)
                p2 = st["track"][-3]
                drift = max(abs(row[k] - p2[k]) / abs(row[k]) for k in ("cd", "cl", "cdv"))
            row["drift"] = drift
            if drift is not None and drift < 1e-4 and rho[-1] <= -6.0:
                st["status"] = "CONVERGED"
            elif it >= a.maxiter:
                st["status"] = f"CAP reached at iteration {it} (drift {drift})"
            tmp = statef + ".tmp"
            json.dump(st, open(tmp, "w"), indent=1)
            os.replace(tmp, statef)
            for f in glob.glob(os.path.join(adir, "restart_*.dat")):
                if not f.endswith((f"_{old}.dat", f"_{it}.dat")):
                    os.remove(f)
            print(f"{tag} a{att + 1} iter {it} rms[Rho] {rho[-1]:.3f} (peak {st['peak']:.3f}) CD {cd:.9e} CL {cl:.9e} "
                  f"CDv {cdv:.9e} CDp {cd - cdv:.9e} (int {cdp_int:.9e}) drift {drift} chunk {dt:.0f} s", flush=True)
    tmp = statef + ".tmp"
    json.dump(st, open(tmp, "w"), indent=1)
    os.replace(tmp, statef)
    return st["status"], st


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True, choices=["sa", "sst", "kw06"])
    ap.add_argument("--level", required=True, type=int, choices=[5, 9, 17, 33])
    ap.add_argument("--chunk", type=int, default=500)
    ap.add_argument("--maxiter", type=int, default=None, help="default: plan cap of the level (CAPS)")
    ap.add_argument("--cfl", type=float, default=50.0)
    ap.add_argument("--su2", default="/opt/su2/patched-haswell")
    ap.add_argument("--rundir", default=None)
    ap.add_argument("--meshdir", default="runs/su2_bump3d/meshes")
    ap.add_argument("--out", default="reports/turbmom_ops/solver_audit/su2_bump3d_runs")
    ap.add_argument("--cost", type=int, default=0)
    a = ap.parse_args()
    a.maxiter = a.maxiter or CAPS[a.level]
    tag = f"{a.model}_{a.level}"
    rundir = os.path.abspath(a.rundir or f"runs/su2_bump3d/{tag}" + ("_cost" if a.cost else ""))
    os.makedirs(rundir, exist_ok=True)
    mesh = os.path.abspath(os.path.join(a.meshdir, f"bump3d_{a.level}.su2"))
    if not os.path.exists(mesh):
        os.makedirs(os.path.dirname(mesh), exist_ok=True)
        X, Y, Z = M.build(a.level, os.path.join(ROOT, "data/tmr_bump3d/grids"), shift=float(os.environ.get("BUMP3D_SHIFT", "0.30")))
        M.write_su2(X, Y, Z, mesh)
    su2 = os.path.join(a.su2, "bin", "SU2_CFD")
    env = dict(os.environ, OMP_NUM_THREADS="1")
    if a.cost:
        cfgtxt = config(a.model, mesh, a.cost, a.cfl, None).replace("SCREEN_WRT_FREQ_INNER= 100", "SCREEN_WRT_FREQ_INNER= 1")
        open(os.path.join(rundir, "run.cfg"), "w").write(cfgtxt)
        t0 = time.time()
        with open(os.path.join(rundir, "su2_cost.log"), "w") as lg:
            r = subprocess.run([su2, "run.cfg"], cwd=rundir, stdout=lg, stderr=subprocess.STDOUT, env=env)
        dt = time.time() - t0
        ru = resource.getrusage(resource.RUSAGE_CHILDREN)
        print(f"COST {tag} cells {(a.level-1)*(M.LEVELS[a.level][0]-1)*(M.LEVELS[a.level][1]-1)} exit {r.returncode} total {dt:.1f} s for {a.cost} its "
              f"peak RSS {ru.ru_maxrss / 1e6:.2f} GB (includes setup)")
        return
    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    log = []
    final = None
    for att in range(len(LADDER)):
        status, st = run_attempt(a, tag, mesh, os.path.join(rundir, f"attempt{att + 1}"), att, su2, env, None)
        log.append({"attempt": att + 1, "cfl": LADDER[att][0], "cflmax": LADDER[att][1], "lin": LADDER[att][2], "status": status,
                    "iters": st["iter"], "wall_s": st["wall"]})
        print(f"{tag} attempt {att + 1} (CFL {LADDER[att][0]}..{LADDER[att][1]:g}, lin {LADDER[att][2]}): {status}", flush=True)
        if status == "CONVERGED":
            final = st
            shutil.copyfile(os.path.join(rundir, f"attempt{att + 1}", "surface_last.csv"), os.path.join(out, f"{tag}_surface.csv"))
            break
    last = final["track"][-1] if final else None
    with open(os.path.join(out, f"{tag}.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "level", "cells", "verdict_state", "scored_attempt", "iterations", "cd", "cl", "cdv", "cdp",
                    "cdp_from_pressure_integral", "orders_dropped", "drift_last_chunk", "attempts_log"])
        if final:
            w.writerow([a.model, a.level, (a.level - 1) * (M.LEVELS[a.level][0] - 1) * (M.LEVELS[a.level][1] - 1),
                        "CONVERGED", log[-1]["attempt"], last["iter"], f"{last['cd']:.12e}", f"{last['cl']:.12e}",
                        f"{last['cdv']:.12e}", f"{last['cdp']:.12e}", f"{last['cdp_int']:.12e}",
                        f"{final['peak'] - last['rms_rho']:.3f}", f"{last['drift']:.3e}", json.dumps(log)])
        else:
            w.writerow([a.model, a.level, "", "ITERATIVELY UNCONVERGED (NOT VERIFIED)", "", "", "", "", "", "", "", "", "", json.dumps(log)])
    with open(os.path.join(out, f"{tag}_track.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["attempt", "iter", "rms_rho", "cd", "cl", "cdv", "cdp", "cdp_int", "drift", "chunk_wall_s"])
        for i in range(len(log)):
            sf = os.path.join(rundir, f"attempt{i + 1}", "state.json")
            for r in json.load(open(sf))["track"]:
                w.writerow([i + 1, r["iter"], f"{r['rms_rho']:.6f}", f"{r['cd']:.12e}", f"{r['cl']:.12e}", f"{r['cdv']:.12e}",
                            f"{r['cdp']:.12e}", f"{r['cdp_int']:.12e}", r.get("drift"), f"{r['wall_s']:.1f}"])
    print("DONE", tag, "CONVERGED" if final else "UNCONVERGED", flush=True)


if __name__ == "__main__":
    main()
