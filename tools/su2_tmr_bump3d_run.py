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
import resource
import shutil
import subprocess
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import su2_tmr_run as T  # noqa: E402
import su2_tmr_bump3d_mesh as M  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REF_AREA = 1.5


def config(model, mesh, chunk, cfl, restart_in):
    c = T.config(model, mesh, chunk, cfl, restart_in)
    c = c.replace("TMR VERIF/2DZP", "TMR VERIF/3DB")
    c = c.replace("REYNOLDS_NUMBER= 5000000.0", "REYNOLDS_NUMBER= 3000000.0")
    c = c.replace("REF_AREA= 2.0", f"REF_AREA= {REF_AREA}")
    c = c.replace("MARKER_FAR= ( farfield )\n", "")
    c = c.replace("LINEAR_SOLVER_ITER= 25", "LINEAR_SOLVER_ITER= 8")     # 3x cheaper per iteration; residual equals the lin25 one for ~3 iterations only (cost/README.md); retries: plan section 4
    return c


def read_csv(path):
    return T.read_csv(path)


def wall_force_split(mesh_path, surf_path):
    """C_D,v from the SU2 surface csv. Vertex dual area = 1/4 of the area vector of each adjacent wall quad."""
    rows = read_csv(surf_path)
    pid = {int(r["PointID"]): r for r in rows}
    pts = {}
    quads = []
    with open(mesh_path) as f:
        txt = f.read()
    pn = int(re.search(r"NPOIN=\s*(\d+)", txt).group(1))
    lines = txt.split("\n")
    ip = next(i for i, l in enumerate(lines) if l.startswith("NPOIN="))
    P = np.array([l.split()[:3] for l in lines[ip + 1: ip + 1 + pn]], dtype=float)
    im = next(i for i, l in enumerate(lines) if l.startswith("MARKER_TAG= wall"))
    ne = int(lines[im + 1].split("=")[1])
    Q = np.array([l.split()[1:5] for l in lines[im + 2: im + 2 + ne]], dtype=int)
    return P, Q, rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True, choices=["sa", "sst", "kw06"])
    ap.add_argument("--level", required=True, type=int, choices=[5, 9, 17, 33])
    ap.add_argument("--chunk", type=int, default=500)
    ap.add_argument("--maxiter", type=int, default=8000)
    ap.add_argument("--cfl", type=float, default=50.0)
    ap.add_argument("--su2", default="/opt/su2/patched-haswell")
    ap.add_argument("--rundir", default=None)
    ap.add_argument("--meshdir", default="runs/su2_bump3d/meshes")
    ap.add_argument("--out", default="reports/turbmom_ops/solver_audit/su2_bump3d_runs")
    ap.add_argument("--cost", type=int, default=0)
    a = ap.parse_args()
    tag = f"{a.model}_{a.level}"
    rundir = os.path.abspath(a.rundir or f"runs/su2_bump3d/{tag}" + ("_cost" if a.cost else ""))
    os.makedirs(rundir, exist_ok=True)
    mesh = os.path.abspath(os.path.join(a.meshdir, f"bump3d_{a.level}.su2"))
    if not os.path.exists(mesh):
        os.makedirs(os.path.dirname(mesh), exist_ok=True)
        X, Y, Z = M.build(a.level, os.path.join(ROOT, "data/tmr_bump3d/grids"))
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
    sys.exit("full run: see plan (not implemented before the plan freeze)")


if __name__ == "__main__":
    main()
