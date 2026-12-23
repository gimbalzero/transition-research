"""Symbolic check of the 1-D forms in reports/turbmom_ops/b1d/baseline_rsm.md (SSG/LRR-omega).

Run:  python validation/turbmom_b1d_ssglrr_terms.py
Method: axisymmetric fields are built in CARTESIAN coordinates, where no curvature term exists, the model's Cartesian
operators are applied, and the result is turned into the (r, theta, z) basis at theta = 0 and compared with the closed
forms written on the page. Rotating frame: the Coriolis term is derived from the fluctuating momentum equation, and the
model's W is the absolute one. Each "differing" count must be 0.
"""
import sympy as sp

x, y, z = sp.symbols("x y z", real=True)
r = sp.symbols("r", positive=True)
nu, k_s = sp.symbols("nu D_over_Cmu", positive=True)
Om = sp.symbols("Omega", real=True)
rr = sp.sqrt(x * x + y * y)

Rf = [sp.Function("R_" + n)(r) for n in ("rr", "tt", "zz", "rt", "rz", "tz")]
IDX = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
V, U, W_, S_ = (sp.Function(n)(r) for n in ("V", "U", "omega", "s"))     # V: swirl, U: axial (relative frame)
Rc = sp.zeros(3, 3)
for f, (i, j) in zip(Rf, IDX):
    Rc[i, j] = Rc[j, i] = f
c, s_ = x / rr, y / rr
Q = sp.Matrix([[c, -s_, 0], [s_, c, 0], [0, 0, 1]])
xs = (x, y, z)


def cart(e):
    return e.subs(r, rr)


def point(e):
    return sp.simplify(e.doit().subs({x: r, y: 0}).doit())


def nonzero(M):
    return sum(1 for e in M if sp.simplify(e) != 0)


R_cart = Q * Rc.applyfunc(cart) * Q.T
U_cart = Q * sp.Matrix([0, cart(V), cart(U)])
G_cart = sp.Matrix(3, 3, lambda i, j: U_cart[i].diff(xs[j]))

# ----- closed forms on the page (component order r, theta, z) ---------------------------------------------------------
sg, tg = (V.diff(r) - V / r) / 2, U.diff(r) / 2                  # S_rt, S_rz
w1, w2 = -(V.diff(r) + V / r) / 2 - Om, -U.diff(r) / 2           # absolute W_rt, W_rz
S_cyl = sp.Matrix([[0, sg, tg], [sg, 0, 0], [tg, 0, 0]])
W_cyl = sp.Matrix([[0, w1, w2], [-w1, 0, 0], [-w2, 0, 0]])
Lam = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])


def Lop(X):
    return Lam * X + X * Lam.T


Rrr, Rtt, Rzz, Rrt, Rrz, Rtz = Rf
ang = V / r + Om
vor = V.diff(r) + V / r + 2 * Om
PF_page = {"rr": 4 * ang * Rrt, "tt": -2 * (V.diff(r) + V / r + 2 * Om) * Rrt, "zz": -2 * U.diff(r) * Rrz,
           "rt": 2 * ang * Rtt - vor * Rrr, "rz": 2 * ang * Rtz - U.diff(r) * Rrr,
           "tz": -vor * Rrz - U.diff(r) * Rrt}
PF_keys = list(PF_page)

# Coriolis from du/dt = ... - 2 Om x u
om = sp.Matrix([0, 0, Om])
u = sp.Matrix(sp.symbols("u1:4"))
rhs = -2 * om.cross(u)
pair = sp.expand(rhs * u.T + u * rhs.T)
mom_sym = sp.Matrix(3, 3, lambda i, j: sp.Symbol("R%d%d" % (min(i, j), max(i, j))))
F = pair.subs({u[i] * u[j]: mom_sym[i, j] for i in range(3) for j in range(i, 3)}, simultaneous=True)
F_cart = F.subs({mom_sym[i, j]: R_cart[i, j] for i in range(3) for j in range(i, 3)}, simultaneous=True)
P_cart = -(R_cart * G_cart.T + G_cart * R_cart.T)
conv_cart = sp.Matrix(3, 3, lambda i, j: sum(U_cart[k] * R_cart[i, j].diff(xs[k]) for k in range(3)))
PFC = (P_cart + F_cart - conv_cart).applyfunc(point)
print("production + Coriolis - convection, six components differing:",
      sum(1 for key, (i, j) in zip(PF_keys, IDX) if sp.simplify(PFC[i, j] - PF_page[key]) != 0))
print("P = tr/2, difference:", sp.simplify((P_cart.applyfunc(point)).trace() / 2
                                          + Rrt * (V.diff(r) - V / r) + Rrz * U.diff(r)))

G_at = G_cart.applyfunc(point)
Om_t = sp.Matrix(3, 3, lambda i, m: sum(sp.LeviCivita(i + 1, k + 1, m + 1) * om[k] for k in range(3)))
S_at, W_at = (G_at + G_at.T) / 2, (G_at - G_at.T) / 2 + Om_t
print("strain, components differing:", nonzero(S_at - S_cyl))
print("absolute rotation tensor, components differing:", nonzero(W_at - W_cyl))
print("W of fluid at rest seen from a rotating frame (nonzero components):",
      nonzero(((-Om_t) - (-Om_t).T) / 2 + Om_t))

# diffusion: GGDH for the stresses, isotropic for omega
omg = W_
D_cart = nu * sp.eye(3) + k_s * R_cart / cart(omg)


def div_flux(D, field):
    return sum(sum(D[l, m] * field.diff(xs[m]) for m in range(3)).diff(xs[l]) for l in range(3))


D_cyl = nu * sp.eye(3) + k_s * Rc / omg
dR = Rc.diff(r)
flux_r = D_cyl[0, 0] * dR + D_cyl[0, 1] * Lop(Rc) / r
flux_t = D_cyl[1, 0] * dR + D_cyl[1, 1] * Lop(Rc) / r
diff_cyl = (r * flux_r).diff(r) / r + Lop(flux_t) / r
diff_cart = sp.zeros(3, 3)
for (i, j) in IDX:
    diff_cart[i, j] = diff_cart[j, i] = point(div_flux(D_cart, R_cart[i, j]))
print("generalised gradient diffusion of the stresses, components differing:", nonzero(diff_cart - diff_cyl))
k_cyl = (Rrr + Rtt + Rzz) / 2
k_cart = sum(R_cart[i, i] for i in range(3)) / 2
Gam = sp.Function("Gamma")(r)
iso = cart(Gam) * sp.eye(3)
print("omega diffusion, difference:", sp.simplify(point(div_flux(iso, cart(omg))) - (r * Gam * omg.diff(r)).diff(r) / r))
print("grad k . grad omega, difference:",
      sp.simplify(point(sum(k_cart.diff(q) * cart(omg).diff(q) for q in xs)) - k_cyl.diff(r) * omg.diff(r)))
print("trace of L(X), symmetric X (no curvature term in k):", sp.simplify(Lop(Rc).trace()))

tau_cart = nu * (G_cart + G_cart.T) - R_cart
mom = sp.Matrix([sum(tau_cart[i, j].diff(xs[j]) for j in range(3)) for i in range(3)]).applyfunc(point)
tau_rt = nu * (V.diff(r) - V / r) - Rrt
tau_rz = nu * U.diff(r) - Rrz
print("theta momentum (1/r^2)(r^2 tau)', difference:", sp.simplify(mom[1] - (r**2 * tau_rt).diff(r) / r**2))
print("z momentum (1/r)(r tau)', difference:", sp.simplify(mom[2] - (r * tau_rz).diff(r) / r))

# the unknown s = omega^(-1/2): -(s^3/2) x (omega equation) on the page
m_ = sp.symbols("m", integer=True, nonnegative=True)
al, be, sd, P, k_, Vw = sp.symbols("alpha beta sigma_d P k V_n")
kf = sp.Function("k")(r)
om_s = S_**-2
for m_val in (0, 1):
    eq = (al * P * om_s / kf - be * om_s**2 + (r**m_val * Gam * om_s.diff(r)).diff(r) / r**m_val
          + sd / om_s * kf.diff(r) * om_s.diff(r) - Vw * om_s.diff(r))
    page = ((r**m_val * Gam * S_.diff(r)).diff(r) / r**m_val - 3 * Gam * S_.diff(r)**2 / S_ - al * P * S_ / (2 * kf)
            + be / (2 * S_) + sd * S_**2 * kf.diff(r) * S_.diff(r) - Vw * S_.diff(r))
    print("s equation, m = %d, difference:" % m_val, sp.simplify(-S_**3 / 2 * eq - page))
print("wall balance -3 nu s'^2/s + beta/(2 s) = 0 gives s' =", sp.sqrt(be / (6 * nu)))

# plane forms (channel, rotating channel, transpiration): pressure-strain components
a11, a22, a33, a12, sig, w, k, eps, Pk, C1, C1s, C2, C3, C3s, C4, C5 = sp.symbols(
    "a11 a22 a33 a12 sigma w k eps P C1 C1s C2 C3 C3s C4 C5")


def pressure_strain(a, S, W):
    II = sum(a[i, j]**2 for i in range(3) for j in range(3))
    I = sp.eye(3)
    return (-(C1 * eps + C1s * Pk) * a + C2 * eps * (a * a - I * (a * a).trace() / 3) + (C3 - C3s * sp.sqrt(II)) * k * S
            + C4 * k * (a * S + S * a - sp.Rational(2, 3) * (a * S).trace() * I) + C5 * k * (a * W.T + W * a.T))


a = sp.Matrix([[a11, a12, 0], [a12, a22, 0], [0, 0, a33]])
S = sp.Matrix([[0, sig, 0], [sig, 0, 0], [0, 0, 0]])
W = sp.Matrix([[0, w, 0], [-w, 0, 0], [0, 0, 0]])
Pi = pressure_strain(a, S, W)
II = a11**2 + a22**2 + a33**2 + 2 * a12**2
lin = -(C1 * eps + C1s * Pk)
page = {(0, 0): lin * a11 + C2 * eps * (a11**2 + a12**2 - II / 3) + C4 * k * 2 * a12 * sig / 3 + 2 * C5 * k * a12 * w,
        (1, 1): lin * a22 + C2 * eps * (a22**2 + a12**2 - II / 3) + C4 * k * 2 * a12 * sig / 3 - 2 * C5 * k * a12 * w,
        (2, 2): lin * a33 + C2 * eps * (a33**2 - II / 3) - C4 * k * 4 * a12 * sig / 3,
        (0, 1): lin * a12 + C2 * eps * a12 * (a11 + a22) + (C3 - C3s * sp.sqrt(II)) * k * sig
        + C4 * k * (a11 + a22) * sig + C5 * k * (a22 - a11) * w}
print("plane pressure-strain, components differing:", sum(1 for ij, e in page.items() if sp.simplify(Pi[ij] - e) != 0))
print("its trace:", sp.simplify(Pi.trace()))
# plane production + Coriolis
Rp = sp.Matrix(3, 3, lambda i, j: mom_sym[i, j])
Sh = sp.symbols("S")
Gp = sp.Matrix([[0, Sh, 0], [0, 0, 0], [0, 0, 0]])
Pp = -(Rp * Gp.T + Gp * Rp.T)
tot = sp.expand(Pp + F)
for name, (i, j) in zip(["uu", "vv", "ww", "uv"], [(0, 0), (1, 1), (2, 2), (0, 1)]):
    print("plane P+F", name, "=", tot[i, j])
# cylindrical pressure-strain: the tensor form is algebraic, so its (r, theta, z) components are the same matrix
# expression in S_cyl, W_cyl; printed for the 1-D zero pattern (no swirl: R_rt = R_tz = 0)
print("swirl-free strain and rotation:", S_cyl.subs({V: 0, Om: 0}).doit().tolist())
