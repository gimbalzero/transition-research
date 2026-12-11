"""Result 100: R99's Couette core-length share re-checked on tabulated dissipation (Hoyas & Oberlack, Re_tau 1975).

Setup frozen in reports/turbmom_results/R100.md (judge gate: FROZEN WITH LIMITS, judge/R100_gate.md) before this
script existed. Assumption test of ledger #2 / #2b; no rule is proposed.
Solver src/turbmom/cpflow.py, D7 constants; run definitions DEF / R1 / R2 / ORA imported unchanged from
validation/turbmom_r99_couette_decomposition.py (which imports R98's active_length and oracle_from).
  Reproduction control (gate reading A): DEF and ORA on Couette 509/989 and channel 1000, R99 construction, n 1600,
  must match R99's log within 0.1 point, else INCONCLUSIVE.
  Case: Hoyas-Oberlack Couette, driven at Re_tau 1975.309 (turbmom.data), target U_c+ 23.661 (DNS last row).
  Mean/stresses: data/couette_dns/Cou2000.16pi.avg.txt. Dissipation: data/couette_budget_hoyas2024 (k budget =
  1/2 sum uu, vv, ww), converted to mean-file wall units by (Re_tau,budget/Re_tau,mean)^4 exactly as in
  validation/turbmom_d37_couette_ho2000.py (convert=True); lower half only, mirrored about mid-gap by R98.oracle_from.
  Lam_DNS: R98.active_length (D35, F = 2) on the budget grid at stride 1, PCHIP in y/h.
Grids n = 800/1600 (yp1 0.3, ret = Re_tau); scored at 1600.
"""
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r99_couette_decomposition as R99  # noqa: E402
from turbmom.data import load_all  # noqa: E402

R98 = R99.R98
A_LEN = R99.A_LEN
GRIDS = (800, 1600)
BUD = ROOT / "data" / "couette_budget_hoyas2024"
MEAN = ROOT / "data" / "couette_dns" / "Cou2000.16pi.avg.txt"
# validation/turbmom_r99_couette_decomposition.log, n 1600 (reproduction control, gate reading A)
R99_REF = {("couette509", "DEF"): -16.02, ("couette509", "ORA"): -3.88, ("couette989", "DEF"): -14.76,
           ("couette989", "ORA"): -2.91, ("channel1000", "DEF"): -0.00, ("channel1000", "ORA"): -0.85}
# R99 log, n 1600, all four runs (for comparison only)
R99_RUNS = {"couette509": {"DEF": -16.02, "R1": -7.15, "R2": -3.83, "ORA": -3.88},
            "couette989": {"DEF": -14.76, "R1": -6.43, "R2": -3.22, "ORA": -2.91}}
R99_CAP = {"couette509": 8.86, "couette989": 8.32}
R99_CORE = {"couette509": 3.32, "couette989": 3.21}
PRINCIPLE = -2.7   # validation/turbmom_lowre_damping.log:66
KW2006 = -8.9      # validation/turbmom_komega_baseline.log:12
R89_PRIOR = {"R1": -2.86, "DEF": -10.93}   # validation/turbmom_r89_step1.log:15 by R99's conversion (declared prior)
D37_LOWER = (1.013, 1.049, 1.083)          # validation/turbmom_d37_couette_ho2000.log, r_lower at y/h 0.4/0.5/0.6
RUNS = ("DEF", "R1", "R2", "ORA")
DIAG = R99.DIAG
PROF = np.array([0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85,
                 0.90, 0.95])
LINES = []


def out(s=""):
    LINES.append(s)
    print(s)


def load(p):
    """Same parsing as validation/turbmom_d37_couette_ho2000.py (copied: importing that script runs it)."""
    rows = []
    for line in open(p, encoding="utf-8", errors="replace"):
        if line.lstrip().startswith("%") or not line.strip():
            continue
        try:
            rows.append([float(x) for x in line.split()])
        except ValueError:
            pass
    n = max(len(r) for r in rows)
    return np.array([r for r in rows if len(r) == n])


def ho_case():
    bud = {c: load(BUD / f"Cou2000.16pi6pi.{c}.txt") for c in ("uu", "vv", "ww")}
    yb, ypb = bud["uu"][:, 0], bud["uu"][:, 1]
    eps = -0.5 * sum(bud[c][:, 2] for c in bud)                      # stored as a loss (negative)
    m = load(MEAN)
    ym, ypm, U, ur, vr, wr, uv, dU = m.T[:8]
    ret_b = float(np.interp(1.0, yb, ypb))
    ret_m = float(np.interp(1.0, ym, ypm))
    fac = (ret_b / ret_m) ** 4                                         # D37 convert=True
    lower = yb <= 1.0 + 1e-12
    beta_b, eps_b = yb[lower], eps[lower] * fac
    k = 0.5 * (ur**2 + vr**2 + wr**2)                                  # rms columns
    retau_fr, beta, lam, nut_h, ka, kb = R98.active_length(ym, ypm, k, np.abs(uv), dU, beta_b, eps_b)
    lam_u, lam_dns, _ = R98.oracle_from(beta, lam)
    p = {q.name: q for q in load_all()}["couette1975"]
    c = dict(geom="couette", retau=float(p.Re_tau), lam_u=lam_u, lam_dns=lam_dns, beta=beta, lam=lam, nut=nut_h,
             ka=ka, kd=kb, target=float(p.U[-1]), target_label="U_c+ (DNS last row)")
    info = dict(ret_b=ret_b, ret_m=ret_m, fac=fac, retau_fr=retau_fr, npts=len(beta), b0=beta[0], b1=beta[-1],
                ntot=len(yb))
    return c, info


def solve_named(c, name, n):
    if name == "DEF":
        return R99.run(c, n)
    if name == "ORA":
        return R99.run(c, n, oracle=c["lam_u"])
    if name == "R1":
        return R99.run(c, n, cap="none")
    if name == "R2":
        return R99.run(c, n, oracle=R99.r2_len(c["lam_dns"]))
    raise ValueError(name)


def row(tag, name, n, s):
    r = s["r"]
    out(f"{tag:12s} {name:4s} {n:5d} {s['vel']:9.4f} {1e3 * s['cf']:9.5f} {s['err']:7.2f} {r['it']:5d} "
        f"{str(bool(r['converged'])):>5s} {r['mask_off']:4d}")
    if not r["converged"]:
        out(f"   not converged: last 20 residuals {r['last'][0]:.3e} - {r['last'][1]:.3e}; "
            f"wall-stress spread {r['spread']:.3e}")


def main():
    t0 = time.time()
    out("Result 100: R99 Couette core share on tabulated Hoyas-Oberlack dissipation (frozen setup, "
        "reports/turbmom_results/R100.md)")
    out(f"a = 2 LW7 = {A_LEN:.6f}; runs DEF / R1 / R2 / ORA as in R99 (R2 join y/h 0.35-0.45; ORA blend 0.05-0.10)")
    hdr = (f"{'case':12s} {'run':4s} {'n':>5s} {'vel+':>9s} {'C_f x1e3':>9s} {'err %':>7s} {'it':>5s} {'conv':>5s} "
           f"{'mask':>4s}")

    # ---------------- reproduction control (gate reading A) ----------------
    out("\nReproduction control: R99 construction, n 1600, must match R99's log within 0.1 point")
    out(hdr)
    allc = R98.cases()
    rep_ok = True
    rep = {}
    for tag in ("couette509", "couette989", "channel1000"):
        for name in ("DEF", "ORA"):
            s = solve_named(allc[tag], name, 1600)
            rep[(tag, name)] = s
            row(tag, name, 1600, s)
    for key, ref in R99_REF.items():
        e = rep[key]["err"]
        d = e - ref
        ok = abs(d) <= 0.1 and bool(rep[key]["r"]["converged"])
        rep_ok &= ok
        out(f"{key[0]:12s} {key[1]:4s} {e:+7.2f}  R99 {ref:+7.2f}  diff {d:+6.3f}  {'ok' if ok else 'FAIL'}")
    out(f"reproduction control passed: {rep_ok}")
    if not rep_ok:
        out("VERDICT: INCONCLUSIVE (reproduction control failed; Couette 1975 not run)")
        Path(__file__).with_suffix(".log").write_text("\n".join(LINES) + "\n")
        return

    # ---------------- Hoyas-Oberlack Couette 1975 ----------------
    c, info = ho_case()
    tag = "couette1975"
    out("\nHoyas-Oberlack Couette: driven Re_tau %.3f (turbmom.data); target %s %.4f" % (
        c["retau"], c["target_label"], c["target"]))
    out("centre y+: budget file %.1f, mean file %.1f; eps x (ratio)^4 = %.4f; R98.active_length friction_reynolds "
        "%.3f (sets Lam/h)" % (info["ret_b"], info["ret_m"], info["fac"], info["retau_fr"]))
    out("budget rows %d (full gap); lower half used, %d points with y/h %.4f-%.4f; mirrored about mid-gap" % (
        info["ntot"], info["npts"], info["b0"], info["b1"]))
    st = np.array([0.4, 0.5, 0.6])
    rr = c["lam_dns"](st) / (2.86 * st)
    out("check against D37 (r = Lam/(2.86 y), lower half): " + " ".join(
        f"y/h {y:.1f} {v:.3f} (D37 {d:.3f})" for y, v, d in zip(st, rr, D37_LOWER)))

    out("\nLam_DNS/(a y) profile, a = 2 LW7 (PCHIP of the budget-grid values)")
    out("y/h        " + " ".join(f"{x:6.2f}" for x in PROF))
    out("Lam/h      " + " ".join(f"{v:6.3f}" for v in c["lam_dns"](PROF)))
    out("Lam/(a y)  " + " ".join(f"{v:6.3f}" for v in c["lam_dns"](PROF) / (A_LEN * PROF)))
    for t in ("couette509", "couette989"):
        out(f"{t} (R98, Pirozzoli) Lam/(a y) " + " ".join(
            f"{v:6.3f}" for v in allc[t]["lam_dns"](PROF) / (A_LEN * PROF)))

    pts = np.r_[0.05, DIAG, 0.98]
    out("\nUndamped lengths Lam_u/h at y/h (n-independent)")
    out("y/h               " + " ".join(f"{x:6.2f}" for x in pts))
    for name, f in (("R1", lambda y: A_LEN * np.asarray(y)), ("ORA", c["lam_u"]), ("R2", R99.r2_len(c["lam_dns"]))):
        out(f"{tag:12s} {name:4s} " + " ".join(f"{v:6.3f}" for v in f(pts)))

    out("\nSolves (cpflow, yp1 0.3, ret = Re_tau). err = drag error % vs DNS last row; conv = stop test met")
    out(hdr)
    sols = {}
    for n in GRIDS:
        for name in RUNS:
            s = solve_named(c, name, n)
            sols[(name, n)] = s
            row(tag, name, n, s)

    out("\nGrid convergence of C_f (within 2% between n 800 and 1600, every run)")
    conv_ok = True
    for name in RUNS:
        a, b = sols[(name, 800)], sols[(name, 1600)]
        d = abs(a["cf"] / b["cf"] - 1)
        ok = d <= 0.02 and a["r"]["converged"] and b["r"]["converged"]
        conv_ok &= ok
        out(f"{tag:12s} {name:4s} change {100 * d:6.3f}%  {'converged' if ok else 'UNCONVERGED'}")

    E = {nm: sols[(nm, 1600)]["err"] for nm in RUNS}
    out("\nAll numbers at n 1600 (drag error %) against cpflow DEF, the principle couette1975 (-2.7%, "
        "lowre_damping.log:66), k-omega 2006 (-8.9%, komega_baseline.log:12), and R99 (509 / 989)")
    out(f"{'run':4s} {'err %':>7s} {'-DEF':>7s} {'-princ':>7s} {'-kw2006':>8s} {'R99 509':>8s} {'R99 989':>8s} "
        f"{'R89 prior':>9s}")
    for nm in RUNS:
        pr = f"{R89_PRIOR[nm]:+9.2f}" if nm in R89_PRIOR else f"{'-':>9s}"
        out(f"{nm:4s} {E[nm]:+7.2f} {E[nm] - E['DEF']:+7.2f} {E[nm] - PRINCIPLE:+7.2f} {E[nm] - KW2006:+8.2f} "
            f"{R99_RUNS['couette509'][nm]:+8.2f} {R99_RUNS['couette989'][nm]:+8.2f} {pr}")

    out("\nDiagnostics (n 1600): model nu_t / DNS nu_t and model k at y/h 0.1-0.9")
    out("y/h                    " + " ".join(f"{x:6.2f}" for x in DIAG))
    nd = np.interp(DIAG, c["beta"], c["nut"])
    out(f"{tag:12s} DNS  k       " + " ".join(f"{v:6.3f}" for v in np.interp(DIAG, c["beta"], c["kd"])))
    out(f"{tag:12s} DNS  k_a     " + " ".join(f"{v:6.3f}" for v in np.interp(DIAG, c["beta"], c["ka"])))
    for nm in RUNS:
        r = sols[(nm, 1600)]["r"]
        out(f"{tag:12s} {nm:4s} nut/DNS " + " ".join(f"{v:6.3f}" for v in np.interp(DIAG, r["s"], r["nut"]) / nd))
        out(f"{tag:12s} {nm:4s} k       " + " ".join(f"{v:6.3f}" for v in np.interp(DIAG, r["s"], r["k"])))

    out("\nReported, not gated")
    cap = E["DEF"] - E["R1"]
    out(f"cap share DEF - R1 = {cap:+6.2f} points (R99: 509 {-R99_CAP['couette509']:+.2f}, 989 "
        f"{-R99_CAP['couette989']:+.2f}; R89 prior ~ {R89_PRIOR['DEF'] - R89_PRIOR['R1']:+.2f}, not a new "
        f"measurement)")
    out(f"R2 - ORA = {E['R2'] - E['ORA']:+6.2f} points")
    out(f"R1 - principle = {E['R1'] - PRINCIPLE:+6.2f}; R2 - principle = {E['R2'] - PRINCIPLE:+6.2f}")

    d_ora = E["R2"] - E["ORA"]
    d_r1 = E["R2"] - E["R1"]
    out("\nDecisive (Re_tau 1975, n 1600): R2 against R1 and ORA")
    out(f"{tag:12s} R2 {E['R2']:+7.2f}  R2 - ORA {d_ora:+6.2f} (|.| <= 1.0: {abs(d_ora) <= 1.0})  "
        f"R2 - R1 {d_r1:+6.2f} (>= 2.4: {d_r1 >= 2.4}; < 1.5: {d_r1 < 1.5})  "
        f"[R99: 509 {R99_CORE['couette509']:+.2f}, 989 {R99_CORE['couette989']:+.2f}]")
    out(f"reproduction control passed: {rep_ok}; decisive runs converged: {conv_ok}")
    if not conv_ok:
        verdict = "INCONCLUSIVE"
    elif abs(d_ora) <= 1.0 and d_r1 >= 2.4:
        verdict = "CORE SHARE CONFIRMED"
    elif d_r1 < 1.5:
        verdict = "CORE SHARE NOT CONFIRMED"
    else:
        verdict = "MIXED"
    out(f"VERDICT: {verdict}")
    print(f"elapsed {time.time() - t0:.1f} s", file=sys.stderr)
    Path(__file__).with_suffix(".log").write_text("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
