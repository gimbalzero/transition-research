"""fp1: the exact statements of the first-principles walk, checked symbolically (sympy).

Owner sandbox, 2026-12-13. Screen-grade: these are identities of the incompressible Navier-Stokes equations, not a
law and not evidence for one. Each check prints PASS or FAIL; the script exits non-zero on any FAIL.

A  Averaging the momentum equation leaves exactly one extra term, the divergence of <u'u'> (single Fourier mode in
   x and z with arbitrary complex wall-normal shapes; average = average over the phase).
B  In the energy equation the nonlinear term and the pressure term are pure divergences (they move energy, they do
   not create or destroy it), for any divergence-free field.
C  The divergence of the advection term about a parallel mean flow U(y) is 2 U' dv'/dx + d_i d_j (u'_i u'_j): the
   pressure obeys a Poisson equation whose "rapid" source is linear in the fluctuation.
D  In parallel shear the mean gradient feeds only <u'u'> and <u'v'>: P_11 = -2 <u'v'> U', P_22 = P_33 = 0,
   P_12 = -<v'v'> U'.
E  For linear dynamics with white forcing the second moment obeys a closed equation (no third moments):
   dR/dt = L R + R L^T + B B^T.
"""
import sys
import sympy as sp

ok = True


def report(tag, cond, note=""):
    global ok
    ok = ok and bool(cond)
    print(f"{tag}: {'PASS' if cond else 'FAIL'} {note}")


x, y, z, phi = sp.symbols("x y z phi", real=True)
al, be = sp.symbols("alpha beta", positive=True)
X = (x, y, z)

# ---------------------------------------------------------------- A
Vr, Vi, Er, Ei = [sp.Function(n, real=True)(y) for n in ("Vr", "Vi", "Er", "Ei")]
k2 = al**2 + be**2
th = al * x + be * z + phi
# hat(u) = (i/k^2)(alpha V' - beta E), hat(v) = V, hat(w) = (i/k^2)(beta V' + alpha E); V = Vr + i Vi, E = Er + i Ei
ur, ui = -(al * Vi.diff(y) - be * Ei) / k2, (al * Vr.diff(y) - be * Er) / k2
wr, wi = -(be * Vi.diff(y) + al * Ei) / k2, (be * Vr.diff(y) + al * Er) / k2
real_mode = lambda a, b: a * sp.cos(th) - b * sp.sin(th)          # Re[(a + i b) exp(i theta)]
up = (real_mode(ur, ui), real_mode(Vr, Vi), real_mode(wr, wi))
div = sum(up[i].diff(X[i]) for i in range(3))
report("A0 continuity of the mode", sp.simplify(div) == 0)
avg = lambda e: sp.simplify(sp.integrate(sp.expand(e), (phi, 0, 2 * sp.pi)) / (2 * sp.pi))
for i, name in enumerate("xyz"):
    adv = sum(up[j] * up[i].diff(X[j]) for j in range(3))          # (u'.grad)u'_i
    lhs = avg(adv)
    rhs = sp.simplify(avg(up[i] * up[1]).diff(y))                   # d<u'_i v'>/dy (x, z derivatives of an average vanish)
    report(f"A{i+1} <(u'.grad)u'>_{name} = d<u'_{name} v'>/dy", sp.simplify(lhs - rhs) == 0)
report("A4 the average of each fluctuation component is zero", all(avg(c) == 0 for c in up))

# ---------------------------------------------------------------- B
A = [sp.Function(f"A{i}")(x, y, z) for i in range(3)]
u = (A[2].diff(y) - A[1].diff(z), A[0].diff(z) - A[2].diff(x), A[1].diff(x) - A[0].diff(y))   # u = curl A
p = sp.Function("p")(x, y, z)
report("B0 curl A is divergence-free", sp.simplify(sum(u[i].diff(X[i]) for i in range(3))) == 0)
e = sum(c**2 for c in u) / 2
work_nl = sum(u[i] * u[j] * u[i].diff(X[j]) for i in range(3) for j in range(3))             # u.(u.grad)u
flux_nl = sum((e * u[j]).diff(X[j]) for j in range(3))                                         # div(e u)
report("B1 u.(u.grad)u = div(|u|^2 u / 2)", sp.expand(work_nl - flux_nl) == 0)
work_p = sum(u[i] * p.diff(X[i]) for i in range(3))
flux_p = sum((p * u[i]).diff(X[i]) for i in range(3))
report("B2 u.grad p = div(p u)", sp.expand(work_p - flux_p) == 0)

# ---------------------------------------------------------------- C
U = sp.Function("U")(y)
tot = (U + u[0], u[1], u[2])
div_adv = sum((sum(tot[j] * tot[i].diff(X[j]) for j in range(3))).diff(X[i]) for i in range(3))
claim = 2 * U.diff(y) * u[1].diff(x) + sum((u[i] * u[j]).diff(X[i]).diff(X[j]) for i in range(3) for j in range(3))
report("C1 div[(u.grad)u] = 2 U' dv'/dx + d_i d_j(u'_i u'_j)", sp.expand(div_adv - claim) == 0,
       "(so laplacian(p)/rho = -[that]; the first source is linear in u')")

# ---------------------------------------------------------------- D
R = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"R{min(i,j)+1}{max(i,j)+1}"))
Up = sp.Symbol("Uprime")
G = sp.zeros(3, 3)
G[0, 1] = Up                                                        # G[i, k] = dU_i/dx_k: only dU/dy
P = -(R * G.T + G * R)                                              # P_ij = -(R_ik dU_j/dx_k + R_jk dU_i/dx_k)
report("D1 P_11 = -2 R_12 U'", sp.simplify(P[0, 0] + 2 * R[0, 1] * Up) == 0)
report("D2 P_22 = P_33 = 0", P[1, 1] == 0 and P[2, 2] == 0)
report("D3 P_12 = -R_22 U'", sp.simplify(P[0, 1] + R[1, 1] * Up) == 0,
       "(the shear stress is produced from <v'v'>, which the mean gradient does not feed)")

# ---------------------------------------------------------------- E
h = sp.Symbol("h", positive=True)
L = sp.Matrix(2, 2, sp.symbols("l11 l12 l21 l22"))
B = sp.Matrix(2, 2, sp.symbols("b11 b12 b21 b22"))
R2 = sp.Matrix(2, 2, [sp.Symbol("r11"), sp.Symbol("r12"), sp.Symbol("r12"), sp.Symbol("r22")])
I2 = sp.eye(2)
# q+ = (I + h L) q + sqrt(h) B xi, xi independent of q, <xi> = 0, <xi xi^T> = I: only second moments of q enter
Rplus = (I2 + h * L) * R2 * (I2 + h * L).T + h * B * B.T
rate = ((Rplus - R2) / h).applyfunc(lambda t: sp.limit(sp.expand(t), h, 0))
report("E1 dR/dt = L R + R L^T + B B^T (closed at second order)",
       (rate - (L * R2 + R2 * L.T + B * B.T)).applyfunc(sp.expand) == sp.zeros(2, 2))

print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
