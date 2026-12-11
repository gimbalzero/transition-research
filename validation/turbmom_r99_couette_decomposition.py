"""Result 99: Couette deficit decomposition (outer cap, core length excess, near-wall length, core nu_t).

Setup frozen in reports/turbmom_results/R99.md (judge gate: FROZEN WITH LIMITS) before this script existed.
Solver src/turbmom/cpflow.py, D7 constants; cases, DNS construction and targets imported unchanged from
validation/turbmom_r98_couette_oracle.py (D35 F = 2, stride 1, PCHIP in y/h, mirrored; channel held beyond 0.90).
Runs (Lam_u undamped dissipation length; Lam = D(y*) Lam_u; transport length Lam/2; a = 2 LW7):
  DEF  cpflow default D7 (cap W)                         ORA  R98 oracle unchanged (its 2.86 y blend)
  R1   cap="none" (Lam_u = a y)
  R2   Lam_u = (1-w) a y + w Lam_DNS(y),  w = clip((y/h - 0.35)/0.10, 0, 1)
  R3   Lam_u = (1-w98) a y + w98 Lam_DNS(y) for y/h <= 0.10 (w98 = clip((y/h-0.05)/0.05, 0, 1)),
       Lam_DNS(0.10) + a (y - 0.10) beyond
  R4   R1 length with nu_t -> s(y) nu_t everywhere (cpflow nut_scale, reading A); sink unchanged;
       s = (1-w) + w sqrt(k_a,DNS(y)/k_R1(y)), w as R2, k_a PCHIP mirrored, k_R1 from the converged R1 solve of the same
       case and grid (frozen), all at the owning-wall distance y.
Grids n = 800/1600 (yp1 0.3, ret = Re_tau); scored at 1600. Decisive: Couette 509 and 989.
"""
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r98_couette_oracle as R98  # noqa: E402
from turbmom import cpflow as CP  # noqa: E402
from turbmom.klwidth import LW7  # noqa: E402

A_LEN = 2.0 * LW7
GRIDS = (800, 1600)
R98_REF = {("couette509", "DEF"): -16.02, ("couette989", "DEF"): -14.76, ("couette509", "ORA"): -3.88,
           ("couette989", "ORA"): -2.91, ("channel1000", "DEF"): -0.00, ("channel1000", "ORA"): -0.85}
# validation/turbmom_scorecard_unified.log lines 53-56: principle (first column) and k-omega 2006 (last column)
PRINCIPLE = {"couette170": -3.5, "couette258": -3.9, "couette509": -7.0, "couette989": -6.3}
KW2006 = {"couette170": -9.8, "couette258": -10.4, "couette509": -13.3, "couette989": -12.5}
EST = {("couette509", "R1"): -7.3, ("couette989", "R1"): -6.5, ("couette170", "R1"): -4.0, ("couette258", "R1"): -4.3,
       ("couette509", "R2"): -4.1, ("couette989", "R2"): -3.4,
       ("couette170", "R3"): -17.0, ("couette258", "R3"): -10.5,
       ("couette509", "R4"): -6.5, ("couette989", "R4"): -5.7}
PLAN = {"couette509": ("DEF", "ORA", "R1", "R2", "R3", "R4"), "couette989": ("DEF", "ORA", "R1", "R2", "R3", "R4"),
        "couette170": ("DEF", "R1", "R3"), "couette258": ("DEF", "R1", "R3"),
        "channel1000": ("DEF", "ORA", "R1", "R2", "R3")}
DIAG = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
LINES = []


def out(s=""):
    LINES.append(s)
    print(s)


def wcore(y):
    return np.clip((np.asarray(y, float) - 0.35) / 0.10, 0.0, 1.0)


def r2_len(lam_dns):
    def f(y):
        y = np.asarray(y, float); w = wcore(y)
        return (1 - w) * A_LEN * y + w * np.where(w > 0, lam_dns(np.maximum(y, 0.35)), 0.0)
    return f


def r3_len(lam_dns):
    l10 = float(lam_dns(0.10))

    def f(y):
        y = np.asarray(y, float)
        w = np.clip((y - 0.05) / 0.05, 0.0, 1.0)
        near = (1 - w) * A_LEN * y + w * np.where(w > 0, lam_dns(np.clip(y, 0.05, 0.10)), 0.0)
        return np.where(y <= 0.10, near, l10 + A_LEN * (y - 0.10))
    return f


def r4_scale(ka_f, s_r1, k_r1):
    def f(y):
        y = np.asarray(y, float); w = wcore(y)
        km = np.interp(y, s_r1, k_r1)
        ratio = np.where(w > 0, np.sqrt(np.maximum(ka_f(np.maximum(y, 0.35)), 0.0) / np.maximum(km, 1e-300)), 1.0)
        return (1 - w) + w * ratio
    return f


def run(c, n, oracle=None, cap="W", nut_scale=None):
    rt = c["retau"]
    kw = dict(n=n, ret=rt, yp1=0.3, oracle=oracle, cap=cap, nut_scale=nut_scale)
    if c["geom"] == "couette":
        r = CP.solve(rt, mode="tau", U0=0.0, U2=0.0, G=0.0, T1=1.0, **kw)
        vel = float(r["U"][-1, 0]) / 2.0 / np.sqrt(r["tw1"])
    else:
        r = CP.solve(rt, mode="G", U0=0.0, U2=0.0, G=1.0, **kw)
        vel = float(r["Ub"][0]) / np.sqrt(r["tw1"])
    err = 100.0 * ((c["target"] / vel) ** 2 - 1.0)
    return dict(r=r, vel=vel, cf=2.0 / vel**2, err=err)


def main():
    t0 = time.time()
    out("Result 99: Couette deficit decomposition (frozen setup, reports/turbmom_results/R99.md)")
    out(f"a = 2 LW7 = {A_LEN:.6f} (R1, R2, R3, R4); ORA = R98 oracle unchanged (2.86 y in its 0.05-0.10 blend)")
    allc = R98.cases()
    ka_fun = {}
    for tag, c in allc.items():
        hold = 0.90 if c["geom"] == "channel" else None
        ka_fun[tag] = R98.oracle_from(c["beta"], c["ka"], hold=hold)[1]
        out(f"{tag:12s} Re_tau {c['retau']:.3f}; target {c['target_label']} {c['target']:.4f}")

    out("\nUndamped lengths Lam_u/h at y/h (Couette 509 and channel shown; n-independent)")
    pts = np.r_[0.05, DIAG, 0.98]
    out("y/h               " + " ".join(f"{x:6.2f}" for x in pts))
    for tag in ("couette509", "couette989", "channel1000"):
        c = allc[tag]
        for name, f in (("R1", lambda y: A_LEN * np.asarray(y)), ("ORA", c["lam_u"]), ("R2", r2_len(c["lam_dns"])),
                        ("R3", r3_len(c["lam_dns"]))):
            out(f"{tag:12s} {name:4s} " + " ".join(f"{v:6.3f}" for v in f(pts)))

    out("\nSolves (cpflow, yp1 0.3, ret = Re_tau). err = drag error % vs DNS last row; conv = stop test met")
    out(f"{'case':12s} {'run':4s} {'n':>5s} {'vel+':>9s} {'C_f x1e3':>9s} {'err %':>7s} {'it':>5s} {'conv':>5s} "
        f"{'mask':>4s}")
    sols = {}
    for tag, runs in PLAN.items():
        c = allc[tag]
        for n in GRIDS:
            for name in runs:
                if name == "DEF":
                    s = run(c, n)
                elif name == "ORA":
                    s = run(c, n, oracle=c["lam_u"])
                elif name == "R1":
                    s = run(c, n, cap="none")
                elif name == "R2":
                    s = run(c, n, oracle=r2_len(c["lam_dns"]))
                elif name == "R3":
                    s = run(c, n, oracle=r3_len(c["lam_dns"]))
                else:
                    r1 = sols[(tag, "R1", n)]["r"]
                    s = run(c, n, cap="none", nut_scale=r4_scale(ka_fun[tag], r1["s"], r1["k"]))
                sols[(tag, name, n)] = s
                r = s["r"]
                out(f"{tag:12s} {name:4s} {n:5d} {s['vel']:9.4f} {1e3 * s['cf']:9.5f} {s['err']:7.2f} {r['it']:5d} "
                    f"{str(bool(r['converged'])):>5s} {r['mask_off']:4d}")
                if not r["converged"]:
                    out(f"   not converged: last 20 residuals {r['last'][0]:.3e} - {r['last'][1]:.3e}; "
                        f"wall-stress spread {r['spread']:.3e}")

    out("\nGrid convergence of C_f (within 2% between n 800 and 1600; decisive = Couette 509/989 all runs, channel DEF/ORA)")
    conv_ok = True
    for tag, runs in PLAN.items():
        for name in runs:
            a, b = sols[(tag, name, 800)], sols[(tag, name, 1600)]
            d = abs(a["cf"] / b["cf"] - 1)
            ok = d <= 0.02 and a["r"]["converged"] and b["r"]["converged"]
            dec = tag in ("couette509", "couette989") or (tag == "channel1000" and name in ("DEF", "ORA"))
            if dec and not ok:
                conv_ok = False
            out(f"{tag:12s} {name:4s} change {100 * d:6.3f}%  {'converged' if ok else 'UNCONVERGED'}"
                f"{'' if dec else '  (reported only)'}")

    E = {(t, nm): sols[(t, nm, 1600)]["err"] for t, runs in PLAN.items() for nm in runs}

    out("\nReproduction control (n 1600, within 0.1 point of R98)")
    rep_ok = True
    for key, ref in R98_REF.items():
        d = E[key] - ref
        ok = abs(d) <= 0.1
        rep_ok &= ok
        out(f"{key[0]:12s} {key[1]:4s} {E[key]:+7.2f}  R98 {ref:+7.2f}  diff {d:+6.3f}  {'ok' if ok else 'FAIL'}")

    out("\nAll numbers at n 1600 against the baselines: cpflow DEF, scorecard principle, k-omega 2006 "
        "(validation/turbmom_scorecard_unified.log); est = frozen discriminator estimate")
    out(f"{'case':12s} {'run':4s} {'err %':>7s} {'-DEF':>7s} {'-princ':>7s} {'-kw2006':>8s} {'est':>7s} {'-est':>7s}")
    for tag, runs in PLAN.items():
        for nm in runs:
            e = E[(tag, nm)]
            dd = e - E[(tag, "DEF")]
            pr = f"{e - PRINCIPLE[tag]:+7.2f}" if tag in PRINCIPLE else f"{'-':>7s}"
            kw = f"{e - KW2006[tag]:+8.2f}" if tag in KW2006 else f"{'-':>8s}"
            est = EST.get((tag, nm))
            es = (f"{est:+7.1f} {e - est:+7.2f}" if est is not None else
                  (f"{'~R1':>7s} {e - E[(tag, 'R1')]:+7.2f}" if (nm == "R3" and tag in ("couette509", "couette989"))
                   else f"{'':>7s} {'':>7s}"))
            out(f"{tag:12s} {nm:4s} {e:+7.2f} {dd:+7.2f} {pr} {kw} {es}")

    out("\nDiagnostics (n 1600): model nu_t / DNS nu_t and model k at y/h 0.1-0.9; R4 multiplier s")
    out("y/h                    " + " ".join(f"{x:6.2f}" for x in DIAG))
    for tag in ("couette509", "couette989"):
        c = allc[tag]
        nd = np.interp(DIAG, c["beta"], c["nut"])
        for nm in PLAN[tag]:
            r = sols[(tag, nm, 1600)]["r"]
            out(f"{tag:12s} {nm:4s} nut/DNS " + " ".join(f"{v:6.3f}" for v in np.interp(DIAG, r["s"], r["nut"]) / nd))
            out(f"{tag:12s} {nm:4s} k       " + " ".join(f"{v:6.3f}" for v in np.interp(DIAG, r["s"], r["k"])))
        r1 = sols[(tag, "R1", 1600)]["r"]
        sc = r4_scale(ka_fun[tag], r1["s"], r1["k"])(DIAG)
        out(f"{tag:12s} R4   s       " + " ".join(f"{v:6.3f}" for v in sc))

    out("\nQuestion 1 (measurement): cap share DEF - R1 = -(R1 - DEF), points")
    for t in ("couette509", "couette989", "couette170", "couette258", "channel1000"):
        out(f"{t:12s} R1 - DEF {E[(t, 'R1')] - E[(t, 'DEF')]:+6.2f}")

    out("\nReported, not gated")
    for t in ("couette509", "couette989", "couette170", "couette258"):
        out(f"{t:12s} R3 - R1 {E[(t, 'R3')] - E[(t, 'R1')]:+6.2f}")
    for t in ("couette509", "couette989"):
        g = E[(t, "R4")] - E[(t, "R1")]
        out(f"{t:12s} R4 - R1 {g:+6.2f}  (rival E support needs >= +3.0: {'yes' if g >= 3.0 else 'no'})")
    for t in ("couette509", "couette989"):
        d = E[(t, "R1")] - PRINCIPLE[t]
        out(f"{t:12s} R1 - principle {d:+6.2f}  (rival S: agreement within 2.4: {'yes' if abs(d) <= 2.4 else 'no'})")

    out("\nQuestion 2 (decisive): R2 against R1 and ORA, Couette 509 and 989, n 1600")
    sup, rej = [], []
    for t in ("couette509", "couette989"):
        d_ora = E[(t, "R2")] - E[(t, "ORA")]; d_r1 = E[(t, "R2")] - E[(t, "R1")]
        sup.append(abs(d_ora) <= 1.0 and d_r1 >= 2.4); rej.append(d_r1 < 1.5)
        out(f"{t:12s} R2 {E[(t, 'R2')]:+7.2f}  R2 - ORA {d_ora:+6.2f} (|.| <= 1.0: {abs(d_ora) <= 1.0})  "
            f"R2 - R1 {d_r1:+6.2f} (>= 2.4: {d_r1 >= 2.4}; < 1.5: {d_r1 < 1.5})")
    out(f"reproduction control passed: {rep_ok}; decisive runs converged: {conv_ok}")
    if not rep_ok or not conv_ok:
        verdict = "INCONCLUSIVE"
    elif all(sup):
        verdict = "CORE SUPPORTED"
    elif all(rej):
        verdict = "CORE REJECTED"
    else:
        verdict = "MIXED"
    out(f"VERDICT: {verdict}")
    print(f"elapsed {time.time() - t0:.1f} s", file=sys.stderr)
    Path(__file__).with_suffix(".log").write_text("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
