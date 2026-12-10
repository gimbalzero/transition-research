"""Result 90, after the decisive pass: wall flows with W = G x planar width (D18), G from the solution's own stress
every iteration (klwidth.solve(wmode="G")), against Result 87's per-wall width (wmode "r87"; pipe R/3 fixed).
A. Pipe regression: solver G for the pipe (expected 2/3) and the bulk velocity (D5 and D7 forms, y* damping).
B. Annulus, Result 87 cases (Orlandi 2025 16 radius ratios; Zhao 2026; Wang 2026), both forms; R87 criterion:
   |C_f err - E_ch| <= 2 points on both walls and C_f ratio within 5%. Grids 800 / 1600.
    python3 -I validation/turbmom_r90_wall.py -> .log
"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np
from turbmom import klwidth as K, data as DT
from turbmom.data import _numeric_rows

GR = (800, 1600)
FORMS = (("d5", 1.5), ("d7", 2.0))
lines = []


def out(s=""):
    lines.append(s); print(s, flush=True)


prof = DT.by_name(DT.load_all())
out("A. PIPE REGRESSION (friction mode, y* damping). Bulk-velocity error % vs DNS, grids 800/1600; G = W_G/(R/2)")
out("case | form | r87 (W = R/3) err 800 1600 | G-mode err 800 1600 | G 800 1600 | change G-r87 (points, 1600)")
worstA = 0.0
for nm, p in prof.items():
    if p.geometry != "pipe":
        continue
    ref = float(p.bulk())
    for form, nx in FORMS:
        a = [K.solve("pipe", p.Re_tau, "tau", n=n, form=form, nexp=nx) for n in GR]
        b = [K.solve("pipe", p.Re_tau, "tau", n=n, form=form, nexp=nx, wmode="G") for n in GR]
        ea = [100 * (r["Ub_plus"] / ref - 1) for r in a]; eb = [100 * (r["Ub_plus"] / ref - 1) for r in b]
        g = [2 * r["W"][0] for r in b]
        worstA = max(worstA, abs(eb[1] - ea[1]))
        cv = all(r["converged"] for r in a + b)
        out(f"  {nm:10s} | {form} | {ea[0]:+7.3f} {ea[1]:+7.3f} | {eb[0]:+7.3f} {eb[1]:+7.3f} | {g[0]:.6f} {g[1]:.6f} | "
            f"{eb[1] - ea[1]:+.4f}" + ("" if cv else "  (NOT CONVERGED)"))
out(f"  largest |change| from the R87/D7 pipe numbers: {worstA:.4f} points (G exact 2/3 = 0.666667)")


def ann(eps, Reb, nexp, n, form, wmode):
    r = (K.solve("annulus", Reb, "bulk", n=n, nexp=nexp, ri=eps, form=form, wmode=wmode) if np.isfinite(eps)
         else K.solve("channel", Reb, "bulk", n=n, nexp=nexp, form=form, wmode=wmode))
    return 2 * r["tw"][0], 2 * r["tw"][1], r["W"][0], r["W"][1], r["converged"]


T = _numeric_rows(ROOT / "data" / "annulus_dns" / "orlandi2025_axial.dat")
ZHAO = [(np.inf, 3000.0, 188, 188), (2.0, 3000.0, 193, 183), (1.0, 3000.0, 198, 183), (0.2, 3000.0, 230, 182)]
WANG = [(np.inf, 2450.0, 157, 157), (2.0, 2450.0, 164, 155), (0.2222, 2450.0, 194, 153), (0.2222, 3062.0, 233, 185)]
out("")
out("B. ANNULUS (bulk mode, y* damping). C_f errors %, grids 800/1600; ratio = C_f,i/C_f,o error % (1600)")
SUM = []
for form, nx in FORMS:
    for wm in ("r87", "G"):
        out(f"form {form} n {nx}, width {wm}")
        out("  Orlandi r_i/gap | Cf_i err 800 1600 | Cf_o err 800 1600 | ratio DNS model err | W_i/gap W_o/gap")
        rows = []
        for ri, al, Rb, Ci, Co in T:
            a = ann(2 * ri, Rb / 2, nx, GR[0], form, wm); b = ann(2 * ri, Rb / 2, nx, GR[1], form, wm)
            ei = (100 * (a[0] / Ci - 1), 100 * (b[0] / Ci - 1)); eo = (100 * (a[1] / Co - 1), 100 * (b[1] / Co - 1))
            er = 100 * ((b[0] / b[1]) / (Ci / Co) - 1)
            ok = abs(a[0] / b[0] - 1) < 0.02 and abs(a[1] / b[1] - 1) < 0.02 and a[4] and b[4]
            rows.append((ri, ei[1], eo[1], er, ok))
            out(f"  {ri:6.3f} | {ei[0]:+6.2f} {ei[1]:+6.2f} | {eo[0]:+6.2f} {eo[1]:+6.2f} | {Ci / Co:.3f} {b[0] / b[1]:.3f} {er:+6.2f}"
                f" | {b[2] / 2:.3f} {b[3] / 2:.3f}" + ("" if ok else "  (NOT CONVERGED)"))
        Ech = 0.5 * (rows[-1][1] + rows[-1][2])
        fi = [r for r in rows if abs(r[1] - Ech) > 2 or abs(r[2] - Ech) > 2 or abs(r[3]) > 5]
        out(f"  E_ch {Ech:+.2f}%; ratio error range {min(r[3] for r in rows):+.2f}..{max(r[3] for r in rows):+.2f};"
            f" outside R87 criterion {len(fi)} of {len(rows)}: " + ", ".join(f"{r[0]:g}" for r in fi)
            + f"; all converged {all(r[4] for r in rows)}")
        thin = [r for r in rows if r[0] <= 0.075]
        out(f"  thin-rod cases (r_i/gap <= 0.075) ratio errors: " + " ".join(f"{r[3]:+.2f}" for r in thin))
        SUM.append((form, wm, Ech, min(r[3] for r in rows), max(r[3] for r in rows), len(fi)))
        for name, grp in (("Zhao 2026", ZHAO), ("Wang 2026", WANG)):
            res = []
            for eps, Reb, Ri, Ro in grp:
                a = ann(eps, Reb, nx, GR[0], form, wm); b = ann(eps, Reb, nx, GR[1], form, wm)
                Ci, Co = 2 * (Ri / Reb) ** 2, 2 * (Ro / Reb) ** 2
                ok = abs(a[0] / b[0] - 1) < 0.02 and abs(a[1] / b[1] - 1) < 0.02
                res.append((eps, 100 * (b[0] / Ci - 1), 100 * (b[1] / Co - 1), 100 * ((b[0] / b[1]) / (Ci / Co) - 1), ok))
            E = 0.5 * (res[0][1] + res[0][2])
            bad = [r for r in res[1:] if abs(r[1] - E) > 2 or abs(r[2] - E) > 2 or abs(r[3]) > 5]
            out(f"  {name}: " + "; ".join(f"eps {r[0]:g} Cf_i {r[1]:+.2f} Cf_o {r[2]:+.2f} ratio {r[3]:+.2f}" + ("" if r[4] else " (NC)") for r in res)
                + f" | outside {len(bad)} of {len(res) - 1}")
out("")
out("SUMMARY Orlandi: form | width | E_ch | ratio error range | cases outside R87 criterion (of 16)")
for f_, wm, E, lo, hi, nb in SUM:
    out(f"  {f_} | {wm:3s} | {E:+.2f} | {lo:+.2f}..{hi:+.2f} | {nb}")
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
