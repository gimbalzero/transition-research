"""Result 96, rows 4, 6 (annulus) and 7 (reports/turbmom_results/R96.md): candidate K1 in the to-wall duct solvers.
klwidth form d7 (y* damping, k to the wall, per-wall W of Result 87, pipe R/3), eps_cap 1 (lambda = 1: L = L_eps = W
away from walls), const C 0.12366, C_D 0.8371 (k+ and the log coefficient recomputed). Grids 800 / 1600.
  A. channel and pipe bulk-velocity error (rows with Re_tau >= 550 count; band +-2%); K1's own E_ch table.
  B. Orlandi annulus, 16 radius ratios, Result 87's gate with K1's own E_ch (r_i/gap 95.5).
  C. pure Couette (cpflow cap W, reported; lambda 1 primary, 1/sqrt2 reading B).
    python validation/turbmom_r96_ducts.py -> .log (+ .json: E_ch table and rows)"""
from multiprocessing import Pool
import numpy as np
import turbmom_r96_common as M
from turbmom import klwidth as K, cpflow as CP, data as DT
from turbmom.data import _numeric_rows

PROF = DT.by_name(DT.load_all())
ORL = _numeric_rows(M.ROOT / "data" / "annulus_dns" / "orlandi2025_axial.dat")


def duct(a):
    nm, n = a
    p = PROF[nm]
    o = K.solve(p.geometry, p.Re_tau, "tau", n=n, form="d7", nexp=2.0, eps_cap=1.0, const=M.K1)
    return a, (100 * (o["Ub_plus"] / float(p.bulk()) - 1), bool(o["converged"]))


def ann(a):
    ri, Rb, n = a
    if np.isfinite(ri):
        r = K.solve("annulus", Rb, "bulk", n=n, nexp=2.0, ri=ri, form="d7", eps_cap=1.0, const=M.K1)
    else:
        r = K.solve("channel", Rb, "bulk", n=n, nexp=2.0, form="d7", eps_cap=1.0, const=M.K1)
    return a, (2 * r["tw"][0], 2 * r["tw"][1], bool(r["converged"]), r["last"])


def couette(a):
    nm, n, wf = a
    p = PROF[nm]
    o = CP.solve(p.Re_tau, mode="tau", T1=1.0, G=0.0, U0=0, cap="W", n=n, ret=p.Re_tau, eps_cap=1.0, const=M.K1, wfac=wf)
    ref = float(np.interp(1.0, p.eta, p.U))
    return a, (100 * (float(np.interp(1.0, o["s"], o["U"][:, 0])) / ref - 1), bool(o["converged"] and o["mask_off"] <= 2))


if __name__ == "__main__":
    log = M.Log(__file__)
    ducts = [nm for nm, p in PROF.items() if p.geometry in ("channel", "pipe")]
    cou = [nm for nm, p in PROF.items() if p.geometry == "couette"]
    jobs_d = [(nm, n) for nm in ducts for n in M.GRIDS]
    jobs_a = [(2 * ri, Rb / 2, n) for ri, al, Rb, Ci, Co in ORL for n in M.GRIDS]
    jobs_c = [(nm, n, wf) for nm in cou for n in M.GRIDS for wf in (1.0, M.LAM_EDGE)]
    with Pool(4) as pool:
        RD = dict(pool.map(duct, jobs_d)); RA = dict(pool.map(ann, jobs_a)); RC = dict(pool.map(couette, jobs_c))
    log(f"RESULT 96, ducts: K1 C {M.C1:.5f}, C_D {M.CD1}, kappa {M.KAP}; k+ {M.KPLUS:.4f}, log coefficient a {M.A_LOG:.4f}; "
        "klwidth d7, eps_cap 1, y* damping A 25.2")
    log("")
    log("A. Bulk-velocity error % (friction mode), grid 800 / 1600; band +-2%; counted: Re_tau >= 550")
    out = dict(rows={})
    nin = ncount = 0
    for nm in ducts:
        p = PROF[nm]
        (e8, c8), (e16, c16) = RD[(nm, 800)], RD[(nm, 1600)]
        ok = abs(e16 - e8) <= 2 and c8 and c16
        cnt = p.Re_tau >= 550
        ins = abs(e16) <= 2 and ok
        if cnt:
            ncount += 1; nin += ins
        out["rows"][nm] = dict(err=e16, inside=bool(ins), counted=bool(cnt))
        log(f"  {nm:12s} Re_tau {p.Re_tau:7.0f} | {e8:+6.2f} / {e16:+6.2f} | conv {c8 and c16} | "
            + (("inside" if ins else "OUTSIDE") if cnt else "listed (Re_tau < 550)"))
    log(f"  inside +-2%: {nin} of {ncount} counted rows")
    out["E_ch_K1"] = [(float(PROF[c].Re_tau), RD[(c, 1600)][0]) for c in M.CHANNELS]
    log("  K1 own E_ch table (grid 1600): " + ", ".join(f"{r:.0f}: {e:+.2f}" for r, e in out["E_ch_K1"]))
    log("")
    log("B. Orlandi 2025 annulus: C_f = 2 tau_w/(rho u_b^2), errors % grid 800/1600; Result 87 gate with K1's own E_ch")
    log("r_i/gap | Cf_i DNS model err | Cf_o DNS model err | ratio DNS model err | conv")
    res = []
    for ri, al, Rb, Ci, Co in ORL:
        a, b = RA[(2 * ri, Rb / 2, 800)], RA[(2 * ri, Rb / 2, 1600)]
        ei = (100 * (a[0] / Ci - 1), 100 * (b[0] / Ci - 1)); eo = (100 * (a[1] / Co - 1), 100 * (b[1] / Co - 1))
        er = (100 * ((a[0] / a[1]) / (Ci / Co) - 1), 100 * ((b[0] / b[1]) / (Ci / Co) - 1))
        cv = M.conv(a[0], b[0]) and M.conv(a[1], b[1]) and a[2] and b[2]
        res.append((ri, ei[1], eo[1], er[1], cv))
        log(f"  {ri:6.3f} | {Ci:.5f} {b[0]:.5f} {ei[0]:+6.2f}/{ei[1]:+6.2f} | {Co:.5f} {b[1]:.5f} {eo[0]:+6.2f}/{eo[1]:+6.2f} | "
            f"{Ci/Co:.3f} {b[0]/b[1]:.3f} {er[0]:+6.2f}/{er[1]:+6.2f} | {cv}"
            + ("" if a[2] and b[2] else f"  (not converged; last-20 residual min/max {a[3][0]:.1e}/{a[3][1]:.1e}, {b[3][0]:.1e}/{b[3][1]:.1e})"))
    E = 0.5 * (res[-1][1] + res[-1][2])
    okf = lambda r: abs(r[1] - E) <= 2 and abs(r[2] - E) <= 2 and abs(r[3]) <= 5 and r[4]
    nA = sum(okf(r) for r in res)
    log(f"  E_ch (r_i/gap 95.5, mean of walls) {E:+.2f}%; band {E-2:+.2f}..{E+2:+.2f}")
    log(f"  ranges: Cf_i {min(r[1] for r in res):+.2f}..{max(r[1] for r in res):+.2f}  Cf_o {min(r[2] for r in res):+.2f}.."
        f"{max(r[2] for r in res):+.2f}  ratio {min(r[3] for r in res):+.2f}..{max(r[3] for r in res):+.2f}")
    log(f"  rows inside the R87 gate: {nA} of {len(res)}; outside: " + ", ".join(f"{r[0]:g}" for r in res if not okf(r)))
    out["annulus"] = dict(inside=int(nA), total=len(res), E=E, rows=[[r[0], r[1], r[2], r[3], bool(okf(r))] for r in res])
    log("")
    log("C. Pure Couette, centreline-velocity error %, grid 800 / 1600 (cap W = h per half); lambda 1 (primary) | 1/sqrt2 (B)")
    out["couette"] = {}
    for nm in cou:
        p = PROF[nm]
        x = [RC[(nm, n, wf)] for wf in (1.0, M.LAM_EDGE) for n in M.GRIDS]
        cv = all(c for _, c in x) and M.conv(1 + x[0][0] / 100, 1 + x[1][0] / 100) and M.conv(1 + x[2][0] / 100, 1 + x[3][0] / 100)
        out["couette"][nm] = [x[1][0], x[3][0]]
        log(f"  {nm:12s} Re_tau {p.Re_tau:6.0f} | {x[0][0]:+6.2f} / {x[1][0]:+6.2f} | {x[2][0]:+6.2f} / {x[3][0]:+6.2f} | conv {cv}")
    M.save_json(__file__, out)
    log.save()
