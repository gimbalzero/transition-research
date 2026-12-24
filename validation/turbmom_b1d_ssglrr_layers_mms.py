"""Manufactured solutions for src/turbmom/b1d_ssglrr_layers.py: sink, supersonic channel and pipe, free shear layers.

Run:  python validation/turbmom_b1d_ssglrr_layers_mms.py
The continuum operators are written here (sympy) from baseline_rsm.md sections 3, 6 and 9, not taken from the solver.
The fields are made up; their numbers say nothing about any flow. Pass line: finest-pair order >= 1.8 and error below
1e-3 (b1d/solver_verification_plan.md (b)). The wall flows freeze F1 at 0, 0.5 and 1 (its switching is tested in
turbmom_b1d_ssglrr_mms.py); free shear has F1 = 0.
"""
import os
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr_layers as L  # noqa: E402

y = sp.symbols("y", real=True)
CMU = sp.Rational(9, 100)


def d(e):
    return sp.diff(e, y)


def consts(F1):
    def bl(inner, outer):
        return F1 * inner + (1 - F1) * outer

    return dict(al=bl(0.5556, 0.44), be=bl(0.075, 0.0828), sig=bl(0.5, 0.856), sd=bl(0.0, 1.712), c1=bl(1.8, 1.7),
                c1s=bl(0.0, 0.9), c2=bl(0.0, 1.05), c3=0.8, c3s=bl(0.0, 0.65),
                c4=bl(0.5 * (18 * 0.52 + 12) / 11, 0.625), c5=bl(0.5 * (-14 * 0.52 + 20) / 11, 0.2),
                Dc=bl(0.75 * 0.09, 0.22) / 0.09)


def model(r11, r22, r33, r12, om, dudn, e1, e2, e3, co):
    """(production + pressure-strain - dissipation as a matrix, P, k)."""
    R = sp.Matrix([[r11, r12, 0], [r12, r22, 0], [0, 0, r33]])
    k = (r11 + r22 + r33) / 2
    G = sp.Matrix([[e1, dudn, 0], [0, e2, 0], [0, 0, e3]])
    Pij = -(R * G.T + G * R.T)
    P = (Pij[0, 0] + Pij[1, 1] + Pij[2, 2]) / 2
    S, W = (G + G.T) / 2, (G - G.T) / 2
    eye = sp.eye(3)
    a = R / k - sp.Rational(2, 3) * eye
    eps = CMU * k * om
    aa, aS, aW = a * a, a * S, a * W.T
    II = aa.trace()
    Pi = (-(co["c1"] * eps + co["c1s"] * P) * a + co["c2"] * eps * (aa - II / 3 * eye)
          + (co["c3"] - co["c3s"] * sp.sqrt(II)) * k * S + co["c4"] * k * (aS + aS.T - sp.Rational(2, 3) * aS.trace() * eye)
          + co["c5"] * k * (aW + aW.T))
    return Pij + Pi - sp.Rational(2, 3) * eps * eye, P, k


def numeric(exprs):
    funs = [sp.lambdify(y, e, ["scipy", "numpy"]) for e in exprs]

    def ev(x):
        return np.stack([np.broadcast_to(np.asarray(f(x), float), x.shape) for f in funs], axis=1)

    return ev


def report(label, errs, names):
    errs = np.array(errs)
    order = np.log2(errs[-2] / errs[-1])
    print("%-28s" % label + "".join("  %s %.1e/%.2f" % (n, e, o) for n, e, o in zip(names, errs[-1], order)), flush=True)
    return bool(errs[-1].max() < 1e-3 and order.min() >= 1.8)


def relative(q, ex):
    return [np.abs(q[:, j] - ex[:, j]).max() / max(np.abs(ex[:, j]).max(), 1e-30) for j in range(ex.shape[1])
            if np.abs(ex[:, j]).max() > 0]


# ----- sink -----------------------------------------------------------------------------------------------------------
def sink(F1, shear_only):
    K, eta_e = 0.02, 1.0
    slope = float(sp.sqrt(0.075 / (6 * K)))
    s = slope * y * (1 - 0.4 * y)
    k = y**2 * (1.0 + 0.2 * y) + 1e-3 * y**4
    fields = [y * (2 - y), 0.9 * k, 0.45 * k, 0.65 * k, -0.25 * k * (1 - 0.5 * y), s]
    f, r11, r22, r33, r12, s = fields
    co = consts(F1)
    om = s**-2
    e = 0 if shear_only else f + y * d(f)
    src, P, k = model(r11, r22, r33, r12, om, d(f), e, -e, 0, co)
    D = K + co["Dc"] * r22 * s**2
    ops = [d(K * d(f) - r12) + 1 - f**2]
    for q, ij in ((r11, (0, 0)), (r22, (1, 1)), (r33, (2, 2)), (r12, (0, 1))):
        ops.append(d(D * d(q)) + src[ij] - 2 * f * q)
    Gam = K + co["sig"] * k * s**2
    eq_w = co["al"] * om * P / k - co["be"] * om**2 + co["sd"] * sp.Max(d(k) * d(om), 0) / om - 2 * f * (om - 1e-7)
    # -(s^3/2) x (the omega equation)
    ops.append(-s**3 / 2 * (eq_w + d(Gam * d(om))))
    ex, op = numeric(fields), numeric(ops)
    end = ex(np.array([eta_e]))[0]
    errs = []
    for n in (50, 100, 200, 400):
        p = L.Sink(K, n, eta_e, stretch=1.5, shear_only=shear_only, f1_fixed=F1, source=lambda yc: -op(yc), far=end,
                   wall=np.zeros(6), utau=0.3)
        q, info = p.solve(ex(p.yc), tol=1e-10, max_iter=100)
        if not info["converged"]:
            print("   sink n=%d did not converge" % n)
        errs.append(relative(q, ex(p.yc)))
    return report("sink F1 %s%s" % (F1, " shear only" if shear_only else ""), errs,
                  ("f", "r11", "r22", "r33", "r12", "s"))


# ----- supersonic -------------------------------------------------------------------------------------------------------
def compressible(pipe, F1):
    muw, M, Pr, P0, F0 = 0.02, 2.0, 0.72, 1.2, 0.4
    slope = float(sp.sqrt(0.075 / (6 * muw)))
    if pipe:
        d_ = (1 - y**2) / 2
        k = d_**2 * (1.2 + 0.3 * y**2)
        th = 1 + 0.3 * d_
        r = [0.9 * k, 0.45 * k + 0.1 * k * y**2, 0.65 * k - 0.1 * k * y**2, 0.2 * k * y]
        u = d_ * (2 + 0.3 * y**2)
    else:
        d_ = y * (2 - y) / 2
        k = d_**2 * (1.2 + 0.3 * y * (2 - y))
        th = 1 + 0.3 * d_
        r = [0.9 * k, 0.45 * k, 0.65 * k, -0.25 * k * (1 - y)]
        u = d_ * (2 + 0.3 * d_)
    s = slope * d_ * (1 + 0.1 * d_)
    fields = [u] + r + [s, th]
    r11, r22, r33, r12 = r
    co = consts(F1)
    om = s**-2
    rho = P0 / th
    mu = muw * th**sp.Rational(3, 2) * (1 + 0.41) / (th + 0.41)
    src, P, k = model(r11, r22, r33, r12, om, d(u), 0, 0, 0, co)
    D = mu + co["Dc"] * rho * r22 * s**2
    w = y if pipe else 1

    def div(flux):
        return d(w * flux) / w

    az = (mu + co["Dc"] * rho * r33 * s**2) / y**2 if pipe else 0
    ops = [div(mu * d(u) - rho * r12) + F0]
    extra = [0, -2 * az * (r22 - r33), 2 * az * (r22 - r33), -az * r12]
    for q, ij, ex_ in zip(r, ((0, 0), (1, 1), (2, 2), (0, 1)), extra):
        ops.append(div(D * d(q)) + ex_ + rho * src[ij])
    Gam = mu + co["sig"] * rho * k * s**2
    eq_w = (co["al"] * om * rho * P / k - co["be"] * rho * om**2 + co["sd"] * rho * sp.Max(d(k) * d(om), 0) / om)
    ops.append(-s**3 / 2 * (eq_w + div(Gam * d(om))))
    heat = mu / Pr + rho * k * s**2 / 0.9
    ops.append(div(heat * d(th)) + 0.4 * M**2 * (div(D * d(k)) + (mu * d(u) - rho * r12) * d(u)))
    ex, op = numeric(fields), numeric(ops)
    xq, wq = np.polynomial.legendre.leggauss(60)
    xq, wq = 0.5 * (xq + 1), 0.5 * wq * (0.5 * (xq + 1) if pipe else 1.0) * (2 if pipe else 1)
    rq = P0 / ex(xq)[:, 6]
    target = (np.sum(wq * rq), np.sum(wq * rq * ex(xq)[:, 0]))

    class Made(L.Compressible):
        def constraints(self, q):
            rho_, _ = self.props(q)
            wt = self.weights()
            return np.array([np.sum(wt * rho_) - target[0], np.sum(wt * rho_ * q[:, 0]) - target[1]])

    errs = []
    for n in (50, 100, 200, 400):
        p = Made(2 / muw, M, Pr, n, pipe=pipe, stretch=1.5, f1_fixed=F1, source=lambda yc: -op(yc))
        p.g = np.array([F0, P0])
        q, info = p.solve(ex(p.yc), tol=1e-10, max_iter=100)
        if not info["converged"]:
            print("   compressible n=%d did not converge" % n)
        errs.append(relative(q, ex(p.yc)) + [abs(p.g[0] / F0 - 1), abs(p.g[1] / P0 - 1)])
    return report("supersonic %s F1 %s" % ("pipe" if pipe else "channel", F1), errs,
                  ("u", "r11", "r22", "r33", "r12", "s", "th", "F", "P"))


# ----- free shear -------------------------------------------------------------------------------------------------------
def free(flow, shear_only=False, grids=(50, 100, 200, 400)):
    kind, m, r = L.FREE[flow]
    p_ = sp.Rational(m + 1, 2)
    ln2 = sp.log(2)
    S0 = 0.3
    if kind == "mixing":
        lo = r / (1 - r)
        W = 1.0
        f = lo + (1 + sp.tanh(y / 0.3)) / 2
        F = lo * y + (y + 0.3 * sp.log(sp.cosh(y / 0.3))) / 2
        g = sp.exp(-(y / 0.5)**2)
        r12 = -0.02 * (0.2 + g)
    else:
        W = 0.8 if kind == "jet" else 2.5
        b = 0.3 if kind == "jet" else 1.0
        f = sp.exp(-ln2 * (y / b)**2)
        c = sp.sqrt(ln2) / b
        F = sp.sqrt(sp.pi) / (2 * c) * sp.erf(c * y) if m == 0 else (1 - sp.exp(-(c * y)**2)) / (2 * c**2)
        g = sp.exp(-(y / b)**2)
        r12 = 0.02 * (y / b) * g
    base = 0.05 * (0.3 + g)
    r11 = 1.1 * base
    r22 = 0.8 * base
    r33 = r22 + (0.1 * base * (y if m else 1)**2 if m else -0.1 * base)
    om = 0.6 + g
    fields = [f, F, r11, r22, r33, r12, om]
    co = consts(0)
    if shear_only or kind == "wake":
        e1 = e2 = e3 = 0
    elif kind == "mixing":
        e1, e2, e3 = -y * d(f), y * d(f), 0
    else:
        e1 = -p_ * f - y * d(f)
        e3 = f - p_ * F / y**2 if m else 0
        e2 = -e1 - e3
    src, P, k = model(r11, r22, r33, r12, om, d(f), e1, e2, e3, co)
    w = y**m if m else 1

    def diff(D, q):
        return d(w * D * d(q)) / w

    if kind == "jet":
        a, ck, cw = p_ * F / y**m, 2 * p_ * f, (1 + p_) * f
    elif kind == "wake":
        a, ck, cw = S0 * y, S0 * 2 * (m + 1), S0 * (m + 2)
    else:
        a, ck, cw = F, 0, f
    D = co["Dc"] * r22 / om
    az = co["Dc"] * r33 / om / y**2 if m else 0
    stress = []
    for q, ij, ex_ in ((r11, (0, 0), 0), (r22, (1, 1), -2 * az * (r22 - r33)), (r33, (2, 2), 2 * az * (r22 - r33))):
        stress.append(diff(D, q) + ex_ + a * d(q) + ck * q + src[ij])
    shear = diff(D, r12) - az * r12 + a * d(r12) + ck * r12 + src[0, 1]
    eq_w = (diff(co["sig"] * k / om, om) + co["al"] * om * P / k - co["be"] * om**2
            + co["sd"] * sp.Max(d(k) * d(om), 0) / om + a * d(om) + cw * om)
    mom = -d(r12) + F * d(f) if kind == "mixing" else -r12 + a * f
    ex = numeric(fields)
    op_nodes, op_shear, op_mom = numeric(stress + [eq_w]), numeric([shear]), numeric([mom])
    errs, unsolved = [], False
    for n in grids:
        def source(xc, xf):
            out = np.zeros((xc.size, 7))
            nodes = op_nodes(xc)
            out[:, 2], out[:, 3], out[:, 4], out[:, 6] = (-nodes[:, j] for j in range(4))
            if kind == "mixing":
                out[:, 0] = -op_mom(xc)[:, 0]
                out[:-1, 5] = -op_shear(xf[:-1])[:, 0]
            else:
                out[1:, 0] = -op_shear(xf[:-1])[:, 0]
                out[:-1, 5] = -op_mom(xf[:-1])[:, 0]
            return out

        lo_x = -W if kind == "mixing" else 0.0
        ends = (ex(np.array([lo_x]))[0] if kind == "mixing" else ex(np.array([1e-9]))[0], ex(np.array([W]))[0])
        prob = L.FreeShear(flow, n, W, (1.0, 0.05), shear_only, source=source, values=ends)
        if kind == "wake":
            prob.g = np.array([S0])
        exact = ex(prob.xc)
        upper = ex(prob.xf[1:])
        exact[:, 1], exact[:, 5] = upper[:, 1], upper[:, 5]
        if kind == "wake":
            exact[:, 1] = 0.0
        q, info = prob.solve(exact, tol=1e-10, max_iter=200)
        if not info["converged"]:
            unsolved = True
            print("   %s n=%d did not converge" % (flow, n))
        errs.append(relative(q, exact) + ([abs(prob.g[0] / S0 - 1)] if kind == "wake" else []))
    if unsolved:                    # no figures from unsettled states: they depend on the processor
        print("%-28s  no solution" % ("%s%s" % (flow, " shear only" if shear_only else "")), flush=True)
        return False
    names = ["f"] + ([] if kind == "wake" else ["F"]) + ["r11", "r22", "r33", "r12", "om"]
    return report("%s%s" % (flow, " shear only" if shear_only else ""), errs,
                  names + (["eig"] if kind == "wake" else []))


if __name__ == "__main__":
    np.seterr(all="ignore")
    print("largest relative error on 400 cells / order between 200 and 400")
    ok = [sink(F1, False) for F1 in (0.0, 0.5, 1.0)] + [sink(0.5, True)]
    ok += [compressible(pipe, F1) for pipe in (False, True) for F1 in (0.0, 0.5, 1.0)]
    ok += [free(name) for name in ("plane_jet", "round_jet", "plane_wake", "round_wake", "mixing_r03")]
    print("passed %d of %d" % (sum(ok), len(ok)))
