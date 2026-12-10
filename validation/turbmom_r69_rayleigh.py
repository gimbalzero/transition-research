"""Result 69: most-amplified inviscid (Rayleigh) mode of each measured mean profile as a predictor of
phi = v'^2/k and B = -uv/v'^2. Rule committed in reports/turbmom_results/R69.md before this script ran.

Temporal problem, pressure form: U L p - 2 U' p' = c L p, L = d2 + (j/y) d - (alpha^2 + j m^2/y^2).
Chebyshev collocation on the full line (algebraic map), folded to a half line by parity.
Channel (bounded, walls): v form (U - c)(v'' - alpha^2 v) - U'' v = 0, v = 0 at the walls.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import scipy.linalg as sla
from scipy.interpolate import UnivariateSpline
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r66_vprime as R66  # noqa: E402  (profile loaders and R66 targets)
R64 = R66.R64

LOG = []
NODES = (96, 192)


def emit(s=""):
    print(s)
    LOG.append(s)


def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N)
    c = np.r_[2.0, np.ones(N - 1), 2.0] * (-1.0) ** np.arange(N + 1)
    X = np.tile(x, (N + 1, 1)).T
    dX = X - X.T
    D = np.outer(c, 1 / c) / (dX + np.eye(N + 1))
    D -= np.diag(D.sum(axis=1))
    return x, D


class Grid:
    """Full-line map y = a xi/sqrt(1-xi^2) on n Gauss-Lobatto nodes (n even: no node at y = 0), Dirichlet ends,
    folded to y > 0 with parity s (p(-y) = s p(y)); s = None keeps the full line."""

    def __init__(self, n, a, s):
        xi, D = cheb(n - 1)
        D2 = D @ D
        inner = np.arange(1, n - 1)
        xi = xi[inner]
        yx = a * (1 - xi ** 2) ** -1.5
        yxx = 3 * a * xi * (1 - xi ** 2) ** -2.5
        Di, D2i = D[np.ix_(inner, inner)], D2[np.ix_(inner, inner)]
        d1 = Di / yx[:, None]
        d2 = D2i / yx[:, None] ** 2 - (yxx / yx ** 3)[:, None] * Di
        y = a * xi / np.sqrt(1 - xi ** 2)
        if s is not None:
            pos = np.where(y > 0)[0]
            neg = np.array([np.argmin(np.abs(y + y[i])) for i in pos])
            d1 = d1[np.ix_(pos, pos)] + s * d1[np.ix_(pos, neg)]
            d2 = d2[np.ix_(pos, pos)] + s * d2[np.ix_(pos, neg)]
            y = y[pos]
        self.y, self.d1, self.d2 = y, d1, d2


def solve(grid, U, dU, alpha, j=0, m=0):
    y = grid.y
    I = np.eye(len(y))
    L = grid.d2 - (alpha ** 2) * I
    if j:
        L = L + np.diag(1 / y) @ grid.d1 - np.diag(m ** 2 / y ** 2)
    A = np.diag(U) @ L - 2 * np.diag(dU) @ grid.d1
    c, vec = sla.eig(A, L)
    ok = np.isfinite(c)
    return c[ok], vec[:, ok]


def top_mode(prof, n, alpha, s, j, m, ref=None):
    g = prof["grids"][(n, s)]
    c, vec = solve(g, prof["U"](g.y), prof["dU"](g.y), alpha, j, m)
    order = np.argsort(-c.imag)
    if ref is None:
        return c[order], vec[:, order], g
    return c[order], vec[:, order], g


def confirmed_ci(prof, alpha, s, j, m):
    """Largest c_i present at both resolutions within 2% (spurious-mode filter). Returns per-resolution c."""
    c1, v1, g1 = top_mode(prof, NODES[0], alpha, s, j, m)
    c2, v2, g2 = top_mode(prof, NODES[1], alpha, s, j, m)
    for i in range(min(8, len(c1))):
        if c1[i].imag <= 1e-6:
            break
        d = np.abs(c2 - c1[i])
        k = int(np.argmin(d))
        if d[k] <= 0.02 * abs(c1[i]):
            return c1[i], c2[k], (v1[:, i], g1), (v2[:, k], g2)
    return None


def velocities(p, g, U, dU, alpha, c, j, m):
    dp = g.d1 @ p
    v = 1j * dp / (alpha * (U - c))
    u = -(p + dU * v / (1j * alpha)) / (U - c)
    w = (-m * p / (g.y * alpha * (U - c))) if j else 0 * p
    o = np.argsort(g.y)
    wt = g.y[o] if j else np.ones_like(g.y)
    I = lambda q: np.trapezoid(np.abs(q[o]) ** 2 * wt, g.y[o])
    return 2 * I(v) / (I(u) + I(v) + I(w))


def most_amplified(prof, s, j, m):
    h = prof["h"]
    res = {}
    for ir, n in enumerate(NODES):
        def neg_wi(al_h):
            r = confirmed_ci(prof, al_h / h, s, j, m)
            if r is None:
                return 0.0
            return -(al_h / h) * r[ir].imag
        grid = np.arange(0.05, 3.0001, 0.05)
        wi = np.array([-neg_wi(a) for a in grid])
        if wi.max() <= 0:
            res[n] = dict(omega_i=0.0, alpha=float("nan"), c=complex(np.nan), Rv=float("nan"))
            continue
        i = int(np.argmax(wi))
        lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
        opt = minimize_scalar(neg_wi, bounds=(lo, hi), method="bounded", options=dict(xatol=1e-5))
        al = opt.x / h
        r = confirmed_ci(prof, al, s, j, m)
        c = r[ir]
        vec, g = r[2 + ir]
        Rv = velocities(vec, g, prof["U"](g.y), prof["dU"](g.y), al, c, j, m)
        res[n] = dict(omega_i=float(al * c.imag), alpha=float(al), c=complex(c), Rv=float(Rv))
    return res


# ------------------------------------------------------------------------------------------------ profiles
def spline_profile(eta, U, sym, smooth):
    """Cubic smoothing spline of a measured U; outside the data U is constant and U' = 0.
    sym: profile given on eta >= 0, mirrored (even)."""
    sp = UnivariateSpline(eta, U, k=3, s=smooth)
    lo, hi = eta.min(), eta.max()
    if sym:
        f = lambda y: sp(np.clip(np.abs(y), lo, hi))
        df = lambda y: np.where(np.abs(y) <= hi, sp.derivative()(np.clip(np.abs(y), lo, hi)) * np.sign(y), 0.0)
    else:
        f = lambda y: sp(np.clip(y, lo, hi))
        df = lambda y: np.where((y >= lo) & (y <= hi), sp.derivative()(np.clip(y, lo, hi)), 0.0)
    return f, df


def make_grids(a, parities):
    return {(n, s): Grid(n, a, s) for n in NODES for s in parities}


def build_profiles(nres):
    P = {}
    # plane wake (R64 Gaussian; deficit, Galilean shift irrelevant)
    P["plane wake"] = dict(U=lambda y: -np.exp(-np.log(2) * y ** 2),
                           dU=lambda y: 2 * np.log(2) * y * np.exp(-np.log(2) * y ** 2), h=1.0, j=0)
    e, U, dU, uv, k, v2 = R66.plane_jet(nres)
    f, df = spline_profile(e, U, True, len(e) * 1e-5)
    P["plane jet"] = dict(U=f, dU=df, h=1.0, j=0)
    e, U, dU, uv, k, v2 = R66.round_jet(nres)
    f, df = spline_profile(e, U, True, len(e) * 1e-6)
    P["round jet"] = dict(U=f, dU=df, h=1.0, j=1)
    z, U, dU, uv, k, v2 = R66.mixing_layer(nres)
    f, df = spline_profile(z, U, False, len(z) * 1e-6)
    dw = 1 / np.max(np.abs(df(z)))                       # vorticity thickness in z units (U falls with z)
    P["mixing layer"] = dict(U=f, dU=df, h=0.5 * dw, j=None, dw=dw)
    R12 = R64.R12
    P["round wake"] = dict(U=lambda y: -R64.f_c7(np.abs(y) * R12),
                           dU=lambda y: -np.gradient(R64.f_c7(np.abs(y) * R12), y), h=1.0, j=1)
    # analytic derivative of the round-wake fit (np.gradient on nodes would be inaccurate)
    def dfc7(y):
        es = np.abs(y) * R12
        a = 1 + 0.049 * es ** 2 + 0.128 * es ** 4
        b = np.exp(-0.345 * es ** 2 - 0.134 * es ** 4)
        da = 0.098 * es + 0.512 * es ** 3
        db = (-0.69 * es - 0.536 * es ** 3) * b
        return -(da * b + a * db) * R12 * np.sign(y)
    P["round wake"]["dU"] = dfc7
    # grids
    P["plane wake"]["grids"] = make_grids(2.0, (1, -1))
    P["plane jet"]["grids"] = make_grids(2.0, (1, -1))
    P["round jet"]["grids"] = make_grids(2.0, (1, -1))
    P["round wake"]["grids"] = make_grids(2.0, (1, -1))
    P["mixing layer"]["grids"] = make_grids(1.5 * P["mixing layer"]["h"], (None,))
    return P


def channel_mode(fn):
    """Rayleigh v-form on the full channel y/h in [-1, 1] (mirrored DNS U+), v = 0 at the walls."""
    a = np.loadtxt(R66.D / "channel_dns" / fn, comments="%")
    yh, Up = a[:, 0], a[:, 2]
    m = yh <= 1.0
    yh, Up = yh[m], Up[m]
    Uc = Up[-1]
    sp = UnivariateSpline(yh, Up / Uc, k=5, s=0)
    out = {}
    for n in NODES:
        x, D = cheb(n - 1)
        D2 = D @ D
        inn = np.arange(1, n - 1)
        y = x[inn]
        yy = 1 - np.abs(y)                                  # distance from the nearer wall
        U = sp(yy)
        Upp = sp.derivative(2)(yy)
        best = (0.0, float("nan"))
        for al in np.arange(0.05, 6.0001, 0.05):
            L = D2[np.ix_(inn, inn)] - al ** 2 * np.eye(len(y))
            c = sla.eigvals(np.diag(U) @ L - np.diag(Upp), L)
            c = c[np.isfinite(c)]
            wi = al * c.imag.max()
            if wi > best[0]:
                best = (float(wi), float(al))
        out[n] = dict(omega_i=best[0], alpha=best[1], Uc_plus=float(Uc))
    return out


def turb_time(nw, nj):
    """T = int k / int eps per flow (similarity units), with R66's budgets; returns T and targets."""
    out = {}
    pk = R66.wm_peaks()
    eta = np.linspace(0, 4.0, nw)
    f, df, uv, k = R64.plane_wake(0.085, eta, pk["k"], "A")
    mt = R64.wake_metrics(eta, f, df, uv, k, 0.085, "plane")
    out["plane wake"] = R66.trap(k, eta) / mt["eps"]
    e, U, dU, uv, k, v2 = R66.plane_jet(nj)
    mt = R64.jet_metrics(e, U, dU, uv, k, 0.100, "plane")
    out["plane jet"] = R66.trap(k, e) / mt["eps"]
    e, U, dU, uv, k, v2 = R66.round_jet(nj)
    mt = R64.jet_metrics(e, U, dU, uv, k, 0.094, "round")
    out["round jet"] = R66.trap(k * 2 * np.pi * e, e) / mt["eps"]
    fs = R66.free_shear(nw, nj)
    z, U, dU, uv, k, v2 = R66.mixing_layer(nj)
    ml = fs["mixing layer"]
    out["mixing layer"] = R66.trap(k, z) / (ml["P"] - ml["A"])
    tg = {nm: dict(phi=fs[nm]["v2k_int"], B=fs[nm]["B_int"]) for nm in fs}
    return out, tg


def main():
    global NODES
    emit("Result 69: Rayleigh mode of the measured mean profile vs phi = v'^2/k (rule in R69.md)")
    emit(f"nodes {NODES}; temporal; spurious filter: eigenvalue at both resolutions within 2%")
    res = {}
    P = build_profiles(800)
    P2 = build_profiles(400)    # profile-resolution check (loaders at R66's two resolutions)
    classes = {"plane wake": [("sinuous", -1, 0), ("varicose", 1, 0)],
               "plane jet": [("sinuous", -1, 0), ("varicose", 1, 0)],
               "round jet": [("m=0", 1, 0), ("m=1", -1, 1)],
               "round wake": [("m=0", 1, 0), ("m=1", -1, 1)],
               "mixing layer": [("KH", None, 0)]}
    emit("\n== Most-amplified temporal modes (omega_i in each flow's units: U_c or u_s or DeltaU per half-width"
         " y_1/2, L, r_1/2; mixing layer per z unit) ==")
    emit(f"{'flow':13s} {'class':9s} {'n':>4s} {'alpha h':>8s} {'omega_i':>9s} {'c_r':>8s} {'R_v':>7s}")
    for nm, cl in classes.items():
        res[nm] = {}
        for lab, s, m in cl:
            j = P[nm]["j"] or 0
            r = most_amplified(P[nm], s, j, m)
            rr = most_amplified(P2[nm], s, j, m) if nm in ("plane jet", "round jet", "mixing layer") else None
            for n in NODES:
                d = r[n]
                emit(f"{nm:13s} {lab:9s} {n:4d} {d['alpha'] * P[nm]['h']:8.4f} {d['omega_i']:9.5f} "
                     f"{d['c'].real:8.4f} {d['Rv']:7.4f}")
            if rr:
                d = rr[NODES[1]]
                emit(f"{nm:13s} {lab:9s} prof400 {d['alpha'] * P2[nm]['h']:8.4f} {d['omega_i']:9.5f} "
                     f"{d['c'].real:8.4f} {d['Rv']:7.4f}")
            conv = [abs(r[NODES[0]][q] / r[NODES[1]][q] - 1) for q in ("omega_i", "alpha", "Rv")
                    if r[NODES[1]][q] and np.isfinite(r[NODES[1]][q])]
            res[nm][lab] = dict(n1=r[NODES[0]], n2=r[NODES[1]], conv=max(conv) if conv else float("nan"),
                                prof400=(rr[NODES[1]] if rr else None))
            emit(f"{'':13s} {lab:9s} max rel diff N vs 2N: {res[nm][lab]['conv']:.2e}")
    emit(f"mixing layer vorticity thickness (z units): {P['mixing layer']['dw']:.4f}; "
         f"KH omega_i delta_w/DeltaU = {res['mixing layer']['KH']['n2']['omega_i'] * P['mixing layer']['dw']:.4f}")
    # supplementary (disclosed amendment): the round jet's weak modes are not converged at 96/192 -> 192/384
    keep = NODES
    NODES = (192, 384)
    Ps = build_profiles(800)
    emit("supplementary round jet, nodes 192/384 (96/192 not within 2%):")
    for lab, s, m in classes["round jet"]:
        r = most_amplified(Ps["round jet"], s, 1, m)
        for n in NODES:
            emit(f"  round jet {lab} n {n}: alpha {r[n]['alpha']:.4f} omega_i {r[n]['omega_i']:.5f} R_v {r[n]['Rv']:.4f}")
        cv = max(abs(r[192][q] / r[384][q] - 1) for q in ("omega_i", "Rv"))
        emit(f"  max rel diff: {cv:.2e} -> {'converged' if cv <= 0.02 else 'NOT converged (treated as neutral)'}")
        res["round jet"][lab] = dict(n1=r[192], n2=r[384], conv=cv, prof400=None)
        if cv > 0.02:
            res["round jet"][lab]["n2"] = dict(omega_i=0.0, alpha=float("nan"), c=complex(np.nan), Rv=float("nan"))
    NODES = keep

    emit("\n== Channel (Rayleigh v-form, mirrored DNS U/U_cl, walls) ==")
    ch = {}
    for lab, fn in (("Re950", "hoyas_jimenez_Re950.prof"), ("Re2000", "hoyas_jimenez_Re2000.prof"),
                    ("Re4200", "lozano_jimenez_Re4200.prof")):
        ch[lab] = channel_mode(fn)
        for n in NODES:
            emit(f"channel {lab} n {n}: max omega_i (h/U_cl units) {ch[lab][n]['omega_i']:.3e} at alpha h "
                 f"{ch[lab][n]['alpha']}")

    T, tg = turb_time(4001, 800)
    T2, tg2 = turb_time(2001, 400)
    chr_ = R66.channel_rows()
    chr2 = R66.channel_rows(2)
    for lab in ("channel Re950", "channel Re2000", "channel Re4200"):
        tg[lab] = dict(phi=chr_[lab]["v2k_logmed"], B=chr_[lab]["B_logmed"])
        tg2[lab] = dict(phi=chr2[lab]["v2k_logmed"], B=chr2[lab]["B_logmed"])
    emit("\n== Targets and turbulence time T = int k / int eps (two resolutions) ==")
    for nm in tg:
        t = T.get(nm, float("nan")); t2 = T2.get(nm, float("nan"))
        emit(f"{nm:15s} phi {tg[nm]['phi']:.4f} ({tg2[nm]['phi']:.4f})  B {tg[nm]['B']:.4f} ({tg2[nm]['B']:.4f})"
             f"  T {t:.4f} ({t2:.4f})")

    # predictors: the most-amplified mode over classes, at the fine resolution
    emit("\n== Predictors (most-amplified mode over classes; N = 192) ==")
    X = {}
    for nm in ("plane wake", "plane jet", "round jet", "mixing layer", "round wake"):
        lab = max(res[nm], key=lambda q: res[nm][q]["n2"]["omega_i"])
        d = res[nm][lab]["n2"]
        X[nm] = dict(K=lab, Rv=d["Rv"], wi=d["omega_i"], G=d["omega_i"] * T.get(nm, float("nan")))
        emit(f"{nm:13s} class {lab:9s} R_v {d['Rv']:.4f}  omega_i {d['omega_i']:.4f}  G = omega_i T "
             f"{X[nm]['G']:.4f}")
    for lab in ("Re950", "Re2000", "Re4200"):
        X["channel " + lab] = dict(K="none", Rv=float("nan"), wi=ch[lab][NODES[1]]["omega_i"],
                                   G=0.0 if ch[lab][NODES[1]]["omega_i"] < 1e-6 else float("nan"))
        emit(f"channel {lab}: no unstable inviscid mode -> R_v undefined, G = {X['channel ' + lab]['G']}")

    rows = ["plane wake", "plane jet", "round jet", "mixing layer", "channel Re2000"]
    emit("\n== One-constant forms (C on the plane wake); ratio pred/meas; * within 10% ==")
    verdict = {}
    for tgt in ("phi", "B"):
        for x in ("Rv", "G"):
            C = tg["plane wake"][tgt] / X["plane wake"][x]
            rat = {r: C * X[r][x] / tg[r][tgt] for r in rows}
            ok5 = all(np.isfinite(v) and abs(v - 1) <= 0.1 for v in rat.values())
            ok4 = all(abs(rat[r] - 1) <= 0.1 for r in rows[:4])
            verdict[f"{tgt}=C*{x}"] = dict(C=C, ratios=rat, pass5=ok5, pass4=ok4)
            emit(f"{tgt} = C*{x:2s}  C {C:.4f}  " + "  ".join(
                f"{r.split()[0][:2]}{r.split()[1][:2] if ' ' in r else ''} {v:.3f}{'*' if abs(v - 1) <= 0.1 else ''}"
                for r, v in rat.items()) + f"   5-row {'PASS' if ok5 else 'FAIL'}  4-free {'PASS' if ok4 else 'FAIL'}")
    # secondary: phi = phi_ch + C G
    pc = tg["channel Re2000"]["phi"]
    C = (tg["plane wake"]["phi"] - pc) / X["plane wake"]["G"]
    rat = {r: (pc + C * X[r]["G"]) / tg[r]["phi"] for r in rows}
    emit("secondary phi = phi_ch + C*G (2 data)  C %.4f  " % C + "  ".join(f"{r} {v:.3f}" for r, v in rat.items()))
    verdict["secondary"] = dict(C=C, ratios=rat)
    # monotone class test over the four free flows
    emit("\n== Diagnostic: exact monotone-class test (any monotone f(X), 10%) over the four free flows ==")
    for x in ("Rv", "G"):
        for tgt in ("phi", "B"):
            fl = sorted(rows[:4], key=lambda r: X[r][x])
            lo = np.array([tg[r][tgt] / 1.1 for r in fl]); hi = np.array([tg[r][tgt] / 0.9 for r in fl])
            inc = all(np.maximum.accumulate(lo)[i] <= hi[i] for i in range(4))
            dec = all(np.maximum.accumulate(lo[::-1])[i] <= hi[::-1][i] for i in range(4))
            emit(f"{x:2s} -> {tgt:3s}: order {[r for r in fl]}  feasible increasing {inc}, decreasing {dec}")
    dec = any(v.get("pass5") for v in verdict.values() if "pass5" in v)
    emit("\n== Decisive ==")
    emit(f"any one-constant form within 10% in all five rows: {'PASS' if dec else 'FAIL'}")
    emit(f"four free flows (sub-criterion): "
         f"{'PASS' if any(v.get('pass4') for v in verdict.values() if 'pass4' in v) else 'FAIL'}")
    emit(f"DECISIVE: {'PASS' if dec else 'FAIL'}")

    def js(o):
        if isinstance(o, dict):
            return {str(k): js(v) for k, v in o.items()}
        if isinstance(o, complex):
            return [o.real, o.imag]
        if isinstance(o, (np.floating, float)):
            return float(o)
        if isinstance(o, (np.bool_, bool)):
            return bool(o)
        return o
    base = Path(__file__).with_suffix("")
    json.dump(js(dict(modes=res, channel=ch, T=T, targets=tg, predictors=X, verdict=verdict)),
              open(str(base) + ".json", "w"), indent=1)
    open(str(base) + ".log", "w").write("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
