"""Runner for validation/turbmom_su2_source_check.py: runs A-H with the SU2 builds and writes the committed outputs.

    python tools/su2_source_check_run.py        (about 10 minutes on 4 cores; needs the builds below)

The validation script reads only what this writes, so tools/verify_logs.py reproduces it on a machine without SU2
(the GitHub runners have none; reports/turbmom_ops/nightly_drift.md). Same pattern as tools/su2_tmr_run.py and
validation/turbmom_su2_tmr_flatplate.py.

Builds (not committed; paths from SU2_ENV and SU2_SRC):
    tools/su2_env.sh DIR                                  -> conda SU2 8.5.0      (SU2_ENV, default /opt/su2/pkg/env_su2)
    tools/su2_build_source.sh SRC vanilla | patched       -> source builds        (SU2_SRC, default /opt/su2)
    tools/su2_build_source.sh SRC conda-replica, inside conda-forge's gcc 14.3 environment (see that script)
    the same two with CPU_ARCH=haswell                    -> vanilla-haswell, conda-replica-haswell

Case and runs: see the validation script's docstring (TMR flat plate 137x97, S-A with f_t2, serial, 1000 iterations;
A conda SA, B vanilla SA, C patched SA, D vanilla laminar, E patched USER_ALGEBRAIC, F conda-recipe rebuild SA,
G F with -march=haswell, H vanilla with -march=haswell).

Writes reports/turbmom_ops/solver_audit/su2_source_check/:
    builds.txt            the first line of each build's build_info.txt (as the check prints it)
    <T>_history.csv       every history row of run T: the rms[...] columns and CD, as SU2 wrote them (strings)
    <T>_wall_cf.csv       x and C_f at every wall node of run T (repr: exact doubles)
    fields.json           per run and restart field: SHA-256 of the float64 array, max |value|, node count
    pairs.json            per compared pair (the check's seven) and field present in both: bit-equal, the max pointwise
                          relative difference, the max absolute difference (exact doubles)
    times.json            wall seconds per run (cost only; not a result)
The raw restart files (about 2 MB per run) are not committed: pairs.json holds every number the checks use from them.
"""
import concurrent.futures as cf
import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import su2_plot3d_mesh  # noqa: E402
import su2_tmr_run  # noqa: E402

ITER = 1000
CFL = 2000.0
SU2_ENV = os.environ.get("SU2_ENV", "/opt/su2/pkg/env_su2")
SU2_SRC = os.environ.get("SU2_SRC", "/opt/su2")
WORK = os.path.join(ROOT, "runs", "su2_source_check")
OUT = os.path.join(ROOT, "reports", "turbmom_ops", "solver_audit", "su2_source_check")

BINS = {"conda": os.path.join(SU2_ENV, "bin", "SU2_CFD"),
        "vanilla": os.path.join(SU2_SRC, "vanilla", "bin", "SU2_CFD"),
        "patched": os.path.join(SU2_SRC, "patched", "bin", "SU2_CFD"),
        "replica": os.path.join(SU2_SRC, "conda-replica", "bin", "SU2_CFD"),
        "replica-hsw": os.path.join(SU2_SRC, "conda-replica-haswell", "bin", "SU2_CFD"),
        "vanilla-hsw": os.path.join(SU2_SRC, "vanilla-haswell", "bin", "SU2_CFD")}
RUNS = {"A": ("conda", "sa"), "B": ("vanilla", "sa"), "C": ("patched", "sa"),
        "D": ("vanilla", "laminar"), "E": ("patched", "user_algebraic"), "F": ("replica", "sa"),
        "G": ("replica-hsw", "sa"), "H": ("vanilla-hsw", "sa")}
PAIRS = [("A", "B"), ("F", "A"), ("F", "B"), ("G", "A"), ("H", "A"), ("B", "C"), ("D", "E")]


def make_mesh():
    x = np.loadtxt(os.path.join(ROOT, "data/tmr_flatplate/grid_137x97_x.txt"))
    y = np.loadtxt(os.path.join(ROOT, "data/tmr_flatplate/grid_137x97_y.txt"))
    X, Y = np.meshgrid(x, y)
    path = os.path.join(WORK, "mesh_137x97.su2")
    su2_plot3d_mesh.write_su2(X, Y, path)
    return path


def cfg_text(kind, mesh):
    c = su2_tmr_run.config("sa", mesh, ITER, CFL, None)
    if kind == "laminar":
        c = c.replace("SOLVER= RANS", "SOLVER= NAVIER_STOKES")
        c = "\n".join(l for l in c.splitlines()
                      if not l.startswith(("KIND_TURB_MODEL", "SA_OPTIONS", "FREESTREAM_NU_FACTOR"))) + "\n"
    elif kind == "user_algebraic":
        c = c.replace("KIND_TURB_MODEL= SA\n", "KIND_TURB_MODEL= USER_ALGEBRAIC\n")
        c = "\n".join(l for l in c.splitlines() if not l.startswith("SA_OPTIONS")) + "\n"
    return c


def run(tag, mesh):
    build, kind = RUNS[tag]
    d = os.path.join(WORK, tag)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    open(os.path.join(d, "run.cfg"), "w").write(cfg_text(kind, mesh))
    env = dict(os.environ, OMP_NUM_THREADS="1")
    t0 = time.time()
    with open(os.path.join(d, "su2.log"), "w") as lg:
        r = subprocess.run([BINS[build], "run.cfg"], cwd=d, stdout=lg, stderr=subprocess.STDOUT, env=env)
    dt = time.time() - t0
    if r.returncode != 0:
        raise RuntimeError(f"run {tag} failed (exit {r.returncode}); see {d}/su2.log")
    return tag, dt


def load(tag):
    d = os.path.join(WORK, tag)
    hist = su2_tmr_run.read_csv(os.path.join(d, "history.csv"))
    _, names, data = su2_tmr_run.read_restart(os.path.join(d, "restart.dat"))
    wall = su2_tmr_run.wall_cf(os.path.join(d, "surface_flow.csv"))
    return hist, dict(zip(names, (np.ascontiguousarray(c, dtype=np.float64) for c in data.T))), wall


def maxrel(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    den = np.maximum(np.maximum(abs(a), abs(b)), 1e-300)
    return float(np.max(np.where(a == b, 0.0, abs(a - b) / den)))


def main():
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    missing = [b for b, p in BINS.items() if not os.access(p, os.X_OK)]
    if missing:
        sys.exit(f"missing SU2 builds {missing}: see the docstring")
    os.makedirs(WORK, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    mesh = make_mesh()
    with open(os.path.join(OUT, "builds.txt"), "w") as f:
        for b, p in BINS.items():
            info = os.path.join(os.path.dirname(os.path.dirname(p)), "build_info.txt")
            first = open(info).readline().strip() if os.path.exists(info) else "conda-forge su2 8.5.0 py311h97eaa5e_0"
            f.write(f"{b}\t{first}\n")
    times = {}
    with cf.ThreadPoolExecutor(max_workers=int(os.environ.get("NPROC", "4"))) as ex:
        for tag, dt in ex.map(lambda t: run(t, mesh), RUNS):
            times[tag] = dt
    R = {t: load(t) for t in RUNS}
    fields = {}
    for t, (h, f, w) in R.items():
        cols = [c for c in h[0] if c.startswith("rms[") or c == "CD"]
        with open(os.path.join(OUT, f"{t}_history.csv"), "w", newline="") as fh:
            wr = csv.writer(fh)
            wr.writerow(cols)
            for r in h:
                wr.writerow([r[c] for c in cols])
        with open(os.path.join(OUT, f"{t}_wall_cf.csv"), "w") as fh:
            fh.write("x,cf\n" + "".join(f"{p[0]!r},{p[1]!r}\n" for p in w))
        fields[t] = {n: {"sha256": hashlib.sha256(a.tobytes()).hexdigest(), "max_abs": float(np.max(abs(a))),
                         "nodes": int(a.size)} for n, a in f.items()}
    pairs = {}
    for t1, t2 in PAIRS:
        f1, f2 = R[t1][1], R[t2][1]
        pairs[f"{t1}-{t2}"] = {n: {"equal": bool(np.array_equal(f1[n], f2[n])), "maxrel": maxrel(f1[n], f2[n]),
                                   "max_abs_diff": float(np.max(abs(f1[n] - f2[n])))}
                               for n in f1 if n in f2}
    for name, obj in (("fields.json", fields), ("pairs.json", pairs), ("times.json", times)):
        with open(os.path.join(OUT, name), "w") as fh:
            json.dump(obj, fh, indent=1)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
