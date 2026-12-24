"""g1 and c_D of the steady law set on plain shear, the check, and the question at R = 0 (reports/turbmom_ops/b1d/v2_rapid_law.md, section 5, points 1 to 6 fixed beforehand).
Stresses only; no split data."""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import fsolve

from turbmom_v2_rapid_law_form1 import phi, stress_only
from turbmom_v2_rapid_law_state import B, I, M_q, M_rd, linear_theory, parts
from turbmom_v2_rapid_law_steady import G, ISO, KNOWN, Law, data
from turbmom_v2_route_a_screen import sources

L = Law()
AT0 = np.array([.18, -.13, -.15])
SETS = {"SSG, linear part": KNOWN["SSG, linear part"][1:], "LRR": KNOWN["LRR"][1:], "T-ID, slow runs": (0, 0, 1.42, 1.03)}
START = np.r_[.3, -.5, -1., -1., .3, -.6, 0, 0, 0]
OFF = "off"                                               # Q* = 0 imposed exactly (repaired after the audit: the first version used c_Q = 10 000, which didn't solve)


def balance(x, g1, cD, cQ, lam):
    v = L.balance(x, g1, cD, cD if cQ is OFF else cQ, lam)
    return np.r_[v[:6], L.averages(x)[1][6:]] if cQ is OFF else v


def close(F, start):
    y = fsolve(F, start, xtol=1e-11)
    return y if abs(F(y)).max() < 1e-7 else None


def setting(b, lam, cQ=None):
    """g1 and c_D so that b11 - b22 and b12 come out; several starts"""
    found = []
    q = lambda c: c if cQ is None else cQ
    for g, c in ((3., 6.), (3., 3.), (5., 8.), (4., 15.), (2.5, 2.5), (6., 4.)):
        y0 = close(lambda x: balance(x, g, c, q(c), lam), START)

        def F(y):
            f = L.averages(y[:9])[1]
            return np.r_[balance(y[:9], y[9], y[10], q(y[10]), lam), f[0] - f[1] - b[0] + b[1], f[2] - b[2]]
        y = close(F, np.r_[START if y0 is None else y0, g, c])
        if y is not None and not any(abs(y[9:] - f[9:]).max() < 1e-3 for f in found):
            found.append(y)
    return found


def given_stress(b, lam, cD, cQ, start):
    """D and Q* from their balance at given stresses"""
    def F(x):
        f = L.averages(x)[1]
        return np.r_[f[:3] - b - ISO[:3], balance(x, 0, cD, cQ, lam)[3:]]
    x, _, ok, _ = fsolve(F, start, full_output=True, xtol=1e-11)
    return x if abs(F(x)).max() < 1e-7 else None


if __name__ == "__main__":
    mean, sd, v = data()
    b33 = -(v[:, 0] + v[:, 1])
    print("1. g1 and c_D from b11 - b22 = %.3f, b12 = %.3f at P/eps = %.3f" % (mean[0] - mean[1], mean[2], mean[3]))
    keep = {}
    for name, cQ in (("Q* at the same rate", None), ("Q* = 0", OFF)):
        ys = setting(mean, mean[3], cQ)
        if not ys:
            print(f"   {name}: NO SOLUTION from six starts")
        for y in ys:
            b = L.report(y[:9])[0]
            keep.setdefault(name, y)
            print(f"   {name}: g1 {y[9]:.2f}, c_D {y[10]:.2f}; b11 b22 b12 " + " ".join("%+.3f" % x for x in b) + f"; check b33 {-b[0]-b[1]:+.3f}, measured {b33.mean():+.3f}, off by {-b[0]-b[1]-b33.mean():+.3f} (limit {2*b33.std(ddof=1):.3f})")
            print("        its own D less 1/3 (11 22 12) " + " ".join("%+.3f" % x for x in L.report(y[:9])[1]) + "; Q* " + " ".join("%+.3f" % x for x in L.report(y[:9])[2]))
    print("\n2. The same, source by source (Q* at the same rate)")
    per = {}
    for k, s in sources().items():
        s = np.asarray(s, float)
        ys = setting(s, s[3])
        per[k] = ys[0] if ys else None
        print(f"   {k:24s} " + ("no solution" if not ys else "; ".join(f"g1 {y[9]:.2f}, c_D {y[10]:.2f}, b33 {-(L.report(y[:9])[0][:2]).sum():+.3f} (measured {-(s[0]+s[1]):+.3f})" for y in ys)), flush=True)
    print("\n3. Rapid part over S k (11-22, 33, 12) at R = 0, P/eps = 1, stresses " + " ".join("%+.2f" % x for x in AT0) + " put in")
    r = np.array([[AT0[0], AT0[2], 0], [AT0[2], AT0[1], 0], [0, 0, -AT0[0] - AT0[1]]]) + I / 3
    sets = {k: stress_only(r, B(0.), G, (G - G.T) / 2, *c) for k, c in SETS.items()}
    law = {}
    for name, y in keep.items():
        x = given_stress(AT0, 1., y[10], y[10] if name != "Q* = 0" else OFF, y[:9])
        law[name] = None if x is None else L.report(x)[3]
        print(f"   law, {name:20s} " + ("none" if x is None else " ".join("%+.3f" % z for z in law[name])))
    for k, p in sets.items():
        print(f"   {k:25s} " + " ".join("%+.3f" % z for z in p))
    if law.get("Q* at the same rate") is not None:
        main = law["Q* at the same rate"]
        s = dict(linear_theory(0., 4.))
        e1 = []
        for t in (2., 4.):
            m, rr, d, Q = parts(s[t])
            p = L.E.fit(np.array([rr[0, 0], rr[1, 1], rr[0, 1], d[0, 0], d[1, 1], d[0, 1], Q[0, 0, 2], Q[1, 1, 2], Q[0, 1, 2]]), list(range(9)))
            e1.append(abs(phi(L.E.M(p), B(0.)) - phi(m, B(0.))))
        e1 = np.max(e1, 0)
        if law.get("Q* = 0") is None:
            sys.exit("the Q* = 0 term is missing: the rule can't be applied")   # the first version counted it as zero
        eQ = abs(law["Q* = 0"] - main) / 2
        reach = [given_stress(AT0, 1., y[10], y[10], y[:9]) for y in per.values() if y is not None]
        reach = [L.report(x)[3] for x in reach if x is not None]
        eS = np.std(reach, axis=0, ddof=1) if len(reach) > 1 else np.full(3, np.nan)
        total = np.sqrt(e1**2 + eQ**2 + np.nan_to_num(eS)**2 + .007**2)
        for what, e in (("form 1", e1), ("Q* rate", eQ), (f"sources ({len(reach)})", eS), ("all, with 0.007", total)):
            print(f"      uncertainty, {what:16s} " + " ".join("%.3f" % z for z in e))
        worse = []
        for k, p in sets.items():
            n = abs(p - main) / total
            worse.append(n.max() > 2)
            print(f"   law less {k:18s} " + " ".join("%+.3f" % z for z in main - p) + "; over the uncertainty " + " ".join("%.1f" % z for z in n) + ("  DIFFERS" if worse[-1] else "  does not differ"))
        print("   " + ("the law differs from all three sets" if all(worse) else "the law does NOT differ from all three sets: STOP"))
        print("\n4. For information (the frozen rule is silent on two solutions; taking the first found from fixed starts was decided afterwards): each solution with its own source spread")
        ys = setting(mean, mean[3])
        for y, side in zip(sorted(ys, key=lambda y: -y[9]), ("larger g1", "smaller g1")):
            x = given_stress(AT0, 1., y[10], y[10], y[:9])
            own = []
            for z in sources().values():
                z = np.asarray(z, float)
                f = [q for q in setting(z, z[3]) if (q[9] > 5) == (side == "larger g1")]
                g = given_stress(AT0, 1., f[0][10], f[0][10], f[0][:9]) if f else None
                if g is not None:
                    own.append(L.report(g)[3])
            if x is None:
                print(f"   {side}: no state at these stresses")
                continue
            m, e = L.report(x)[3], np.std(own, axis=0, ddof=1) if len(own) > 1 else np.full(3, np.nan)
            t = np.sqrt(e1**2 + (abs(law["Q* = 0"] - m) / 2)**2 + np.nan_to_num(e)**2 + .007**2)
            print(f"   {side}: g1 {y[9]:.2f}, c_D {y[10]:.2f}: " + " ".join("%+.3f" % z for z in m) + f"; spread over {len(own)} sources " + " ".join("%.3f" % z for z in e)
                  + "; largest difference over the uncertainty: " + ", ".join(f"{k} {(abs(p - m) / t).max():.1f}" for k, p in sets.items()))
