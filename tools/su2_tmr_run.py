"""Run SU2 on the NASA TMR 2-D zero-pressure-gradient flat plate (VERIF/2DZP) and write a committed summary.

    python tools/su2_tmr_run.py --model sa|sa-noft2|sst|kw06 --grid 35|69|137|273|545 [--np 4] [--chunk 1000]
                                [--maxiter 60000] [--cfl 400] [--su2 DIR] [--rundir DIR] [--out DIR]

Case (TMR flatplate.html, BC sketch and SA/SST pages): M = 0.2, Re = 5e6 per unit length, T = 540 R = 300 K,
compressible RANS, adiabatic no-slip plate 0 <= x <= 2, symmetry -1/3 <= x < 0, inflow Pt/Pref = 1.02828 and
Tt/Tref = 1.008 (isentropic at M 0.2), outflow p/pref = 1, Riemann farfield on top. Reference length 1 (Re),
reference area (2D: length) 2 for C_D.
Models:
  sa        SU2 KIND_TURB_MODEL= SA, SA_OPTIONS= WITHFT2: the standard SA of TMR (spalart.html#sa, with f_t2,
            c_t3 = 1.2, c_t4 = 0.5), the version CFL3D and FUN3D ran for the TMR SA references.
            Freestream nu~/nu = 3 (TMR flatplate_sa.html).
  sa-noft2  SU2 default SA (SA_OPTIONS= NONE) = TMR SA-noft2. TMR: "SA-noft2 yields essentially identical results
            for this case as SA".
  sst       SU2 KIND_TURB_MODEL= SST, SST_OPTIONS= V1994m, VORTICITY: the 1994 Menter SST (production limiter
            20 beta* rho omega k, CD_kw floor 1e-20, mu_t = rho a1 k / max(a1 omega, Omega F2)) with vorticity
            production P = mu_t Omega^2 and the 2/3 rho k term dropped = TMR SST-Vm (flatplate_sst.html).
            Freestream: k = 9e-9 a^2 and omega = 1e-6 rho a^2 / mu (TMR), i.e. Tu = sqrt(k/1.5)/U = 0.0387298 %
            and mu_t/mu = 0.009.
  kw06      KIND_TURB_MODEL= KW2006, KW2006_KLIM= YES: Wilcox (2006) k-omega with stress limiter and cross diffusion,
            in the m form (P = mu_t S^2, 2/3 rho k dropped) with the k-production limiter = TMR Wilcox2006-klim-m
            (flatplate_w06.html). Needs a build with tools/su2_patches/0002-wilcox2006-komega.patch. Freestream as sst.
Numerics (as TMR's codes where SU2 has the option): Roe, MUSCL (2nd order) for the mean flow without limiter, first
order upwind for the turbulence model, implicit Euler, weighted least-squares gradients.

The run is chunked: SU2 runs --chunk iterations from the last good restart, the driver reads C_f(0.970084) and C_D,
keeps restart_<iter>.dat, and stops when (V2a) rms[Rho] has fallen 10 orders below its peak value (the
first iteration starts from uniform flow, whose residual is small; the peak comes a few iterations later) or
(V2b) C_f(0.97) changed by less than 1e-7 relative over the last chunk (chunk = 1000 iterations), or at --maxiter.
Killing it at any point loses at most one chunk; re-running the same command resumes (safe under
tools/run_resumable.sh). On finishing it writes --out/<model>_<grid>.csv (one summary row), <model>_<grid>_track.csv
(per chunk) and <model>_<grid>_cf.csv (C_f(x) on the plate), and prints DONE.
"""
import argparse
import csv
import glob
import json
import math
import os
import shutil
import subprocess
import sys
import time

GRIDS = {
    35: "flatplate_clust2_4levelsdown_35x25", 69: "flatplate_clust2_3levelsdown_69x49",
    137: "flatplate_clust2_2levelsdown_137x97", 273: "flatplate_clust2_1leveldown_273x193",
    545: "flatplate_clust2",
}
DIMS = {35: (35, 25), 69: (69, 49), 137: (137, 97), 273: (273, 193), 545: (545, 385)}
X_CF = 0.970084071

# Free stream (SU2 defaults for air: gamma 1.4, R 287.058, Sutherland mu_ref 1.716e-5 at 273.15 K, S 110.4 K)
GAMMA, RGAS = 1.4, 287.058
T_INF = 300.0          # 540 R
MACH, RE, LREF = 0.2, 5.0e6, 1.0


def freestream():
    mu = 1.716e-5 * (T_INF / 273.15) ** 1.5 * (273.15 + 110.4) / (T_INF + 110.4)
    a = math.sqrt(GAMMA * RGAS * T_INF)
    u = MACH * a
    rho = RE * mu / (u * LREF)
    p = rho * RGAS * T_INF
    fac = 1.0 + 0.5 * (GAMMA - 1.0) * MACH ** 2      # 1.008
    return dict(mu=mu, a=a, u=u, rho=rho, p=p, pt=p * fac ** (GAMMA / (GAMMA - 1.0)), tt=T_INF * fac)


def config(model, mesh, chunk, cfl, restart_in):
    fs = freestream()
    turb = {
        "sa": "KIND_TURB_MODEL= SA\nSA_OPTIONS= WITHFT2\nFREESTREAM_NU_FACTOR= 3.0",
        "sa-noft2": "KIND_TURB_MODEL= SA\nSA_OPTIONS= NONE\nFREESTREAM_NU_FACTOR= 3.0",
        "sst": ("KIND_TURB_MODEL= SST\nSST_OPTIONS= V1994m, VORTICITY\n"
                f"FREESTREAM_TURBULENCEINTENSITY= {math.sqrt(9e-9 / 1.5) / MACH:.10g}\n"
                "FREESTREAM_TURB2LAMVISCRATIO= 0.009"),
        "kw06": ("KIND_TURB_MODEL= KW2006\nKW2006_KLIM= YES\n"
                 f"FREESTREAM_TURBULENCEINTENSITY= {math.sqrt(9e-9 / 1.5) / MACH:.10g}\n"
                 "FREESTREAM_TURB2LAMVISCRATIO= 0.009"),
    }[model]
    return f"""% written by tools/su2_tmr_run.py: TMR VERIF/2DZP, model {model}
SOLVER= RANS
{turb}
MATH_PROBLEM= DIRECT
RESTART_SOL= {"YES" if restart_in else "NO"}
MACH_NUMBER= {MACH}
AOA= 0.0
SIDESLIP_ANGLE= 0.0
INIT_OPTION= REYNOLDS
FREESTREAM_OPTION= TEMPERATURE_FS
FREESTREAM_TEMPERATURE= {T_INF}
REYNOLDS_NUMBER= {RE}
REYNOLDS_LENGTH= {LREF}
GAMMA_VALUE= {GAMMA}
GAS_CONSTANT= {RGAS}
VISCOSITY_MODEL= SUTHERLAND
MU_REF= 1.716E-5
MU_T_REF= 273.15
SUTHERLAND_CONSTANT= 110.4
PRANDTL_LAM= 0.72
PRANDTL_TURB= 0.90
REF_ORIGIN_MOMENT_X= 0.25
REF_ORIGIN_MOMENT_Y= 0.00
REF_ORIGIN_MOMENT_Z= 0.00
REF_LENGTH= 1.0
REF_AREA= 2.0
MARKER_HEATFLUX= ( wall, 0.0 )
MARKER_FAR= ( farfield )
MARKER_INLET= ( inlet, {fs['tt']:.10g}, {fs['pt']:.10g}, 1.0, 0.0, 0.0 )
INLET_TYPE= TOTAL_CONDITIONS
MARKER_OUTLET= ( outlet, {fs['p']:.10g} )
MARKER_SYM= ( symmetry )
MARKER_PLOTTING= ( wall )
MARKER_MONITORING= ( wall )
NUM_METHOD_GRAD= WEIGHTED_LEAST_SQUARES
CFL_NUMBER= {cfl}
CFL_ADAPT= NO
ITER= {chunk}
LINEAR_SOLVER= FGMRES
LINEAR_SOLVER_PREC= ILU
LINEAR_SOLVER_ILU_FILL_IN= 0
LINEAR_SOLVER_ERROR= 1E-15
LINEAR_SOLVER_ITER= 25
CONV_NUM_METHOD_FLOW= ROE
MUSCL_FLOW= YES
SLOPE_LIMITER_FLOW= NONE
TIME_DISCRE_FLOW= EULER_IMPLICIT
CONV_NUM_METHOD_TURB= SCALAR_UPWIND
MUSCL_TURB= NO
TIME_DISCRE_TURB= EULER_IMPLICIT
CONV_FIELD= RMS_DENSITY
CONV_RESIDUAL_MINVAL= -16
MESH_FILENAME= {mesh}
MESH_FORMAT= SU2
SOLUTION_FILENAME= {restart_in or "restart_none.dat"}
RESTART_FILENAME= restart.dat
TABULAR_FORMAT= CSV
CONV_FILENAME= history
SURFACE_FILENAME= surface_flow
OUTPUT_FILES= RESTART, SURFACE_CSV
VOLUME_OUTPUT= COORDINATES, SOLUTION, PRIMITIVE
WRT_RESTART_COMPACT= NO
OUTPUT_WRT_FREQ= {chunk}
OUTPUT_PRECISION= 15
SCREEN_OUTPUT= INNER_ITER WALL_TIME RMS_DENSITY RMS_MOMENTUM-X DRAG
SCREEN_WRT_FREQ_INNER= 100
HISTORY_OUTPUT= ITER RMS_RES AERO_COEFF
"""


def read_restart(path):
    """SU2 binary restart: int32 magic 535532, nFields, nPoints, 2 more ints; nFields names of 33 bytes; doubles."""
    import numpy as np
    b = open(path, "rb").read()
    hdr = np.frombuffer(b[:20], dtype="<i4")
    nf, npt = int(hdr[1]), int(hdr[2])
    names = [b[20 + 33 * k:53 + 33 * k].split(b"\0")[0].decode() for k in range(nf)]
    off = 20 + 33 * nf
    data = np.frombuffer(b[off:off + 8 * nf * npt], dtype="<f8").reshape(npt, nf)
    return hdr, names, data


def write_init_from_coarse(coarse_restart, fine_mesh_grid, model, out):
    """Grid sequencing on the nested TMR family: fine node (I, J) of the 545 grid is coarse node (I/2, J/2) of the 273
    grid when both are even; other nodes are interpolated bilinearly in physical x and y (log-linear for omega).
    Writes a compact SU2 binary restart (coordinates + solution fields only)."""
    import numpy as np
    hdr, names, d = read_restart(coarse_restart)
    nsol = {"sa": 5, "sa-noft2": 5, "sst": 6, "kw06": 6}[model]          # rho, rhou, rhov, rhoE + nu~ | k, omega
    keep = names[:2 + nsol]
    ni_f, nj_f = fine_mesh_grid
    ni_c, nj_c = (ni_f + 1) // 2, (nj_f + 1) // 2
    if d.shape[0] != ni_c * nj_c:
        raise ValueError("coarse restart is not the nested coarse grid")
    c = d[:, :2 + nsol].reshape(nj_c, ni_c, 2 + nsol).copy()
    if model in ("sst", "kw06"):
        c[..., -1] = np.log(c[..., -1])
    xc, yc = c[0, :, 0], c[:, 0, 1]
    xf = np.loadtxt(os.path.join(os.path.dirname(__file__), "..", "data/tmr_flatplate/grid_545x385_x.txt"))
    yf = np.loadtxt(os.path.join(os.path.dirname(__file__), "..", "data/tmr_flatplate/grid_545x385_y.txt"))
    if (ni_f, nj_f) != (len(xf), len(yf)) or abs(xf[::2] - xc).max() > 1e-9 or abs(yf[::2] - yc).max() > 1e-12:
        raise ValueError("grids are not nested")
    def weights(fine, coarse):
        k = np.clip(np.searchsorted(coarse, fine, side="right") - 1, 0, len(coarse) - 2)
        return k, (fine - coarse[k]) / (coarse[k + 1] - coarse[k])
    ki, wi = weights(xf, xc)
    kj, wj = weights(yf, yc)
    a = c[kj][:, ki] * (1 - wj)[:, None, None] * (1 - wi)[None, :, None] \
        + c[kj][:, ki + 1] * (1 - wj)[:, None, None] * wi[None, :, None] \
        + c[kj + 1][:, ki] * wj[:, None, None] * (1 - wi)[None, :, None] \
        + c[kj + 1][:, ki + 1] * wj[:, None, None] * wi[None, :, None]
    a[..., 0], a[..., 1] = xf[None, :], yf[:, None]
    if model in ("sst", "kw06"):
        a[..., -1] = np.exp(a[..., -1])
    a = a.reshape(ni_f * nj_f, 2 + nsol)
    h = hdr.copy()
    h[1], h[2] = 2 + nsol, ni_f * nj_f
    with open(out, "wb") as f:
        f.write(h.astype("<i4").tobytes())
        for n in keep:
            f.write(n.encode().ljust(33, b"\0"))
        f.write(np.ascontiguousarray(a, dtype="<f8").tobytes())


def read_csv(path):
    with open(path) as f:
        rows = list(csv.reader(f))
    head = [h.strip().strip('"') for h in rows[0]]
    return [dict(zip(head, (v.strip() for v in r))) for r in rows[1:] if r]


def wall_cf(path):
    rows = read_csv(path)
    pts = sorted((float(r["x"]), float(r["Skin_Friction_Coefficient_x"]), float(r["Y_Plus"])) for r in rows)
    return [p for p in pts if p[0] >= -1e-12]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True, choices=["sa", "sa-noft2", "sst", "kw06"])
    ap.add_argument("--grid", required=True, type=int, choices=sorted(GRIDS))
    ap.add_argument("--np", type=int, default=4)
    ap.add_argument("--chunk", type=int, default=1000)
    ap.add_argument("--maxiter", type=int, default=60000)
    ap.add_argument("--cfl", type=float, default=None)
    ap.add_argument("--su2", default=os.environ.get("SU2_ENV", "/home/user/su2/env_su2"))
    ap.add_argument("--rundir", default=None)
    ap.add_argument("--init-from", default=None,
                    help="run directory of the converged next-coarser nested grid: start from its interpolated solution")
    ap.add_argument("--meshdir", default="runs/su2_tmr/meshes")
    ap.add_argument("--out", default="reports/turbmom_ops/solver_audit/su2_tmr_runs")
    a = ap.parse_args()
    tag = f"{a.model}_{a.grid}"
    cfl = a.cfl if a.cfl is not None else (2000.0 if a.model.startswith("sa") else 1000.0)
    rundir = os.path.abspath(a.rundir or f"runs/su2_tmr/{tag}")
    os.makedirs(rundir, exist_ok=True)
    mesh = os.path.abspath(os.path.join(a.meshdir, GRIDS[a.grid] + ".su2"))
    if not os.path.exists(mesh):
        sys.exit(f"missing mesh {mesh}: run tools/su2_plot3d_mesh.py on the TMR grid first")
    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    statef = os.path.join(rundir, "state.json")
    st = json.load(open(statef)) if os.path.exists(statef) else {
        "iter": 0, "wall": 0.0, "track": [], "rho0": None, "converged": None, "chunk": a.chunk, "cfl": cfl,
        "np": a.np, "init_from": None}
    if st["chunk"] != a.chunk or st["cfl"] != cfl:
        sys.exit(f"state.json was made with chunk {st['chunk']} cfl {st['cfl']}; refusing to mix")
    if st["iter"]:
        print(f"resumed from {rundir}/restart_{st['iter']}.dat at iteration {st['iter']}", flush=True)
    su2 = os.path.join(a.su2, "bin", "SU2_CFD")
    mpirun = os.path.join(a.su2, "bin", "mpirun")
    env = dict(os.environ, OMP_NUM_THREADS="1")
    while st["converged"] is None:
        rin = f"restart_{st['iter']}.dat" if st["iter"] else None
        if rin is None and a.init_from:
            cst = json.load(open(os.path.join(a.init_from, "state.json")))
            if not (cst["converged"] or "").startswith("V2") or a.grid != 545:
                sys.exit("--init-from needs a converged 273x193 run and --grid 545")
            write_init_from_coarse(os.path.join(a.init_from, f"restart_{cst['iter']}.dat"), DIMS[a.grid], a.model,
                                   os.path.join(rundir, "init.dat"))
            rin, st["init_from"] = "init.dat", f"{os.path.basename(os.path.abspath(a.init_from))} at iteration {cst['iter']}"
            st["rho0"] = cst["rho0"]   # V2a measured against the peak of the uniform-start coarse run
        cfg = os.path.join(rundir, "run.cfg")
        open(cfg, "w").write(config(a.model, mesh, a.chunk, cfl, rin))
        for f in ("history.csv", "surface_flow.csv", "restart.dat"):
            if os.path.exists(os.path.join(rundir, f)):
                os.remove(os.path.join(rundir, f))
        cmd = ([mpirun, "--allow-run-as-root", "--oversubscribe", "-n", str(a.np), su2, "run.cfg"] if a.np > 1
               else [su2, "run.cfg"])
        t0 = time.time()
        with open(os.path.join(rundir, f"su2_{st['iter']:06d}.log"), "w") as lg:
            r = subprocess.run(cmd, cwd=rundir, stdout=lg, stderr=subprocess.STDOUT, env=env)
        dt = time.time() - t0
        if r.returncode != 0:
            sys.exit(f"SU2 failed (exit {r.returncode}); see {rundir}/su2_{st['iter']:06d}.log")
        hist = read_csv(os.path.join(rundir, "history.csv"))
        rho = [float(h["rms[Rho]"]) for h in hist]
        if not all(math.isfinite(v) for v in rho):
            sys.exit("non-finite residual")
        cf = wall_cf(os.path.join(rundir, "surface_flow.csv"))
        x97 = min(cf, key=lambda p: abs(p[0] - X_CF))
        if abs(x97[0] - X_CF) > 1e-6:
            sys.exit(f"no wall node at x = {X_CF} (nearest {x97[0]})")
        it = st["iter"] + len(hist)
        st["rho0"] = max(rho + ([st["rho0"]] if st["rho0"] is not None else []))   # peak rms[Rho] so far
        row = {"iter": it, "rms_rho": rho[-1], "cf097": x97[1], "cd": float(hist[-1]["CD"]), "wall_s": dt}
        prev = st["track"][-1]["cf097"] if st["track"] else None
        st["track"].append(row)
        shutil.copyfile(os.path.join(rundir, "restart.dat"), os.path.join(rundir, f"restart_{it}.dat"))
        shutil.copyfile(os.path.join(rundir, "surface_flow.csv"), os.path.join(rundir, "surface_last.csv"))
        old = st["iter"]
        st["iter"], st["wall"] = it, st["wall"] + dt
        if rho[-1] <= st["rho0"] - 10.0:
            st["converged"] = "V2a: rms[Rho] down 10 orders"
        elif prev is not None and len(hist) == a.chunk and abs(x97[1] - prev) < 1e-7 * abs(x97[1]):
            st["converged"] = f"V2b: Cf(0.97) relative change < 1e-7 over the last {a.chunk} iterations"
        elif len(hist) < a.chunk:
            st["converged"] = f"SU2 stopped early at CONV_RESIDUAL_MINVAL (rms[Rho] {rho[-1]:.3f})"
        elif it >= a.maxiter:
            st["converged"] = f"NOT CONVERGED: maxiter {a.maxiter} reached"
        tmp = statef + ".tmp"
        json.dump(st, open(tmp, "w"), indent=1)
        os.replace(tmp, statef)
        if old and os.path.exists(os.path.join(rundir, f"restart_{old}.dat")):
            for f in glob.glob(os.path.join(rundir, "restart_*.dat")):
                if f.endswith((f"_{old}.dat", f"_{it}.dat")):
                    continue
                os.remove(f)
        print(f"{tag} iter {it} rms[Rho] {rho[-1]:.4f} (peak {st['rho0']:.4f}) Cf(0.97) {x97[1]:.12e} "
              f"CD {row['cd']:.12e} chunk {dt:.1f} s", flush=True)
    # summary
    last = st["track"][-1]
    ni, nj = DIMS[a.grid]
    with open(os.path.join(out, f"{tag}.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["grid", "ni", "nj", "cells", "model", "iterations", "rms_rho_peak", "rms_rho_final",
                    "orders_dropped", "cf_097", "cd", "wall_time_s", "mpi_ranks", "cfl", "converged", "init"])
        w.writerow([a.grid, ni, nj, (ni - 1) * (nj - 1), a.model, last["iter"], f"{st['rho0']:.6f}",
                    f"{last['rms_rho']:.6f}", f"{st['rho0'] - last['rms_rho']:.3f}", f"{last['cf097']:.12e}",
                    f"{last['cd']:.12e}", f"{st['wall']:.1f}", a.np, cfl, st["converged"], st.get("init_from") or "uniform freestream"])
    with open(os.path.join(out, f"{tag}_track.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["iter", "rms_rho", "cf_097", "cd", "chunk_wall_s"])
        for r in st["track"]:
            w.writerow([r["iter"], f"{r['rms_rho']:.6f}", f"{r['cf097']:.12e}", f"{r['cd']:.12e}",
                        f"{r['wall_s']:.1f}"])
    with open(os.path.join(out, f"{tag}_cf.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["x", "cf", "y_plus"])
        for x, c, yp in wall_cf(os.path.join(rundir, "surface_last.csv")):
            w.writerow([f"{x:.10g}", f"{c:.10e}", f"{yp:.6g}"])
    print(f"DONE {tag}: {st['converged']}; iterations {last['iter']}, wall {st['wall']:.0f} s", flush=True)


if __name__ == "__main__":
    main()
