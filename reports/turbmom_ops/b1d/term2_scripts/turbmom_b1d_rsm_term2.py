"""Screen S-TERM2 (reports/turbmom_ops/b1d/screen_term2_plan.md): the published closure's terms on simulated
rotating-channel stresses and budgets.

Run:  python reports/turbmom_ops/b1d/term2_scripts/turbmom_b1d_rsm_term2.py
Needs the CSVs of data/rotating_channel_budgets_kasagi, which are not in the repository (its README says how to rebuild
them). CI therefore does not replay the log beside this file.
Data only: no flow is solved, no constant fitted. Screen-grade, diagnosis only.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "src"))
from turbmom import b1d_rsm as m  # noqa: E402

DATA = os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "data", "rotating_channel_budgets_kasagi")
if not os.path.exists(os.path.join(DATA, "WL1_suction.csv")):
    sys.exit("CANNOT RUN: the CSVs are absent; rebuild them as data/rotating_channel_budgets_kasagi/README.md says")
STATIONS = np.array([0.1, 0.15, 0.2, 0.3])
COMPS = {"uu": (0, 0), "vv": (1, 1), "ww": (2, 2), "uv": (0, 1)}
TERMS = ("pressure", "dissipation", "transport")
# case: (Re_tau of the mean friction velocity, Ro_tau)
CASES = {"WL1": (150.0, 2.5), "WL5": (295.5, 2.5), "WL7": (150.479, 0.0), "WL8": (297.899, 0.0)}
PAIRS = (("WL1", "WL7"), ("WL5", "WL8"))


def load(case, wall):
    return np.genfromtxt(os.path.join(DATA, "%s_%s.csv" % (case, wall)), delimiter=",", names=True)


def blending(yp, L, n):
    """a - L^2 a'' = 1 on 0 < y < y+ of mid-channel, a(0) = 0, a' = 0 at mid-channel; on n uniform cells."""
    h = yp[-1] / n
    y = h * np.arange(1, n + 1)
    c = (np.interp(y, yp, L) / h)**2
    A = np.zeros((3, n))
    A[1] = 1 + 2 * c
    A[0, 1:] = -c[:-1]
    A[2, :-1] = -c[1:]
    A[1, -1] = 1 + c[-1]
    b = np.ones(n)
    for i in range(1, n):                                        # Thomas algorithm
        w = A[2, i - 1] / A[1, i - 1]
        A[1, i] -= w * A[0, i]
        b[i] -= w * b[i - 1]
    x = np.zeros(n)
    x[-1] = b[-1] / A[1, -1]
    for i in range(n - 2, -1, -1):
        x[i] = (b[i] - A[0, i + 1] * x[i + 1]) / A[1, i]
    return np.concatenate([[0.0], y]), np.concatenate([[0.0], x])


def evaluate(case, wall, cells=4000):
    """Model and simulated terms on the file's points away from the wall, in the wall's frame."""
    d = load(case, wall)
    ret, rot = CASES[case]
    ratio = 1.0 if case == "WL5" else d["yp"][-1] / ret          # this file's friction velocity over the mean one
    omega = 0.5 * rot / ret / ratio**2 * (-1.0 if wall == "suction" else 1.0)
    yp = d["yp"]
    dU = np.gradient(d["U"], yp, edge_order=2)
    eps = -0.5 * (d["uu_D"] + d["vv_D"] + d["ww_D"])
    i0 = 1                                                       # drop the wall point
    n = len(yp) - i0
    R = np.zeros((n, 3, 3))
    for name, (i, j) in COMPS.items():
        R[:, i, j] = R[:, j, i] = d[name][i0:]
    k = 0.5 * np.trace(R, axis1=1, axis2=2)
    e = eps[i0:]
    L = m.C["cl"] * np.maximum(k**1.5 / e, m.C["ceta"] / e**0.25)    # nu = 1 in wall units
    ya, a = blending(np.concatenate([[0.0], yp[i0:]]), np.concatenate([[L[0]], L]), cells)
    alpha = np.interp(yp[i0:], ya, a)

    case_ = m.Case("plane", 0.0, 1.0, "wall", "wall", nu=1.0, omega=omega)
    s = m.Solver(case_, n)
    s.n, s.yc = n, yp[i0:]
    q = np.zeros((n, m.NV))
    q[:, 2:8] = m.pack(R)
    q[:, 8], q[:, 9] = e, alpha
    gc = np.zeros((n, m.NV))
    gc[:, 0] = dU[i0:]
    f = s.fields(q, gc)

    G = np.zeros((n, 3, 3))
    G[:, 0, 1] = dU[i0:]
    Om = omega * m.LAM
    P = -(R @ np.swapaxes(G, 1, 2) + G @ np.swapaxes(R, 1, 2))
    F = -2 * (Om @ R + R @ Om.T)
    a3 = (alpha**3)[:, None, None]
    epsij = (1 - a3) * R * (e / k)[:, None, None] + a3 * ((2.0 / 3.0) * e)[:, None, None] * np.eye(3)
    phi = f["src"] - P - F + epsij                               # the routine's src = P + F + phi* - eps_ij

    yy = np.concatenate([[0.0], yp[i0:]])
    D = np.concatenate([[0.0], m.C["cmu"] / m.C["sk"] * f["T"] * R[:, 1, 1]])
    out = {"y_d": d["y_d"][i0:], "alpha": alpha, "eps": e, "P": P, "F": F, "data": d, "i0": i0}
    for name, (i, j) in COMPS.items():
        flux = D * np.gradient(d[name], yp, edge_order=2)
        out[name] = {"pressure": (phi[:, i, j], (d[name + "_PS"] + d[name + "_PD"])[i0:]),
                     "dissipation": (epsij[:, i, j], -d[name + "_D"][i0:]),
                     "transport": (np.gradient(flux, yy, edge_order=2)[i0:], d[name + "_TD"][i0:])}
    # dissipation-rate equation with the simulated eps: imbalance over Ce2 eps / T
    Pk = f["P"]
    T = f["T"]
    ce1 = m.C["ce1"] * (1 + m.C["a1"] * (1 - a3[:, 0, 0]) * Pk / e)
    flux = np.concatenate([[1.0], 1 + m.C["cmu"] / m.C["se"] * T * R[:, 1, 1]]) * np.gradient(eps, yp, edge_order=2)
    lhs = (ce1 * Pk - m.C["ce2"] * e) / T + np.gradient(flux, yy, edge_order=2)[i0:]
    out["scale"] = lhs / (m.C["ce2"] * e / T)
    return out


def at(o, values):
    return np.interp(STATIONS, o["y_d"], values)


def errors(o):
    """e = (model - simulation)/eps at the stations, per component and term."""
    return {c: {t: at(o, (o[c][t][0] - o[c][t][1]) / o["eps"]) for t in TERMS} for c in COMPS}


def fmt(v):
    return " ".join("%+.2f" % x for x in v)


def main():
    print("1. checks: the model's exact production and rotation against the budget columns (largest difference at the "
          "stations over eps), and the blending factor on 2000 against 4000 cells")
    runs = {}
    for case in CASES:
        for wall in (("wall",) if case in ("WL7", "WL8") else ("suction", "pressure")):
            o = evaluate(case, wall)
            runs[(case, wall)] = o
            d, i0 = o["data"], o["i0"]
            worst = 0.0
            for c, (i, j) in COMPS.items():
                for mod, col in ((o["P"][:, i, j], c + "_P"), (o["F"][:, i, j], c + "_R")):
                    worst = max(worst, np.abs(at(o, (mod - d[col][i0:]) / o["eps"])).max())
            coarse = evaluate(case, wall, 2000)
            print("  %-4s %-8s exact terms %.3f | a at stations %s | cells change a by %.4f"
                  % (case, wall, worst, " ".join("%.2f" % v for v in at(o, o["alpha"])),
                     np.abs(at(o, o["alpha"]) - at(coarse, coarse["alpha"])).max()))

    print("\n2. e = (model - simulation)/eps at y/h 0.1, 0.15, 0.2, 0.3")
    E = {key: errors(o) for key, o in runs.items()}
    for key in E:
        print("  %s %s" % key)
        for c in COMPS:
            print("    %-3s " % c + " | ".join("%-11s %s" % (t, fmt(E[key][c][t])) for t in TERMS))

    med = {}
    for wall in ("suction", "pressure"):
        print("\n3. Delta = e(rotating, %s wall) - e(plane channel), stations; [median]" % wall)
        for rot, plane in PAIRS:
            for c in COMPS:
                line = []
                for t in TERMS:
                    delta = E[(rot, wall)][c][t] - E[(plane, "wall")][c][t]
                    med[(wall, rot, c, t)] = float(np.median(delta))
                    line.append("%-11s %s [%+.2f]" % (t, fmt(delta), np.median(delta)))
                print("  %-4s %-3s " % (rot, c) + " | ".join(line))
        sc = [np.median(at(runs[(r, wall)], runs[(r, wall)]["scale"]) - at(runs[(p, "wall")], runs[(p, "wall")]["scale"]))
              for r, p in PAIRS]
        print("  scale equation, median imbalance over Ce2 eps/T, rotating minus plane: WL1 %+.2f, WL5 %+.2f" % tuple(sc))

    print("\n4. the controls against each other, e(WL8) - e(WL7), median")
    for c in COMPS:
        print("  %-3s " % c + " | ".join("%-11s %+.2f" % (t, np.median(E[("WL8", "wall")][c][t] - E[("WL7", "wall")][c][t]))
                                          for t in TERMS))

    print("\n5. the plan's lines, suction wall")
    size, where = {}, {}
    for t in TERMS:
        size[t], where[t] = 0.0, "-"
        for c in COMPS:
            a, b = med[("suction", "WL1", c, t)], med[("suction", "WL5", c, t)]
            if a * b > 0 and min(abs(a), abs(b)) > size[t]:
                size[t], where[t] = min(abs(a), abs(b)), c
    top = max(abs(med[("suction", r, c, t)]) for r, _ in PAIRS for c in COMPS for t in TERMS)
    for t in TERMS:
        print("  %-11s size %.2f (%s); uv median %+.2f (WL1), %+.2f (WL5)"
              % (t, size[t], where[t], med[("suction", "WL1", "uv", t)], med[("suction", "WL5", "uv", t)]))
    order = sorted(TERMS, key=lambda t: -size[t])
    big = [t for t in TERMS if size[t] >= 0.25]
    if big and size[order[0]] >= 2 * size[order[1]]:
        verdict = "named: " + order[0]
    elif len(big) >= 2:
        verdict = "several terms fail: " + ", ".join(big)
    elif top < 0.10:
        verdict = "none fails"
    else:
        verdict = "the data can't say"
    print("  largest |median Delta| %.2f; verdict: %s" % (top, verdict))


if __name__ == "__main__":
    main()
