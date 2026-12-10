"""Result 92 (decisive): the region length L_o^2 = 1/2 sum_i T_i^2 (D20) in Result 87's D7-form annulus solver
(klwidth.solve(form="d7", nexp=2, wmode="region")); T_i = G_i x int|tau| dr / max|tau| per layer (Result 90's G),
from the solution's own stress every iteration. Rule and criterion: reports/turbmom_results/R92.md.
A. Regression: channel and pipe (friction mode, DNS set of R87 Part 1): region vs R87 D7 (wmode r87), grids 800/1600.
B. Annulus, Orlandi 2025, 16 radius ratios (bulk mode, Re_b = R_b/2), grids 800/1600: baseline R87 D7 (r87),
   Result 90 (G), region (primary: R87's owner-based y), region with y to the nearest wall (reading B).
    python3 -I validation/turbmom_r92_annulus.py -> .log
"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np
from turbmom import klwidth as K, data as DT
from turbmom.data import _numeric_rows

GR = (800, 1600)
lines = []


def out(s=""):
    lines.append(s); print(s, flush=True)


prof = DT.by_name(DT.load_all())
out("A. REGRESSION (D7 form, n 2, y* damping, friction mode). Bulk-velocity error % vs DNS, grids 800/1600")
out("case | R87 D7 (r87) 800 1600 | region 800 1600 | change region - R87 (points, both grids) | T_1 T_2 (1600)")
worst = 0.0
for nm, p in prof.items():
    if p.geometry not in ("channel", "pipe"):
        continue
    ref = float(p.bulk())
    a = [K.solve(p.geometry, p.Re_tau, "tau", n=n, form="d7", nexp=2.0) for n in GR]
    b = [K.solve(p.geometry, p.Re_tau, "tau", n=n, form="d7", nexp=2.0, wmode="region") for n in GR]
    ea = [100 * (r["Ub_plus"] / ref - 1) for r in a]; eb = [100 * (r["Ub_plus"] / ref - 1) for r in b]
    ch = [eb[i] - ea[i] for i in range(2)]
    worst = max(worst, *map(abs, ch))
    cv = all(r["converged"] for r in a + b)
    out(f"  {nm:12s} | {ea[0]:+7.3f} {ea[1]:+7.3f} | {eb[0]:+7.3f} {eb[1]:+7.3f} | {round(ch[0], 4) + 0.0:+.4f} {round(ch[1], 4) + 0.0:+.4f} | "
        f"{b[1]['T'][0]:.6f} {b[1]['T'][1]:.6f}" + ("" if cv else "  (NOT CONVERGED)"))
out(f"  largest |change| from R87's D7 numbers: {worst:.4f} points (requirement 0.01): {'MET' if worst <= 0.01 else 'MISSED'}")

T = _numeric_rows(ROOT / "data" / "annulus_dns" / "orlandi2025_axial.dat")
VARS = (("R87 D7 (per-wall W, baseline)", dict(wmode="r87")), ("Result 90 (G x planar width per wall)", dict(wmode="G")),
        ("REGION, owner y (primary)", dict(wmode="region")), ("REGION, nearest-wall y (reading B)", dict(wmode="region", ynear=True)))
out("")
out("B. ANNULUS, Orlandi 2025 (bulk mode, D7 form, y* damping). C_f errors %, grids 800/1600; ratio = C_f,i/C_f,o error %")
out("   decisive: thin rod (r_i/gap < 0.125) ratio errors all within 5% and none at r_i/gap >= 0.125 outside 5%: PASS;")
out("   worst thin-rod |error| <= 8.86 (half of R87 D7's 17.71): PARTIAL; else FAIL")
SUM = []
for name, kw in VARS:
    out(f"{name}")
    out("  r_i/gap | Cf_i err 800 1600 | Cf_o err 800 1600 | ratio DNS model err 800 1600 | (r0-r_i)/gap | T_i T_o L_o /gap")
    rows = []
    for ri, al, Rb, Ci, Co in T:
        res = [K.solve("annulus", Rb / 2, "bulk", n=n, nexp=2.0, ri=2 * ri, form="d7", **kw) for n in GR]
        cf = [(2 * r["tw"][0], 2 * r["tw"][1]) for r in res]
        ei = [100 * (c[0] / Ci - 1) for c in cf]; eo = [100 * (c[1] / Co - 1) for c in cf]
        er = [100 * ((c[0] / c[1]) / (Ci / Co) - 1) for c in cf]
        ok = all(abs(cf[0][j] / cf[1][j] - 1) < 0.02 for j in (0, 1)) and all(r["converged"] for r in res)
        b = res[1]
        Tt = (f"{b['T'][0] / 2:.3f} {b['T'][1] / 2:.3f} {b['W'][0] / 2:.3f}" if "T" in b
              else f"  -     -   {b['W'][0] / 2:.3f}/{b['W'][1] / 2:.3f}")
        rows.append((ri, ei[1], eo[1], er[1], ok))
        out(f"  {ri:6.3f} | {ei[0]:+6.2f} {ei[1]:+6.2f} | {eo[0]:+6.2f} {eo[1]:+6.2f} | {Ci / Co:.3f} {cf[1][0] / cf[1][1]:.3f} "
            f"{er[0]:+6.2f} {er[1]:+6.2f} | {(b['r0'] - 2 * ri) / 2:.3f} | {Tt}" + ("" if ok else "  (NOT CONVERGED)"))
    thin = [r for r in rows if r[0] < 0.125]; thick = [r for r in rows if r[0] >= 0.125]
    wt = max(abs(r[3]) for r in thin)
    bad = [r for r in thick if abs(r[3]) > 5]
    verdict = ("PASS" if wt <= 5 and not bad else "PARTIAL" if wt <= 0.5 * 17.71 else "FAIL")
    Ech = 0.5 * (rows[-1][1] + rows[-1][2])
    out(f"  thin-rod ratio errors: " + " ".join(f"{r[3]:+.2f}" for r in thin) + f"; worst |{wt:.2f}|")
    out(f"  r_i/gap >= 0.125 ratio errors {min(r[3] for r in thick):+.2f}..{max(r[3] for r in thick):+.2f}; outside 5%: "
        + (", ".join(f"{r[0]:g}" for r in bad) or "none"))
    out(f"  E_ch (r_i/gap 95.5) {Ech:+.2f}%; all converged {all(r[4] for r in rows)}; decisive criterion: {verdict}")
    SUM.append((name, wt, min(r[3] for r in rows), max(r[3] for r in rows), len(bad), Ech, verdict))
out("")
out("SUMMARY: variant | worst thin-rod |ratio err| | ratio error range | r_i/gap >= 0.125 outside 5% | E_ch | decisive")
for s_ in SUM:
    out(f"  {s_[0]:38s} | {s_[1]:5.2f} | {s_[2]:+.2f}..{s_[3]:+.2f} | {s_[4]} | {s_[5]:+.2f} | {s_[6]}")
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
