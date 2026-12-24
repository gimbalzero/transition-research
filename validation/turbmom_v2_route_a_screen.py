"""Screen S-A-PAIR: reports/turbmom_ops/b1d/screen_route_a_plan.md (lines committed first). Screen-grade; no flow solver.
Axes for shear: 1 stream, 2 gradient, 3 span. R = 2 Omega/S. Constants set by homogeneous shear without rotation only."""
import contextlib
import csv
import io
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import brentq, lsq_linear, minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
with contextlib.redirect_stdout(io.StringIO()):
    from turbmom_v2_route_a import equilibrium
DATA = os.path.join(HERE, "..", "data")
I = np.eye(3)
g4_of = lambda g5: 24 / 7 - 9 / 7 * g5
PUB = dict(g1=3.4, g1s=1.8, g3s=1.3, g4=1.25, g5=0.40)
NUM = re.compile(r"[-+]?(\d+\.?\d*|\.\d+)([eEdD][-+]?\d+)?$")


def table(path, n):
    rows = [ln.split() for ln in open(os.path.join(DATA, path), errors="replace")]
    return np.array([[float(x.replace("D", "E")) for x in t] for t in rows if len(t) == n and all(NUM.match(x) for x in t)])


def sources():
    """name: b11, b22, b12, P/eps, averaged over stations with St >= 8 (simulations up to 16)."""
    out = {}
    d, e = table("homogeneous_shear_tavoularis_corrsin1981/HOM21A.DAT", 5), table("homogeneous_shear_agard_hom21_hom22/HOM21F.DAT", 2)
    S, U, h = 46.8, 12.4, 0.305
    St, q = d[:, 0] * h * S / U, d[:, 1:4].sum(1)
    uv = -d[:, 4] * np.sqrt(d[:, 1] * d[:, 2])
    pe = -uv * 1e-4 * U**2 * S / np.interp(d[:, 0], e[:, 0], e[:, 1])
    m = (St >= 8) & (d[:, 0] >= 7)
    out["Tavoularis & Corrsin"] = np.array([d[:, 1] / q - 1 / 3, d[:, 2] / q - 1 / 3, uv / q, pe])[:, m].mean(1)
    for c in "AB":                                                    # files A and B hold cases A and G
        d = table(f"homogeneous_shear_agard_hom21_hom22/HOM22KT{c}.DAT", 7)
        g = np.polyfit(d[d[:, 0] >= 5, 0], np.log(d[d[:, 0] >= 5, 1]), 1)[0]
        m = d[:, 0] >= 8
        b = np.array([d[m, 2] - 1 / 3, d[m, 3] - 1 / 3, -d[m, 5]]).mean(1)
        out[f"Tavoularis & Karnik {'AG'['AB'.index(c)]}"] = np.append(b, 2 * -b[2] / (2 * -b[2] - g))
    for r in "uwx":
        p = f"homogeneous_shear_rogers_moin1987/hom23{r}U.dat"
        S = float(re.search(r"SHEAR *= *([\d.]+)", open(os.path.join(DATA, p)).read()).group(1))
        d = table(p, 6)
        q, m = d[:, 1:4].sum(1), (d[:, 0] >= 8) & (d[:, 0] <= 16)
        out[f"Rogers & Moin {r}"] = np.array([d[:, 1] / q - 1 / 3, d[:, 2] / q - 1 / 3, d[:, 4] / q, -d[:, 4] * S / d[:, 5]])[:, m].mean(1)
    d = table("agard_ar345_homogeneous/HOM24/velocity.dat", 8)
    m = (d[:, 0] >= 8) & (d[:, 0] <= 16)
    out["HOM24"] = np.array([d[:, 3], d[:, 4], d[:, 5], -2 * d[:, 5] * d[:, 6]])[:, m].mean(1)
    return out


def rate(b, G, x, g):
    """db/dt for d<uu>/dt = P + phi - 2/3 eps, x = eps/k. G_ij = dU_i/dx_j in inertial axes (its skew part is the absolute rotation)."""
    S, W = (G + G.T) / 2, (G - G.T) / 2
    r = 2 * (b + I / 3)                                               # <uu>/k
    P = -(G @ r + r @ G.T)
    p = np.trace(P) / 2
    size = np.sqrt((b * b).sum())
    phi = (-(g["g1"] * x + g["g1s"] * p) * b + (0.8 - g["g3s"] * size) * S + g["g4"] * (b @ S + S @ b - 2 / 3 * np.trace(b @ S) * I)
           + g["g5"] * (b @ W.T + W @ b.T))
    return (P + phi - 2 / 3 * x * I) / 2 - (b + I / 3) * (p - x)


def march(b, times, G, x, g, n):
    """Runge-Kutta 4, n steps between stations."""
    out = [b]
    for t0, t1 in zip(times, times[1:]):
        h = (t1 - t0) / n
        for i in range(n):
            t = t0 + i * h
            k1 = rate(b, G(t), x(t), g)
            k2 = rate(b + h / 2 * k1, G(t + h / 2), x(t + h / 2), g)
            k3 = rate(b + h / 2 * k2, G(t + h / 2), x(t + h / 2), g)
            k4 = rate(b + h * k3, G(t + h), x(t + h), g)
            b = b + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(b)
    return np.array(out)


SHEAR = np.zeros((3, 3))
SHEAR[0, 1] = 1.0


def fit(s, w):
    """G1, g3s, g5 from the steady balance; exact if admissible, else bounded and weighted."""
    b11, b22, b12, pe = s
    b = np.array([[b11, b12, 0], [b12, b22, 0], [0, 0, -b11 - b22]])
    x = -2 * b12 / pe                                                 # eps/(k S)
    pick = lambda m: np.array([m[0, 0], m[1, 1], m[0, 1]])
    def f(G1, g3s, g5):
        return pick(rate(b, SHEAR, x, dict(g1=G1, g1s=0.0, g3s=g3s, g4=g4_of(g5), g5=g5)))
    c = f(0, 0, 0)
    A = np.array([f(1, 0, 0) - c, f(0, 1, 0) - c, f(0, 0, 1) - c]).T
    z = np.linalg.solve(A, -c)
    ok = z[0] > 0 and z[1] >= 0 and 0 <= z[2] <= 8 / 3
    raw = z
    if not ok:
        z = lsq_linear(A / w[:, None], -c / w, bounds=([1e-6, 0, 0], [50, 50, 8 / 3])).x
    n = A / np.linalg.norm(A, axis=0)
    sv = np.linalg.svd(n, compute_uv=False)
    return z, ok, raw, sv[-1] / sv[0]


def steady(g, pe):
    """State the shear equations run to from isotropy when eps/k keeps P/eps at pe."""
    b = np.zeros((3, 3))
    b[0, 1] = b[1, 0] = -1e-3
    for h, n in ((0.02, 6000),):
        for _ in range(n):
            f = lambda q: rate(q, SHEAR, -2 * q[0, 1] / pe, g)
            k1 = f(b)
            b = b + h * f(b + h / 2 * k1)
    return b, abs(f(b)).max()


def rdt(St, nt, nph):
    """Exact linear theory of plain shear from isotropy, viscosity off."""
    mu, wt = np.polynomial.legendre.leggauss(nt)
    ph = 2 * np.pi * (np.arange(nph) + 0.5) / nph
    mu, ph, w = (a.ravel() for a in np.broadcast_arrays(mu[:, None], ph[None], wt[:, None] / nph / 2))
    s = np.sqrt(1 - mu**2)
    k0 = np.array([s * np.cos(ph), mu, s * np.sin(ph)])
    pr = np.eye(3)[:, :, None] - k0[:, None] * k0[None]               # start spectrum per direction
    def solve(T, n=200):
        A = np.repeat(np.eye(3)[:, :, None], len(w), 2)
        h = T / n
        def f(t, A):
            k = k0.copy()
            k[1] = k0[1] - t * k0[0]
            d = 2 * k[0] / (k * k).sum(0) * k                         # du_i = -S d_i1 u2 + 2 k_i k_1 S u2 / k^2
            d[0] -= 1
            return d[:, None] * A[1][None]
        for i in range(n):
            t = i * h
            a = f(t, A); b = f(t + h / 2, A + h / 2 * a); c = f(t + h / 2, A + h / 2 * b); e = f(t + h, A + h * c)
            A = A + h / 6 * (a + 2 * b + 2 * c + e)
        R = np.einsum("iaq,abq,jbq,q->ij", A, pr, A, w)
        return R / np.trace(R) - I / 3
    return np.array([solve(t) for t in St])


def rapid_misfit(g1s, z, St, ref):
    g = dict(g1=0.0, g1s=g1s, g3s=z[1], g4=g4_of(z[2]), g5=z[2])
    m = march(np.zeros((3, 3)), np.append(0, St), lambda t: SHEAR, lambda t: 0.0, g, 40)[1:]
    d = m - ref
    return np.sqrt((d[:, 0, 0]**2 + d[:, 1, 1]**2 + d[:, 0, 1]**2).mean() / 3)


GRID = np.round(np.arange(-3.0, 3.0001, 0.02), 2)


def window(job):
    pe, kw = job
    on = GRID[[equilibrium(a, pe=pe, **kw) > 0.005 for a in GRID]]
    if not len(on):
        return np.nan, np.nan, 0
    return on.min(), on.max(), int(np.sum(np.diff(on) > 0.021))


def ducts():
    out = {}
    d = table("agard_ar345_homogeneous/HOM14/hom14a.dat", 11)
    q = d[:, 3:6].sum(1)
    b = np.zeros((len(d), 3, 3))
    for i in range(3):
        b[:, i, i] = d[:, 3 + i] / q - 1 / 3
    b[:, 1, 2] = b[:, 2, 1] = d[:, 6] / q
    D, O = 31.4, 62.8
    G = np.zeros((3, 3))
    G[1, 2], G[2, 1] = D - O, D + O
    out["HOM14"] = (d[:, 0], d[:, 2], 2 * d[:, 7] / q, b, lambda t, G=G: G, [(0, 0), (1, 1), (2, 2), (1, 2)])
    for c in "bcd":
        d = table(f"agard_ar345_homogeneous/HOM12/hom12{c}.dat", 8)
        q = d[:, 6]
        a = d[:, 4] / q - 1 / 3
        b = a[:, None, None] * np.diag([1, -0.5, -0.5])
        out["HOM12" + c] = (d[:, 0], d[:, 3], 2 * d[:, 7] / q, b, (d[:, 1], d[:, 2]), [(0, 0)])
    return out


def duct_error(case, g, n, rotation=1.0):
    x, U, r, b, G, comp = case
    t = np.concatenate([[0], np.cumsum(0.5 * (1 / U[1:] + 1 / U[:-1]) * np.diff(x))])
    if not callable(G):
        D, O = G
        rot = np.array([[0, 0, 0], [0, 0, -1.0], [0, 1.0, 0]])
        G = lambda s: np.interp(s, t, D) * np.diag([1, -0.5, -0.5]) + rotation * np.interp(s, t, O) * rot
    m = march(b[0], t, G, lambda s: np.interp(s, t, r), g, n)
    e = np.array([m[1:, i, j] - b[1:, i, j] for i, j in comp])
    return np.sqrt((e**2).mean()), m


def brethouwer(g, n=20):
    s = list(csv.DictReader(open(os.path.join(DATA, "rotating_homogeneous_shear_brethouwer2005", "shear.csv"))))
    e = list(csv.DictReader(open(os.path.join(DATA, "rotating_homogeneous_shear_brethouwer2005", "energy.csv"))))
    comp = {"b11": (0, 0), "b33": (1, 1), "b13": (0, 1)}              # paper axes 1 stream, 2 span, 3 gradient
    out = {}
    for R in (-1.5, -1.0, -0.5, 0.0, 0.5):
        G = SHEAR.copy()
        C = np.array([[0, R, 0], [-R, 0, 0], [0, 0, 0]]) / 2
        err = []
        for ser in "AB":
            q = sorted((float(r["St"]), (float(r["Sk_over_eps_low"]) + float(r["Sk_over_eps_high"])) / 2) for r in e if float(r["R"]) == R and r["series"] == ser and r["Sk_over_eps_low"])
            if not q:
                continue
            ts, sk = np.array([a for a, _ in q]), np.array([a for _, a in q])
            if ts[0] > 0:
                ts, sk = np.append(0, ts), np.append(18.0, sk)
            obs = [(float(r["St"]), comp[r["quantity"]], float(r["value"])) for r in s if float(r["R"]) == R and r["series"] == ser and r["quantity"] in comp and float(r["St"]) > 0]
            tt = np.unique([0.0] + [o[0] for o in obs])
            m = march_frame(np.zeros((3, 3)), tt, G, C, lambda a: 1 / np.interp(a, ts, sk), g, n)
            err += [m[np.searchsorted(tt, a)][c] - v for a, c, v in obs]
        out[R] = np.sqrt(np.mean(np.square(err)))
    return out


def march_frame(b, times, G, C, x, g, n):
    """In the rotating frame: inertial-axes rate with absolute gradient G + C, minus the turning of the axes."""
    def f(t, b):
        return rate(b, G + C, x(t), g) - (C @ b + b @ C.T)
    out = [b]
    for t0, t1 in zip(times, times[1:]):
        h = (t1 - t0) / n
        for i in range(n):
            t = t0 + i * h
            k1 = f(t, b); k2 = f(t + h / 2, b + h / 2 * k1); k3 = f(t + h / 2, b + h / 2 * k2); k4 = f(t + h, b + h * k3)
            b = b + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(b)
    return np.array(out)


def corner(job):
    """Constants that make plain shear settle exactly at a given state; do they keep an equilibrium at R = -1 and at R = +0.35?"""
    s, sd = job
    (G1, g3s, g5), ok, *_ = fit(np.array(s), sd)
    if not ok:
        return None
    kw = dict(g1=G1, g3s=g3s, g4=g4_of(g5), g5=g5, pe=s[3])
    return s, G1, g3s, g5, equilibrium(-1.0, **kw) > 0.005, equilibrium(0.35, **kw) > 0.005


def after(M, mean, lo, hi, W, k):
    print("\n6. After the fact, not in the plan")
    print(f"   window tool against the judge's numbers, exact line with the published pair, P/eps 1.886: g5 1.31: {W[k + 6][0]:+.2f} to {W[k + 6][1]:+.2f}; g5 1.6: {W[k + 7][0]:+.2f} to {W[k + 7][1]:+.2f}")
    print(f"   unbounded exact solution for the mean state (g3* negative): window {W[k + 8][0]:+.2f} to {W[k + 8][1]:+.2f}")
    box = [(a, b, c, p) for a in np.linspace(lo[0], hi[0], 16) for b in np.linspace(lo[1], hi[1], 12) for c in np.linspace(lo[2], hi[2], 6) for p in (M[:, 3].min(), mean[3], M[:, 3].max())]
    sd = M[:, :3].std(0, ddof=1)
    with ProcessPoolExecutor(4) as ex:
        R = [r for r in ex.map(corner, [(b, sd) for b in box], chunksize=32) if r]
    print(f"   every plain-shear state inside the seven sources' range, {len(box)} tried: {len(R)} have admissible constants; of those keep R = -1: {sum(r[4] for r in R)}, keep R = +0.35: {sum(r[5] for r in R)}, both: {sum(r[4] and r[5] for r in R)}")
    if R:
        print("   their constants: " + ", ".join(f"{n} {min(r[i] for r in R):.2f} to {max(r[i] for r in R):.2f}" for n, i in (("G1", 1), ("g3*", 2), ("g5", 3))) + "; pipe fraction up to " + f"{max(r[3] / 4 + 0.31 * g4_of(r[3]) / 4 for r in R):.2f}")
        for n, i in (("R = -1", 4), ("R = +0.35", 5)):
            q = [r for r in R if r[i]]
            if q:
                print(f"   states that keep {n}: b11 {min(r[0][0] for r in q):+.3f} to {max(r[0][0] for r in q):+.3f}, b22 {min(r[0][1] for r in q):+.3f} to {max(r[0][1] for r in q):+.3f}, b12 {min(r[0][2] for r in q):+.3f} to {max(r[0][2] for r in q):+.3f}, g3* from {min(r[2] for r in q):.2f}, g5 {min(r[3] for r in q):.2f} to {max(r[3] for r in q):.2f}")


def main():
    src = sources()
    M = np.array(list(src.values()))
    sd, mean = M[:, :3].std(0, ddof=1), M.mean(0)
    print("Screen S-A-PAIR, screen-grade. Plan: reports/turbmom_ops/b1d/screen_route_a_plan.md\n\n1. Homogeneous shear without rotation, St from 8 on: b11, b22, b12, P/eps")
    for n, v in list(src.items()) + [("mean of the seven", mean)]:
        print(f"   {n:<22}" + " ".join(f"{a:+.3f}" for a in v[:3]) + f"  {v[3]:.2f}")
    print("   standard deviation    " + " ".join(f" {a:.3f}" for a in sd))
    names, fits = ["mean of the seven"] + list(src), [fit(v, sd) for v in [mean] + list(src.values())]
    pes = [mean[3]] + [v[3] for v in src.values()]
    kw = [dict(g1=z[0], g4=g4_of(z[2]), g5=z[2], g3s=z[1]) for z, *_ in fits]      # split irrelevant at one P/eps: all in g1
    jobs = list(zip(pes, kw))
    P = lambda G1, g1s, pe: dict(g1=G1 - g1s * pe, g1s=g1s)
    z = fits[0][0]
    grids = [rdt([1, 2, 3, 4, 6, 8], *n) for n in ((96, 96), (192, 192))]
    ref = grids[1]
    best = lambda k: minimize_scalar(rapid_misfit, bounds=(0, 12), args=(z, np.array([1, 2, 3, 4, 6, 8.0])[:k], ref[:k]), method="bounded")
    L4, L8 = best(4), best(6)
    rules = {"P": 1.8, "L": float(L4.x)}
    x186 = 0.83 / 0.44
    jobs += [(x186, dict(P(z[0], v, mean[3]), g4=g4_of(z[2]), g5=z[2], g3s=z[1])) for v in rules.values()]
    jobs += [(mean[3], dict(P(z[0], 1.8, mean[3]), g4=g4_of(z[2]), g5=z[2], g3s=z[1]))]
    jobs += [(x186, dict(g1=3.4, g1s=1.8, g3s=1.3, g4=1.25, g5=0.4)), (x186, dict(g1=3.4, g1s=1.8, g3s=1.3, g4=g4_of(0.4), g5=0.4)), (mean[3], dict(g1=3.4, g1s=1.8, g3s=1.3, g4=1.25, g5=0.4))]
    jobs += [(x186, dict(g1=3.4, g1s=1.8, g3s=1.3, g4=g4_of(a), g5=a)) for a in (1.31, 1.6)]
    q = fits[0][2]
    jobs += [(mean[3], dict(g1=q[0], g3s=q[1], g4=g4_of(q[2]), g5=q[2]))]
    with ProcessPoolExecutor(4) as ex:
        W = list(ex.map(window, jobs))
    print("\n2. Constants from the steady balance (G1 = g1 + g1* P/eps), window of R at the source's P/eps, pipe fraction at N = 1")
    pipe = lambda g5: g5 / 4 + 0.31 * g4_of(g5) / 4
    for n, (q, ok, raw, cond), w in zip(names, fits, W):
        note = "exact" if ok else "exact solution (%.2f, %.2f, %.2f) not admissible: bounded fit" % tuple(raw)
        print(f"   {n:<22}G1 {q[0]:5.2f}  g3* {q[1]:5.2f}  g5 {q[2]:5.2f}  g4 {g4_of(q[2]):5.2f} | window {w[0]:+.2f} to {w[1]:+.2f}{' (gaps)' if w[2] else ''} | pipe {pipe(q[2]):.2f} | conditioning {cond:.3f} | {note}")
    k = len(names)
    print(f"   check, split 1.8 instead of 0 at the same P/eps: window {W[k + 2][0]:+.2f} to {W[k + 2][1]:+.2f}")
    print(f"   published set, P/eps 1.886: {W[k + 3][0]:+.2f} to {W[k + 3][1]:+.2f}; at {mean[3]:.2f}: {W[k + 5][0]:+.2f} to {W[k + 5][1]:+.2f}; judge's borrowed point (exact line g5 0.4): {W[k + 4][0]:+.2f} to {W[k + 4][1]:+.2f}")
    print(f"\n3. The split. Exact linear theory of plain shear, two grids differ by {abs(grids[0] - grids[1]).max():.1e}: b11, b22, b12 at St 4: " + ", ".join(f"{ref[3][i, j]:+.3f}" for i, j in ((0, 0), (1, 1), (0, 1))))
    print(f"   rule L: g1* {L4.x:.2f} (rms {L4.fun:.3f}; at 0: {rapid_misfit(0, z, np.array([1, 2, 3, 4.0]), ref[:4]):.3f}; at 1.8: {rapid_misfit(1.8, z, np.array([1, 2, 3, 4.0]), ref[:4]):.3f}); St 1 to 8: {L8.x:.2f}")
    D = ducts()
    lo, hi = M[:, :3].min(0), M[:, :3].max(0)
    zero = max(abs(duct_error(D["HOM12b"], PUB, 20)[1] - duct_error(D["HOM12b"], PUB, 20, 0.0)[1]).max(), 0)
    print(f"   check: effect of HOM12's rotation on this form of equation: {zero:.1e}")
    pub = {c: duct_error(D[c], PUB, 20)[0] for c in D}
    comb = lambda e: np.sqrt(np.mean([e[c]**2 for c in ("HOM12b", "HOM12c", "HOM12d")]))
    bp = brethouwer(PUB)
    print(f"\n4. Lines\n   published set: HOM14 rms {pub['HOM14']:.4f}; HOM12 b, c, d {pub['HOM12b']:.4f} {pub['HOM12c']:.4f} {pub['HOM12d']:.4f}, together {comb(pub):.4f}")
    for i, (r, v) in enumerate(rules.items()):
        g = dict(P(z[0], v, mean[3]), g3s=z[1], g4=g4_of(z[2]), g5=z[2])
        print(f"   rule {r}: g1 {g['g1']:.2f}, g1* {v:.2f}, g3* {z[1]:.2f}, g4 {g['g4']:.2f}, g5 {z[2]:.2f}")
        if g["g1"] <= 0:
            print("      NO ADMISSIBLE VALUE: g1 not positive (plan section 4). Not run further")
            continue
        b, res = steady(g, mean[3])
        s = np.array([b[0, 0], b[1, 1], b[0, 1]])
        l1 = bool(((s >= lo) & (s <= hi)).all())
        w, w2 = W[0], W[k + i]
        l2, l2b = (bool(a[0] <= -1 and a[1] >= 0.35) for a in (w, w2))
        l3 = bool(pipe(z[2]) >= 0.40)
        e = {c: duct_error(D[c], g, 20)[0] for c in D}
        e2 = {c: duct_error(D[c], g, 40)[0] for c in D}
        l4 = bool(e["HOM14"] <= 0.9 * pub["HOM14"] and comb(e) <= 1.1 * comb(pub))
        print(f"      line 1 shear state reached from isotropy {s[0]:+.3f} {s[1]:+.3f} {s[2]:+.3f} (residual {res:.0e}): {'pass' if l1 else 'FAIL'}")
        print(f"      line 2 window {w[0]:+.2f} to {w[1]:+.2f} at P/eps {mean[3]:.2f}: {'pass' if l2 else 'FAIL'}; {w2[0]:+.2f} to {w2[1]:+.2f} at 1.886: {'pass' if l2b else 'FAIL'}")
        print(f"      line 3 pipe fraction {pipe(z[2]):.2f}: {'pass' if l3 else 'FAIL'}")
        print(f"      line 4 HOM14 {e['HOM14']:.4f} ({e['HOM14'] / pub['HOM14'] - 1:+.0%}); HOM12 b, c, d {e['HOM12b']:.4f} {e['HOM12c']:.4f} {e['HOM12d']:.4f}, together {comb(e):.4f} ({comb(e) / comb(pub) - 1:+.0%}): {'pass' if l4 else 'FAIL'}; halved step changes {max(abs(e[c] - e2[c]) for c in D):.0e}")
        print(f"      ALL FOUR: {'PASS' if l1 and l2 and l2b and l3 and l4 else 'FAIL'}")
        br = brethouwer(g)
        print("      apart, rotating shear (Brethouwer), rms, published in brackets: " + "; ".join(f"R {R:+.1f}: {br[R]:.3f} ({bp[R]:.3f})" for R in br))
    n2 = sum(bool(a[0] <= -1 and a[1] >= 0.35) != bool(W[0][0] <= -1 and W[0][1] >= 0.35) for a in W[1:8])
    n3 = sum((pipe(f[0][2]) >= 0.4) != (pipe(z[2]) >= 0.4) for f in fits[1:])
    print(f"\n5. Single-source fits whose verdict differs from the mean's: line 2: {n2} of 7; line 3: {n3} of 7")
    after(M, mean, lo, hi, W, k)


if __name__ == "__main__":
    main()
