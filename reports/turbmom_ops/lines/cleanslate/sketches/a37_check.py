"""cleanslate A37: symbolic checks of what the 2-D mean momentum equations leave free in the Reynolds stress.

Exact algebra only (no data, no constants). tau_ij = <u_i'u_j'> (in-plane), mean momentum
U.grad U = -grad P + nu lap U - div tau.
"""
import sympy as sp

import sys
print(f"# python {sys.version.split()[0]}, sympy {sp.__version__}; exact symbolic check (no data, no constants)")
x, y, eps = sp.symbols("x y epsilon", positive=True)
txx, tyy, txy, chi, P = [sp.Function(n)(x, y) for n in ("txx", "tyy", "txy", "chi", "P")]


def div(a, b, c):  # rows of the symmetric tensor [[a, c], [c, b]]
    return (sp.diff(a, x) + sp.diff(c, y), sp.diff(c, x) + sp.diff(b, y))


def curl(F):
    return sp.diff(F[1], x) - sp.diff(F[0], y)


# 1. The stress enters the mean vorticity equation only through one scalar, the turbulent torque
#    T = -curl(div tau) = d_xy(txx - tyy) - (d_xx - d_yy) txy.
T = -curl(div(txx, tyy, txy))
T_claim = sp.diff(txx - tyy, x, y) - (sp.diff(txy, x, 2) - sp.diff(txy, y, 2))
assert sp.simplify(T - T_claim) == 0
print("1. T = -curl(div tau) = d_xy(txx-tyy) - (d_xx-d_yy) txy  : verified")

# 2. The null space is the Airy family: txx = chi_yy, tyy = chi_xx, txy = -chi_xy gives div tau = 0 exactly,
#    so it changes neither U, V nor P.
d = div(sp.diff(chi, y, 2), sp.diff(chi, x, 2), -sp.diff(chi, x, y))
assert all(sp.simplify(c) == 0 for c in d)
print("2. Airy stress (chi_yy, chi_xx, -chi_xy) is divergence-free for every chi : verified")

# 3. Counting: given U, V, the two momentum equations fix div tau + grad P (two fields); unknowns P, txx, tyy, txy
#    (four). Isotropic part absorbed in P: three unknowns, two equations, one free scalar = chi (item 2).
#    Conversely any (txx, tyy, txy, P) with the same div tau + grad P differs from a given one by an Airy stress plus
#    an isotropic part q*delta with P shifted by -q: check that a gradient divergence is spanned.
q = sp.Function("q")(x, y)
d2 = div(sp.diff(chi, y, 2) + q, sp.diff(chi, x, 2) + q, -sp.diff(chi, x, y))
assert sp.simplify(d2[0] - sp.diff(q, x)) == 0 and sp.simplify(d2[1] - sp.diff(q, y)) == 0
print("3. Airy + isotropic q: div tau = grad q, absorbed by P -> P - q : verified")

# 4. Thin layer: x = X/eps (slow), stresses of comparable size. T in scaled variables: the normal-stress
#    difference term is O(eps) relative to the shear term d_yy txy.
X = sp.symbols("X")
N_ = sp.Function("N")(X, y)
S_ = sp.Function("S")(X, y)
# d/dx = eps d/dX
T_thin = eps * sp.diff(N_, X, y) - (eps**2 * sp.diff(S_, X, 2) - sp.diff(S_, y, 2))
lead = sp.limit(T_thin, eps, 0)
assert sp.simplify(lead - sp.diff(S_, y, 2)) == 0
print("4. thin layer: T = d_yy txy + O(eps) (normal-stress difference enters at O(eps)) : verified")
print("   first correction:", sp.simplify(sp.diff(T_thin, eps).subs(eps, 0)))
