"""SU2 8.5.0 on the NASA TMR 2-D zero-pressure-gradient flat plate (VERIF/2DZP): compare with CFL3D and FUN3D.

Reads only committed files, so tools/verify_logs.py reproduces it without SU2:
  reports/turbmom_ops/solver_audit/su2_tmr_runs/<model>_<grid>.csv, <model>_<grid>_cf.csv  (tools/su2_tmr_run.py)
  data/tmr_flatplate/{cf,drag}_convergence.dat (SA), {cf,drag}_convergence_sstv.dat (SST-Vm),
  data/tmr_flatplate/cf_plate.dat, cf_plate_sstv.dat
Criteria (fixed by the coordinator's task, 2026-12-17; not loosened here):
  V1  each model on at least grids 3, 2, 1 (137x97, 273x193, 545x385).
  V2  iterative convergence: rms[Rho] down 10 orders, or C_f(0.97) relative change < 1e-7 over the last 1000 iterations.
  V3  C_f(0.97) and C_D: the finest SU2 run within 0.5 % of CFL3D on that grid, and the Richardson-extrapolated
      value (three finest grids, ratio 2) within 0.1 % of CFL3D's extrapolated value. Observed order reported.
  Reading (no pass/fail): C_f(x) against cf_plate*.dat on 545x385; wall time per grid.

    python validation/turbmom_su2_tmr_flatplate.py > validation/turbmom_su2_tmr_flatplate.log
"""
import csv
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "reports/turbmom_ops/solver_audit/su2_tmr_runs"
DATA = ROOT / "data/tmr_flatplate"
GRIDS = [35, 69, 137, 273, 545]
CELLS = {35: 816, 69: 3264, 137: 13056, 273: 52224, 545: 208896}
REF = {"sa": ("cf_convergence.dat", "drag_convergence.dat", "cf_plate.dat"),
       "sa-noft2": ("cf_convergence.dat", "drag_convergence.dat", "cf_plate.dat"),
       "sst": ("cf_convergence_sstv.dat", "drag_convergence_sstv.dat", "cf_plate_sstv.dat")}
LABEL = {"sa": "SA (SU2 SA_OPTIONS= WITHFT2) vs TMR SA",
         "sa-noft2": "SA-noft2 (SU2 default SA) vs TMR SA (TMR: SA-noft2 essentially identical here)",
         "sst": "SST-Vm (SU2 SST_OPTIONS= V1994m, VORTICITY) vs TMR SST-Vm"}


def tecplot_zones(path):
    """Zones of a small Tecplot ASCII file: {zone title: rows of floats}."""
    zones, cur = {}, None
    for line in open(path):
        s = line.strip()
        if not s or s.startswith(("#", "variables", "VARIABLES")):
            continue
        if s.lower().startswith("zone"):
            cur = s.split('"')[1]
            zones[cur] = []
            continue
        zones[cur].append([float(v) for v in s.split()])
    return {k: np.array(v) for k, v in zones.items()}


def ref_by_grid(fname):
    z = tecplot_zones(DATA / fname)
    return {code: {int(round(r[0])): r[3] for r in rows} for code, rows in z.items()}


def richardson(f1, f2, f3, r=2.0):
    """f1 finest. Returns (order p, extrapolated value); (None, None) for oscillatory convergence and (p, None) for
    p <= 0 (increments growing with refinement: not in the asymptotic range, no extrapolation)."""
    e21, e32 = f2 - f1, f3 - f2
    if e21 == 0 or e32 == 0 or e21 * e32 < 0:
        return None, None
    p = math.log(e32 / e21) / math.log(r)
    if p <= 0:
        return p, None
    return p, f1 - e21 / (r ** p - 1.0)


def pct(a, b):
    return 100.0 * (a - b) / b


def load_runs():
    runs = {}
    for f in sorted(RUNS.glob("*.csv")):
        if f.stem.endswith(("_cf", "_track", "_bl", "_prof097")):  # kw06 adds _bl and _prof097 files (2026-12-19)
            continue
        row = next(csv.DictReader(open(f)))
        runs[(row["model"], int(row["grid"]))] = row
    return runs


def main():
    runs = load_runs()
    models = [m for m in ("sa", "sst", "sa-noft2") if any(k[0] == m for k in runs)]
    verdict = {}
    for m in models:
        cfr, cdr = ref_by_grid(REF[m][0]), ref_by_grid(REF[m][1])
        have = [g for g in GRIDS if (m, g) in runs]
        print(f"=== {LABEL[m]}")
        print(f"{'grid':>8} {'iters':>6} {'drop':>6} {'Cf(0.97) SU2':>14} {'vs CFL3D %':>10} {'vs FUN3D %':>10} "
              f"{'CD SU2':>14} {'vs CFL3D %':>10} {'vs FUN3D %':>10}")
        for g in have:
            r = runs[(m, g)]
            cf, cd, n = float(r["cf_097"]), float(r["cd"]), CELLS[g]
            print(f"{g:>8} {int(r['iterations']):>6} {float(r['orders_dropped']):>6.2f} {cf:>14.8e} "
                  f"{pct(cf, cfr['CFL3D'][n]):>+10.4f} {pct(cf, cfr['FUN3D'][n]):>+10.4f} {cd:>14.8e} "
                  f"{pct(cd, cdr['CFL3D'][n]):>+10.4f} {pct(cd, cdr['FUN3D'][n]):>+10.4f}")
        # V1
        v1 = all(g in have for g in (137, 273, 545))
        print(f"V1 grids run: {have} -> {'PASS' if v1 else 'FAIL'} (needs 137, 273, 545)")
        # V2
        v2 = all(runs[(m, g)]["converged"].startswith("V2") for g in have)
        for g in have:
            print(f"V2 grid {g}: {runs[(m, g)]['converged']}")
        print(f"V2 -> {'PASS' if v2 else 'FAIL'}")
        # V3
        v3 = v1
        if v1:
            n1 = CELLS[545]
            for q, ref, key in (("Cf(0.97)", cfr, "cf_097"), ("CD", cdr, "cd")):
                s = [float(runs[(m, g)][key]) for g in (545, 273, 137)]
                c = [ref["CFL3D"][CELLS[g]] for g in (545, 273, 137)]
                fu = [ref["FUN3D"][CELLS[g]] for g in (545, 273, 137)]
                fine = pct(s[0], c[0])
                ps, xs = richardson(*s)
                pc, xc = richardson(*c)
                pf, xf = richardson(*fu)
                ok_f = abs(fine) <= 0.5
                ok_x = xs is not None and xc is not None and abs(pct(xs, xc)) <= 0.1
                v3 = v3 and ok_f and ok_x
                print(f"V3 {q}: finest SU2 {s[0]:.8e} vs CFL3D {c[0]:.8e}: {fine:+.4f} % (limit 0.5) -> "
                      f"{'PASS' if ok_f else 'FAIL'}")
                def fmt(p, x):
                    if p is None:
                        return "oscillatory, no extrapolation"
                    if x is None:
                        return f"p = {p:.3f} (increments grow under refinement), no extrapolation"
                    return f"p = {p:.3f}, f_ext = {x:.8e}"
                print(f"   Richardson (545, 273, 137): SU2 {fmt(ps, xs)}; CFL3D {fmt(pc, xc)}; FUN3D {fmt(pf, xf)}")
                if xs is not None and xc is not None:
                    extra = f"; vs FUN3D extrapolated {pct(xs, xf):+.4f} %" if xf is not None else ""
                    print(f"   SU2 extrapolated vs CFL3D extrapolated: {pct(xs, xc):+.4f} % (limit 0.1) -> "
                          f"{'PASS' if ok_x else 'FAIL'}{extra}")
                else:
                    print("   extrapolated comparison undefined -> FAIL")
        print(f"V3 -> {'PASS' if v3 else 'FAIL'}")
        # Reading: Cf(x) on the finest grid
        cff = RUNS / f"{m}_545_cf.csv"
        if cff.exists():
            su = np.array([[float(r["x"]), float(r["cf"])] for r in csv.DictReader(open(cff))])
            zones = tecplot_zones(DATA / REF[m][2])
            for code, z in zones.items():
                z = z[np.argsort(z[:, 0])]
                for lo, hi in ((0.01, 1.95), (0.1, 1.9)):
                    sel = (su[:, 0] >= lo) & (su[:, 0] <= hi)
                    d = pct(su[sel, 1], np.interp(su[sel, 0], z[:, 0], z[:, 1]))
                    print(f"Reading Cf(x) 545x385 vs {code}, {lo} <= x <= {hi}: {sel.sum()} nodes, "
                          f"mean {d.mean():+.3f} %, max |diff| {abs(d).max():.3f} % at x = {su[sel, 0][np.argmax(abs(d))]:.4f}")
        print("Reading wall time: " + ", ".join(
            f"{g}: {float(runs[(m, g)]['wall_time_s']):.0f} s on {runs[(m, g)]['mpi_ranks']} ranks" for g in have)
            + " (wall time)")
        verdict[m] = (v1, v2, v3)
        print()
    print("SUMMARY")
    for m, (v1, v2, v3) in verdict.items():
        print(f"{m}: V1 {'PASS' if v1 else 'FAIL'}, V2 {'PASS' if v2 else 'FAIL'}, V3 {'PASS' if v3 else 'FAIL'}")


if __name__ == "__main__":
    main()
