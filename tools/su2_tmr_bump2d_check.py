"""Pipeline check (coordinator request 2026-12-21): the TMR 2-D bump-in-channel (VERIF/2DB) through the same SU2 pipeline as the
3-D bump (tools/su2_tmr_bump3d_run.config: M 0.2, Re 3e6, T 540 R, REF_AREA 1.5, SA nu~/nu 3, total-condition inflow, static outflow,
JST + Green-Gauss + CFL adaptation), on the TMR 2-D grids (the 2-D source grids of the 3-D case). Published CFL3D and FUN3D SA values:
https://tmbwg.github.io/turbmodels/Bump/SA/force_convergence.dat (committed copy data/tmr_bump3d/ref2d/).

    python tools/su2_tmr_bump2d_check.py --level 9|17|33|65 --scheme jst|roe [--maxiter 8000] [--model sa]

Level = spanwise count of the 3-D family, i.e. 2-D grids 89x41, 177x81, 353x161, 705x321. Prints C_D, C_L, C_D,v, C_D,p at the end of
each 500-iteration chunk. Unscored diagnostic.
"""
import argparse
import csv
import os
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import su2_tmr_bump3d_mesh as M  # noqa: E402
import su2_tmr_bump3d_run as B  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def write_mesh2d(x2, z2, wj, out):
    nj, nk = x2.shape
    pid = lambda j, k: k * nj + j
    L = ["NDIME= 2", f"NELEM= {(nj - 1) * (nk - 1)}"]
    e = 0
    for k in range(nk - 1):
        for j in range(nj - 1):
            L.append(f"9 {pid(j, k)} {pid(j + 1, k)} {pid(j + 1, k + 1)} {pid(j, k + 1)} {e}")
            e += 1
    L.append(f"NPOIN= {nj * nk}")
    for k in range(nk):
        for j in range(nj):
            L.append(f"{x2[j, k]:.17g} {z2[j, k]:.17g} {pid(j, k)}")
    w0, w1 = wj
    mk = {"wall": [(pid(j, 0), pid(j + 1, 0)) for j in range(w0, w1)],
          "symmetry": [(pid(j, 0), pid(j + 1, 0)) for j in range(0, w0)] + [(pid(j, 0), pid(j + 1, 0)) for j in range(w1, nj - 1)]
                      + [(pid(j + 1, nk - 1), pid(j, nk - 1)) for j in range(nj - 1)],
          "inlet": [(pid(0, k + 1), pid(0, k)) for k in range(nk - 1)],
          "outlet": [(pid(nj - 1, k), pid(nj - 1, k + 1)) for k in range(nk - 1)]}
    L.append(f"NMARK= {len(mk)}")
    for n, q in mk.items():
        L.append(f"MARKER_TAG= {n}")
        L.append(f"MARKER_ELEMS= {len(q)}")
        L += [f"3 {a} {b}" for a, b in q]
    open(out, "w").write("\n".join(L) + "\n")
    return mk


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--level", type=int, required=True, choices=[9, 17, 33, 65])
    ap.add_argument("--scheme", required=True, choices=["jst", "roe"])
    ap.add_argument("--model", default="sa")
    ap.add_argument("--maxiter", type=int, default=8000)
    ap.add_argument("--rundir", default=None)
    a = ap.parse_args()
    jd, kd, lv = M.LEVELS[a.level]
    x2, z2 = M.read_p2d(os.path.join(ROOT, "data/tmr_bump3d/grids", f"bump_{lv}levelsdown_{jd}x{kd}.p2dfmt" + (".gz" if a.level >= 33 else "")))
    wj = (int(np.argmin(abs(x2[:, 0]))), int(np.argmin(abs(x2[:, 0] - 1.5))))
    rd = os.path.abspath(a.rundir or f"runs/su2_bump2d/{a.model}_{a.scheme}_{a.level}")
    os.makedirs(rd, exist_ok=True)
    mesh = os.path.join(rd, "bump2d.su2")
    mk = write_mesh2d(x2, z2, wj, mesh)
    cfg = B.config(a.model, mesh, 500, 50.0, None).replace("{CFLMAX}", "1000")
    if a.scheme == "roe":     # the section 2 numerics of the 3-D plan for comparison: Roe, unlimited MUSCL, Green-Gauss
        cfg = cfg.replace("CONV_NUM_METHOD_FLOW= JST", "CONV_NUM_METHOD_FLOW= ROE").replace("MUSCL_FLOW= NO", "MUSCL_FLOW= YES")
        cfg = cfg.replace("JST_SENSOR_COEFF= ( 0.5, 0.02 )\n", "")
    pts = np.stack([x2.T.ravel(), z2.T.ravel()], axis=1)
    it, rin = 0, None
    while it < a.maxiter:
        open(os.path.join(rd, "run.cfg"), "w").write(cfg.replace("RESTART_SOL= NO", "RESTART_SOL= " + ("YES" if rin else "NO"))
                                                    .replace("SOLUTION_FILENAME= restart_none.dat", f"SOLUTION_FILENAME= {rin or 'restart_none.dat'}"))
        for f in ("history.csv", "surface_flow.csv"):
            if os.path.exists(os.path.join(rd, f)):
                os.remove(os.path.join(rd, f))
        r = subprocess.run(["/opt/su2/patched-haswell/bin/SU2_CFD", "run.cfg"], cwd=rd, stdout=open(os.path.join(rd, "su2.log"), "w"),
                           stderr=subprocess.STDOUT, env=dict(os.environ, OMP_NUM_THREADS="1"))
        if r.returncode != 0:
            print("SU2 failed", flush=True)
            return
        h = list(csv.reader(open(os.path.join(rd, "history.csv"))))
        hd = [x.strip().strip('"') for x in h[0]]
        last = h[-1]
        rho, cd, cl = (float(last[hd.index(k)]) for k in ("rms[Rho]", "CD", "CL"))
        rows = B.read_csv(os.path.join(rd, "surface_flow.csv"))
        cf = {int(q["PointID"]): float(q["Skin_Friction_Coefficient_x"]) for q in rows}
        seg = np.array([(a_, b_) for a_, b_ in mk["wall"]])
        ln = np.linalg.norm(pts[seg[:, 1]] - pts[seg[:, 0]], axis=1)
        acc = {}
        for (p0, p1), l in zip(seg, ln):
            acc[int(p0)] = acc.get(int(p0), 0) + 0.5 * l
            acc[int(p1)] = acc.get(int(p1), 0) + 0.5 * l
        cdv = sum(cf[v] * l for v, l in acc.items()) / 1.5
        it += 500
        print(f"2D {a.model} {a.scheme} L{a.level} iter {it} rms[Rho] {rho:.2f} CD {cd:.6e} CL {cl:.6e} CDv {cdv:.6e} CDp {cd - cdv:.6e}", flush=True)
        os.replace(os.path.join(rd, "restart.dat"), os.path.join(rd, f"restart_{it}.dat"))
        rin = f"restart_{it}.dat"
        if it > 500:
            os.remove(os.path.join(rd, f"restart_{it - 500}.dat"))
    print("DONE")


if __name__ == "__main__":
    main()
