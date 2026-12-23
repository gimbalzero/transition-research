"""Symbolic check of the self-similar stress forms with exact production (baseline_rsm.md section 9).

Run:  python validation/turbmom_b1d_ssglrr_similarity_terms.py
Method: the dimensional mean field and stresses are written in (x, y), differentiated, scaled, and compared with the
forms on the page. The one thin-layer step is dropping dV/dx (and, for the sink flow, dv/ds), which is shown to be of
higher order in eta. Components: 1 streamwise, 2 across the layer, 3 spanwise or azimuthal.
"""
import sympy as sp

x, y = sp.symbols("x y", positive=True)
h = sp.symbols("eta", positive=True)
Q = sp.symbols("Q", positive=True)
f = sp.Function("f")
rf = {n: sp.Function("r" + n) for n in ("11", "22", "33", "12")}
eta = y / x


def stresses(scale2):
    a, b, c, d = (scale2 * rf[n](eta) for n in ("11", "22", "33", "12"))
    return sp.Matrix([[a, d, 0], [d, b, 0], [0, 0, c]])


def at_eta(e, rate):
    return sp.simplify((e / rate).doit().subs(y, h * x).doit())


r = sp.Matrix([[rf["11"](h), rf["12"](h), 0], [rf["12"](h), rf["22"](h), 0], [0, 0, rf["33"](h)]])
r11, r22, r33, r12 = r[0, 0], r[1, 1], r[2, 2], r[0, 1]
fp = f(h).diff(h)


def jet(m):
    p = sp.Rational(m + 1, 2)
    Us = x**-p
    F = sp.Function("F")
    U = Us * f(eta)
    V = Us * (eta * f(eta) - p * F(eta) / eta**m)
    Fp = f(h) * h**m
    e1 = -p * f(h) - h * fp
    e2 = f(h) + h * fp - p * f(h) + p * m * F(h) / h**(m + 1)
    e3 = sp.Integer(0) if m == 0 else f(h) - p * F(h) / h**(m + 1)

    def fix(e):
        return e.subs(F(h).diff(h), Fp)

    d2V = fix(at_eta(sp.diff(V, y), Us / x))
    print("  jet m=%d: dV/dy - e2 = %s,  continuity e1 + e2 + e3 = %s" % (
        m, sp.simplify(d2V - e2), sp.simplify(e1 + e2 + e3)))
    R = stresses(Us**2)
    G11 = at_eta(sp.diff(U, x), Us / x)
    print("  jet m=%d: dU/dx - e1 = %s, dU/dy - f' = %s" % (
        m, sp.simplify(G11 - e1), sp.simplify(at_eta(sp.diff(U, y), Us / x) - fp)))
    conv = [sp.simplify(fix(at_eta(U * R[i, j].diff(x) + V * R[i, j].diff(y), Us**3 / x))
                        - (-2 * p * f(h) * r[i, j] - p * F(h) * r[i, j].diff(h) / h**m))
            for i, j in ((0, 0), (1, 1), (2, 2), (0, 1))]
    print("  jet m=%d: convection components differing %d" % (m, sum(1 for v in conv if v != 0)))
    G = sp.Matrix([[e1, fp, 0], [0, e2, 0], [0, 0, e3]])
    P = -(r * G.T + G * r.T)
    page = {(0, 0): -2 * (r11 * e1 + r12 * fp), (1, 1): -2 * r22 * e2, (2, 2): -2 * r33 * e3,
            (0, 1): -(r22 * fp + r12 * (e1 + e2))}
    print("  jet m=%d: production components differing %d" % (m, sum(1 for ij, v in page.items()
                                                               if sp.simplify(P[ij] - v) != 0)))


def mixing():
    F = sp.Function("F")
    U = f(eta)
    V = eta * f(eta) - F(eta)

    def fix(e):
        return e.subs(F(h).diff(h), f(h))

    print("  mixing: dU/dx + eta f' = %s, dV/dy - eta f' = %s" % (
        sp.simplify(at_eta(sp.diff(U, x), 1 / x) + h * fp),
        sp.simplify(fix(at_eta(sp.diff(V, y), 1 / x)) - h * fp)))
    R = stresses(1)
    conv = [sp.simplify(fix(at_eta(U * R[i, j].diff(x) + V * R[i, j].diff(y), 1 / x)) + F(h) * r[i, j].diff(h))
            for i, j in ((0, 0), (1, 1), (2, 2), (0, 1))]
    print("  mixing: convection components differing %d" % sum(1 for v in conv if v != 0))


def sink():
    """Downstream coordinate s = -x, x the distance to the sink; U_e = Q/x, u = U_e f, v = -U_e eta f."""
    Ue = Q / x
    e = f(h) + h * fp
    U = Ue * f(eta)
    V = -Ue * eta * f(eta)
    rate = Ue / x
    print("  sink: du/ds - e = %s, du/dy - f' = %s, dv/dy + e = %s, dv/ds over U_e/x = %s (order eta)" % (
        sp.simplify(at_eta(-sp.diff(U, x), rate) - e), sp.simplify(at_eta(sp.diff(U, y), rate) - fp),
        sp.simplify(at_eta(sp.diff(V, y), rate) + e), sp.simplify(at_eta(-sp.diff(V, x), rate))))
    R = stresses(Ue**2)
    conv = [sp.simplify(at_eta(U * (-R[i, j].diff(x)) + V * R[i, j].diff(y), Ue**3 / x) - 2 * f(h) * r[i, j])
            for i, j in ((0, 0), (1, 1), (2, 2), (0, 1))]
    print("  sink: convection differs from 2 f r in %d components" % sum(1 for v in conv if v != 0))
    w = sp.Function("w")
    om = Q / x**2 * w(eta)
    print("  sink: omega convection - 2 f w =",
          sp.simplify(at_eta(U * (-om.diff(x)) + V * om.diff(y), Q**2 / x**4) - 2 * f(h) * w(h)))
    G = sp.Matrix([[e, fp, 0], [0, -e, 0], [0, 0, 0]])
    P = -(r * G.T + G * r.T)
    page = {(0, 0): -2 * r12 * fp - 2 * r11 * e, (1, 1): 2 * r22 * e, (2, 2): 0, (0, 1): -r22 * fp}
    print("  sink: production components differing", sum(1 for ij, v in page.items()
                                                         if sp.simplify(P[ij] - v) != 0),
          " P difference", sp.simplify(P.trace() / 2 + r12 * fp + (r11 - r22) * e))


def round_diffusion():
    """The azimuthal part of the stress diffusion in an axisymmetric layer: L(L(R)) for the components used."""
    Lam = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])          # order (r, theta, x)
    a, b, c, d = sp.symbols("rr tt xx rx")
    R = sp.Matrix([[a, 0, d], [0, b, 0], [d, 0, c]])
    L = lambda X: Lam * X + X * Lam.T  # noqa: E731
    LL = L(L(R))
    print("  round layer: L(L(R)) rr, tt, xx, rx =", LL[0, 0], "|", LL[1, 1], "|", LL[2, 2], "|", LL[0, 2])


if __name__ == "__main__":
    jet(0)
    jet(1)
    mixing()
    sink()
    round_diffusion()
