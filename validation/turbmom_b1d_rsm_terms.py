"""Symbolic check of the 1-D terms of the Reynolds-stress equations used by src/turbmom/b1d_rsm.py.

Written independently of the solver. Run:  python validation/turbmom_b1d_rsm_terms.py
Method: axisymmetric fields are built in CARTESIAN coordinates (x, y, z), where no curvature term exists, the
Cartesian operators are applied, and the result is turned into the (r, theta, z) basis at theta = 0 and compared with
the closed cylindrical forms of rsm_equations.md. The Coriolis term is derived from the fluctuating momentum equation.
Every line prints the number of components that differ from zero after simplification (must be 0).
"""
import sympy as sp

x, y, z = sp.symbols("x y z", real=True)
r = sp.symbols("r", positive=True)
nu = sp.symbols("nu", positive=True)
Om = sp.symbols("Omega", real=True)
rr = sp.sqrt(x * x + y * y)

# generic radial profiles (undefined functions of r)
NAMES = ["rr", "tt", "zz", "rt", "rz", "tz"]
IDX = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
Rf = [sp.Function("R_" + n)(r) for n in NAMES]
Ut, Uz, eps, K = (sp.Function(n)(r) for n in ("U_t", "U_z", "eps", "T"))
Rc = sp.zeros(3, 3)
for f, (i, j) in zip(Rf, IDX):
    Rc[i, j] = Rc[j, i] = f
Cm = sp.symbols("Cmu_sig", positive=True)

c, s = x / rr, y / rr
Q = sp.Matrix([[c, -s, 0], [s, c, 0], [0, 0, 1]])          # columns: e_r, e_theta, e_z
at = {x: r, y: 0}


def cart(expr_r):
    """A radial function as a function of x, y."""
    return expr_r.subs(r, rr)


R_cart = Q * Rc.applyfunc(cart) * Q.T
U_cart = Q * sp.Matrix([0, cart(Ut), cart(Uz)])
xs = (x, y, z)


def point(e):
    """Value at theta = 0 (x = r, y = 0), derivatives evaluated."""
    e = e.doit()
    e = e.subs(at)
    return sp.simplify(e.doit())


def nonzero(M):
    return sum(1 for e in M if sp.simplify(e) != 0)


# closed cylindrical forms -----------------------------------------------------------------------------------------
Lam = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])


def Lop(X):
    return Lam * X + X * Lam.T


G = sp.Matrix([[0, -Ut / r, 0], [Ut.diff(r), 0, 0], [Uz.diff(r), 0, 0]])      # G_ij = dU_i/dx_j
P_cyl = -(Rc * G.T + G * Rc.T)
conv_cyl = Ut / r * Lop(Rc)
D = nu * sp.eye(3) + Cm * K * Rc
dR = Rc.diff(r)
flux_r = D[0, 0] * dR + D[0, 1] * Lop(Rc) / r
flux_t = D[1, 0] * dR + D[1, 1] * Lop(Rc) / r
diff_cyl = (r * flux_r).diff(r) / r + Lop(flux_t) / r
diff_eps_cyl = (r * D[0, 0] * eps.diff(r)).diff(r) / r

# Cartesian operators ----------------------------------------------------------------------------------------------
G_cart = sp.Matrix(3, 3, lambda i, j: U_cart[i].diff(xs[j]))
G_at = G_cart.applyfunc(point)
print("velocity gradient, components differing:", nonzero(G_at - G))
P_cart = -(R_cart * G_cart.T + G_cart * R_cart.T)
print("production, components differing:", nonzero(P_cart.applyfunc(point) - P_cyl))
conv_cart = sp.Matrix(3, 3, lambda i, j: sum(U_cart[k] * R_cart[i, j].diff(xs[k]) for k in range(3)))
print("mean convection by swirl, components differing:", nonzero(conv_cart.applyfunc(point) - conv_cyl))

eps_cart = cart(eps)
D_cart = nu * sp.eye(3) + Cm * cart(K) * R_cart


def div_flux(field):
    return sum(sum(D_cart[l, m] * field.diff(xs[m]) for m in range(3)).diff(xs[l]) for l in range(3))


diff_cart = sp.zeros(3, 3)
for (i, j) in IDX:
    diff_cart[i, j] = diff_cart[j, i] = point(div_flux(R_cart[i, j]))
print("gradient diffusion of the stresses, components differing:", nonzero(diff_cart - diff_cyl))
print("gradient diffusion of epsilon, differing:", int(sp.simplify(point(div_flux(eps_cart)) - diff_eps_cyl) != 0))
print("trace of L(X) for symmetric X (no curvature term in k):", sp.simplify(Lop(Rc).trace()))

# mean momentum: div (nu (grad U + grad U^T) - R) in the theta and z directions
S_cart = nu * (G_cart + G_cart.T) - R_cart
mom = sp.Matrix([sum(S_cart[i, j].diff(xs[j]) for j in range(3)) for i in range(3)]).applyfunc(point)
tau_rt = nu * (Ut.diff(r) - Ut / r) - Rc[0, 1]
tau_rz = nu * Uz.diff(r) - Rc[0, 2]
print("theta momentum (1/r^2) d(r^2 tau)/dr, differing:", int(sp.simplify(mom[1] - (r**2 * tau_rt).diff(r) / r**2) != 0))
print("z momentum (1/r) d(r tau)/dr, differing:", int(sp.simplify(mom[2] - (r * tau_rz).diff(r) / r) != 0))

# Coriolis: du_i/dt = ... - 2 eps_ikm Om_k u_m, then <u_j du_i/dt + u_i du_j/dt>
om = sp.Matrix(sp.symbols("O1:4"))
u = sp.Matrix(sp.symbols("u1:4"))
rhs = -2 * om.cross(u)
pair = sp.expand(rhs * u.T + u * rhs.T)
moments = sp.Matrix(3, 3, lambda i, j: sp.Symbol("R%d%d" % (min(i, j), max(i, j))))
avg = pair.subs({u[i] * u[j]: moments[i, j] for i in range(3) for j in range(i, 3)}, simultaneous=True)
Ot = sp.Matrix(3, 3, lambda i, m: sum(sp.LeviCivita(i + 1, k + 1, m + 1) * om[k] for k in range(3)))
F_form = -2 * (Ot * moments + moments * Ot.T)
print("Coriolis term F = -2 (Ot R + R Ot^T), components differing:", nonzero(sp.expand(avg - F_form)))
W_abs = lambda Gm, O: (Gm - Gm.T) / 2 + O
Ot_z = Ot.subs({om[0]: 0, om[1]: 0, om[2]: Om})
G_solid = -Ot_z                                               # fluid at rest seen from a frame rotating at Om
print("absolute rotation of fluid at rest seen from a rotating frame, nonzero components:",
      nonzero(W_abs(G_solid, Ot_z)))
# plane shear dU/dy with spanwise rotation: production plus Coriolis for the four stresses
a, Sh = sp.symbols("Omega S")
P_plane = -(moments * sp.Matrix([[0, Sh, 0], [0, 0, 0], [0, 0, 0]]).T + sp.Matrix([[0, Sh, 0], [0, 0, 0], [0, 0, 0]]) * moments)
F_plane = F_form.subs({om[0]: 0, om[1]: 0, om[2]: a})
tot = sp.expand(P_plane + F_plane)
for n_, (i, j) in zip(["uu", "vv", "ww", "uv"], [(0, 0), (1, 1), (2, 2), (0, 1)]):
    print("plane P+F", n_, "=", tot[i, j])
