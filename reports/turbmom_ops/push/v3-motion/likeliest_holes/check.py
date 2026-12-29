"""Small exact checks for ../likeliest_holes.md.
1  Without noise no smooth positive state meets the conditions: <L ln p>_p = sum of the losses, for any such p.
2  One wave, no stirring: whatever pushes it, a settled law makes the average push given the wave equal to its loss.
3  Three waves, each settled so: the trio's own first-order equation asks equal energies.
4  One wave at a time (s = 1): three settled states where the exact law has one."""
import numpy as np
import sympy as sp

# 1. three waves, exchange B with sum 0, losses g; p = exp(phi), phi an arbitrary (made-up) function of all three with a confining part
x = sp.symbols("x1:4", real=True)
B = (2, -3, 1)
g = (sp.Rational(1, 2), 1, 3)
v = [B[i] * x[(i + 1) % 3] * x[(i + 2) % 3] - g[i] * x[i] for i in range(3)]
print("1. minus the divergence of the motion in the space of waves:", -sum(sp.diff(v[i], x[i]) for i in range(3)), "= sum of losses", sum(g))
f = sp.lambdify(x, [sum(v[i] * sp.diff(ph, x[i]) for i in range(3)) for ph in [-(x[0]**2 + 2*x[1]**2 + x[2]**2)/2 - (x[0]*x[1]*x[2])**2/5 + sp.sin(x[0]*x[1]*x[2]) + sp.cos(x[0] - x[1])]][0])
ph = lambda a, b, c: -(a*a + 2*b*b + c*c)/2 - (a*b*c)**2/5 + np.sin(a*b*c) + np.cos(a - b)  # noqa: E731
for n in (61, 121):
    y = np.linspace(-9, 9, n)
    X = np.meshgrid(y, y, y, indexing="ij")
    w = np.exp(ph(*X))
    print(f"   made-up p, net {n}: <L ln p> = {np.sum(w * f(*X)) / np.sum(w):.6f}")

# 2, 3.  first-order trio law: p = p1 p2 p3 (1 + e k(x1,x2,x3)), single waves settled with outside push = loss, so they stand still on average.
u = sp.symbols("u1:4", real=True)
b = sp.symbols("beta1:4", positive=True)
src = sum(-B[i] * u[(i + 1) % 3] * u[(i + 2) % 3] * (-b[i] * u[i]) for i in range(3))
print("3. what the trio's own exchange makes of independent Gaussian waves, per e:", sp.factor(src), " must vanish: with B summing to 0, B.beta = 0")
q = sp.symbols("Q", positive=True)
sols = sp.linsolve([sum(B[i] * b[i] for i in range(3)), sum(C * b[i] for i, C in enumerate((1, 1, -2)))], b)
print("   two trios on the same three waves with different B (as the two helicity sums give): beta =", sols)

# 4. three waves with an outside gain (the Lorenz equations), noise on each: one wave at a time
X_, Y_, Z_ = sp.symbols("X Y Z", real=True)
r, s, c = 5, 10, 2
print("4. s = 1, averages:", sp.solve([s * (Y_ - X_), r * X_ - Y_ - X_ * Z_, X_ * Y_ - c * Z_], [X_, Y_, Z_]))
