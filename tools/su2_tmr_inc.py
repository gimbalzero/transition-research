"""Incompressible SU2 (INC_RANS) on the TMR 2-D ZPG flat plate, against the compressible (M 0.2) runs: a smoke check
that KIND_TURB_MODEL= KW2006 runs on the incompressible path the benchmark rows will use (su2_source_build.md).

    python tools/su2_tmr_inc.py --model kw06|sst --grid 69 [--iters 3000] [--cfl 200]
        [--su2 /opt/su2b/patched-haswell] [--rundir runs/su2_tmr_inc] [--out reports/turbmom_ops/solver_audit/su2_kw06]

Case: the mesh of tools/su2_tmr_run.py; constant density and viscosity equal to the compressible free stream
(tools/su2_tmr_run.freestream(): Re 5e6 per unit length), no energy equation, INC_NONDIM= INITIAL_VALUES (so C_f and
C_D are based on the free stream), velocity inlet, pressure outlet (p = 0), far field on top, symmetry ahead of the
plate. Turbulence free stream and model options as tools/su2_tmr_run.config() (kw06: KW2006_KLIM= YES; sst: V1994m,
VORTICITY). Numerics: FDS with MUSCL for the mean flow, first-order upwind for the turbulence, weighted least squares.
Writes <out>/<model>_<grid>_inc.csv: iterations, rms[P] peak and final, C_f(0.970084), C_D.
"""
import argparse
import csv
import math
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import su2_tmr_run as T  # noqa: E402


def config(model, mesh, iters, cfl):
    fs = T.freestream()
    turb = {
        "kw06": "KIND_TURB_MODEL= KW2006\nKW2006_KLIM= YES",
        "sst": "KIND_TURB_MODEL= SST\nSST_OPTIONS= V1994m, VORTICITY",
    }[model]
    return f"""% written by tools/su2_tmr_inc.py: TMR VERIF/2DZP, incompressible, model {model}
SOLVER= INC_RANS
{turb}
FREESTREAM_TURBULENCEINTENSITY= {math.sqrt(9e-9 / 1.5) / T.MACH:.10g}
FREESTREAM_TURB2LAMVISCRATIO= 0.009
RESTART_SOL= NO
INC_DENSITY_MODEL= CONSTANT
INC_DENSITY_INIT= {fs['rho']:.12g}
INC_ENERGY_EQUATION= NO
INC_TEMPERATURE_INIT= {T.T_INF}
INC_VELOCITY_INIT= ( {fs['u']:.12g}, 0.0, 0.0 )
INC_NONDIM= INITIAL_VALUES
VISCOSITY_MODEL= CONSTANT_VISCOSITY
MU_CONSTANT= {fs['mu']:.12g}
REF_LENGTH= 1.0
REF_AREA= 2.0
MARKER_HEATFLUX= ( wall, 0.0 )
MARKER_SYM= ( symmetry )
MARKER_FAR= ( farfield )
INC_INLET_TYPE= VELOCITY_INLET
MARKER_INLET= ( inlet, {T.T_INF}, {fs['u']:.12g}, 1.0, 0.0, 0.0 )
INC_OUTLET_TYPE= PRESSURE_OUTLET
MARKER_OUTLET= ( outlet, 0.0 )
MARKER_PLOTTING= ( wall )
MARKER_MONITORING= ( wall )
NUM_METHOD_GRAD= WEIGHTED_LEAST_SQUARES
CFL_NUMBER= {cfl}
CFL_ADAPT= NO
ITER= {iters}
LINEAR_SOLVER= FGMRES
LINEAR_SOLVER_PREC= ILU
LINEAR_SOLVER_ERROR= 1E-15
LINEAR_SOLVER_ITER= 25
CONV_NUM_METHOD_FLOW= FDS
MUSCL_FLOW= YES
SLOPE_LIMITER_FLOW= NONE
TIME_DISCRE_FLOW= EULER_IMPLICIT
CONV_NUM_METHOD_TURB= SCALAR_UPWIND
MUSCL_TURB= NO
TIME_DISCRE_TURB= EULER_IMPLICIT
CONV_FIELD= RMS_PRESSURE
CONV_RESIDUAL_MINVAL= -16
MESH_FILENAME= {mesh}
MESH_FORMAT= SU2
RESTART_FILENAME= restart.dat
TABULAR_FORMAT= CSV
CONV_FILENAME= history
SURFACE_FILENAME= surface_flow
OUTPUT_FILES= RESTART, SURFACE_CSV
VOLUME_OUTPUT= COORDINATES, SOLUTION, PRIMITIVE
WRT_RESTART_COMPACT= NO
OUTPUT_PRECISION= 15
SCREEN_WRT_FREQ_INNER= 100
HISTORY_OUTPUT= ITER RMS_RES AERO_COEFF
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True, choices=["kw06", "sst"])
    ap.add_argument("--grid", type=int, default=69, choices=sorted(T.GRIDS))
    ap.add_argument("--iters", type=int, default=3000)
    ap.add_argument("--cfl", type=float, default=200.0)
    ap.add_argument("--su2", default="/opt/su2b/patched-haswell")
    ap.add_argument("--meshdir", default="runs/su2_tmr/meshes")
    ap.add_argument("--rundir", default="runs/su2_tmr_inc")
    ap.add_argument("--out", default="reports/turbmom_ops/solver_audit/su2_kw06")
    a = ap.parse_args()
    tag = f"{a.model}_{a.grid}_inc"
    d = os.path.abspath(os.path.join(a.rundir, tag))
    os.makedirs(d, exist_ok=True)
    mesh = os.path.abspath(os.path.join(a.meshdir, T.GRIDS[a.grid] + ".su2"))
    open(os.path.join(d, "run.cfg"), "w").write(config(a.model, mesh, a.iters, a.cfl))
    with open(os.path.join(d, "su2.log"), "w") as lg:
        r = subprocess.run([os.path.join(a.su2, "bin", "SU2_CFD"), "run.cfg"], cwd=d, stdout=lg, stderr=subprocess.STDOUT,
                           env=dict(os.environ, OMP_NUM_THREADS="1"))
    if r.returncode:
        sys.exit(f"SU2 failed; see {d}/su2.log")
    hist = T.read_csv(os.path.join(d, "history.csv"))
    rp = [float(h["rms[P]"]) for h in hist]
    if not all(math.isfinite(v) for v in rp):
        sys.exit("non-finite residual")
    cf = T.wall_cf(os.path.join(d, "surface_flow.csv"))
    x97 = min(cf, key=lambda p: abs(p[0] - T.X_CF))
    if abs(x97[0] - T.X_CF) > 1e-6:
        sys.exit("no wall node at x = 0.97")
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, f"{tag}.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "grid", "iterations", "rms_p_peak", "rms_p_final", "orders_dropped", "cf_097", "cd"])
        w.writerow([a.model, a.grid, len(hist), f"{max(rp):.6f}", f"{rp[-1]:.6f}", f"{max(rp) - rp[-1]:.3f}",
                    f"{x97[1]:.12e}", f"{float(hist[-1]['CD']):.12e}"])
    print(f"DONE {tag}: {len(hist)} iterations, rms[P] {max(rp):.2f} -> {rp[-1]:.2f}, Cf(0.97) {x97[1]:.10e}, "
          f"CD {float(hist[-1]['CD']):.10e}")


if __name__ == "__main__":
    main()
