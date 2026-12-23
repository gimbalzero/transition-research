"""Screen S-ROT, checks 3 and 4: data only, no flow is solved. Screen-grade.

Run:  python validation/turbmom_screen_rot_data.py
Plan (committed first): reports/turbmom_ops/b1d/screen_rotation_response_plan.md, sections 3 and 4.
"""
import csv
import os

import numpy as np

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
C2LRR, CMU = 0.52, 0.09
SSG = dict(c1=1.7, c1s=0.9, c2=1.05, c3=0.8, c3s=0.65, c4=0.625, c5=0.2, sig=0.856, sd=1.712)
LRR = dict(c1=1.8, c1s=0.0, c2=0.0, c3=0.8, c3s=0.0, c4=0.5 * (18 * C2LRR + 12) / 11,
           c5=0.5 * (-14 * C2LRR + 20) / 11, sig=0.5, sd=0.0)
I3 = np.eye(3)
COMP = {"11": (0, 0), "33": (2, 2), "13": (0, 2)}


def dev(T):
    return T - np.trace(T) / 3 * I3


# ----- check 3 ------------------------------------------------------------------------------------------------------
def states():
    """{(R, series, St): {quantity: value}} of Brethouwer 2005, St >= 4."""
    out = {}
    path = os.path.join(DATA, "rotating_homogeneous_shear_brethouwer2005", "shear.csv")
    for r in csv.DictReader(open(path)):
        if float(r["St"]) >= 4:
            out.setdefault((float(r["R"]), r["series"], int(float(r["St"]))), {})[r["quantity"]] = float(r["value"])
    for v in out.values():                                      # b33 symbols are hidden at some samples of series A
        v.setdefault("b33", -v["b11"] - v.get("b22", float("nan")))
    return out


def tensors3(v, R):
    b = np.diag([v["b11"], -v["b11"] - v["b33"], v["b33"]])
    assert np.isfinite(b).all()
    b[0, 2] = b[2, 0] = v["b13"]
    S = np.zeros((3, 3))
    S[0, 2] = S[2, 0] = 0.5
    W = np.zeros((3, 3))
    W[0, 2], W[2, 0] = 0.5 * (1 + R), -0.5 * (1 + R)
    return 2 * b, S, W


def shapes(a, S, W):
    X = a @ S + S @ a - (2.0 / 3.0) * np.trace(a @ S) * I3
    Y = a @ W.T + W @ a.T
    return X, Y


def rapid(a, S, W, co, c1s, P):
    X, Y = shapes(a, S, W)
    c3 = co["c3"] - co["c3s"] * np.sqrt(np.trace(a @ a))
    return c3 * S + co["c4"] * X + co["c5"] * Y - c1s * P * a


def check3():
    data = states()
    rs = sorted({k[0] for k in data})
    print("=" * 100)
    print("CHECK 3. Published rapid term on Brethouwer 2005 (b and rapid/(S k) as digitised), St >= 4, both series")
    print("P/(S k) = -2 b13. 'SSG+C1*P' is the SSG column with its C1* term, 'SSG' without it; LRR has C1* = 0.")
    cols = (("SSG+C1*P", SSG, SSG["c1s"]), ("SSG", SSG, 0.0), ("LRR", LRR, 0.0))
    for name, co, c1s in cols:
        print("\ncolumn %-9s      |13 error| over St >= 4            mean over St >= 4 (model, data)" % name)
        print("  %5s %3s %9s %9s %9s   %15s %15s %15s" % ("R", "n", "mean", "max", "min", "11", "33", "13"))
        worst, means = 0.0, []
        for R in rs:
            keys = sorted(k for k in data if k[0] == R)
            mod, dat = [], []
            for k in keys:
                v = data[k]
                a, S, W = tensors3(v, R)
                pi = rapid(a, S, W, co, c1s, -2 * v["b13"])
                mod.append([pi[c] for c in COMP.values()])
                dat.append([v["rapid" + n] for n in COMP])
            mod, dat = np.array(mod), np.array(dat)
            e = np.abs(mod[:, 2] - dat[:, 2])
            worst = max(worst, e.max())
            means.append(e.mean())
            pair = "   ".join("%6.3f %6.3f" % (m, d) for m, d in zip(mod.mean(0), dat.mean(0)))
            print("  %5.1f %3d %9.3f %9.3f %9.3f   %s" % (R, len(keys), e.mean(), e.max(), e.min(), pair))
            for ser in "AB":
                sel = [i for i, k in enumerate(keys) if k[1] == ser]
                print("        series %s: mean |13 error| %.3f, signed %+.3f"
                      % (ser, e[sel].mean(), (mod[sel, 2] - dat[sel, 2]).mean()))
        print("  largest |13 error| of all states %.3f; per-R mean error %.3f to %.3f (varies by %.3f)"
              % (worst, min(means), max(means), max(means) - min(means)))

    print("\nEach state solved for its own C3eff = C3 - C3* sqrt(a:a), C4, C5 (C4, C5 from 11 and 33; C3eff from 13;")
    print("R = -1 has no absolute vorticity: C4 by least squares, no C5). Means per R, series pooled.")
    spreads = []
    for label, c1s in (("data as read (C1*P counted as part of the rapid term)", 0.0),
                       ("0.9 (P/Sk) a added back (C1*P taken out, SSG constants)", 0.9)):
        print("\n  %s" % label)
        print("  %5s %9s %9s %9s %9s %11s %11s" % ("R", "C3eff", "C4", "C5", "C3*=0.65", "C5 min", "C5 max"))
        c5_means = []
        for R in rs:
            rows = []
            for k in sorted(k for k in data if k[0] == R):
                v = data[k]
                a, S, W = tensors3(v, R)
                X, Y = shapes(a, S, W)
                t = {n: v["rapid" + n] + c1s * (-2 * v["b13"]) * a[COMP[n]] for n in COMP}
                A = np.array([[X[0, 0], Y[0, 0]], [X[2, 2], Y[2, 2]]])
                rhs = np.array([t["11"], t["33"]])
                if R == -1:
                    c4, c5 = float(np.dot(A[:, 0], rhs) / np.dot(A[:, 0], A[:, 0])), float("nan")
                    c3 = 2 * (t["13"] - c4 * X[0, 2])
                else:
                    c4, c5 = np.linalg.solve(A, rhs)
                    c3 = 2 * (t["13"] - c4 * X[0, 2] - c5 * Y[0, 2])
                rows.append((c3, c4, c5, c3 + 0.65 * np.sqrt(np.trace(a @ a))))
            rows = np.array(rows)
            m = rows.mean(0)
            print("  %5.1f %9.3f %9.3f %9.3f %9.3f %11.3f %11.3f"
                  % (R, m[0], m[1], m[2], m[3], rows[:, 2].min(), rows[:, 2].max()))
            if R != -1:
                c5_means.append(m[2])
        spreads.append(max(c5_means) - min(c5_means))
        print("  C5 spread of the per-R means (R = -1 left out): %.3f" % spreads[-1])
    print("\nsmaller C5 spread of the two: %.3f (line 0.3)" % min(spreads))


# ----- check 4 ------------------------------------------------------------------------------------------------------
def rome(tag, n_rot):
    name = "stats_inn_Retau%s_N%g.dat" % (tag, n_rot)
    a = np.loadtxt(os.path.join(DATA, "rotating_pipe_dns", name), comments="#")
    for line in open(os.path.join(DATA, "rotating_pipe_dns", "summary_all_cases.dat")):
        t = line.split()
        if t and t[0].isdigit() and abs(float(t[1]) - {"180": 180.10, "500": 495.29}[tag]) < 0.1 \
                and float(t[2]) == n_rot and float(t[7]) == 15:
            return a, float(t[8]), float(t[9])
    raise ValueError(name)


def ashton(reb, n_rot):
    path = os.path.join(DATA, "rotating_pipe_ashton2019", "shear.csv")
    p = [(float(r["r_R"]), float(r["value_over_Ub2"])) for r in csv.DictReader(open(path))
         if r["Re_b"] == str(reb) and r["quantity"] == "uw" and float(r["N"]) == n_rot]
    p.sort()
    r, v = np.array(p).T
    r, i = np.unique(r, return_index=True)
    return r, v[i]


def profiles(tag, n_rot):
    """Rome profiles in units of R and u_tau, on the cell centres ordered from the axis to the wall."""
    a, reb, ret = rome(tag, n_rot)
    ubp = reb / (2 * ret)
    yf, yc = a[:, 0] / ret, a[:, 1] / ret
    r = 1 - yc[::-1]
    W, Uz = a[::-1, 2], a[::-1, 4]
    tt, rr, zz = a[::-1, 5]**2, a[::-1, 6]**2, a[::-1, 7]**2
    rz = np.interp(yc, yf, a[:, 8])[::-1]
    dUz = np.interp(yc, yf, a[:, 9])[::-1] * ret                                 # dUz/dr
    V = W + n_rot * ubp * r
    dV = np.gradient(W, r) + n_rot * ubp
    rt = r * np.gradient(W / r, r) / ret                                          # angular momentum balance
    return dict(r=r, W=W, V=V, dV=dV, Uz=Uz, dUz=dUz, rr=rr, tt=tt, zz=zz, rz=rz, rt=rt, ubp=ubp, ret=ret)


def eps_estimate(p, hold):
    r = p["r"]
    P = -(p["rt"] * (p["dV"] - p["V"] / r) + p["rz"] * p["dUz"])
    e = np.maximum(P, 1e-3)
    if hold:
        e = np.where(r < 0.3, np.interp(0.3, r, e), e)
    return e, P


def f1_profile(p, eps, k):
    r, ret = p["r"], p["ret"]
    d = np.maximum(1 - r, 1e-6)
    om = eps / (CMU * k)
    cd = SSG["sd"] * np.maximum(np.gradient(k, r) * np.gradient(om, r), 0) / om
    arg = np.maximum(np.sqrt(k) / (CMU * om * d), 500 / ret / (om * d**2))
    with np.errstate(divide="ignore"):
        third = np.where(cd > 0, 4 * SSG["sig"] * k / (np.maximum(cd, 1e-300) * d**2), np.inf)
    return np.tanh(np.minimum(np.minimum(arg, third), 10)**4)


def moment(p, tz, eps, const, c1star=True):
    """Arrays along r of P, Pi_rapid, Pi_slow(C2), C1 eps a_tz (all the theta-z component). const: 'F1', SSG or LRR."""
    r = p["r"]
    n = len(r)
    k = 0.5 * (p["rr"] + p["tt"] + p["zz"])
    F1 = f1_profile(p, eps, k)
    if const == "F1":
        co = {key: F1 * LRR[key] + (1 - F1) * SSG[key] for key in SSG}
    else:
        co = {key: np.full(n, v) for key, v in const.items()}
    P, Pr, Ps2, C1t, Ps1 = (np.zeros(n) for _ in range(5))
    for i in range(n):
        R = np.array([[p["rr"][i], p["rt"][i], p["rz"][i]], [p["rt"][i], p["tt"][i], tz[i]],
                      [p["rz"][i], tz[i], p["zz"][i]]])
        G = np.zeros((3, 3))
        G[1, 0], G[0, 1], G[2, 0] = p["dV"][i], -p["V"][i] / r[i], p["dUz"][i]
        S, W = 0.5 * (G + G.T), 0.5 * (G - G.T)
        a = R / k[i] - (2.0 / 3.0) * I3
        Pij = -(R @ G.T + G @ R.T)
        Pk = 0.5 * np.trace(Pij)
        conv = p["V"][i] / r[i] * R[0, 2]                                       # (V/r)[J, R] of the theta-z equation
        P[i] = Pij[1, 2] - conv
        c = {key: co[key][i] for key in co}
        c3 = c["c3"] - c["c3s"] * np.sqrt(np.trace(a @ a))
        X, Y = shapes(a, S, W)
        Pr[i] = (c3 * k[i] * S + c["c4"] * k[i] * X + c["c5"] * k[i] * Y
                 - (c["c1s"] * Pk if c1star else 0.0) * a)[1, 2]
        Ps2[i] = c["c2"] * eps[i] * dev(a @ a)[1, 2]
        C1t[i] = c["c1"] * eps[i] * a[1, 2]
    return P, Pr, Ps2, C1t, F1


def integral(r, f):
    x = np.concatenate([[0.0], r, [1.0]])
    y = np.concatenate([[0.0], r**2 * f, [0.0]])
    return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x)))


def check4():
    print("\n" + "=" * 100)
    print("CHECK 4. Moment (r^2) of the u_theta u_z balance, axis to wall. Units R and u_tau. eps is an estimate (plan).")
    print("m = int r^2 (P + Pi_rapid + Pi_slow,C2) / int r^2 C1 eps a_tz. E1: eps = production of k, held inside r/R 0.3;")
    print("E2: not held. share = -int r^2 Pi_rapid / int r^2 P (what the rapid term cancels). need = share for m = 1.")
    for reb, tag in (("5300", "180"), ("19000", "500")):
        for n_rot in (0.5, 1.0):
            p = profiles(tag, n_rot)
            ra, va = ashton(reb, n_rot)
            uw = np.interp(p["r"], ra, va) * p["ubp"]**2
            print("\nRe_b %s (Rome Re_tau0 %s, Re_tau %.1f)  N %g" % (reb, tag, p["ret"], n_rot))
            for sign in (1, -1):
                print("  sign of uw %+d" % sign)
                print("    %-4s %-6s %-6s %8s %8s %8s %8s %8s %8s %9s %9s" % (
                    "eps", "const", "C1*P", "int P", "int Pr", "int Ps2", "int C1", "m", "m(C2=0)", "share", "need"))
                for hold, ename in ((True, "E1"), (False, "E2")):
                    eps, _ = eps_estimate(p, hold)
                    for cname, const in (("F1", "F1"), ("SSG", SSG), ("LRR", LRR)):
                        for c1star in (True, False):
                            P, Pr, Ps2, C1t, F1 = moment(p, sign * uw, eps, const, c1star)
                            I = [integral(p["r"], f) for f in (P, Pr, Ps2, C1t)]
                            m = (I[0] + I[1] + I[2]) / I[3]
                            m0 = (I[0] + I[1]) / I[3]
                            print("    %-4s %-6s %-6s %8.4f %8.4f %8.4f %8.4f %8.2f %8.2f %9.3f %9.3f" % (
                                ename, cname, "with" if c1star else "without", I[0], I[1], I[2], I[3], m, m0,
                                -I[1] / I[0], 1 - (I[3] - I[2]) / I[0]))
                eps, _ = eps_estimate(p, True)
                P, Pr, Ps2, C1t, F1 = moment(p, sign * uw, eps, "F1")
                I = [integral(p["r"], f) for f in (P, Pr, Ps2, C1t)]
                m = (I[0] + I[1] + I[2]) / I[3]
                num = I[0] + I[1]
                print("    E1, F1: factor f on eps (in C1 and C2 terms) giving m = 5: %.3f; m = 1.69: %.3f; m = 0.24: %.3f"
                      % tuple(num / (I[3] * t - I[2]) for t in (5, 1.69, 0.24)))
                use = (p["r"] >= 0.3) & (p["r"] <= 0.7)
                local = (P + Pr + Ps2)[use] / C1t[use]
                print("    local m(r) at r/R 0.3-0.7: median %.2f, range %.2f to %.2f; differs from moment m by %+.0f%%"
                      % (np.median(local), local.min(), local.max(), 100 * (np.median(local) / m - 1)))
                print("    F1 at r/R 0.1, 0.3, 0.5, 0.7, 0.9: " + " ".join(
                    "%.3f" % v for v in np.interp([0.1, 0.3, 0.5, 0.7, 0.9], p["r"], F1)))


def after_the_fact():
    """Added after the results were seen (judge's finding on reports/turbmom_ops/judge/v2_p1_carrier.md; coordinator)."""
    print("\n" + "=" * 100)
    print("COMPUTED AFTER THE FACT. Share of production the rapid term would need to cancel for m = 1 (C1 and C2 terms as")
    print("published), axis to wall, estimated eps, both signs of uw, all three constant sets, E1 and E2.")
    for reb, tag in (("5300", "180"), ("19000", "500")):
        for n_rot in (0.5, 1.0):
            p = profiles(tag, n_rot)
            ra, va = ashton(reb, n_rot)
            uw = np.interp(p["r"], ra, va) * p["ubp"]**2
            need = []
            for sign in (1, -1):
                for hold in (True, False):
                    eps, _ = eps_estimate(p, hold)
                    for const in ("F1", SSG, LRR):
                        P, _, Ps2, C1t, _ = moment(p, sign * uw, eps, const)
                        I = [integral(p["r"], f) for f in (P, Ps2, C1t)]
                        need.append(1 - (I[2] - I[1]) / I[0])
            print("  Re_b %5s N %g: %.2f to %.2f" % (reb, n_rot, min(need), max(need)))


if __name__ == "__main__":
    np.seterr(invalid="raise")
    check3()
    check4()
    after_the_fact()
