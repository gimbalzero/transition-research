"""P1: the lines of ../p1_carrier.md with the IPRM (Kassinos & Reynolds). Stages, each committed before the next:
--selftest  made-up inputs only, no flow data
--check     the authors' own model table for plain shear (code check; ../p1_carrier.md, section 3a)
--fit       rho and kap on plain shear; writes ../../constants/drafts/iprm_p1.json
--run       all lines, once, with the committed constants. Finished jobs are kept in a cache file, so a broken run goes on where it stopped (jobs don't depend on each other)."""
import csv
import json
import pickle
import os
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed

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
SETS = {"working": (26, 0.1), "finer directions": (38, 0.1), "half step": (26, 0.05)}
PIPE_SETS = {"working": (14, 0.1), "finer directions": (20, 0.1)}                      # reported lines only; long runs at high rates
REGISTRY = os.path.join(HERE, "..", "..", "constants", "drafts", "iprm_p1.json")
# plain shear, mean over four papers, spread between papers, range of seven sources: ../p1_carrier.md, section 3. b11, b22, b33, b12
MEAN, SPREAD = np.array([0.2047, -0.1531, -0.0516, -0.1552]), np.array([0.0262, 0.0251, 0.0096, 0.0100])
LOW, HIGH, PEPS = np.array([0.167, -0.225, -0.094, -0.165]), np.array([0.319, -0.118, -0.039, -0.141]), 1.6609
four = lambda b: np.array([b[0, 0], b[1, 1], b[2, 2], b[0, 1]])


def ours(rho, kap):
    return dict(rho=rho, kap=kap, C0=C0, Cs=2 + (C0 - 2) / PEPS, Cw=0.0)


LINEAR = "linear theory"                                                             # in place of a constant set: nonlinear part off
NONE = ours(1.0, 1.0)


def driven(c, **kw):
    """Constants and driving for a set, or for linear theory (eps/k = 0)."""
    return (NONE, dict(epsk=lambda t: 0.0)) if c == LINEAR else (c, kw)


# ---------------------------------------------------------------- flows
def plain(c, res=SETS["working"]):
    """Over S t 15 to 25: mean b, largest change between the two halves, mean S k/eps, mean P/eps, mean diagonal of d."""
    c, kw = driven(c, epsk0=1 / 2.36)
    o = m.solve(res[0], np.concatenate([[0], np.arange(15, 26)]), SHEAR, Z, c, dt=res[1], **kw)[1:]
    b, e = np.array([four(x["b"]) for x in o]), np.array([max(x["epsk"], 1e-30) for x in o])
    return b.mean(0), abs(b[:6].mean(0) - b[5:].mean(0)).max(), (1 / e).mean(), (-2 * b[:, 3] / e).mean(), np.mean([np.diag(x["d"]) for x in o], 0)


def rotating(c, R, res=SETS["working"], held=None, end=14):
    """ln k at S t 0, 1, ... from isotropic turbulence with S k/eps = 18; eps equation on, or eps/k held at the measured value."""
    t = np.arange(0, end + 1.0)
    c, kw = driven(c, **(dict(epsk0=1 / 18) if held is None else dict(epsk=lambda s: 1 / np.interp(s, *held))))
    o = m.solve(res[0], t, SHEAR, m.coriolis([0, 0, -R / 2]), c, dt=res[1], **kw)
    return np.array([x["lnk"] for x in o]), np.array([four(x["b"]) for x in o])


def pipe(c, St, res=SETS["working"]):
    """Axes r, theta, z in the frame turning with the fluid. St = S, A, Omega in units of eps/k. Marched to total shear 40."""
    S, A, Om = St
    G = Z.copy()
    G[2, 0], G[1, 0] = S, A
    W, u = m.coriolis([0, 0, Om]), 1 / np.hypot(S, A)
    t = np.array([0, *np.arange(30, 41)]) * u
    c, kw = driven(c, epsk=lambda s: 1.0)
    o = m.solve(res[0], t, G, W, c, dt=res[1] * u, spacing=3 * u, keep=True, **kw)[1:]
    b = np.array([x["b"] for x in o])
    v = []
    for x in o:
        n, R = x["state"]
        Rt = R.sum(0)
        source, wide = -(2 * Om + A) * Rt[0, 2], -((G + W) @ Rt + Rt @ (G + W).T)[1, 2]                     # without and with S u_r u_theta
        slow = (m.rhs(n, R, G, W, kw["epsk"](0), c)[1].sum(0) - m.rhs(n, R, G, W, 0.0, c)[1].sum(0))[1, 2]   # slow pressure and loss together
        rapid = m.rapid_pressure(n, R, 2 * G + W)[1, 2]
        v.append([-rapid / source, -slow / source, -rapid / wide, -slow / wide, Rt[1, 2] / Rt[0, 2], Rt[0, 1] / Rt[0, 2], x["d"][2, 2]])
    v = np.array(v)
    return dict(share=v[:, 0].mean(), slow=v[:, 1].mean(), share2=v[:, 2].mean(), slow2=v[:, 3].mean(), tz=abs(v[:, 4].mean()), rt=abs(v[:, 5].mean()), dzz=v[:, 6].mean(),
                drift=abs(b[:6].mean(0) - b[5:].mean(0)).max(), b=b.mean(0))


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


def duct(c, t, grad, epsk, b0, kind, res=SETS["working"]):
    """b at the stations t (inertial axes; grad(t) holds the rotation). Time in units of the largest gradient."""
    g = max(np.linalg.norm(grad(s), 2) for s in t)
    X = entry(b0, kind)
    c, kw = driven(c, epsk=lambda q: epsk(q / g) / g)
    o = m.solve(res[0], t * g, lambda q: grad(q / g) / g, Z, c, start=strained(X) if kind == "strained" else squeezed(X), dt=res[1], **kw)
    return np.array([y["b"] for y in o])


def stress_model():
    """The published elliptic stress model away from walls (functions of the earlier screen), on the same flows: dict of functions."""
    sys.path.insert(0, os.path.join(ROOT, "validation"))
    import turbmom_v2_route_a_screen as t

    def grow(R, x0, end, held=None):
        C = np.array([[0, R, 0], [-R, 0, 0], [0, 0, 0]]) / 2
        b, x, k, out, h = np.zeros((3, 3)), x0, 0.0, [], 0.01
        ks = []

        def f(b, x):
            p = -2 * b[0, 1]
            return t.rate(b, SHEAR + C, x, t.PUB) - (C @ b + b @ C.T), (0.44 * p - 0.83 * x) * x, p - x
        for i in range(int(round(end / h)) + 1):
            if i % 100 == 0:
                out.append(four(b)), ks.append(k)
            a = f(b, x)
            q = f(b + h / 2 * a[0], x + h / 2 * a[1])
            b, x, k = b + h * q[0], x + h * q[1], k + h * q[2]
        return np.array(ks), np.array(out)

    def along(times, grad, epsk, b0):
        return t.march(b0, times, grad, epsk, t.PUB, 40)
    return dict(grow=grow, along=along)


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
        D[name] = (t, G(0.0) if callable(G) else G, r, b, comp)                      # HOM14: a constant gradient
    return P, K, H, D


def ducts_all(ducts):
    """HOM14 and HOM12 b to d as in the earlier screen, and HOM12 a, read the same way."""
    from turbmom_v2_route_a_screen import table
    out = ducts()
    d = table("agard_ar345_homogeneous/HOM12/hom12a.dat", 8)
    a = d[:, 4] / d[:, 6] - 1 / 3
    out["HOM12a"] = (d[:, 0], d[:, 3], 2 * d[:, 7] / d[:, 6], a[:, None, None] * np.diag([1, -0.5, -0.5]), (d[:, 1], d[:, 2]), [(0, 0)])
    return out


def gradient(t, G, spin=1.0):
    if isinstance(G, np.ndarray):
        return lambda s: G
    D, O = G
    O = spin * np.asarray(O)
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
        return a, duct(c, t, gradient(t, G, 0.0 if "no rotation" in key else 1.0), lambda s: np.interp(s, t, r), b[0], key[1], res)
    except (AssertionError, np.linalg.LinAlgError, FloatingPointError, ValueError) as e:
        return a, f"no result: {e}"


def residual(p, res=SETS["working"]):
    return (plain(ours(*np.exp(p)), res)[0] - MEAN) / SPREAD


def fit_from(p0):
    return least_squares(residual, np.log(p0), bounds=(np.log([0.5, 0.01]), np.log([10, 50])), method="trf", diff_step=0.03, xtol=1e-3, ftol=1e-4)


def fit():
    """rho (0.5 to 10) and kap (0.01 to 50) from plain shear, on a log scale; kap = 0 is tried apart. Writes the registry."""
    print("P1, fit of the IPRM's two constants on homogeneous shear without rotation; objective and data: ../p1_carrier.md, section 3")
    with ProcessPoolExecutor(4) as ex:
        fits = list(ex.map(fit_from, [(2.2, 8.5), (1, 2), (5, 20)]))
    for p0, f in zip(("2.2, 8.5", "1, 2", "5, 20"), fits):
        print(f"   from {p0}: rho {np.exp(f.x[0]):.4f}, kap {np.exp(f.x[1]):.4f}, objective {2 * f.cost:.4f}, residuals {f.fun.round(2)}, {f.nfev} steps, {f.message}")
    f = min(fits, key=lambda f: f.cost)
    print(f"   curvature: singular values of the scaled residuals in ln rho, ln kap: " + ", ".join(f"{v:.3f}" for v in np.linalg.svd(f.jac, compute_uv=False)) + "; right vectors " + str(np.linalg.svd(f.jac)[2].round(2).tolist()))
    pub = (plain(m.PUBLISHED)[0] - MEAN) / SPREAD
    print(f"   published set: objective {pub @ pub:.4f}; kap = 0 with the best rho: objective {np.sum(((plain(ours(np.exp(f.x[0]), 0.0))[0] - MEAN) / SPREAD)**2):.4f}")
    c = ours(*np.round(np.exp(f.x), 4))
    x = plain(c)
    print(f"   fitted: rho {c['rho']:.4f}, kap {c['kap']:.4f}, C0 {c['C0']:.4f}, Cs {c['Cs']:.4f}; b11, b22, b33, b12 {x[0].round(4)}; P/eps over S t 15 to 25 {x[3]:.3f}; S k/eps {x[2]:.2f}")
    src = "homogeneous shear without rotation, four papers (b1d/p1_carrier.md, section 3)"
    reg = {"rule": "IPRM, package P1 (homogeneous turbulence only)", "status": "draft; screen-grade; not a rule of the scorecard", "constants": [
        {"name": "C0", "value": c["C0"], "class": "measured", "source": "decay of isotropic turbulence, exponent 1.2 (published value, no data held): 2 (1.2 + 1)/1.2"},
        {"name": "Cs", "value": c["Cs"], "class": "fitted", "source": f"P/eps {PEPS} in {src}: 2 + (C0 - 2)/(P/eps)"},
        {"name": "rho", "value": c["rho"], "class": "fitted", "source": src}, {"name": "kap", "value": c["kap"], "class": "fitted", "source": src},
        {"name": "Cw", "value": 0.0, "class": "chosen", "source": "published term deleted (C6)"},
        {"name": "form of C1 to C3 and C5", "value": None, "class": "chosen", "source": "Kassinos & Reynolds 1996, eqs. 32, 37, 40"}]}
    json.dump(reg, open(REGISTRY, "w"), indent=1)


def check():
    """Code check against the authors' own model table; limits written in ../p1_carrier.md, section 3a, before this was run."""
    x = plain(m.PUBLISHED)
    rr = x[0] + np.array([1 / 3, 1 / 3, 1 / 3, 0])
    table, bad = np.array([0.59, 0.16, 0.25, -0.16]), 0
    print("Code check: published constants, start S k/eps 2.36, against Table 1 of Kassinos & Reynolds 1996, model column only")
    for n, a, b in zip(("r11", "r22", "r33", "r12"), rr, table):
        ok = abs(a - b) <= 0.0101
        bad += not ok
        print(f"   {'ok  ' if ok else 'FAIL'} {n} {a:.4f}, printed {b:.2f} (limit 0.01)")
    closed = (m.PUBLISHED["C0"] - 2 + 2 * m.PUBLISHED["Cw"] * x[2] * np.sqrt(x[4][2])) / (m.PUBLISHED["Cs"] - 2)
    ok = abs(x[3] / closed - 1) <= 0.01
    bad += not ok
    print(f"   {'ok  ' if ok else 'FAIL'} P/eps {x[3]:.3f} against the closed form at this S k/eps and d33 {closed:.3f} (limit 1%); printed 1.86, which the printed equations can't give")
    print(f"   S k/eps {x[2]:.2f}, printed 5.97 (reported only: it follows from P/eps and r12); halves differ {x[1]:.4f}")
    return bad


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


def run(cache):
    P, K, H, D = flow_data()
    sm = stress_model()
    inside = lambda v, a, b: bool(a <= v <= b)
    val = {q["name"]: q["value"] for q in json.load(open(REGISTRY))["constants"]}
    CS = {"fitted": {k: val[k] for k in m.FITTED_NAMES}, "published": m.PUBLISHED, LINEAR: LINEAR}
    print("P1, screen-grade; not evidence for a law. Lines: reports/turbmom_ops/b1d/p1_carrier.md. IPRM of Kassinos & Reynolds. Fitted set: " + ", ".join(f"{k} {v:.4f}" for k, v in CS["fitted"].items()))
    J, RS = [], (0.0, -0.5, -1.0, -1.5, 0.5)
    for cn, c in CS.items():
        for rn, res in SETS.items():
            if cn == LINEAR and rn == "half step":
                continue
            J.append(("plain", (cn, rn), c, res))
            J += [("rotating", (R, cn, rn, "eps equation"), c, res, None, 14) for R in RS]
            J += [("duct", (k, s, cn, rn), c, res, v[:4]) for k, v in D.items() for s in ("strained", "even")]
        J += [("duct", (k, s, cn, "working", "no rotation"), c, SETS["working"], D[k][:4]) for k in ("HOM12b", "HOM12d") for s in ("strained", "even")]
        J += [("pipe", (k, cn, rn), c, PIPE_SETS[rn], St) for k, St in P.items() for rn in (("working", "finer directions") if cn == "fitted" else ("working",))]
        if cn != LINEAR:
            J += [("rotating", (R, cn, "working", "eps/k measured"), c, SETS["working"], H[R], 14) for R in RS if R in H]
            J += [("rotating", (-1.0, cn, rn, "long"), c, SETS[rn], None, 60) for rn in ("working", "finer directions")]
    strip = lambda a: (a[0], a[1])
    X = pickle.load(open(cache, "rb")) if os.path.exists(cache) else {}
    J.sort(key=lambda a: a[0] == "pipe")                                             # verdict lines first
    todo = [a for a in J if strip(a) not in X]
    with ProcessPoolExecutor(4) as ex:
        for f in as_completed([ex.submit(job_named, a) for a in todo]):
            a, v = f.result()
            X[a] = v
            with open(cache + ".new", "wb") as f:
                pickle.dump(X, f)
            os.replace(cache + ".new", cache)
    for k, v in X.items():
        if isinstance(v, str):
            print("   NO RESULT", k, v)
    g = lambda kind, *k: X[(kind, k)]
    lost = lambda *v: any(isinstance(x, str) for x in v)
    G3 = list(SETS)
    lin = lambda kind, *k: X.get((kind, k))
    err = lambda B, nm: np.sqrt(np.mean([(B[1:, i, j] - D[nm][3][1:, i, j])**2 for i, j in D[nm][4]]))
    pub = {nm: sm["along"](v[0], gradient(v[0], v[1]), lambda s, v=v: np.interp(s, v[0], v[2]), v[3][0]) for nm, v in D.items()}
    kp = {R: np.exp(sm["grow"](R, 1 / 18, 14)[0]) for R in RS}
    meas = {p: D["HOM12" + p[0]][3][-1, 0, 0] - D["HOM12" + p[1]][3][-1, 0, 0] for p in ("ba", "dc")}
    for cn in ("fitted", "published"):
        print(f"\n== {cn} set" + ("" if cn == "fitted" else " (reported, no verdict)") + ". Beside each line: linear theory, and the published elliptic stress model")
        V = {}

        def line(name, res, text):
            """res: None for no verdict, else True or False."""
            V[name] = "NO VERDICT (numerics)" if res is None else "pass" if res else "FAIL"
            print(f"   {name}: {V[name]}. {text}")

        x = [g("plain", cn, rn) for rn in G3]
        if lost(*x):
            line("L1", None, "no result")
        else:
            b, d = x[0][0], [abs(y[0] - x[0][0]).max() for y in x[1:]]
            line("L1", None if max(d) >= 0.003 else bool(((b >= LOW) & (b <= HIGH)).all()) and x[0][1] < 0.01,
                 "b11, b22, b33, b12 " + " ".join(f"{v:+.3f}" for v in b) + "; distance from the mean in spreads " + " ".join(f"{v:+.1f}" for v in (b - MEAN) / SPREAD) + f"; halves differ {x[0][1]:.4f}; S k/eps {x[0][2]:.2f}, P/eps {x[0][3]:.2f}; d {x[0][4].round(3)}; directions, step: {d[0]:.4f}, {d[1]:.4f}")
            print("       linear theory " + " ".join(f"{v:+.3f}" for v in g("plain", LINEAR, "working")[0]) + "; stress model " + " ".join(f"{v:+.3f}" for v in sm["grow"](0.0, 1 / 2.36, 25)[1][15:].mean(0)))
        kr = {R: [g("rotating", R, cn, rn, "eps equation") for rn in G3] for R in RS}
        kl = {R: np.exp(g("rotating", R, LINEAR, "working", "eps equation")[0]) for R in RS}
        bad = {R: lost(*kr[R]) for R in RS}
        kr = {R: None if bad[R] else [np.exp(y[0]) for y in kr[R]] for R in RS}
        off = lambda R, t: [abs(y[t] / kr[R][0][t] - 1) for y in kr[R][1:]]
        if bad[-1.0]:
            line("L2", None, "no result")
        else:
            k = kr[-1.0][0]
            line("L2", None if max(off(-1.0, 14)) >= 0.02 else inside(k[14], 2.2, 8.8) and bool(k[14] > k[13]),
                 f"R -1: k(14)/k(0) {k[14]:.2f}, k(13) {k[13]:.2f}; measured {K[-1.0][14.0]:.2f}; linear theory {kl[-1.0][14]:.2f}; stress model {kp[-1.0][14]:.2f}; directions, step: " + ", ".join(f"{v:.1%}" for v in off(-1.0, 14)))
        if bad[0.5] or bad[-1.5]:
            line("L3", None, "no result")
        else:
            a, q = kr[0.5][0][8], kr[-1.5][0][8]
            line("L3", None if max(off(0.5, 8) + off(-1.5, 8)) >= 0.02 else inside(a, 0.40, 0.90) and inside(q, 0.24, 0.55),
                 "; ".join(f"R {R:+.1f}: k(8)/k(0) {kr[R][0][8]:.2f}, measured {K[R][8.0]:.2f}, linear theory {kl[R][8]:.2f}, stress model {kp[R][8]:.2f}" for R in (0.5, -1.5)))
        st2 = ("strained", "even")
        h = {st: [g("duct", "HOM14", st, cn, rn) for rn in G3] for st in st2}
        if lost(*h["strained"], *h["even"]):
            line("L7", None, "no result")
        else:
            e = {st: [err(B, "HOM14") for B in h[st]] for st in st2}
            line("L7", None if max(abs(y - v[0]) for v in e.values() for y in v) >= 0.003 else all(v[0] <= 0.0595 for v in e.values()),
                 "HOM14 rms " + ", ".join(f"start '{st}' {v[0]:.4f}" for st, v in e.items()) + "; linear theory " + ", ".join(f"{err(g('duct', 'HOM14', st, LINEAR, 'working'), 'HOM14'):.4f}" for st in st2) + f"; stress model {err(pub['HOM14'], 'HOM14'):.4f}")
        diff = lambda c2, p, st, rn, *more: g("duct", "HOM12" + p[0], st, c2, rn, *more)[-1, 0, 0] - g("duct", "HOM12" + p[1], st, c2, rn)[-1, 0, 0]
        cells = [(p, st) for p in ("ba", "dc") for st in st2]
        if lost(*(g("duct", "HOM12" + q, st, cn, rn) for q in "abcd" for st in st2 for rn in G3)):
            line("L8", None, "no result")
        else:
            e = {k: [diff(cn, *k, rn) for rn in G3] for k in cells}
            line("L8", None if max(abs(y - v[0]) for v in e.values() for y in v) >= 0.003 else all(inside(v[0] / meas[p], 0.5, 2.0) for (p, st), v in e.items()),
                 "exit uu/q2, rotating minus not (with rotation switched off; linear theory; stress model): " + "; ".join(
                     f"{p[0]}-{p[1]} '{st}' {v[0]:+.4f} ({diff(cn, p, st, 'working', 'no rotation'):+.4f}; {diff(LINEAR, p, st, 'working'):+.4f}; {pub['HOM12' + p[0]][-1, 0, 0] - pub['HOM12' + p[1]][-1, 0, 0]:+.4f}), measured {meas[p]:+.4f}" for (p, st), v in e.items()))
        need = ("L1", "L2", "L3", "L7", "L8")
        print(f"   PASSED (L1, L2, L3, L7, L8 all): {'YES' if all(V[q] == 'pass' for q in need) else 'NO'}. Stop rule (L1 or L2 fails): " + ("FIRES" if "FAIL" in (V["L1"], V["L2"]) else "does not fire" if V["L1"] == V["L2"] == "pass" else "no verdict"))
        print("   Reported, no verdict:")
        print("      k/k0 at S t 14, eps equation on: " + "; ".join(f"R {R:+.1f} " + ("no result" if bad[R] else f"{kr[R][0][14]:.2f}") + f" (linear {kl[R][14]:.2f}, stress model {kp[R][14]:.2f})" for R in RS))
        for R in RS:
            if R in H:
                y = g("rotating", R, cn, "working", "eps/k measured")
                print(f"      R {R:+.1f}, last measured time {max(K[R]):.0f}: measured {K[R][max(K[R])]:.2f}; with eps/k held at the measured value " + (y if isinstance(y, str) else f"{np.exp(y[0][int(max(K[R]))]):.2f}") + "; eps equation on " + ("no result" if bad[R] or max(K[R]) > 14 else f"{kr[R][0][int(max(K[R]))]:.2f}"))
        lo = [g("rotating", -1.0, cn, rn, "long") for rn in ("working", "finer directions")]
        print("      R -1 beyond the data, ln k at S t 14, 20, 30, 40, 60: " + " | ".join(y if isinstance(y, str) else " ".join(f"{y[0][t]:+.2f}" for t in (14, 20, 30, 40, 60)) for y in lo) + " (two direction sets)")
        print("      HOM12 rms, starts strained/even: " + ", ".join(f"{q} " + "/".join(f"{err(g('duct', 'HOM12' + q, st, cn, 'working'), 'HOM12' + q):.4f}" for st in st2) + f" (stress model {err(pub['HOM12' + q], 'HOM12' + q):.4f})" for q in "abcd" if not lost(g("duct", "HOM12" + q, "strained", cn, "working"), g("duct", "HOM12" + q, "even", cn, "working"))))
        print("      Pipe. Transport is left out and its size in the pipe is not known. Source (2 Omega + A) u_r u_z; in brackets with S u_r u_theta added. Simulated u_theta u_z over u_r u_z: 0.07 to 0.35 at N 0.5 and 1, 0.67 and 1.65 at N 3, Re_b 5300 and 19000; none at N 0.25 and 2")
        for Re in (1140, 2000):
            for N in (0.25, 0.5, 1, 2, 4):
                y = g("pipe", (Re, N), cn, "working")
                z = X.get(("pipe", ((Re, N), cn, "finer directions")))
                l = g("pipe", (Re, N), LINEAR, "working")
                print(f"         Re_tau {Re} N {N}: " + (y if isinstance(y, str) else f"rapid {y['share']:.2f} ({y['share2']:.2f}), slow {y['slow']:+.2f} ({y['slow2']:+.2f}), total {y['share'] + y['slow']:.2f} ({y['share2'] + y['slow2']:.2f}); tz/rz {y['tz']:.2f}; rt/rz {y['rt']:.2f}; d_zz {y['dzz']:.3f}; drift {y['drift']:.3f}")
                      + ("" if z is None or isinstance(y, str) else "; finer: " + (z if isinstance(z, str) else f"rapid {z['share']:.2f}, tz/rz {z['tz']:.2f}")) + ("" if isinstance(l, str) else f"; linear theory: rapid {l['share']:.2f}, tz/rz {l['tz']:.2f}"))


def job_named(a):
    b, v = job(a)
    return (b[0], b[1]), v


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(int(selftest() > 0))
    elif "--check" in sys.argv:
        sys.exit(int(check() > 0))
    elif "--fit" in sys.argv:
        fit()
    elif "--run" in sys.argv:
        run(sys.argv[sys.argv.index("--run") + 1])
    else:
        sys.exit("say --selftest, --check, --fit or --run CACHEFILE")
