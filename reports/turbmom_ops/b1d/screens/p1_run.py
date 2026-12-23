"""P1: the one run of the lines of ../p1_carrier.md with the IPRM. `--selftest`: made-up inputs only, no flow data. `--run`: the frozen run, only after the judge's yes."""
import csv
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.linalg import expm
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..", "..")
DATA = os.path.join(ROOT, "data")
sys.path.insert(0, HERE)
import p1_iprm as m

I, Z = np.eye(3), np.zeros((3, 3))
SHEAR = Z.copy()
SHEAR[0, 1] = 1.0
C0 = 2 * (1.2 + 1) / 1.2
SETS = {"working": (18, 0.05), "finer directions": (26, 0.05), "half step": (18, 0.025)}
# plain shear, mean over four papers, spread between papers, range of seven sources: ../p1_carrier.md, section 3. b11, b22, b33, b12
MEAN, SPREAD = np.array([0.2047, -0.1531, -0.0516, -0.1552]), np.array([0.0262, 0.0251, 0.0096, 0.0100])
LOW, HIGH, PEPS = np.array([0.167, -0.225, -0.094, -0.165]), np.array([0.319, -0.118, -0.039, -0.141]), 1.6609
four = lambda b: np.array([b[0, 0], b[1, 1], b[2, 2], b[0, 1]])


def ours(rho, kap):
    return dict(rho=rho, kap=kap, C0=C0, Cs=2 + (C0 - 2) / PEPS, Cw=0.0)


# ---------------------------------------------------------------- flows
def plain(c, res=(18, 0.05)):
    """Mean b over S t 15 to 25, largest change between its two halves, eps/k and P/eps at the end, mean n_z^2 and n_x^2 of the eddies."""
    o = m.solve(res[0], np.concatenate([[0], np.arange(15, 26)]), SHEAR, Z, c, epsk0=1 / 2.36, dt=res[1])[1:]
    b = np.array([four(x["b"]) for x in o])
    return b.mean(0), abs(b[:6].mean(0) - b[5:].mean(0)).max(), 1 / o[-1]["epsk"], -2 * b[-1, 3] / o[-1]["epsk"], np.diag(o[-1]["d"])


def rotating(c, R, res=(18, 0.05), held=None, end=14):
    """ln k at S t 0, 1, ... from isotropic turbulence with S k/eps = 18; eps equation on, or eps/k held at the measured value."""
    t = np.arange(0, end + 1.0)
    kw = dict(epsk0=1 / 18) if held is None else dict(epsk=lambda s: 1 / np.interp(s, *held))
    o = m.solve(res[0], t, SHEAR, m.coriolis([0, 0, R / 2]), c, dt=res[1], **kw)
    return np.array([x["lnk"] for x in o]), np.array([four(x["b"]) for x in o])


def pipe(c, St, res=(18, 0.05)):
    """Axes r, theta, z in the frame turning with the fluid. St = S, A, Omega in units of eps/k. Marched to total shear 40."""
    S, A, Om = St
    G = Z.copy()
    G[2, 0], G[1, 0] = S, A
    W, u = m.coriolis([0, 0, Om]), 1 / np.hypot(S, A)
    t = np.array([0, *np.arange(30, 41)]) * u
    o = m.solve(res[0], t, G, W, c, epsk=lambda s: 1.0, dt=res[1] * u, spacing=3 * u, keep=True)[1:]
    b = np.array([x["b"] for x in o])
    v = []
    for x in o:
        n, R = x["state"]
        Rt = R.sum(0)
        source = -((G + W) @ Rt + Rt @ (G + W).T)[1, 2]
        slow = m.rhs(n, R, G, W, 1.0, c)[1].sum(0) - m.rhs(n, R, G, W, 0.0, c)[1].sum(0)
        v.append([-m.rapid_pressure(n, R, 2 * G + W)[1, 2] / source, -slow[1, 2] / source, Rt[1, 2] / Rt[0, 2], Rt[0, 1] / Rt[0, 2], x["d"][2, 2]])
    v = np.array(v)
    return dict(share=v[:, 0].mean(), slow=v[:, 1].mean(), tz=abs(v[:, 2].mean()), rt=abs(v[:, 3].mean()), dzz=v[:, 4].mean(), drift=abs(b[:6].mean(0) - b[5:].mean(0)).max(), b=b.mean(0))


def entry(b0, kind):
    """A start whose stress has anisotropy b0. kind 'strained': isotropic turbulence under a rapid strain without rotation, returned as the strain (a gradient acting for unit time).
    kind 'even': directions evenly spread, R|n = P Q P, returned as Q."""
    ev, X = np.linalg.eigh(b0)
    full = lambda p: X @ np.diag([p[0], p[1], -p[0] - p[1]]) @ X.T
    n, w = m.directions(24)
    if kind == "strained":
        f = lambda p: np.diag(X.T @ m.march(n, w[:, None, None] * m.even(n), [0, 1], full(p), Z, ours(1, 1), epsk=lambda t: 0.0, dt=0.05)[-1]["b"] @ X)[:2] - ev[:2]
    else:
        f = lambda p: np.diag(X.T @ m.tensors(n, w[:, None, None] * squeezed(I + full(p))(n))[1] @ X)[:2] - 1 / 3 - ev[:2]
    s = least_squares(f, [0.01, 0.0], xtol=1e-12, ftol=1e-14, gtol=1e-14)
    assert abs(s.fun).max() < 1e-6, "start not matched"
    Q = I + full(s.x)
    assert kind == "strained" or np.linalg.eigvalsh(Q).min() > 0, "start not realisable"
    return full(s.x) if kind == "strained" else Q


def squeezed(Q):
    def start(n):
        P = I - n[:, :, None] * n[:, None, :]
        return P @ Q @ P / 2
    return start


def strained(E):
    """Start function: isotropic turbulence after the rapid strain E has acted for unit time. The directions are traced back through their linear map, then carried forward exactly."""
    B = expm(E.T)                                                                   # n(0) from n(1): N(1) = exp(-E^T) N(0)

    def start(n):
        n0 = n @ B.T
        w = np.linalg.norm(n0, axis=1)
        n0 = n0 / w[:, None]
        o = m.march(n0, w[:, None, None]**-3 * m.even(n0), [0, 1], E, Z, ours(1, 1), epsk=lambda t: 0.0, dt=0.05, keep=True)[-1]["state"]
        assert abs(o[0] - n).max() < 1e-6
        return o[1]
    return start


def duct(c, t, grad, epsk, b0, kind, res=(18, 0.05)):
    """b at the stations t (inertial axes; grad(t) holds the rotation). Time in units of the largest gradient."""
    g = max(np.linalg.norm(grad(s), 2) for s in t)
    X = entry(b0, kind)
    o = m.solve(res[0], t * g, lambda q: grad(q / g) / g, Z, c, start=strained(X) if kind == "strained" else squeezed(X), epsk=lambda q: epsk(q / g) / g, dt=res[1])
    return np.array([y["b"] for y in o])


# ---------------------------------------------------------------- data (only with --run)
def flow_data():
    sys.path[:0] = [os.path.join(ROOT, "validation"), os.path.join(HERE, "..", "..", "ideas", "inventor", "2026-12-22_stabilised_scripts")]
    import dpipe
    from turbmom_v2_route_a_screen import ducts
    P = {}
    for Re in (1140, 2000):
        for N in (0.25, 0.5, 1, 2, 4):
            q = dpipe.case(Re, N)
            j, tau = (q["y"] > 0.3) & (q["y"] < 0.7), q["k"] / q["eps"]
            P[Re, N] = tuple(float(np.median((f * tau)[j])) for f in (q["dU"], q["dV"] - q["Vr"], q["Vr"]))
    T = os.path.join(DATA, "rotating_homogeneous_shear_brethouwer2005", "energy.csv")
    K, H = {}, {}
    for q in csv.DictReader(open(T)):
        R = float(q["R"])
        K.setdefault(R, {}).setdefault(float(q["St"]), []).append(float(q["k_over_k0"]))
        if q["Sk_over_eps_low"]:
            H.setdefault(R, {}).setdefault(float(q["St"]), []).append((float(q["Sk_over_eps_low"]) + float(q["Sk_over_eps_high"])) / 2)
    K = {R: {t: np.mean(v) for t, v in d.items()} for R, d in K.items()}
    H = {R: (np.array([0.0, *sorted(d)]), np.array([18.0, *(np.mean(d[t]) for t in sorted(d))])) for R, d in H.items()}
    D = {}
    for name, (x, U, r, b, G, comp) in ducts_all(ducts).items():
        t = np.concatenate([[0], np.cumsum(0.5 * (1 / U[1:] + 1 / U[:-1]) * np.diff(x))])
        D[name] = (t, G, r, b, comp)
    return P, K, H, D


def ducts_all(ducts):
    """HOM14 and HOM12 b to d as in the earlier screen, and HOM12 a, read the same way."""
    from turbmom_v2_route_a_screen import table
    out = ducts()
    d = table("agard_ar345_homogeneous/HOM12/hom12a.dat", 8)
    a = d[:, 4] / d[:, 6] - 1 / 3
    out["HOM12a"] = (d[:, 0], d[:, 3], 2 * d[:, 7] / d[:, 6], a[:, None, None] * np.diag([1, -0.5, -0.5]), (d[:, 1], d[:, 2]), [(0, 0)])
    return out


def gradient(t, G):
    if callable(G):
        return G
    D, O = G
    rot = np.array([[0, 0, 0], [0, 0, -1.0], [0, 1.0, 0]])
    return lambda s: np.interp(s, t, D) * np.diag([1, -0.5, -0.5]) + np.interp(s, t, O) * rot


# ---------------------------------------------------------------- jobs
def job(a):
    kind, key, c, res = a[:4]
    try:
        if kind == "plain":
            return a, plain(c, res)
        if kind == "rotating":
            return a, rotating(c, key[0], res, *a[4:])
        if kind == "pipe":
            return a, pipe(c, a[4], res)
        t, G, r, b = a[4]
        return a, duct(c, t, gradient(t, G), lambda s: np.interp(s, t, r), b[0], key[1], res)
    except (AssertionError, np.linalg.LinAlgError, FloatingPointError, ValueError) as e:
        return a, f"no result: {e}"


def residual(p, res=(14, 0.05)):
    return (plain(ours(*np.exp(p)), res)[0] - MEAN) / SPREAD


def fit_from(p0):
    return least_squares(residual, np.log(p0), bounds=(np.log([0.5, 0.01]), np.log([10, 50])), diff_step=0.02, xtol=1e-4, ftol=1e-5)


def fit(ex):
    """rho and kap from plain shear (kap from 0.01 to 50 on a log scale; 0 itself is tried apart)."""
    fits = list(ex.map(fit_from, [(2.2, 8.5), (1, 2), (5, 20)]))
    for p0, f in zip(("2.2, 8.5", "1, 2", "5, 20"), fits):
        print(f"   from {p0}: rho {np.exp(f.x[0]):.3f}, kap {np.exp(f.x[1]):.3f}, objective {2 * f.cost:.3f}")
    f = min(fits, key=lambda f: f.cost)
    sv = np.linalg.svd(f.jac, compute_uv=False)
    print(f"   curvature: singular values of the scaled residuals in ln rho, ln kap: {sv[0]:.2f}, {sv[1]:.3f}")
    return np.exp(f.x)


def selftest():
    """Made-up inputs. Prints no stress that could be compared with a flow."""
    c, bad = ours(1.7, 6.0), 0
    b0 = np.array([[0.05, 0.01, 0], [0.01, -0.03, 0], [0, 0, -0.02]])
    t = np.linspace(0, 0.1, 5)
    G = lambda s: np.array([[4.0, 0, 0], [0, -2, -9], [0, 9, -2.0]])
    for kind in ("strained", "even"):
        x = [duct(c, t, G, lambda s: 20.0, b0, kind, r) for r in ((14, 0.05), (20, 0.05), (14, 0.025))]
        e = abs(x[0][0] - b0).max(), abs(x[0] - x[1]).max(), abs(x[0] - x[2]).max()
        ok = e[0] < 1e-4 and max(e[1:]) < 3e-3
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} duct, start '{kind}': start matched to {e[0]:.0e}; grids differ {e[1]:.0e}; steps differ {e[2]:.0e}")
    # a duct flow with rotation about its own axis and the nonlinear part off must agree with the same flow seen in the turning frame
    a = duct(c, t, G, lambda s: 0.0, b0 * 0 + np.diag([0.06, -0.03, -0.03]), "even", (14, 0.05))[-1]
    q = m.solve(14, t * 9, np.diag([4.0, -2, -2]) / 9, m.coriolis([1.0, 0, 0]), c, start=squeezed(entry(np.diag([0.06, -0.03, -0.03]), "even")), epsk=lambda s: 0.0, dt=0.05)[-1]["b"]
    e = abs(a[0, 0] - q[0, 0])
    bad += e > 1e-4
    print(f"{'ok  ' if e <= 1e-4 else 'FAIL'} duct in fixed axes against the turning frame, axial component: {e:.0e}")
    t0 = time.time()
    x = [pipe(c, (2.0, 0.7, 0.9), r) for r in ((14, 0.05), (20, 0.05))]
    print(f"     pipe with made-up gradients: share differs {abs(x[0]['share'] / x[1]['share'] - 1):.1%}, b differs {abs(x[0]['b'] - x[1]['b']).max():.0e}; {time.time() - t0:.0f} s (a report, not a check)")
    # source, pressure and slow part must add up to the rate of change
    n, w = m.directions(8)
    R = w[:, None, None] * squeezed(I + 0.3 * b0)(n)
    GG, W = np.array([[0, 0, 0], [0.7, 0, 0], [2.0, 0, 0]]), m.coriolis([0, 0, 0.9])
    Rt, L = R.sum(0), GG + W
    lin = m.rhs(n, R, GG, W, 0.0, c)[1].sum(0)
    e = abs(lin + L @ Rt + Rt @ L.T - m.rapid_pressure(n, R, 2 * GG + W)).max()
    bad += e > 1e-14
    print(f"{'ok  ' if e <= 1e-14 else 'FAIL'} source plus rapid pressure gives the linear rate: {e:.0e}")
    return bad


def run():
    P, K, H, D = flow_data()
    inside = lambda v, a, b: bool(a <= v <= b)
    print("P1, screen-grade. Lines: reports/turbmom_ops/b1d/p1_carrier.md. IPRM of Kassinos & Reynolds.\n\n1. Fit on plain shear")
    with ProcessPoolExecutor(4) as ex:
        rho, kap = fit(ex)
        CS = {"fitted": ours(rho, kap), "published": m.PUBLISHED}
        print(f"   fitted set: rho {rho:.3f}, kap {kap:.3f}, C0 {C0:.4f}, Cs {CS['fitted']['Cs']:.4f}")
        J = []
        for cn, c in CS.items():
            for rn, res in SETS.items():
                J.append(("plain", (cn, rn), c, res))
                J += [("rotating", (R, cn, rn, "eps equation"), c, res, None, 14) for R in (0.0, -0.5, -1.0, -1.5, 0.5)]
                J += [("pipe", (k, cn, rn), c, res, St) for k, St in P.items()]
                J += [("duct", (k, s, cn, rn), c, res, v[:4]) for k, v in D.items() for s in ("strained", "even")]
            J += [("rotating", (R, cn, "working", "eps/k measured"), c, SETS["working"], H[R], 14) for R in (0.0, -1.0, -1.5, 0.5) if R in H]
            J += [("rotating", (-1.0, cn, rn, "long"), c, SETS[rn], None, 60) for rn in ("working", "finer directions")]
        X = {(a[0], a[1]): v for a, v in ex.map(job, J)}
    bad = [k for k, v in X.items() if isinstance(v, str)]
    for k in bad:
        print("   NO RESULT", k, X[k])
    for cn in CS:
        print(f"\n2. Lines, {cn} set" + ("" if cn == "fitted" else " (reported, no verdict)"))
        V = {}
        g = lambda kind, *k: X[(kind, k)]
        G3 = list(SETS)

        def line(name, ok, num, text):
            V[name] = "NO VERDICT (numerics)" if not num else "pass" if ok else "FAIL"
            print(f"   {name}: {V[name]}. {text}")

        x = [g("plain", cn, rn) for rn in G3]
        b = x[0][0]
        line("L1", bool(((b >= LOW) & (b <= HIGH)).all()) and x[0][1] < 0.01, max(abs(y[0] - b).max() for y in x) < 0.003,
             "b11, b22, b33, b12 " + " ".join(f"{v:+.3f}" for v in b) + f" (sources {MEAN}); halves differ {x[0][1]:.3f}; S k/eps {x[0][2]:.2f}, P/eps {x[0][3]:.2f}; d {x[0][4].round(3)}; grids and steps differ " + " ".join(f"{abs(y[0] - b).max():.4f}" for y in x[1:]))
        kr = {R: [np.exp(g("rotating", R, cn, rn, "eps equation")[0]) for rn in G3] for R in (0.0, -0.5, -1.0, -1.5, 0.5)}
        near = lambda R, t: max(abs(y[t] / kr[R][0][t] - 1) for y in kr[R][1:]) < 0.02
        k = kr[-1.0][0]
        line("L2", inside(k[14], 2.2, 8.8) and k[14] > k[13], near(-1.0, 14), f"R -1: k(14)/k(0) {k[14]:.2f} (measured {K[-1.0][14.0]:.2f}), k(13) {k[13]:.2f}; grids and steps differ by " + " ".join(f"{abs(y[14] / k[14] - 1):.1%}" for y in kr[-1.0][1:]))
        a, q = kr[0.5][0][8], kr[-1.5][0][8]
        line("L3", inside(a, 0.40, 0.90) and inside(q, 0.24, 0.55), near(0.5, 8) and near(-1.5, 8), f"k(8)/k(0): R +1/2 {a:.2f} (measured {K[0.5][8.0]:.2f}); R -3/2 {q:.2f} ({K[-1.5][8.0]:.2f})")
        pk = {kk: [g("pipe", kk, cn, rn) for rn in G3] for kk in P}
        num = lambda kk, f: max(abs(y[f] - pk[kk][0][f]) for y in pk[kk][1:]) < 0.02 and pk[kk][0]["drift"] < 0.01
        s = [pk[Re, 1][0] for Re in (1140, 2000)]
        line("L4", all(inside(y["share"], 0.80, 1.20) for y in s), all(num((Re, 1), "share") for Re in (1140, 2000)), "[our reading, transport left out] rapid share at N 1: " + ", ".join(f"{y['share']:.2f}" for y in s) + "; slow part " + ", ".join(f"{y['slow']:+.2f}" for y in s))
        s = {kk: pk[kk][0]["tz"] for kk in P if kk[1] != 4}
        line("L5", all(v <= 0.5 for v in s.values()), all(num(kk, "tz") for kk in s), "size of u_theta u_z over u_r u_z: " + ", ".join(f"{Re} N {N}: {v:.2f}" for (Re, N), v in s.items()))
        err = lambda nm, st, rn: np.sqrt(np.mean([(g("duct", nm, st, cn, rn)[1:, i, j] - D[nm][3][1:, i, j])**2 for i, j in D[nm][4]]))
        e = {st: [err("HOM14", st, rn) for rn in G3] for st in ("strained", "even")}
        line("L7", all(v[0] <= 0.0595 for v in e.values()), all(max(abs(y - v[0]) for y in v[1:]) < 0.003 for v in e.values()), "HOM14 rms " + ", ".join(f"start '{st}' {v[0]:.4f}" for st, v in e.items()) + " (published elliptic model 0.0661)")
        out = lambda nm, st, rn: g("duct", nm, st, cn, rn)[-1, 0, 0]
        meas = {p: D["HOM12" + p[0]][3][-1, 0, 0] - D["HOM12" + p[1]][3][-1, 0, 0] for p in ("ba", "dc")}
        e = {(p, st): [out("HOM12" + p[0], st, rn) - out("HOM12" + p[1], st, rn) for rn in G3] for p in ("ba", "dc") for st in ("strained", "even")}
        line("L8", all(inside(v[0] / meas[p], 0.5, 2.0) for (p, st), v in e.items()), all(max(abs(y - v[0]) for y in v[1:]) < 0.003 for v in e.values()),
             "exit uu/q2, rotating minus not: " + ", ".join(f"{p[0]}-{p[1]} '{st}' {v[0]:+.4f} (measured {meas[p]:+.4f})" for (p, st), v in e.items()))
        V8 = [v == "pass" for v in V.values()]
        print(f"   ALL LINES: {'PASS' if all(V8) else 'NOT PASSED'}; stop rule (L1, L2, L4): " + ("fires" if "FAIL" in (V["L1"], V["L2"], V["L4"]) else "does not fire" if all(V[q] == "pass" for q in ("L1", "L2", "L4")) else "no verdict"))
        print("   Reported, no verdict:")
        print("      k(14)/k(0), eps equation on / eps/k measured / simulation at its last time: " + "; ".join(f"R {R:+.1f}: {kr[R][0][14]:.2f} / " + (f"{np.exp(g('rotating', R, cn, 'working', 'eps/k measured')[0][int(max(K[R]))]):.2f} at {max(K[R]):.0f}" if R in H else "-") + (f" / {K[R][max(K[R])]:.2f} at {max(K[R]):.0f}" if R in K else "") for R in kr))
        lo = [g("rotating", -1.0, cn, rn, "long")[0] for rn in ("working", "finer directions")]
        print("      R -1 beyond the data, ln k at S t 14, 20, 30, 40, 60: " + " | ".join(" ".join(f"{y[t]:+.2f}" for t in (14, 20, 30, 40, 60)) for y in lo) + " (two direction sets)")
        print("      pipe, u_r u_theta over u_r u_z, N 0.25 to 4: " + "; ".join(f"{Re}: " + " ".join(f"{pk[Re, N][0]['rt']:.2f}" for N in (0.25, 0.5, 1, 2, 4)) for Re in (1140, 2000)) + "; u_theta u_z over u_r u_z at N 4: " + ", ".join(f"{pk[Re, 4][0]['tz']:.2f}" for Re in (1140, 2000)))
        print("      pipe, d_zz (small: eddies long along the pipe): " + "; ".join(f"{Re}: " + " ".join(f"{pk[Re, N][0]['dzz']:.3f}" for N in (0.25, 0.5, 1, 2, 4)) for Re in (1140, 2000)) + "; drift, largest: " + f"{max(v[0]['drift'] for v in pk.values()):.3f}")
        print("      HOM12 rms: " + ", ".join(f"{nm[-1]} {err(nm, 'strained', 'working'):.4f}/{err(nm, 'even', 'working'):.4f}" for nm in sorted(D) if nm != "HOM14"))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(int(selftest() > 0))
    elif "--run" in sys.argv:
        run()
    else:
        sys.exit("say --selftest or --run")
