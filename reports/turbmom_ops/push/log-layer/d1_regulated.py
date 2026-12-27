"""Algebra of the flow with viscosity nu(y) = m y: force, pressure source, energy book, mean flow."""
import sympy as sp
x, y, z, m, V, A = sp.symbols("x y z m V A", positive=True)
X = (x, y, z); nu = m * y
a = [sp.Function(n)(*X) for n in "abc"]                  # u = curl a: any solenoidal field
u = [sp.diff(a[2], y) - sp.diff(a[1], z), sp.diff(a[0], z) - sp.diff(a[2], x), sp.diff(a[1], x) - sp.diff(a[0], y)]
S = [[(sp.diff(u[i], X[j]) + sp.diff(u[j], X[i])) / 2 for j in range(3)] for i in range(3)]
lap = lambda f: sum(sp.diff(f, s, 2) for s in X)
f = [sum(sp.diff(2 * nu * S[i][j], X[j]) for j in range(3)) for i in range(3)]
z0 = lambda e: sp.simplify(sp.expand(e.doit())) == 0
print("force = nu lap u_i + nu' (d_y u_i + d_i v):", all(z0(f[i] - nu * lap(u[i]) - m * (sp.diff(u[i], y) + sp.diff(u[1], X[i]))) for i in range(3)))
print("div force = 2 nu' lap v:", z0(sum(sp.diff(f[i], X[i]) for i in range(3)) - 2 * m * lap(u[1])))
work = sum(u[i] * f[i] for i in range(3)) + 2 * nu * sum(S[i][j] ** 2 for i in range(3) for j in range(3))
print("u.force + 2 nu S:S is a divergence:", z0(work - sum(sp.diff(2 * nu * S[i][j] * u[i], X[j]) for i in range(3) for j in range(3))))
print("dropping the nu' term breaks the energy book:", not z0(work - sum(u[i] * m * (sp.diff(u[i], y) + sp.diff(u[1], X[i])) for i in range(3)) - sum(sp.diff(2 * nu * S[i][j] * u[i], X[j]) for i in range(3) for j in range(3))))
U = V * sp.log(y)
print("mean viscous stress for U = V ln y:", sp.simplify(nu * sp.diff(U, y)), " (same at every height)")
k, I, B = sp.symbols("kappa I B", positive=True)
bal = I / k**2 + 1 / (k * A) - 1                          # u_tau = 1, V = 1/kappa, nu = y/A
print("with B = A/kappa:  kappa^2 =", sp.solve(sp.simplify(bal.subs(A, B * k) * k**2), I)[0], "= I  -> kappa^2 = I + 1/B")
