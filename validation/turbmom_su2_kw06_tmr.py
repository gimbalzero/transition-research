"""Wilcox (2006) k-omega in SU2 8.5.0 (turbmom patch 0002, KIND_TURB_MODEL= KW2006): bit-identity of the default models,
NASA TMR 2-D ZPG flat plate against TMR's Wilcox2006-klim-m results, and against our in-house k-omega 2006.

Reads only committed files, so tools/verify_logs.py replays it without SU2:
  reports/turbmom_ops/solver_audit/su2_kw06/identity.csv, identity_build_info_{ref,new}.txt   (tools/su2_patch_identity.py)
  reports/turbmom_ops/solver_audit/su2_tmr_runs/kw06_<grid>.csv, _cf.csv                        (tools/su2_tmr_run.py)
  reports/turbmom_ops/solver_audit/su2_tmr_runs/kw06_<grid>_bl.csv, _prof097.csv                 (tools/su2_tmr_bl.py)
  data/tmr_flatplate/{cf,drag}_convergence_w06.dat, cf_plate_w06.dat, mut_0.97_w06.dat, flatplate_u+y+_w06.dat
  data/tmr_sa_kw06_verification/w06-cf_cfl3d.dat (TMR validation: CFL3D C_f vs Re_theta, 545x385)
  validation/turbmom_baseline_verification.json item V10 (in-house sigma.march(closure="komega"), ZPG from the DNS inflow)
SU2 model: KW2006 with KW2006_KLIM= YES = TMR Wilcox2006-klim-m (P = mu_t S^2, 2/3 rho k dropped, k production
limited to 20 beta* rho omega k); free stream k = 9e-9 a^2, omega = 1e-6 rho a^2/mu; serial runs (one process).

Criteria (written 2026-12-19 before the official-build runs finished; the coordinator's task asked for "two grids
agreeing within 2%". Seen before writing them: development-build runs of the same code on grids 35, 69, 137, with
C_f(0.97) 2.699e-3, 2.688e-3, 2.7015e-3):
  K1  bit-identity: for S-A (TMR SA, SU2 default) and SST (TMR SST-Vm, SU2 default), 137x97, 1000 iterations, serial,
      the build with patches 0001 + 0002 writes restart.dat, history.csv and surface_flow.csv byte for byte equal to the
      build with 0001 only; the two build_info files name exactly those patch sets, with the committed patches' sha256.
  K2  iterative convergence of every KW2006 grid run: rms[Rho] down 10 orders, or C_f(0.97) relative change < 1e-7
      over the last 1000 iterations (as the SA/SST audit, V2).
  K3  TMR: on the two finest SU2 grids (545x385, 273x193), C_f(0.97) and C_D each within 2 % of CFL3D and of FUN3D on
      the same grid, and the two SU2 grids within 2 % of each other.
  K4  in-house: SU2 C_f interpolated at Re_theta 3969, 4061, 6000, 10000, 14000 (wall nodes 0 < x <= 1.95) on the two
      finest grids, each within 2 % of the in-house k-omega 2006 march (V10, finest step R4), and the two SU2 grids
      within 2 % of each other at each Re_theta.
  Readings (no pass/fail): the 0.5 % / Richardson comparison of the SA/SST audit; C_f(x) against cf_plate_w06.dat;
  C_f(Re_theta) against TMR's CFL3D validation curve; mu_t/mu max and u+ at y+ 30, 100, 1000 at x = 0.97 against TMR.
  Reading R11 (added after the 3-D runs, no criterion was frozen for it): the 69x49 plate extruded to 3-D
  (tools/su2_tmr_3d.py, 3 z planes, symmetry sides; su2_kw06/<model>_69_3d.csv) against the 2-D run, KW2006 and SST.
  Reading INC (added after the runs, smoke check): INC_RANS on the 69x49 plate (tools/su2_tmr_inc.py, constant rho and
  mu of the M 0.2 free stream; su2_kw06/<model>_69_inc.csv) against the compressible run, KW2006 and SST.

    python validation/turbmom_su2_kw06_tmr.py > validation/turbmom_su2_kw06_tmr.log
"""
import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "reports/turbmom_ops/solver_audit/su2_tmr_runs"
AUD = ROOT / "reports/turbmom_ops/solver_audit/su2_kw06"
DATA = ROOT / "data/tmr_flatplate"
GRIDS = [35, 69, 137, 273, 545]
CELLS = {35: 816, 69: 3264, 137: 13056, 273: 52224, 545: 208896}
FINE = (545, 273)
RT_POINTS = ["3969", "4061", "6000", "10000", "14000"]
TOL = 2.0


def tecplot_zones(path):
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
    e21, e32 = f2 - f1, f3 - f2
    if e21 == 0 or e32 == 0 or e21 * e32 < 0:
        return None, None
    p = math.log(e32 / e21) / math.log(r)
    if p <= 0:
        return p, None
    return p, f1 - e21 / (r ** p - 1.0)


def pct(a, b):
    return 100.0 * (a - b) / b


def rows(path):
    return list(csv.DictReader(open(path)))


def ok(b):
    return "PASS" if b else "FAIL"


def k1():
    print("=== K1 bit-identity of S-A and SST (0001 vs 0001 + 0002)")
    if not (AUD / "identity.csv").exists():
        print("identity.csv not committed yet")
        print("K1 -> FAIL")
        return False
    idr = rows(AUD / "identity.csv")
    good = len(idr) == 12
    for r in idr:
        same = r["identical"] == "True" and r["sha256_ref"] == r["sha256_new"]
        good = good and same
        md = f", max |diff| {r['max_abs_diff']}" if r["max_abs_diff"] else ""
        print(f"{r['case']:12s} {r['file']:17s} grid {r['grid']} iters {r['iters']}: "
              f"{'identical' if same else 'DIFFERENT'} (sha256 {r['sha256_new'][:16]}){md}")
    want = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((ROOT / "tools/su2_patches").glob("*.patch"))}
    for tag, names in (("ref", ["0001-user-algebraic-stub.patch"]),
                       ("new", ["0001-user-algebraic-stub.patch", "0002-wilcox2006-komega.patch"])):
        got = {}
        for line in open(AUD / f"identity_build_info_{tag}.txt"):
            if line.startswith("patch: "):
                n, _, h = line[7:].split()
                got[n] = h
        match = got == {n: want[n] for n in names}
        good = good and match
        print(f"build {tag}: patches {sorted(got)} -> {'match the committed files' if match else 'MISMATCH'}")
    print(f"K1 -> {ok(good)}")
    return good


def main():
    k1_ok = k1()
    print()
    runs = {}
    for g in GRIDS:
        f = RUNS / f"kw06_{g}.csv"
        if f.exists():
            runs[g] = rows(f)[0]
    cfr, cdr = ref_by_grid("cf_convergence_w06.dat"), ref_by_grid("drag_convergence_w06.dat")
    print("=== KW2006 (KW2006_KLIM= YES) vs TMR Wilcox2006-klim-m, C_f(x = 0.970084) and C_D")
    print(f"{'grid':>6} {'iters':>6} {'drop':>6} {'Cf(0.97) SU2':>14} {'vs CFL3D %':>10} {'vs FUN3D %':>10} "
          f"{'CD SU2':>14} {'vs CFL3D %':>10} {'vs FUN3D %':>10}")
    for g, r in runs.items():
        cf, cd, n = float(r["cf_097"]), float(r["cd"]), CELLS[g]
        print(f"{g:>6} {int(r['iterations']):>6} {float(r['orders_dropped']):>6.2f} {cf:>14.8e} "
              f"{pct(cf, cfr['CFL3D'][n]):>+10.4f} {pct(cf, cfr['FUN3D'][n]):>+10.4f} {cd:>14.8e} "
              f"{pct(cd, cdr['CFL3D'][n]):>+10.4f} {pct(cd, cdr['FUN3D'][n]):>+10.4f}")
    have_fine = all(g in runs for g in FINE)
    # K2
    k2_ok = bool(runs) and all(r["converged"].startswith("V2") for r in runs.values())
    for g, r in runs.items():
        print(f"K2 grid {g}: {r['converged']}")
    print(f"K2 -> {ok(k2_ok)}")
    # K3
    k3_ok = have_fine
    if have_fine:
        for q, ref, key in (("Cf(0.97)", cfr, "cf_097"), ("CD", cdr, "cd")):
            for g in FINE:
                v = float(runs[g][key])
                for code in ("CFL3D", "FUN3D"):
                    e = pct(v, ref[code][CELLS[g]])
                    k3_ok = k3_ok and abs(e) <= TOL
                    print(f"K3 {q} grid {g} vs {code}: {e:+.4f} % (limit {TOL}) -> {ok(abs(e) <= TOL)}")
            a, b = float(runs[FINE[0]][key]), float(runs[FINE[1]][key])
            e = pct(b, a)
            k3_ok = k3_ok and abs(e) <= TOL
            print(f"K3 {q} SU2 {FINE[1]} vs {FINE[0]}: {e:+.4f} % (limit {TOL}) -> {ok(abs(e) <= TOL)}")
    else:
        print(f"K3 needs grids {FINE}: have {sorted(runs)}")
    print(f"K3 -> {ok(k3_ok)}")
    # Reading: 0.5 % and Richardson (SA/SST audit convention)
    if all(g in runs for g in (545, 273, 137)):
        for q, ref, key in (("Cf(0.97)", cfr, "cf_097"), ("CD", cdr, "cd")):
            s = [float(runs[g][key]) for g in (545, 273, 137)]
            out = []
            for code in ("SU2", "CFL3D", "FUN3D"):
                v = s if code == "SU2" else [ref[code][CELLS[g]] for g in (545, 273, 137)]
                p, x = richardson(*v)
                out.append(f"{code} " + ("oscillatory" if p is None else
                                         f"p = {p:.3f}" + (f", f_ext = {x:.8e}" if x is not None else ", no extrapolation")))
            print(f"Reading {q} Richardson (545, 273, 137): " + "; ".join(out))
    print()
    # K4: in-house
    print("=== K4 C_f(Re_theta) against the in-house k-omega 2006 march (V10, step R4)")
    v10 = json.load(open(ROOT / "validation/turbmom_baseline_verification.json"))["V10"]
    tmr = tecplot_zones(ROOT / "data/tmr_sa_kw06_verification/w06-cf_cfl3d.dat")["Wilcox2006"]
    tmr = tmr[tmr[:, 1] > 3000]
    tmr = tmr[np.argsort(tmr[:, 1])]
    bl = {}
    for g in GRIDS:
        f = RUNS / f"kw06_{g}_bl.csv"
        if f.exists():
            a = np.array([[float(r["x"]), float(r["cf"]), float(r["re_theta"])] for r in rows(f)])
            bl[g] = a[(a[:, 0] > 0) & (a[:, 0] <= 1.95)]
    k4_ok = all(g in bl for g in FINE)
    print(f"{'Re_theta':>9} {'in-house R4':>12} " + " ".join(f"{'SU2 ' + str(g):>12} {'vs in-house %':>13}" for g in FINE if g in bl)
          + f" {'TMR CFL3D':>11} {'SU2 fine vs TMR %':>17}")
    for rt in RT_POINTS:
        ih = v10["R4"]["cf"][rt]
        line = f"{rt:>9} {ih:>12.6e} "
        vals = {}
        for g in FINE:
            if g not in bl:
                continue
            a = bl[g]
            if not (a[0, 2] <= float(rt) <= a[-1, 2]):
                line += f"{'out of range':>12} {'':>13} "
                k4_ok = False
                continue
            v = float(np.interp(float(rt), a[:, 2], a[:, 1]))
            vals[g] = v
            e = pct(v, ih)
            k4_ok = k4_ok and abs(e) <= TOL
            line += f"{v:>12.6e} {e:>+13.4f} "
        t = float(np.interp(float(rt), tmr[:, 1], tmr[:, 0]))
        line += f"{t:>11.5e} {pct(vals[FINE[0]], t) if FINE[0] in vals else float('nan'):>+17.4f}"
        print(line)
        if all(g in vals for g in FINE):
            e = pct(vals[FINE[1]], vals[FINE[0]])
            k4_ok = k4_ok and abs(e) <= TOL
            print(f"          SU2 {FINE[1]} vs {FINE[0]}: {e:+.4f} % (limit {TOL}) -> {ok(abs(e) <= TOL)}")
    print(f"K4 -> {ok(k4_ok)}")
    print()
    # Readings on the finest grid
    gfin = max(runs) if runs else None
    if gfin and (RUNS / f"kw06_{gfin}_cf.csv").exists():
        su = np.array([[float(r["x"]), float(r["cf"])] for r in rows(RUNS / f"kw06_{gfin}_cf.csv")])
        for code, z in tecplot_zones(DATA / "cf_plate_w06.dat").items():
            z = z[np.argsort(z[:, 0])]
            for lo, hi in ((0.01, 1.95), (0.1, 1.9)):
                sel = (su[:, 0] >= lo) & (su[:, 0] <= hi)
                d = pct(su[sel, 1], np.interp(su[sel, 0], z[:, 0], z[:, 1]))
                print(f"Reading Cf(x) grid {gfin} vs {code}, {lo} <= x <= {hi}: {sel.sum()} nodes, mean {d.mean():+.3f} %, "
                      f"max |diff| {abs(d).max():.3f} % at x = {su[sel, 0][np.argmax(abs(d))]:.4f}")
    if gfin and (RUNS / f"kw06_{gfin}_prof097.csv").exists():
        pr = rows(RUNS / f"kw06_{gfin}_prof097.csv")
        mut = max(float(r["mut_over_muinf"]) for r in pr)
        for code, z in tecplot_zones(DATA / "mut_0.97_w06.dat").items():
            print(f"Reading max mu_t/mu_inf at x = 0.97, grid {gfin}: SU2 {mut:.4f}, TMR {code} {z[:, 2].max():.4f} "
                  f"({pct(mut, z[:, 2].max()):+.3f} %)")
        yp = np.array([float(r["y_plus"]) for r in pr])
        up = np.array([float(r["u_plus"]) for r in pr])
        z = tecplot_zones(DATA / "flatplate_u+y+_w06.dat")
        zt = next(v for k, v in z.items() if "0.97" in k)
        for y in (30.0, 100.0, 1000.0):
            a = float(np.interp(math.log10(y), np.log10(yp[1:]), up[1:]))
            b = float(np.interp(math.log10(y), zt[:, 0], zt[:, 1]))
            print(f"Reading u+ at y+ = {y:g}, x = 0.97, grid {gfin}: SU2 {a:.4f}, TMR CFL3D {b:.4f} ({pct(a, b):+.3f} %)")
    if runs:
        print("Reading wall time: " + ", ".join(f"{g}: {float(r['wall_time_s']):.0f} s on {r['mpi_ranks']} rank(s)"
                                               for g, r in runs.items()) + " (wall time)")
    print()
    print("=== Reading R11: 3-D extruded plate (69x49 x 3 planes, patched build) against 2-D "
          "(KW2006: same build; SST: the committed 4-rank conda-forge run of the SA/SST audit)")
    for m in ("kw06", "sst"):
        f3 = AUD / f"{m}_69_3d.csv"
        f2 = RUNS / f"{m}_69.csv"
        if not (f3.exists() and f2.exists()):
            print(f"{m}: missing")
            continue
        r3, r2 = rows(f3)[0], rows(f2)[0]
        cf2 = float(r2["cf_097"])
        cfs = [float(v) for k, v in r3.items() if k.startswith("cf_097_z")]
        print(f"{m}: 3-D {r3['iterations']} iterations, rms[Rho] down {r3['orders_dropped']} orders; "
              f"Cf(0.97) per z plane vs 2-D: " + ", ".join(f"{pct(c, cf2):+.2e} %" for c in cfs)
              + f"; CD vs 2-D: {pct(float(r3['cd']), float(r2['cd'])):+.2e} %")
    print()
    print("=== Reading INC: INC_RANS (constant rho, mu) against compressible M 0.2, 69x49")
    for m in ("kw06", "sst"):
        fi, f2 = AUD / f"{m}_69_inc.csv", RUNS / f"{m}_69.csv"
        if not (fi.exists() and f2.exists()):
            print(f"{m}: missing")
            continue
        ri, r2 = rows(fi)[0], rows(f2)[0]
        print(f"{m}: INC {ri['iterations']} iterations, rms[P] down {ri['orders_dropped']} orders; Cf(0.97) {float(ri['cf_097']):.6e} "
              f"({pct(float(ri['cf_097']), float(r2['cf_097'])):+.3f} % vs compressible), CD {float(ri['cd']):.6e} "
              f"({pct(float(ri['cd']), float(r2['cd'])):+.3f} %)")
    print()
    print("SUMMARY")
    print(f"K1 bit-identity {ok(k1_ok)}; K2 convergence {ok(k2_ok)}; K3 TMR {ok(k3_ok)}; K4 in-house {ok(k4_ok)}")


if __name__ == "__main__":
    main()
