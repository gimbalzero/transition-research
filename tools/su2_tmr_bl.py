"""Boundary-layer quantities from a finished tools/su2_tmr_run.py run (TMR 2-D ZPG flat plate), written as committed CSVs.

    python tools/su2_tmr_bl.py --rundir runs/su2_tmr/kw06_545 --grid 545 --tag kw06_545 \
        [--out reports/turbmom_ops/solver_audit/su2_tmr_runs]

Reads the run's last restart (state.json "iter") and its last surface file. The TMR grids are tensor products, so the
restart's points are j-major on an ni x nj array (checked: x constant along each i line and y along each j
line to 1e-9; the grid files carry y to about 2e-12).
Writes
  <tag>_bl.csv     x, cf, theta, Re_theta, u_e/U_inf at every wall node with x > 0:
                   theta = int_0^Y rho u / (rho_e u_e) (1 - u/u_e) dy (compressible momentum thickness), e = the node at
                   the integration top Y = 0.15 (about 4 boundary-layer thicknesses at x = 2; --ytop), trapezoid rule
                   on the grid nodes; Re_theta = rho_e u_e theta / mu_e.
  <tag>_prof097.csv  the profile at the wall node nearest x = 0.970084071: y, u/U_inf, mu_t/mu_inf, k/a_inf^2,
                   omega mu_inf/(rho_inf a_inf^2) (TMR's nondimensionalisation), y+, u+ (u_tau from the wall C_f).
U_inf, rho_inf, mu_inf, a_inf: tools/su2_tmr_run.freestream().
"""
import argparse
import csv
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import su2_tmr_run as T  # noqa: E402


def load(rundir, grid):
    st = json.load(open(os.path.join(rundir, "state.json")))
    _, names, d = T.read_restart(os.path.join(rundir, f"restart_{st['iter']}.dat"))
    ni, nj = T.DIMS[grid]
    f = {n: d[:, k].reshape(nj, ni) for k, n in enumerate(names)}
    if np.abs(f["x"] - f["x"][0:1, :]).max() > 1e-9 or np.abs(f["y"] - f["y"][:, 0:1]).max() > 1e-9:
        raise ValueError("restart is not a tensor-product j-major array")
    return st, f


def theta_at(f, i, ytop):
    y = f["y"][:, i]
    jt = int(np.argmin(np.abs(y - ytop)))
    rho, u = f["Density"][: jt + 1, i], f["Velocity_x"][: jt + 1, i]
    re, ue, mue = rho[-1], u[-1], f["Laminar_Viscosity"][jt, i]
    g = rho * u / (re * ue) * (1.0 - u / ue)
    th = float(np.sum(0.5 * (g[1:] + g[:-1]) * np.diff(y[: jt + 1])))
    return th, re * ue * th / mue, ue


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rundir", required=True)
    ap.add_argument("--grid", type=int, required=True, choices=sorted(T.GRIDS))
    ap.add_argument("--tag", required=True)
    ap.add_argument("--ytop", type=float, default=0.15)
    ap.add_argument("--out", default="reports/turbmom_ops/solver_audit/su2_tmr_runs")
    a = ap.parse_args()
    fs = T.freestream()
    st, f = load(a.rundir, a.grid)
    cf = {round(x, 9): c for x, c, _ in T.wall_cf(os.path.join(a.rundir, "surface_last.csv"))}
    xs = f["x"][0]
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, f"{a.tag}_bl.csv"), "w", newline="") as fo:
        w = csv.writer(fo)
        w.writerow(["x", "cf", "theta", "re_theta", "ue_over_uinf"])
        for i, x in enumerate(xs):
            if x <= 0:
                continue
            th, rt, ue = theta_at(f, i, a.ytop)
            w.writerow([f"{x:.10g}", f"{cf[round(x, 9)]:.10e}", f"{th:.10e}", f"{rt:.8g}", f"{ue / fs['u']:.8f}"])
    i = int(np.argmin(np.abs(xs - T.X_CF)))
    c = cf[round(xs[i], 9)]
    rw, muw = f["Density"][0, i], f["Laminar_Viscosity"][0, i]
    utau = math.sqrt(0.5 * c * fs["rho"] * fs["u"] ** 2 / rw)
    with open(os.path.join(a.out, f"{a.tag}_prof097.csv"), "w", newline="") as fo:
        w = csv.writer(fo)
        w.writerow(["y", "u_over_uinf", "mut_over_muinf", "k_over_ainf2", "omega_nd", "y_plus", "u_plus"])
        for j in range(f["y"].shape[0]):
            y = f["y"][j, i]
            w.writerow([f"{y:.10e}", f"{f['Velocity_x'][j, i] / fs['u']:.10e}",
                        f"{f['Eddy_Viscosity'][j, i] / fs['mu']:.10e}",
                        f"{f['Turb_Kin_Energy'][j, i] / fs['a'] ** 2:.10e}",
                        f"{f['Omega'][j, i] * fs['mu'] / (fs['rho'] * fs['a'] ** 2):.10e}",
                        f"{rw * utau * y / muw:.8e}", f"{f['Velocity_x'][j, i] / utau:.8e}"])
    print(f"{a.tag}: x(0.97) = {xs[i]:.9f}, iter {st['iter']}, wrote {a.tag}_bl.csv and {a.tag}_prof097.csv")


if __name__ == "__main__":
    main()
