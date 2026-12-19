"""R11 check for the TMR 2-D ZPG flat plate in SU2: the same case on a 3-D grid (the 2-D grid extruded in z, symmetry
planes on both sides) must reproduce the 2-D answer.

    python tools/su2_tmr_3d.py --model kw06|sst --grid 69 [--nk 3] [--lz 0.05] [--iters 2000]
        [--su2 /opt/su2b/patched-haswell] [--rundir runs/su2_tmr3d] [--out reports/turbmom_ops/solver_audit/su2_kw06]

Mesh: the committed coordinate lines data/tmr_flatplate/grid_<ni>x<nj>_{x,y}.txt (tensor product), extruded to nk
planes z = 0 .. lz; hexahedra (SU2 type 12); boundary quadrilaterals (type 9) with the 2-D markers plus "side0"
(z = 0) and "side1" (z = lz), both MARKER_SYM. Config: tools/su2_tmr_run.config() for the model, with the side
planes added to MARKER_SYM and REF_AREA = 2 lz (plate area), serial, --iters iterations from uniform free stream.
Writes <out>/<model>_<grid>_3d.csv (one row: iterations, rms[Rho] peak and final, C_f(0.97) on every z plane, C_D) and
<out>/<model>_<grid>_3d_cf.csv (x, C_f on the middle plane).
"""
import argparse
import csv
import os
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import su2_tmr_run as T  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def write_mesh(grid, nk, lz, out):
    ni, nj = T.DIMS[grid]
    xs = np.loadtxt(os.path.join(ROOT, f"data/tmr_flatplate/grid_{ni}x{nj}_x.txt"))
    ys = np.loadtxt(os.path.join(ROOT, f"data/tmr_flatplate/grid_{ni}x{nj}_y.txt"))
    zs = np.linspace(0.0, lz, nk)
    i0 = int(np.argmax(xs >= -1e-12))
    if abs(xs[i0]) > 1e-12:
        raise ValueError("no node at x = 0")
    pid = lambda i, j, k: (k * nj + j) * ni + i
    L = ["NDIME= 3", f"NELEM= {(ni - 1) * (nj - 1) * (nk - 1)}"]
    e = 0
    for k in range(nk - 1):
        for j in range(nj - 1):
            for i in range(ni - 1):
                b = [pid(i, j, k), pid(i + 1, j, k), pid(i + 1, j + 1, k), pid(i, j + 1, k)]
                t = [pid(i, j, k + 1), pid(i + 1, j, k + 1), pid(i + 1, j + 1, k + 1), pid(i, j + 1, k + 1)]
                L.append("12 " + " ".join(map(str, b + t)) + f" {e}")
                e += 1
    L.append(f"NPOIN= {ni * nj * nk}")
    for k in range(nk):
        for j in range(nj):
            for i in range(ni):
                L.append(f"{xs[i]:.17g} {ys[j]:.17g} {zs[k]:.17g} {pid(i, j, k)}")
    def lower(lo, hi):
        return [(pid(i, 0, k), pid(i + 1, 0, k), pid(i + 1, 0, k + 1), pid(i, 0, k + 1))
                for k in range(nk - 1) for i in range(lo, hi)]
    mk = {
        "symmetry": lower(0, i0),
        "wall": lower(i0, ni - 1),
        "outlet": [(pid(ni - 1, j, k), pid(ni - 1, j + 1, k), pid(ni - 1, j + 1, k + 1), pid(ni - 1, j, k + 1))
                   for k in range(nk - 1) for j in range(nj - 1)],
        "farfield": [(pid(i, nj - 1, k), pid(i, nj - 1, k + 1), pid(i + 1, nj - 1, k + 1), pid(i + 1, nj - 1, k))
                     for k in range(nk - 1) for i in range(ni - 1)],
        "inlet": [(pid(0, j, k), pid(0, j, k + 1), pid(0, j + 1, k + 1), pid(0, j + 1, k))
                  for k in range(nk - 1) for j in range(nj - 1)],
        "side0": [(pid(i, j, 0), pid(i, j + 1, 0), pid(i + 1, j + 1, 0), pid(i + 1, j, 0))
                  for j in range(nj - 1) for i in range(ni - 1)],
        "side1": [(pid(i, j, nk - 1), pid(i + 1, j, nk - 1), pid(i + 1, j + 1, nk - 1), pid(i, j + 1, nk - 1))
                  for j in range(nj - 1) for i in range(ni - 1)],
    }
    L.append(f"NMARK= {len(mk)}")
    for tag, faces in mk.items():
        L += [f"MARKER_TAG= {tag}", f"MARKER_ELEMS= {len(faces)}"] + [f"9 {a} {b} {c} {d}" for a, b, c, d in faces]
    open(out, "w").write("\n".join(L) + "\n")
    return zs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True, choices=["kw06", "sst"])
    ap.add_argument("--grid", type=int, default=69, choices=[69, 137])
    ap.add_argument("--nk", type=int, default=3)
    ap.add_argument("--lz", type=float, default=0.05)
    ap.add_argument("--iters", type=int, default=2000)
    ap.add_argument("--su2", default="/opt/su2b/patched-haswell")
    ap.add_argument("--rundir", default="runs/su2_tmr3d")
    ap.add_argument("--out", default="reports/turbmom_ops/solver_audit/su2_kw06")
    a = ap.parse_args()
    tag = f"{a.model}_{a.grid}_3d"
    d = os.path.abspath(os.path.join(a.rundir, tag))
    os.makedirs(d, exist_ok=True)
    zs = write_mesh(a.grid, a.nk, a.lz, os.path.join(d, "mesh3d.su2"))
    cfg = T.config(a.model, "mesh3d.su2", a.iters, 2000.0 if a.model.startswith("sa") else 1000.0, None)
    cfg = cfg.replace("MARKER_SYM= ( symmetry )", "MARKER_SYM= ( symmetry, side0, side1 )")
    cfg = cfg.replace("REF_AREA= 2.0", f"REF_AREA= {2.0 * a.lz!r}")
    assert "side0" in cfg and f"REF_AREA= {2.0 * a.lz!r}" in cfg
    open(os.path.join(d, "run.cfg"), "w").write(cfg)
    with open(os.path.join(d, "su2.log"), "w") as lg:
        r = subprocess.run([os.path.join(a.su2, "bin", "SU2_CFD"), "run.cfg"], cwd=d, stdout=lg, stderr=subprocess.STDOUT,
                           env=dict(os.environ, OMP_NUM_THREADS="1"))
    if r.returncode:
        sys.exit(f"SU2 failed; see {d}/su2.log")
    hist = T.read_csv(os.path.join(d, "history.csv"))
    rho = [float(h["rms[Rho]"]) for h in hist]
    rows = T.read_csv(os.path.join(d, "surface_flow.csv"))
    pts = np.array([[float(r["x"]), float(r["z"]), float(r["Skin_Friction_Coefficient_x"])] for r in rows])
    pts = pts[pts[:, 0] >= -1e-12]
    cf097 = []
    for z in zs:
        p = pts[np.abs(pts[:, 1] - z) < 1e-9]
        q = p[np.argmin(np.abs(p[:, 0] - T.X_CF))]
        if abs(q[0] - T.X_CF) > 1e-6:
            sys.exit("no wall node at x = 0.97")
        cf097.append(q[2])
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, f"{tag}.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "grid", "nk", "lz", "iterations", "rms_rho_peak", "rms_rho_final", "orders_dropped", "cd"]
                   + [f"cf_097_z{k}" for k in range(a.nk)])
        w.writerow([a.model, a.grid, a.nk, a.lz, len(hist), f"{max(rho):.6f}", f"{rho[-1]:.6f}",
                    f"{max(rho) - rho[-1]:.3f}", f"{float(hist[-1]['CD']):.12e}"] + [f"{c:.12e}" for c in cf097])
    mid = zs[a.nk // 2]
    p = pts[np.abs(pts[:, 1] - mid) < 1e-9]
    p = p[np.argsort(p[:, 0])]
    with open(os.path.join(a.out, f"{tag}_cf.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["x", "cf"])
        for x, _, c in p:
            w.writerow([f"{x:.10g}", f"{c:.10e}"])
    print(f"DONE {tag}: {len(hist)} iterations, rms[Rho] {max(rho):.2f} -> {rho[-1]:.2f}, Cf(0.97) "
          + ", ".join(f"{c:.10e}" for c in cf097) + f", CD {float(hist[-1]['CD']):.10e}")


if __name__ == "__main__":
    main()
