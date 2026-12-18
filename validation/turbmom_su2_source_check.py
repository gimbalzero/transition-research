"""SU2 8.5.0 built from source: bit-match against the packaged conda-forge build, and the USER_ALGEBRAIC stub.

Engineering check, no physics (owner decision 2026-12-18: SU2 is the default solver for 2D and separated rows).

    python validation/turbmom_su2_source_check.py        (about 10 minutes on 4 cores)

Needs the two builds (not committed):
    tools/su2_env.sh /home/user/su2                       -> conda SU2 8.5.0   (env SU2_ENV, default /home/user/su2/env_su2)
    tools/su2_build_source.sh /home/user/su2src vanilla   -> source build      (env SU2_SRC, default /home/user/su2src)
    tools/su2_build_source.sh /home/user/su2src patched   -> + tools/su2_patches/*.patch
    tools/su2_build_source.sh /home/user/su2src conda-replica, run inside conda-forge's gcc 14.3 environment (see the
                                                             script) -> the conda recipe rebuilt here (diagnostic)
    the same two with CPU_ARCH=haswell (-march=haswell in place of -march=native)  -> conda-replica-haswell, vanilla-haswell

Case: the NASA TMR 2-D zero-pressure-gradient flat plate exactly as tools/su2_tmr_run.py writes it (its config()),
S-A with f_t2 (TMR "SA"), grid 137x97 rebuilt from the committed coordinate lines data/tmr_flatplate/grid_137x97_*.txt
with tools/su2_plot3d_mesh.write_su2, serial (one process, no MPI), 1000 iterations from uniform free stream
(the committed 4-rank run sa_137 converged in 1000: rms[Rho] down 10.9 orders). Runs:
    A  conda  SA                       B  source vanilla SA        C  source patched SA
    D  source vanilla laminar (SOLVER= NAVIER_STOKES)              E  source patched RANS, KIND_TURB_MODEL= USER_ALGEBRAIC
    F  source rebuilt with the conda recipe's compiler (conda-forge gcc 14.3.0), flags and options (MPI, OpenBLAS), SA
    G  as F with -march=haswell        H  source vanilla (system gcc 13.3, serial) with -march=haswell, SA
Checks (frozen before the runs):
    1 bit-match  A vs B: every double of the binary restart (solution and primitives), every history row and C_f at every
                 wall node equal; otherwise the size of the largest difference is reported.
    2 defaults   B vs C: the patch leaves S-A untouched (all equal, bit for bit).
    1b cause     F vs A and F vs B: if F matches A bit for bit, the A-B difference is the compiler and flags; if not,
                 it is the build host (-march=native on conda-forge's build machine) or something else, said as such.
                 Added after the first runs showed F != A (the conda binary has no AVX-512 instructions, this host has
                 AVX-512): G vs A tests the target instruction set, H vs A the compiler with the target fixed.
    3 stub       D vs E: mu_t = 0 reproduces SU2's own laminar solver (flow fields, C_f at every wall node, rms[Rho]
                 history); PASS if equal, or if the largest relative C_f difference is below 1e-10.
Wall times per iteration are printed for the cost of the hook (labelled wall time; not compared by verify_logs).
"""
import concurrent.futures as cf
import csv
import math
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
SU2_ENV = os.environ.get("SU2_ENV", "/home/user/su2/env_su2")
SU2_SRC = os.environ.get("SU2_SRC", "/home/user/su2src")
WORK = os.path.join(ROOT, "runs", "su2_source_check")
X_STATIONS = [0.25, 0.5, su2_tmr_run.X_CF, 1.5, 1.9]

BINS = {"conda": os.path.join(SU2_ENV, "bin", "SU2_CFD"),
        "vanilla": os.path.join(SU2_SRC, "vanilla", "bin", "SU2_CFD"),
        "patched": os.path.join(SU2_SRC, "patched", "bin", "SU2_CFD"),
        "replica": os.path.join(SU2_SRC, "conda-replica", "bin", "SU2_CFD"),
        "replica-hsw": os.path.join(SU2_SRC, "conda-replica-haswell", "bin", "SU2_CFD"),
        "vanilla-hsw": os.path.join(SU2_SRC, "vanilla-haswell", "bin", "SU2_CFD")}
RUNS = {"A": ("conda", "sa"), "B": ("vanilla", "sa"), "C": ("patched", "sa"),
        "D": ("vanilla", "laminar"), "E": ("patched", "user_algebraic"), "F": ("replica", "sa"),
        "G": ("replica-hsw", "sa"), "H": ("vanilla-hsw", "sa")}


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
    return hist, dict(zip(names, data.T)), wall


def maxrel(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    den = np.maximum(np.maximum(abs(a), abs(b)), 1e-300)
    return float(np.max(np.where(a == b, 0.0, abs(a - b) / den)))


def compare(t1, t2, R, fields=None):
    h1, f1, w1 = R[t1]
    h2, f2, w2 = R[t2]
    names = [n for n in f1 if n in f2 and (fields is None or n in fields)]
    nbad = [n for n in names if not np.array_equal(f1[n], f2[n])]
    worst = max((maxrel(f1[n], f2[n]) for n in names), default=0.0)
    scaled = {n: float(np.max(abs(f1[n] - f2[n])) / max(np.max(abs(f1[n])), 1e-300)) for n in names}
    wname = max(scaled, key=scaled.get)
    sol = [n for n in ("Density", "Momentum_x", "Momentum_y", "Energy", "Nu_Tilde") if n in scaled]
    sname = max(sol, key=scaled.get)
    cols = [c for c in h1[0] if c in h2[0] and c.startswith("rms[") and c != "rms[nu]"]
    rows_eq = sum(all(r1[c] == r2[c] for c in cols) for r1, r2 in zip(h1, h2))
    dlog = max(abs(float(r1[c]) - float(r2[c])) for r1, r2 in zip(h1, h2) for c in cols)
    xs1, xs2 = [p[0] for p in w1], [p[0] for p in w2]
    if xs1 != xs2:
        raise RuntimeError("wall nodes differ")
    cf_eq = all(p[1] == q[1] for p, q in zip(w1, w2))
    cf_rel = maxrel([p[1] for p in w1], [q[1] for q in w2])
    print(f"  restart fields compared {len(names)}: bit-identical {len(names) - len(nbad)}, differing {len(nbad)}"
          + (f" ({', '.join(nbad[:6])}{' ...' if len(nbad) > 6 else ''})" if nbad else ""))
    print(f"  max pointwise relative difference over all restart fields and nodes: {worst:.3e}")
    print(f"  max difference scaled by the field's largest magnitude: {scaled[wname]:.3e} ({wname});"
          f" solution variables {scaled[sname]:.3e} ({sname})")
    print(f"  history rows (columns {', '.join(cols)}) equal as written: {rows_eq} of {min(len(h1), len(h2))};"
          f" max |d log10 rms|: {dlog:.3e}")
    print(f"  C_f at {len(w1)} wall nodes: all equal {'yes' if cf_eq else 'no'}; max relative difference {cf_rel:.3e}")
    return {"fields_equal": not nbad, "rows_equal": rows_eq == min(len(h1), len(h2)), "cf_equal": cf_eq,
            "cf_rel": cf_rel, "worst": worst, "scaled": scaled[sname], "wname": sname}


def main():
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    missing = [b for b, p in BINS.items() if not os.access(p, os.X_OK)]
    if missing:
        sys.exit(f"missing SU2 builds {missing}: see the docstring")
    os.makedirs(WORK, exist_ok=True)
    mesh = make_mesh()
    print(f"SU2 source-build check: TMR flat plate 137x97, serial, {ITER} iterations, CFL {CFL:g}")
    for b, p in BINS.items():
        info = os.path.join(os.path.dirname(os.path.dirname(p)), "build_info.txt")
        first = open(info).readline().strip() if os.path.exists(info) else "conda-forge su2 8.5.0 py311h97eaa5e_0"
        print(f"  build {b}: {first[:150]}")
    times = {}
    with cf.ThreadPoolExecutor(max_workers=int(os.environ.get("NPROC", "4"))) as ex:
        for tag, dt in ex.map(lambda t: run(t, mesh), RUNS):
            times[tag] = dt
    R = {t: load(t) for t in RUNS}
    print("\nruns (final iteration):")
    print(f"  {'run':3s} {'build':8s} {'model':15s} {'iters':>6s} {'rms[Rho]':>10s} {'orders':>7s} "
          f"{'Cf(0.970084)':>22s} {'CD':>22s}")
    for t, (b, k) in RUNS.items():
        h, _, w = R[t]
        rho = [float(r["rms[Rho]"]) for r in h]
        x97 = min(w, key=lambda p: abs(p[0] - su2_tmr_run.X_CF))
        print(f"  {t:3s} {b:8s} {k:15s} {len(h):6d} {rho[-1]:10.4f} {max(rho) - rho[-1]:7.3f} "
              f"{x97[1]:22.15e} {float(h[-1]['CD']):22.15e}")
    print("\nC_f at stations (nearest wall node):")
    for xs in X_STATIONS:
        row = []
        for t in RUNS:
            p = min(R[t][2], key=lambda p: abs(p[0] - xs))
            row.append(f"{t} {p[1]:.15e}")
        p = min(R["A"][2], key=lambda p: abs(p[0] - xs))
        print(f"  x = {p[0]:.6f}: " + "  ".join(row))
    print("\n1 bit-match, conda (A) vs source vanilla (B), S-A:")
    c1 = compare("A", "B", R)
    v1 = all((c1["fields_equal"], c1["rows_equal"], c1["cf_equal"]))
    print("  VERDICT 1: " + ("BIT-IDENTICAL" if v1 else f"NOT bit-identical; largest difference "
                              f"{c1['scaled']:.1e} of the field scale in the solution variables ({c1['wname']}), "
                              f"C_f {c1['cf_rel']:.1e} relative"))
    print("\n1b cause: conda recipe rebuilt here with conda-forge gcc 14.3 (F) vs conda package (A), S-A:")
    c1b = compare("F", "A", R)
    v1b = all((c1b["fields_equal"], c1b["rows_equal"], c1b["cf_equal"]))
    print("  F vs source vanilla with system gcc 13.3 (B):")
    c1c = compare("F", "B", R)
    v1c = all((c1c["fields_equal"], c1c["rows_equal"], c1c["cf_equal"]))
    print("  VERDICT 1b: F = A " + ("bit-identical" if v1b else f"NOT bit-identical ({c1b['scaled']:.1e})")
          + "; F = B " + ("bit-identical" if v1c else f"NOT bit-identical ({c1c['scaled']:.1e})"))
    print("\n1c target instruction set: recipe build with -march=haswell (G) vs conda package (A), S-A:")
    c1d = compare("G", "A", R)
    v1d = all((c1d["fields_equal"], c1d["rows_equal"], c1d["cf_equal"]))
    print("  system gcc 13.3 serial build with -march=haswell (H) vs conda package (A):")
    c1e = compare("H", "A", R)
    v1e = all((c1e["fields_equal"], c1e["rows_equal"], c1e["cf_equal"]))
    print("  VERDICT 1c: G = A " + ("BIT-IDENTICAL" if v1d else f"NOT bit-identical ({c1d['scaled']:.1e})")
          + "; H = A " + ("BIT-IDENTICAL" if v1e else f"NOT bit-identical ({c1e['scaled']:.1e})"))
    print("\n2 defaults untouched, source vanilla (B) vs source patched (C), S-A:")
    c2 = compare("B", "C", R)
    v2 = all((c2["fields_equal"], c2["rows_equal"], c2["cf_equal"]))
    print("  VERDICT 2: " + ("PASS (bit-identical)" if v2 else "FAIL"))
    print("\n3 stub, SU2 laminar (D) vs USER_ALGEBRAIC mu_t = 0 (E):")
    flow = ["Density", "Momentum_x", "Momentum_y", "Energy", "Pressure", "Temperature", "Mach",
            "Laminar_Viscosity", "Skin_Friction_Coefficient_x", "Skin_Friction_Coefficient_y", "Heat_Flux"]
    c3 = compare("D", "E", R, fields=flow)
    mut = R["E"][1].get("Eddy_Viscosity")
    print(f"  E: max |mu_t| over the nodes: {float(np.max(abs(mut))) if mut is not None else float('nan'):.3e}")
    x97 = min(R["D"][2], key=lambda p: abs(p[0] - su2_tmr_run.X_CF))
    print(f"  D: Cf sqrt(Re_x) at x = {x97[0]:.6f}: {x97[1] * math.sqrt(su2_tmr_run.RE * x97[0]):.4f}"
          " (Blasius 0.664; sanity only)")
    v3 = (c3["fields_equal"] and c3["cf_equal"]) or c3["cf_rel"] < 1e-10
    print("  VERDICT 3: " + ("PASS" if v3 else "FAIL") +
          (" (bit-identical)" if c3["fields_equal"] and c3["cf_equal"] else ""))
    print("\ncost (wall time per iteration, serial, runs sharing 4 cores):")
    for t, (b, k) in RUNS.items():
        print(f"  {t} {b} {k}: wall time {1e3 * times[t] / len(R[t][0]):.1f} ms per iteration")
    print("\nDONE")


if __name__ == "__main__":
    main()
