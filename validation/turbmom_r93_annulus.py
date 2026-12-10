"""Result 93, held-out set 1: annulus (Result 87's sets and criterion), D7 against D23 (eps_cap = 1) in klwidth's
D7 form (n 2, y* damping, per-wall W, owner-based y). Orlandi 2025 (16 radius ratios, R87 criterion 1: C_f,i and
C_f,o within E_ch +/- 2 points, E_ch = the variant's own error at r_i/gap 95.5, ratio within 5%); reading 1b adds
R87's secondary annular cases (Zhao 3, Wang 3; criterion 2). Grids 800/1600. Rule: reports/turbmom_results/R93.md.
    python validation/turbmom_r93_annulus.py -> .log (+ .json rows for the verdict)"""
import numpy as np
import turbmom_r93_common as R
from turbmom import klwidth as K
from turbmom.data import _numeric_rows


def ann(eps, Reb, n, ec):
    if np.isfinite(eps):
        r = K.solve("annulus", Reb, "bulk", n=n, nexp=2.0, ri=eps, form="d7", eps_cap=ec)
    else:
        r = K.solve("channel", Reb, "bulk", n=n, nexp=2.0, form="d7", eps_cap=ec)
    return 2 * r["tw"][0], 2 * r["tw"][1], r["converged"], r["last"]


log = R.Log(__file__); rows = R.Rows(__file__)
T = _numeric_rows(R.ROOT / "data" / "annulus_dns" / "orlandi2025_axial.dat")
ZHAO = [(np.inf, 3000.0, 188, 188), (2.0, 3000.0, 193, 183), (1.0, 3000.0, 198, 183), (0.2, 3000.0, 230, 182)]
WANG = [(np.inf, 2450.0, 157, 157), (2.0, 2450.0, 164, 155), (0.2222, 2450.0, 194, 153), (0.2222, 3062.0, 233, 185)]
log("C_f = 2 tau_w/(rho u_b^2); errors %; model value on grid 1600, errors on grids 800 / 1600")
for var, ec in R.VARIANTS:
    log("")
    log(f"{var} ({'L_eps = 2 L' if ec is None else '1/L_eps^2 = 1/(2.86 y)^2 + 1/W^2'}). Orlandi 2025:")
    log("r_i/gap | Cf_i DNS model err | Cf_o DNS model err | ratio DNS model err | conv")
    res = []
    for ri, al, Rb, Ci, Co in T:
        a = ann(2 * ri, Rb / 2, R.GRIDS[0], ec); b = ann(2 * ri, Rb / 2, R.GRIDS[1], ec)
        ei = (100 * (a[0] / Ci - 1), 100 * (b[0] / Ci - 1)); eo = (100 * (a[1] / Co - 1), 100 * (b[1] / Co - 1))
        er = (100 * ((a[0] / a[1]) / (Ci / Co) - 1), 100 * ((b[0] / b[1]) / (Ci / Co) - 1))
        cv = R.conv(a[0], b[0]) and R.conv(a[1], b[1]) and a[2] and b[2]
        res.append((ri, ei[1], eo[1], er[1], cv))
        log(f"  {ri:6.3f} | {Ci:.5f} {b[0]:.5f} {ei[0]:+6.2f}/{ei[1]:+6.2f} | {Co:.5f} {b[1]:.5f} {eo[0]:+6.2f}/{eo[1]:+6.2f} | "
            f"{Ci/Co:.3f} {b[0]/b[1]:.3f} {er[0]:+6.2f}/{er[1]:+6.2f} | {cv}"
            + ("" if a[2] and b[2] else f"  (not converged; last-20 residual min/max {a[3][0]:.1e}/{a[3][1]:.1e}, {b[3][0]:.1e}/{b[3][1]:.1e})"))
    E = 0.5 * (res[-1][1] + res[-1][2])
    nin = 0
    for ri, ei, eo, er, cv in res:
        ok = abs(ei - E) <= 2 and abs(eo - E) <= 2 and abs(er) <= 5 and cv
        nin += ok
        rows.add("orlandi", f"{ri:g}", var, ok, ok, [ei - E, eo - E, er], [ei - E, eo - E, er], [ei, eo, er])
    out = [f"{r[0]:g}" for r in res if not (abs(r[1] - E) <= 2 and abs(r[2] - E) <= 2 and abs(r[3]) <= 5 and r[4])]
    log(f"  E_ch (r_i/gap 95.5, mean of walls) {E:+.2f}%; band {E-2:+.2f}..{E+2:+.2f}")
    log(f"  ranges: Cf_i {min(r[1] for r in res):+.2f}..{max(r[1] for r in res):+.2f}  Cf_o {min(r[2] for r in res):+.2f}.."
        f"{max(r[2] for r in res):+.2f}  ratio {min(r[3] for r in res):+.2f}..{max(r[3] for r in res):+.2f}")
    log(f"  rows inside the R87 gate: {nin} of {len(res)}; outside: " + ", ".join(out))
    log(f"  all converged on two grids: {all(r[4] for r in res)}")
    for name, grp in (("zhao", ZHAO), ("wang", WANG)):
        log(f"{var} {name} (reading 1b): eps | Re_tau,i DNS model | Re_tau,o DNS model | Cf_i err Cf_o err (800/1600) | ratio err | conv")
        rr = []
        for eps, Reb, Ri, Ro in grp:
            a = ann(eps, Reb, R.GRIDS[0], ec); b = ann(eps, Reb, R.GRIDS[1], ec)
            Ci, Co = 2 * (Ri / Reb) ** 2, 2 * (Ro / Reb) ** 2
            ei = (100 * (a[0] / Ci - 1), 100 * (b[0] / Ci - 1)); eo = (100 * (a[1] / Co - 1), 100 * (b[1] / Co - 1))
            er = 100 * ((b[0] / b[1]) / (Ci / Co) - 1)
            cv = R.conv(a[0], b[0]) and R.conv(a[1], b[1]) and a[2] and b[2]
            rr.append((eps, ei[1], eo[1], er, cv))
            log(f"  {eps:6.3f} {Reb:5.0f} | {Ri} {np.sqrt(b[0]/2)*Reb:6.1f} | {Ro} {np.sqrt(b[1]/2)*Reb:6.1f} | "
                f"{ei[0]:+6.2f}/{ei[1]:+6.2f} {eo[0]:+6.2f}/{eo[1]:+6.2f} | {er:+6.2f} | {cv}"
                + ("" if a[2] and b[2] else f"  (k iteration not converged to 1e-10; last-20 residual min/max grid 800 "
                   f"{a[3][0]:.1e}/{a[3][1]:.1e}, grid 1600 {b[3][0]:.1e}/{b[3][1]:.1e})"))
        Eg = 0.5 * (rr[0][1] + rr[0][2]); n2 = 0
        for eps, ei, eo, er, cv in rr[1:]:
            ok = abs(ei - Eg) <= 2 and abs(eo - Eg) <= 2 and abs(er) <= 5 and cv
            n2 += ok
            rows.add(name, f"{eps:g}", var, ok, ok,
                     [ei - Eg, eo - Eg, er], [ei - Eg, eo - Eg, er], [ei, eo, er])
        log(f"  channel E_ch {Eg:+.2f}%; annular rows inside: {n2} of {len(rr)-1}")
log.save(); rows.save()
