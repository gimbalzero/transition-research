"""D35 test (criterion committed in reports/turbmom_derivations.md, D35, before this script existed).

Active energy implied by the closure's own transport law: k_a = sqrt(F nu_t eps / (C C_D)), nu_t = |uv|/(dU/dy).
F = 2 (D7: transport length = half the dissipation length; log layer k_a+ = 4.17, Lambda_a = 2.86 y, consistent with
the reference below) is the corrected reading; F = 1 is the formula as first written in D35, whose log-layer length
is 1.70 y and so inconsistent with the 2.86 y reference (error found after the first run; both are printed).
Lambda_a = C_D k_a^1.5/eps.  Outer cap L_c,a from 1/Lambda_a^2 = 1/(2.86 y)^2 + 1/L_c,a^2, mean over y/l 0.4-0.6.
Same cases and dissipation as validation/turbmom_wall_budget_dns.py.  No constant is fitted.
"""
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_wall_budget_dns as M

C, CD, A = 0.1374, 0.8371, 2.86
PTS = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])


def caps(mean, bud, F=2.0):
    eta, yplus, k, tau, shear = mean
    retau = M.friction_reynolds(eta, yplus)
    k, tau, shear = (np.interp(PTS, eta, q) for q in (k, tau, shear))
    eps = np.interp(PTS, bud[0], bud[1])
    y = PTS * retau
    nut = tau / shear
    res = {}
    for tag, en in (("k", k), ("ka", np.sqrt(F * nut * eps / (C * CD)))):
        lam = CD * en**1.5 / eps
        v = 1 / lam**2 - 1 / (A * y)**2
        lc = np.where(v > 0, 1 / np.sqrt(np.maximum(v, 1e-30)), np.inf) / retau
        res[tag] = float(np.mean(lc[3:6])) if np.all(np.isfinite(lc[3:6])) else np.inf
        res[tag + "_prof"] = lc
    res["ka/k"] = float(np.mean((res and np.sqrt(F * nut * eps / (C * CD)) / k)[3:6]))
    res["nut"] = float(np.mean(nut[3:6] / retau))
    return retau, res


def main(F=2.0):
    print("F = %g" % F)
    rows = []
    for fam, gen in (("boundary layer", M.schlatter_cases()), ("boundary layer", M.sillero_cases()),
                     ("channel", M.lee_moser_cases()), ("pipe", M.pirozzoli_pipe_cases(1)),
                     ("Couette", M.pirozzoli_couette_cases(1))):
        for name, mean, bud in gen:
            rows.append((fam, name) + caps(mean, bud, F))

    print("mid-layer (y/l 0.4-0.6) means; l = delta99, h, R or Couette half-gap")
    print("%-15s %-26s %7s %8s %8s %7s %9s" % ("family", "case", "Re_tau", "Lc(k)", "Lc(k_a)", "k_a/k", "nu_t/u_tau l"))
    for fam, name, rt, r in rows:
        print("%-15s %-26s %7.0f %8.3f %8.3f %7.3f %9.4f" % (fam, name, rt, r["k"], r["ka"], r["ka/k"], r["nut"]))
    print()
    print("Lc(k_a) profiles at y/l " + " ".join("%5.1f" % v for v in PTS))
    for fam, name, rt, r in rows:
        print("%-26s %s" % (name, " ".join("%5.3f" % v if np.isfinite(v) else "  inf" for v in r["ka_prof"])))
    print()
    ok = True
    for tag in ("k", "ka"):
        for fam in ("channel", "pipe", "boundary layer"):
            d = [(np.log(rt), r[tag]) for f, n, rt, r in rows if f == fam and rt > 450 and np.isfinite(r[tag])]
            x, yv = np.array(d).T
            s = np.polyfit(x, yv, 1)[0]
            print("%-3s %-15s trend per e-fold %+.4f (%d cases)" % (tag, fam, s, len(d)))
            if tag == "ka" and fam in ("channel", "pipe") and abs(s) >= 0.02:
                ok = False
        bl = np.mean([r[tag] for f, n, rt, r in rows if f == "boundary layer" and rt > 1800])
        ch = np.mean([r[tag] for f, n, rt, r in rows if f == "channel" and 900 < rt < 1100])
        pi = np.mean([r[tag] for f, n, rt, r in rows if f == "pipe" and 1800 < rt < 2200])
        print("%-3s channel(1000)/BL(1990) %.3f   pipe(2000)/BL(1990) %.3f" % (tag, ch / bl, pi / bl))
        if tag == "ka" and not (0.87 <= ch / bl <= 1.15 and 0.87 <= pi / bl <= 1.15):
            ok = False
    co = [r["ka"] for f, n, rt, r in rows if f == "Couette"]
    print("Couette Lc(k_a): " + " ".join("%.3f" % v for v in co))
    print()
    print("D35 criterion (i)+(ii): %s;  (iii) Couette cap finite in %d of %d cases" % (
        "MET" if ok else "NOT MET", sum(np.isfinite(co)), len(co)))


if __name__ == "__main__":
    main(float(sys.argv[1]) if len(sys.argv) > 1 else 2.0)
