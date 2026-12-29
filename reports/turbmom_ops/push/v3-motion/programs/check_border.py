"""Border test of form C on paper (../form_c_whole.md, section 4).
kappa = u*/(y U'), medium nu_e = lam u* y, eddy carries the share F of the stress; border b: finer motion is smaller than b y."""
import math

import sympy as sp

lam, kap, F, b, C, p, q, ust, y = sp.symbols("lambda kappa F b C p q u_s y", positive=True)
Up = ust / (kap * y)
print("medium's share of the stress:", sp.simplify(lam * ust * y * Up / ust**2), " so kappa = lambda/(1-F)")
eps = ust**2 * Up                                            # what the mean gives per volume; handed down through the border
print("medium at the border b y:  nu_e/(u* y) =", sp.simplify(C * eps**sp.Rational(1, 3) * (b * y)**sp.Rational(4, 3) / (ust * y)))
# friction of the eddy with its own medium: Cf = u*^2/(u*/kappa)^2 = kappa^2,  Re = (u*/kappa) y/nu_e = 1/(kappa lambda),  Cf ~ Re^-p
L, K, B = sp.symbols("L K B", real=True)                     # logarithms
k_of_l = sp.solve(sp.Eq(2 * K, p * (K + L)), K)[0]
print("ln kappa per ln lambda, q =", sp.simplify(k_of_l / L))
sol = sp.solve([sp.Eq(K, q * L), sp.Eq(L, -K / 3 + sp.Rational(4, 3) * B)], [K, L], dict=True)[0]
print("ln kappa per ln b =", sp.simplify(sol[K] / B))


def factor(pv, border=2.0):
    qv = pv / (2 - pv)
    return border ** (4 * qv / (3 + qv))


for name, pv in (("no eddy, or p = 1 (published lower families)", 1.0), ("0.67 (channel, upper, short range)", 0.67), ("0.54 (Couette, upper, short range)", 0.54), ("0.5", 0.5), ("0.25", 0.25), ("0", 0.0)):
    print(f"p = {name}: kappa changes by {factor(pv):.2f} when the border moves twofold")
e = math.log(1.1, 2)
qv = 3 * e / (4 - e)
print(f"10% line: q <= {qv:.3f}, p <= {2 * qv / (1 + qv):.3f}")
print(f"check: factor at that p {factor(2 * qv / (1 + qv)):.4f}")
