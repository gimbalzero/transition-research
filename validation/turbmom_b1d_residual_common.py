"""The equation residual of a turbmom.b1d solution, node by node, against the size of that equation's own terms.

The terms are written out here again from turbmom.b1d.Problem.residual; `local_residual` refuses to report unless
their sum equals the solver's residual at every node that carries a differential equation (to 1e-9 of the face
fluxes and terms), so a slip in the copy cannot pass unseen.  Nothing here changes a solve.

At node i of one equation: T_k are its terms (net diffusion as one term, each source, each sink, convection) and
gross = sum over its faces of (area gamma (|f_left| + |f_right|) / dx) / volume + sum |T_k| (+ the sink-flow
coefficient for u): the sizes that are subtracted from each other to make R_i.
    rel = max(|R_i| - 100 eps gross, 0) / big_i                (100 eps gross: what rounding alone can leave)
    raw = |R_i| / big_i
    glob = max_i max(|R_i| - 100 eps gross, 0) / max_i big_i   (the same against the equation's largest term anywhere)
    big_i = max_k |T_k|; for u, w and theta also the flux through either face / volume, since a momentum equation with
    no source has one term only (the net diffusion), which would make rel 1 for any R that is not zero.
Prescribed (wall, far) values: |R_i| / |target|, or for a target of zero against the field's largest magnitude.  Constraints (bulk velocity and so on): |c|.
"""
import numpy as np

from turbmom import b1d

EPS = np.finfo(float).eps


def terms(P, F, g):
    """{unknown: (list of term arrays, gross array, mask of prescribed nodes)}"""
    su, x, n = P.su, P.x, P.n
    rho, mu = P.properties(F, g)
    S, W = P.rates(F)
    mut, aux = P.eddy(F, rho, mu, S, W)
    mue = mu + mut
    G, V = g.get("G", su.G), su.V
    arr = lambda v: np.broadcast_to(np.asarray(v, float), (n,)).copy()
    def faces(area_gamma, f, vol):
        a = np.abs(area_gamma) * (np.abs(f[1:]) + np.abs(f[:-1])) / P.dx
        return (np.r_[a, 0.0] + np.r_[0.0, a]) / vol
    mean = lambda q: 0.5 * (q[1:] + q[:-1])
    conv = lambda f: -P.convect(f) / P.vol if V else np.zeros(n)

    def ends(kinds, axis_only=False):
        m = np.zeros(n, bool)
        for end, i in ((0, 0), (1, -1)):
            k = su.bc[end]
            if k in kinds or (axis_only and k == "sym" and x[i] == 0):
                m[i] = True
        return m

    out, diss = {}, 0.0

    def add(name, T, flux, prescribed, through=0.0):
        T = [arr(t) for t in T]
        out[name] = (T, flux + sum(np.abs(t) for t in T), prescribed, arr(through))

    def through(Fl, vol):                                     # the larger of the two face fluxes of a node
        a = np.abs(Fl)
        return np.maximum(np.r_[a, 0.0], np.r_[0.0, a]) / vol

    if "u" in su.mom:
        d, Fl = P.diffuse(mue, F["u"], True)
        src = su.sink * (1 - F["u"] ** 2) if su.sink else G
        add("u", [d / P.vol, src, conv(F["u"])], faces(P.af * mean(mue), F["u"], P.vol) + su.sink, ends(("wall", "fixed", "far")), through(Fl, P.vol))
        E = Fl * np.diff(F["u"])
        diss = (np.r_[E, 0.0] + np.r_[0.0, E]) / (2 * P.vol)
    if "w" in su.mom:
        om = F["w"] / np.where(x > 0, x, 1.0)
        if x[0] == 0:
            om[0] = om[1]
        Fl = P.xf**3 * 0.5 * (mue[1:] + mue[:-1]) * np.diff(om) / P.dx
        d = np.zeros(n)
        d[:-1] += Fl
        d[1:] -= Fl
        src = G if su.mom == ("w",) else su.Gw
        add("w", [d / P.volr, src], faces(P.xf**3 * mean(mue), om, P.volr), ends(("wall",), axis_only=True), through(Fl, P.volr))
    if su.comp:
        d, Fl = P.diffuse(mu / su.comp["Pr"] + mut / b1d.PR_T, F["th"], True)
        add("th", [d / P.vol, (b1d.GAMMA - 1) * su.comp["M"] ** 2 * diss], faces(P.af * mean(mu / su.comp["Pr"] + mut / b1d.PR_T), F["th"], P.vol), ends(("wall",)), through(Fl, P.vol))
    sym = P.symflag(("sym", "fixed"))
    if P.model == "sa":
        nt = F["nt"]
        d_, chi, fv1, nu = aux["d"], aux["chi"], aux["fv1"], aux["nu"]
        ft2 = b1d.CT3 * np.exp(-b1d.CT4 * chi**2)
        fv2 = 1 - nt / (nu + nt * fv1) if su.ks else 1 - chi / (1 + chi * fv1)
        Sbar = nt * fv2 / (b1d.KAP**2 * d_**2)
        c2, c3 = 0.7, 0.9
        alt = W + W * (c2**2 * W + c3 * Sbar) / ((c3 - 2 * c2) * W - Sbar)
        St = np.where(Sbar >= -c2 * W, W + Sbar, np.where(np.isfinite(alt), alt, 0.0))
        St = np.maximum(St, 1e-10)
        r = np.minimum(nt / (St * b1d.KAP**2 * d_**2), 10.0)
        gg = r + b1d.CW2 * (r**6 - r)
        fw = gg * ((1 + b1d.CW3**6) / (gg**6 + b1d.CW3**6)) ** (1.0 / 6.0)
        d, Fl = P.diffuse(nu + nt, nt, True)
        T = [d / b1d.SIG / P.vol, b1d.CB1 * (1 - ft2) * St * nt,
             -(b1d.CW1 * fw - b1d.CB1 * ft2 / b1d.KAP**2) * (nt / d_) ** 2,
             b1d.CB2 / b1d.SIG * P.grad(nt, sym) ** 2, conv(nt)]
        fixed = ends(("far",)) | (np.zeros(n, bool) if su.ks else ends(("wall", "free")))
        if su.ks:
            robin = np.zeros(n)
            for end, i in ((0, 0), (1, -1)):
                if su.bc[end] in ("wall", "free"):
                    area = x[i] ** su.m if su.m else 1.0
                    robin[i] = -area * (mu[i] / rho[i] + nt[i]) * nt[i] / (0.03 * su.ks) / b1d.SIG / P.vol[i]
            T.append(robin)
        T = [np.where(fixed, 0.0, t) for t in T]
        add("nt", T, faces(P.af * mean(nu + nt), nt, P.vol) / b1d.SIG, fixed)
    elif P.model in ("kw", "sst"):
        k, p, om = F["k"], aux["p"], aux["om"]
        dk, dp = P.grad(k, sym), P.grad(F["p"], sym)
        if P.model == "kw":
            gk = mu + 0.6 * rho * k / om
            gw = mu + 0.5 * rho * k / om
            Pk = np.minimum(mut * S**2, 20 * b1d.BSTAR * rho * om * k)
            Pw = 13.0 / 25.0 * rho * S**2 * om / aux["wh"]
            beta = 0.0708
            Xd = 0.125 * rho / om * np.maximum(dk * dp if su.ks else -2 * dk * dp / p**3, 0.0)
        else:
            F1 = aux["F1"]
            gk = mu + (F1 * b1d.SK1 + (1 - F1) * b1d.SK2) * mut
            gw = mu + (F1 * b1d.SW1 + (1 - F1) * b1d.SW2) * mut
            Pk = np.minimum(mut * W**2, 20 * b1d.BSTAR * rho * om * k)
            Pw = (F1 * b1d.AL1 + (1 - F1) * b1d.AL2) * rho * W**2
            beta = F1 * b1d.BE1 + (1 - F1) * b1d.BE2
            Xd = 2 * (1 - F1) * rho * b1d.SW2 * aux["kdw"] / om
        fixed = ends(("wall", "free", "far"))
        decay = 2 * F["u"] * k if su.sink else 0.0
        d, Fl = P.diffuse(gk, k, True)
        add("k", [d / P.vol, Pk, -b1d.BSTAR * rho * om * k, -decay * np.ones(n), conv(k)], faces(P.af * mean(gk), k, P.vol), fixed)
        pr = F["p"]
        d, Fl = P.diffuse(gw, pr, True)
        if su.ks:
            T = [d / P.vol, Pw, Xd, -beta * rho * om**2]
        else:
            T = [d / P.vol, -3 * gw * P.grad_sq(pr, sym) / p, -0.5 * p**3 * Pw, -0.5 * p**3 * Xd, 0.5 * beta * rho / p]
        if su.sink:
            T.append(F["u"] * pr * (1 - b1d.SINK_OMEGA_FLOOR * pr**2))
        T.append(conv(pr))
        T = [np.where(fixed, 0.0, arr(t)) for t in T]
        add("p", T, faces(P.af * mean(gw), pr, P.vol), fixed)
    return out


def local_residual(sol):
    """{unknown: (rel, raw, node, wall distance)} at each unknown's worst node, and 'constraint': |c|."""
    P, F, g = sol.prob, sol.F, sol.g
    out = {}
    with np.errstate(all="ignore"):
        R = P.residual(F, g)
        for name, (T, gross, fixed, flux) in terms(P, F, g).items():
            r = R[:, P.names.index(name)]
            free = ~fixed
            total = sum(T)
            off = np.abs(total - r)[free] / (sum(np.abs(t) for t in T)[free] + gross[free] * EPS * 1e6 + 1e-300)
            if not np.all(off < 1e-9):
                raise AssertionError(f"the terms of {name} do not add up to the solver's residual: {np.nanmax(off):.1e}")
            big = np.maximum(np.max(np.abs(np.stack(T)), axis=0), flux)
            excess = np.maximum(np.abs(r) - 100 * EPS * gross, 0.0)
            rel = np.where(excess > 0, excess / (big + 1e-300), 0.0)
            raw = np.where(np.abs(r) > 0, np.abs(r) / (big + 1e-300), 0.0)
            f = F[name]
            target = np.abs(f + r)
            bc = np.where(np.abs(r) > 0, np.abs(r) / (np.where(target > 0, target, np.max(np.abs(f))) + 1e-300), 0.0)
            rel, raw = np.where(fixed, bc, rel), np.where(fixed, bc, raw)
            rel = np.where(np.isfinite(rel), rel, np.inf)
            i = int(np.argmax(rel))
            top = float(np.max(big[free])) + 1e-300
            out[name] = (float(rel[i]), float(np.max(raw)), i, float(P.d[i]), float(np.max(excess[free])) / top)
        c = [abs(v) for v, _ in P.constraints(F, g)]
    out["constraint"] = max(c, default=0.0)
    return out


def worst(res):
    """(unknown, rel, raw, node, wall distance, glob) of the largest rel over the unknowns."""
    name = max((k for k in res if k != "constraint"), key=lambda k: res[k][0])
    return (name, *res[name])


def show(res):
    name, rel, raw, i, d, _ = worst(res)
    glob = max(v[4] for k, v in res.items() if k != "constraint")
    return (f"residual {rel:8.1e} (raw {raw:8.1e}, glob {glob:8.1e}) in {name:2s} at node {i:5d} d={d:8.2e}  "
            + " ".join(f"{k}={v[0]:.1e}" for k, v in res.items() if k != "constraint")
            + f"  constraint {res['constraint']:.1e}")
