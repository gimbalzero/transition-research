"""Run one v8 wall row in SU2 (INC_RANS) and write its committed summary (reports/turbmom_ops/v8/plan.md).

    python tools/su2_wall_run.py --row ROW --model sa|kw06 --dim 2|3 --grid G1|G2 [--chunk 1000] [--maxiter 40000]
                                 [--cfl 50] [--su2 /opt/su2/patched-haswell] [--rundir DIR] [--out DIR]

ROW is a scorer row name: channel186 ... channel4179, pipe496 ... pipe12055, open_channel181 ... open_channel6010,
couette170 ... couette1975 (src/turbmom/scorecard.PAR), or CP1, CP2, CP3 (KKH).  The pipe is 3-D only (--dim 3).
Set-up (plan section 3), units rho = 1, h = 1:
  channel / open channel: Delta p = L (u_tau = 1 by the momentum balance), nu = 1/Re_tau; read U_b.
  pipe (1 degree wedge): Delta p = 2L; read U_b.
  Couette: no pressure drop, upper wall moving at U_w = 2 U_c+ of the in-house solver of the same model at the row's
           Re_tau (read from reports/turbmom_ops/v8/su2_wall/inhouse.csv), nu = 1/Re_tau; read tau_w.
  KKH: Delta p = a L, upper wall at U_w = 1, nu = 1/Re; read tau_w on both walls.
Models: sa = KIND_TURB_MODEL= SA, SA_OPTIONS= NONE (SA-noft2, as src/turbmom/sa.py); kw06 = KW2006, KW2006_KLIM= NO
(official Wilcox 2006 with stress limiter; patch 0002).  Initial state: uniform velocity (in-house U_b, or U_w / 2)
with a turbulent eddy-viscosity ratio 0.05 Re_tau (only an initial value: the flows are periodic, nothing flows in).
Numerics: FDS + MUSCL (no limiter), first-order upwind turbulence, weighted least squares, implicit Euler, CFL fixed.
The run is chunked: SU2 runs --chunk iterations from the last restart; the driver reads the result after each chunk
and stops when rms[P] has fallen 10 orders below its peak (S1), or the read-out changed by less than 1e-7 relative
over the chunk (S2), or at --maxiter (NOT CONVERGED).  Killing it loses at most one chunk; re-running resumes (safe
under tools/run_resumable.sh).  Writes <out>/<model>_<row>_<dim>d_<grid>.csv (summary), _track.csv (per chunk) and
_prof.csv (profile of the first x column; in 3-D also the z/x non-uniformity in the summary), then prints DONE.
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

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "reports/turbmom_ops/v8/su2_wall")
KKH = {"CP1": (1800, 4.34e-3, 148, 79.0), "CP2": (2640, 1.86e-3, 152, 49.0), "CP3": (3000, 1.33e-3, 154, 17.7)}
WEDGE = math.radians(1.0)


def parse_row(row):
    if row in KKH:
        return "kkh", float(KKH[row][2])
    for g in ("open_channel", "channel", "pipe", "couette"):
        if row.startswith(g):
            return g, float(row[len(g):])
    raise ValueError(row)


def inhouse(model, row):
    p = os.path.join(OUT, "inhouse.csv")
    for r in csv.DictReader(open(p)):
        if r["model"] == model and r["row"] == row and r["grid"] == "fine":
            return r
    raise KeyError(f"{model} {row} not in {p}: run tools/v8_inhouse_wall.py first")


def case(row, model):
    """geometry, nu, forcing and initial values for the row."""
    g, re = parse_row(row)
    c = dict(geom=g, re=re)
    if g == "kkh":
        Re, a, rf, _ = KKH[row]
        c.update(nu=1.0 / Re, dp_per_L=a, uw=1.0, u0=0.5, re_wall=rf, nut_ratio=0.05 * rf)
    elif g == "couette":
        uc = float(inhouse(model, row)["Uc"])
        c.update(nu=1.0 / re, dp_per_L=0.0, uw=2.0 * uc, u0=uc, re_wall=re, nut_ratio=0.05 * re)
    else:
        ub = float(inhouse(model, row)["Ub"])
        c.update(nu=1.0 / re, dp_per_L=(2.0 if g == "pipe" else 1.0), uw=None, u0=ub, re_wall=re, nut_ratio=0.05 * re)
    return c


def mesh_for(row, dim, grid, path):
    g, re = parse_row(row)
    if g == "pipe":
        M.WEDGE_DEG = math.degrees(WEDGE)
        return M.pipe(re, grid, path)
    kind = {"channel": "channel", "open_channel": "open", "couette": "couette", "kkh": "kkh"}[g]
    return M.slab(kind, re, grid, dim, path)


def config(c, model, dim, mesh, chunk, cfl, restart_in):
    L = M.L_SLAB
    turb = {"sa": f"KIND_TURB_MODEL= SA\nSA_OPTIONS= NONE\nFREESTREAM_NU_FACTOR= {c['nut_ratio']:.10g}",
            "kw06": ("KIND_TURB_MODEL= KW2006\nKW2006_KLIM= NO\nFREESTREAM_TURBULENCEINTENSITY= 0.05\n"
                     f"FREESTREAM_TURB2LAMVISCRATIO= {c['nut_ratio']:.10g}")}[model]
    g = c["geom"]
    per = f"inlet, outlet, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, {L!r}, 0.0, 0.0"
    walls = {"channel": "lower, 0.0, upper, 0.0", "open_channel": "lower, 0.0", "couette": "lower, 0.0, upper, 0.0",
             "kkh": "lower, 0.0, upper, 0.0", "pipe": "wall, 0.0"}[g]
    extra = []
    if g == "open_channel" and dim == 2:
        extra.append("MARKER_SYM= ( upper )")
    if g == "pipe":
        extra.append("MARKER_SYM= ( side0, side1 )")
    elif dim == 3:
        # spanwise sides: symmetry planes (plan section 3 fallback: SU2 8.5.0 diverges at the first iteration with a
        # second periodic pair next to the streamwise-periodic one; plan.md, Deviations)
        extra.append("MARKER_SYM= ( front, back" + (", upper )" if g == "open_channel" else " )"))
    if c["uw"] is not None:
        extra += ["SURFACE_MOVEMENT= MOVING_WALL", "MARKER_MOVING= ( upper )",
                  "SURFACE_MOTION_ORIGIN= ( 0.0, 0.0, 0.0 )", "SURFACE_ROTATION_RATE= ( 0.0, 0.0, 0.0 )",
                  f"SURFACE_TRANSLATION_RATE= ( {c['uw']!r}, 0.0, 0.0 )"]
    mon = "wall" if g == "pipe" else ("lower, upper" if g in ("channel", "couette", "kkh") else "lower")
    return f"""% written by tools/su2_wall_run.py (reports/turbmom_ops/v8/plan.md)
SOLVER= INC_RANS
{turb}
RESTART_SOL= {"YES" if restart_in else "NO"}
SOLUTION_FILENAME= {restart_in or "restart_none.dat"}
INC_DENSITY_MODEL= CONSTANT
INC_DENSITY_INIT= 1.0
INC_ENERGY_EQUATION= NO
INC_VELOCITY_INIT= ( {c['u0']!r}, 0.0, 0.0 )
INC_NONDIM= DIMENSIONAL
INC_DENSITY_REF= 1.0
INC_VELOCITY_REF= 1.0
VISCOSITY_MODEL= CONSTANT_VISCOSITY
MU_CONSTANT= {c['nu']!r}
KIND_STREAMWISE_PERIODIC= PRESSURE_DROP
STREAMWISE_PERIODIC_PRESSURE_DROP= {c['dp_per_L'] * L!r}
MARKER_PERIODIC= ( {per} )
MARKER_HEATFLUX= ( {walls} )
{chr(10).join(extra)}
MARKER_PLOTTING= ( {mon} )
MARKER_MONITORING= ( {mon} )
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
HISTORY_OUTPUT= ITER RMS_RES AERO_COEFF STREAMWISE_PERIODIC
"""


def read_csv(path):
    with open(path) as f:
        rows = list(csv.reader(f))
    head = [h.strip().strip('"') for h in rows[0]]
    return [dict(zip(head, (v.strip() for v in r))) for r in rows[1:] if r]


def read_restart(path):
    b = open(path, "rb").read()
    hdr = np.frombuffer(b[:20], dtype="<i4")
    nf, npt = int(hdr[1]), int(hdr[2])
    names = [b[20 + 33 * k:53 + 33 * k].split(b"\0")[0].decode() for k in range(nf)]
    off = 20 + 33 * nf
    return names, np.frombuffer(b[off:off + 8 * nf * npt], dtype="<f8").reshape(npt, nf)


def readout(c, dim, rundir):
    """U_b (or U_c), wall shears, profile, non-uniformity.  Bulk: trapezoid over the nodes of each x(,z) line."""
    names, d = read_restart(os.path.join(rundir, "restart.dat"))
    col = {n: d[:, k] for k, n in enumerate(names)}
    x, y = col["x"], col["y"]
    u = col["Velocity_x"]
    nut = col["Eddy_Viscosity"] if "Eddy_Viscosity" in col else np.zeros_like(u)
    g = c["geom"]
    surf = read_csv(os.path.join(rundir, "surface_flow.csv"))
    tw = {}
    for s in surf:
        yy = float(s["y"])
        if g == "pipe":
            key = "wall"
        else:
            key = "lower" if yy < 1.0 else "upper"
        # Skin_Friction_Coefficient_x = tau_x / (0.5 rho U_init^2): SU2 non-dimensionalises the coefficients by the
        # free-stream (= INC_VELOCITY_INIT) dynamic pressure, also with INC_NONDIM= DIMENSIONAL (checked on the
        # channel, where the momentum balance fixes tau_w = 1)
        tw.setdefault(key, []).append(0.5 * c["u0"] ** 2 * float(s["Skin_Friction_Coefficient_x"]))
    tw_all = {k: np.array(v) for k, v in tw.items()}
    tw = {k: float(np.mean(v)) for k, v in tw.items()}
    tw_spread = float(max(np.ptp(v) for v in tw_all.values()))
    out = dict(tau_lower=tw.get("lower", tw.get("wall")), tau_upper=tw.get("upper"))
    if g == "pipe":
        r = np.hypot(y, col["z"]); th = np.arctan2(col["z"], y)
        keys = np.round(x, 12)
        ubs = []
        for xv in np.unique(keys):
            m = (keys == xv) & (np.abs(th) < 1e-9)          # the theta = 0 plane
            o = np.argsort(r[m]); rr, uu = r[m][o], u[m][o]
            ubs.append(float(np.trapezoid(uu * rr, rr) * 2.0 / rr[-1] ** 2))
        prof_m = (keys == np.unique(keys)[0]) & (np.abs(th) < 1e-9)
        yw = 1.0 - r
        nonu = float(np.max(np.abs(u - np.interp(r, np.sort(r[prof_m]), u[prof_m][np.argsort(r[prof_m])]))))
    else:
        zc = col.get("z", np.zeros_like(x))
        keys = [tuple(k) for k in np.round(np.c_[x, zc], 12)]
        lines = {}
        for i, k in enumerate(keys):
            lines.setdefault(k, []).append(i)
        ubs = []
        for k, idx in lines.items():
            idx = np.array(idx); o = np.argsort(y[idx]); yy, uu = y[idx][o], u[idx][o]
            ubs.append(float(np.trapezoid(uu, yy) / (yy[-1] - yy[0])))
        first = np.array(lines[sorted(lines)[0]])
        o0 = np.argsort(y[first]); y0, u0 = y[first][o0], u[first][o0]
        nonu = float(max(np.max(np.abs(u[np.array(idx)][np.argsort(y[np.array(idx)])] - u0)) for idx in lines.values()))
        prof_m = np.zeros_like(u, dtype=bool); prof_m[first] = True
        yw = y
    ub = float(np.mean(ubs))
    pm = np.where(prof_m)[0]
    pm = pm[np.argsort(yw[pm])]
    prof = np.c_[yw[pm], u[pm], nut[pm]]
    # centre velocity relative to the lower wall (Couette: half the wall speed by symmetry; read at y = 1)
    uc = float(np.interp(1.0, prof[:, 0], prof[:, 1])) if g != "pipe" else float(prof[-1, 1])
    out.update(ub=ub, ub_spread=float(np.ptp(ubs)), uc=uc, nonuniform=nonu, tw_spread=tw_spread, prof=prof)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--row", required=True)
    ap.add_argument("--model", required=True, choices=["sa", "kw06"])
    ap.add_argument("--dim", type=int, choices=[2, 3], required=True)
    ap.add_argument("--grid", choices=["G1", "G2"], required=True)
    ap.add_argument("--chunk", type=int, default=1000)
    ap.add_argument("--maxiter", type=int, default=40000)
    ap.add_argument("--cfl", type=float, default=50.0)
    ap.add_argument("--su2", default="/opt/su2/patched-haswell")
    ap.add_argument("--rundir", default=None)
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args()
    g, _ = parse_row(a.row)
    if g == "pipe" and a.dim != 3:
        sys.exit("the pipe is 3-D only (plan section 3)")
    tag = f"{a.model}_{a.row}_{a.dim}d_{a.grid}"
    rundir = os.path.abspath(a.rundir or os.path.join(ROOT, "runs/v8_su2_wall", tag))
    os.makedirs(rundir, exist_ok=True)
    c = case(a.row, a.model)
    mesh = os.path.join(rundir, "mesh.su2")
    minfo = mesh_for(a.row, a.dim, a.grid, mesh)
    statef = os.path.join(rundir, "state.json")
    st = json.load(open(statef)) if os.path.exists(statef) else {
        "iter": 0, "wall": 0.0, "track": [], "p0": None, "converged": None, "chunk": a.chunk, "cfl": a.cfl}
    if st["chunk"] != a.chunk or st["cfl"] != a.cfl:
        sys.exit(f"state.json was made with chunk {st['chunk']} cfl {st['cfl']}; refusing to mix")
    if st["iter"]:
        print(f"resumed from {rundir}/restart_{st['iter']}.dat at iteration {st['iter']}", flush=True)
    su2 = os.path.join(a.su2, "bin", "SU2_CFD")
    key = "ub" if g in ("channel", "open_channel", "pipe") else "tau_lower"
    while st["converged"] is None:
        rin = f"restart_{st['iter']}.dat" if st["iter"] else None
        open(os.path.join(rundir, "run.cfg"), "w").write(config(c, a.model, a.dim, mesh, a.chunk, a.cfl, rin))
        for f in ("history.csv", "surface_flow.csv", "restart.dat"):
            if os.path.exists(os.path.join(rundir, f)):
                os.remove(os.path.join(rundir, f))
        t0 = time.time()
        with open(os.path.join(rundir, f"su2_{st['iter']:06d}.log"), "w") as lg:
            r = subprocess.run([su2, "run.cfg"], cwd=rundir, stdout=lg, stderr=subprocess.STDOUT,
                               env=dict(os.environ, OMP_NUM_THREADS="1"))
        dt = time.time() - t0
        if r.returncode != 0:
            sys.exit(f"SU2 failed (exit {r.returncode}); see {rundir}/su2_{st['iter']:06d}.log")
        hist = read_csv(os.path.join(rundir, "history.csv"))
        rp = [float(h["rms[P]"]) for h in hist]
        if not all(math.isfinite(v) for v in rp):
            sys.exit("non-finite residual")
        ro = readout(c, a.dim, rundir)
        it = st["iter"] + len(hist)
        st["p0"] = max(rp + ([st["p0"]] if st["p0"] is not None else []))
        row = {"iter": it, "rms_p": rp[-1], "ub": ro["ub"], "uc": ro["uc"], "tau_lower": ro["tau_lower"],
               "tau_upper": ro["tau_upper"], "wall_s": dt}
        prev = st["track"][-1][key] if st["track"] else None
        st["track"].append(row)
        shutil.copyfile(os.path.join(rundir, "restart.dat"), os.path.join(rundir, f"restart_{it}.dat"))
        old = st["iter"]
        st["iter"], st["wall"] = it, st["wall"] + dt
        if rp[-1] <= st["p0"] - 10.0:
            st["converged"] = "S1: rms[P] down 10 orders"
        elif prev is not None and len(hist) == a.chunk and abs(ro[key] - prev) < 1e-7 * abs(ro[key]):
            st["converged"] = f"S2: {key} relative change < 1e-7 over the last {a.chunk} iterations"
        elif it >= a.maxiter:
            st["converged"] = f"NOT CONVERGED: maxiter {a.maxiter} reached"
        json.dump(st, open(statef + ".tmp", "w"), indent=1)
        os.replace(statef + ".tmp", statef)
        if old and os.path.exists(os.path.join(rundir, f"restart_{old}.dat")):
            os.remove(os.path.join(rundir, f"restart_{old}.dat"))
        print(f"iter {it} rms[P] {rp[-1]:.3f} ub {ro['ub']:.10g} tau {ro['tau_lower']:.10g} {ro['tau_upper']} "
              f"({dt:.0f} s)", flush=True)
    os.makedirs(a.out, exist_ok=True)
    ro = readout(c, a.dim, rundir)
    base = os.path.join(a.out, tag)
    with open(base + ".csv", "w", newline="") as f:
        w = csv.writer(f)
        cols = ["model", "row", "dim", "grid", "cells", "ny", "y1", "nu", "dp_per_L", "u_wall", "iterations", "stop",
                "rms_p_peak", "rms_p_final", "ub", "uc", "tau_lower", "tau_upper", "ub_spread", "tw_spread",
                "nonuniform", "wall_s"]
        w.writerow(cols)
        w.writerow([a.model, a.row, a.dim, a.grid, minfo["cells"], minfo["ny"], repr(minfo["y1"]), repr(c["nu"]),
                    repr(c["dp_per_L"]), repr(c["uw"]) if c["uw"] is not None else "", st["iter"], st["converged"],
                    repr(st["p0"]), repr(st["track"][-1]["rms_p"]), repr(ro["ub"]), repr(ro["uc"]),
                    repr(ro["tau_lower"]), repr(ro["tau_upper"]) if ro["tau_upper"] is not None else "",
                    repr(ro["ub_spread"]), repr(ro["tw_spread"]), repr(ro["nonuniform"]), round(st["wall"], 1)])
    with open(base + "_track.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(st["track"][0]))
        w.writeheader()
        for t in st["track"]:
            w.writerow({k: (repr(v) if isinstance(v, float) else v) for k, v in t.items()})
    with open(base + "_prof.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["y_from_wall", "u", "nu_t"])
        for p in ro["prof"]:
            w.writerow([repr(float(v)) for v in p])
    print(f"DONE {tag}: {st['converged']}; ub {ro['ub']:.10g} uc {ro['uc']:.10g} tau {ro['tau_lower']!r} "
          f"{ro['tau_upper']!r}")


if __name__ == "__main__":
    main()
