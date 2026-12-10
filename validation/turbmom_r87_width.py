"""Result 87: held-out test of the constant-free width W (derivation D5) on the concentric annulus.
Rule (frozen, reports/turbmom_results/R87.md): nu_t = C sqrt(k) L, eps = C_D k^1.5/L, k to the wall,
L = 1.70 D [y^-n + W^-n]^(-1/n), n = 1.5, D = 1 - exp(-y sqrt|tau|/nu / 25.2); W per wall from the stress integral
over the region the wall owns (out to the zero-stress radius). Solver: src/turbmom/klwidth.py.
Part 1: near-wall choice on channel and pipe (vs the D5 patch).  Part 2: annulus (Orlandi 2025; Zhao 2026; Wang 2026).
Part 3: diagnostics n = 1 and n -> inf.  Every number on grids 800 and 1600.
    python validation/turbmom_r87_width.py -> .log
"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
from turbmom import klwidth as K, data as DT
from turbmom.data import _numeric_rows
import turbmom_d4_stage1_wall as M

GR = (800, 1600)
lines = []


def out(s=""):
    lines.append(s); print(s, flush=True)


def conv(a, b):
    return abs(a / b - 1) < 0.02


# ---------------- Part 1: channel and pipe ----------------
prof = DT.by_name(DT.load_all())
out("PART 1. Channel and pipe, bulk-velocity error % vs DNS (grids 800/1600).  n = 1.5")
out("case | to wall, y+ (wall u_tau) | to wall, y* = y sqrt|tau|/nu [CHOSEN] | D5 patch (y+ 60; grid 400/800) | change chosen - patch")
worst = 0.0
for nm, p in prof.items():
    g = p.geometry
    if g not in ("channel", "pipe"):
        continue
    ref = float(p.bulk())
    e = {}
    for dmp in ("wall", "local"):
        v = [100 * (K.solve(g, p.Re_tau, "tau", n=n, damp=dmp)["Ub_plus"] / ref - 1) for n in GR]
        e[dmp] = v
    pa = []
    for n in (400, 800):
        y, U, _ = M.solve(g, p.Re_tau, n, blend=1.5, width=0.5 if g == "channel" else 1 / 3)
        pa.append(100 * (M.bulk(g, y, U, p.Re_tau) / ref - 1))
    ch = e["local"][1] - pa[1]
    if p.Re_tau >= 550:
        worst = max(worst, abs(ch))
    out(f"{nm:12s} | {e['wall'][0]:+6.2f} {e['wall'][1]:+6.2f} | {e['local'][0]:+6.2f} {e['local'][1]:+6.2f} | "
        f"{pa[0]:+6.2f} {pa[1]:+6.2f} | {ch:+5.2f}")
out(f"largest |change| at Re_tau >= 550: {worst:.2f} points (task asked < 0.5)")
out("lower patch heights (D5 solver, grid 400): channel 550 and pipe 1132, error % at y+ 30 / 20 / 10")
for nm in ("channel550", "pipe1132"):
    p = prof[nm]; g = p.geometry; v = []
    for y0 in (30.0, 20.0, 10.0):
        M.Y0 = y0
        y, U, _ = M.solve(g, p.Re_tau, 400, blend=1.5, width=0.5 if g == "channel" else 1 / 3)
        v.append(100 * (M.bulk(g, y, U, p.Re_tau) / float(p.bulk()) - 1))
    M.Y0 = 60.0
    out(f"  {nm}: " + " / ".join(f"{q:+.2f}" for q in v))


# ---------------- Part 2/3: annulus ----------------
def ann(eps, Reb, nexp, n):
    """eps = r_i / half gap; Reb on the half gap. Returns Cf_i, Cf_o, r0 - r_i (half-gap units), W_i, W_o, conv."""
    if np.isfinite(eps):
        r = K.solve("annulus", Reb, "bulk", n=n, nexp=nexp, ri=eps)
    else:
        r = K.solve("channel", Reb, "bulk", n=n, nexp=nexp)
    s0 = r["s"][0]
    return 2 * r["tw"][0], 2 * r["tw"][1], r["r0"] - s0, r["W"][0], r["W"][1], r["converged"], r["last"]


T = _numeric_rows(ROOT / "data" / "annulus_dns" / "orlandi2025_axial.dat")
ZHAO = [(np.inf, 3000.0, 188, 188), (2.0, 3000.0, 193, 183), (1.0, 3000.0, 198, 183), (0.2, 3000.0, 230, 182)]
WANG = [(np.inf, 2450.0, 157, 157), (2.0, 2450.0, 164, 155), (0.2222, 2450.0, 194, 153), (0.2222, 3062.0, 233, 185)]

verdict = {}
for nexp, lab in ((1.5, "TEST n = 1.5"), (1.0, "DIAGNOSTIC n = 1"), (np.inf, "DIAGNOSTIC n -> inf (sharp min)")):
    out("")
    out(f"PART {'2' if nexp == 1.5 else '3'}. Annulus, {lab}.  C_f = 2 tau_w/(rho u_b^2); errors in %; grids 800 / 1600")
    out("Orlandi 2025: r_i/gap | Cf_i DNS model err(800) err(1600) | Cf_o DNS model err(800) err(1600) | ratio DNS model err | (r0-r_i)/gap W_i/gap W_o/gap")
    rows = []
    for ri, al, Rb, Ci, Co in T:
        a = ann(2 * ri, Rb / 2, nexp, GR[0]); b = ann(2 * ri, Rb / 2, nexp, GR[1])
        ei = (100 * (a[0] / Ci - 1), 100 * (b[0] / Ci - 1)); eo = (100 * (a[1] / Co - 1), 100 * (b[1] / Co - 1))
        er = 100 * ((b[0] / b[1]) / (Ci / Co) - 1)
        ok = conv(a[0], b[0]) and conv(a[1], b[1]) and a[5] and b[5]
        rows.append((ri, ei[1], eo[1], er, ok))
        out(f"  {ri:6.3f} | {Ci:.5f} {b[0]:.5f} {ei[0]:+6.2f} {ei[1]:+6.2f} | {Co:.5f} {b[1]:.5f} {eo[0]:+6.2f} {eo[1]:+6.2f} | "
            f"{Ci/Co:.3f} {b[0]/b[1]:.3f} {er:+6.2f} | {b[2]/2:.3f} {b[3]/2:.3f} {b[4]/2:.3f}" + ("" if ok else "  (NOT CONVERGED)"))
    Ech = 0.5 * (rows[-1][1] + rows[-1][2])
    fi = [r for r in rows if abs(r[1] - Ech) > 2 or abs(r[2] - Ech) > 2 or abs(r[3]) > 5]
    out(f"  channel-limit error E_ch (r_i/gap 95.5, mean of walls) = {Ech:+.2f}%; band {Ech-2:+.2f}..{Ech+2:+.2f}")
    out(f"  range: Cf_i {min(r[1] for r in rows):+.2f}..{max(r[1] for r in rows):+.2f}  Cf_o {min(r[2] for r in rows):+.2f}..{max(r[2] for r in rows):+.2f}  ratio {min(r[3] for r in rows):+.2f}..{max(r[3] for r in rows):+.2f}")
    out(f"  cases outside criterion 1: {len(fi)} of {len(rows)}: " + ", ".join(f"{r[0]:g}" for r in fi))
    out(f"  all converged (two grids within 2%): {all(r[4] for r in rows)}")
    verdict[lab] = len(fi) == 0
    for name, grp in (("Zhao 2026 (Re_b 3000)", ZHAO), ("Wang 2026 (Re_f 2450; last row 3062)", WANG)):
        out(f"{name}: eps | Re_tau,i DNS model | Re_tau,o DNS model | Cf_i err  Cf_o err (800/1600) | ratio err")
        res = []
        for eps, Reb, Ri, Ro in grp:
            a = ann(eps, Reb, nexp, GR[0]); b = ann(eps, Reb, nexp, GR[1])
            Ci, Co = 2 * (Ri / Reb) ** 2, 2 * (Ro / Reb) ** 2
            ei = (100 * (a[0] / Ci - 1), 100 * (b[0] / Ci - 1)); eo = (100 * (a[1] / Co - 1), 100 * (b[1] / Co - 1))
            er = 100 * ((b[0] / b[1]) / (Ci / Co) - 1)
            ok = conv(a[0], b[0]) and conv(a[1], b[1])
            res.append((eps, ei[1], eo[1], er))
            out(f"  {eps:6.3f} {Reb:5.0f} | {Ri} {np.sqrt(b[0]/2)*Reb:6.1f} | {Ro} {np.sqrt(b[1]/2)*Reb:6.1f} | "
                f"{ei[0]:+6.2f}/{ei[1]:+6.2f}  {eo[0]:+6.2f}/{eo[1]:+6.2f} | {er:+6.2f}" + ("" if ok else "  (NOT CONVERGED)"))
        E = 0.5 * (res[0][1] + res[0][2])
        bad = [r for r in res[1:] if abs(r[1] - E) > 2 or abs(r[2] - E) > 2 or abs(r[3]) > 5]
        out(f"  channel error E_ch {E:+.2f}%; annular cases outside the criterion: {len(bad)} of {len(res)-1}: " + ", ".join(f"{r[0]:g}" for r in bad))

out("")
out("VERDICT criterion 1 (decisive, n = 1.5, Orlandi 16 cases): " + ("PASS" if verdict["TEST n = 1.5"] else "FAIL"))
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
