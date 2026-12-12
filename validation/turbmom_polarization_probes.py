"""Verify the analytic separation of pressure-projected polarization probes."""
import sympy as sp

m = sp.symbols("m", positive=True)
x, y, z = (sp.eye(3)[:, i] for i in range(3))


def projector(k):
    return sp.eye(3) - k*k.T/k.dot(k)


def outer_sum(a, b):
    return a*b.T + b*a.T


def projected_route(p, e, q, f):
    b = projector(p + q) * (q.dot(e)*f + p.dot(f)*e)
    c_p = projector(p) * (p.dot(b)*f + p.dot(f)*b)
    c_q = projector(q) * (q.dot(b)*e + q.dot(e)*b)
    return (4*b*b.T - 2*outer_sum(c_p, e) - 2*outer_sum(c_q, f))[0, 1]


def exchange(f):
    p = m*x
    q = x-y-z
    return sp.factor(sum(
        projected_route(p, y, sign*q, f) - projected_route(p, z, sign*q, f)
        for sign in (-1, 1)
    ))


def g(t):
    u = t*t
    return -24*u*(u-3)/(u*u+2*u+9)


assert exchange(y-z) == 0
assert sp.simplify(exchange(x+z) - g(m)) == 0
print("Pressure-projected exchange: inactive polarization zero; active polarization g(m).")

u = sp.symbols("u", nonnegative=True)
h = sp.factor(g(sp.sqrt(u)) - g(sp.sqrt(u)/2))
den = (u*u+2*u+9)*(u*u+8*u+144)
poly = 5*u*u+45*u-108
assert sp.simplify(h*den + 72*u*poly) == 0
assert h.subs(u, 1) == sp.Rational(116, 51)
assert poly.subs(u, 0) == -108 and poly.subs(u, 1) == -58
assert all(value >= 0 for value in sp.Poly(sp.diff(poly, u), u).all_coeffs())
assert den.subs(u, 0) == 1296
assert all(value >= 0 for value in sp.Poly(den, u).all_coeffs())
assert poly.subs(u, 2) >= 0
assert all(value >= 0 for value in sp.Poly(5*den-u*u*poly, u).all_coeffs())
off_diagonal_bound = sp.Rational(366, 32**2-1)
assert off_diagonal_bound < 1
print(f"Probe diagonal {h.subs(u, 1)}; off-diagonal row-sum bound {off_diagonal_bound}.")

nodes = [32**j for j in range(4)]
# In this example the encoder records stress, dissipation and one exact probe.
matrix = sp.Matrix([[g(sp.Rational(m_j, m_i)) - g(sp.Rational(m_j, 2*m_i))
                     for m_j in nodes] for m_i in nodes])
weights = sp.Matrix([[1]*len(nodes), [radius**2 for radius in nodes], list(matrix[0, :])])
delta = weights.nullspace()[0]
delta /= max(map(abs, delta))
assert weights*delta == sp.zeros(3, 1)
assert max(map(abs, matrix*delta)) > 1
print("Explicit four-scale pair: stress, dissipation and one probe matched.")
print(f"Maximum remaining probe contrast (before dividing by N): {float(max(map(abs, matrix*delta))):.8f}")

for width in (0, 1):
    tail_bound = off_diagonal_bound / 32**(2*width)
    tail = matrix.copy()
    for i in range(tail.rows):
        for j in range(tail.cols):
            if abs(i-j) <= width:
                tail[i, j] = 0
    assert max(sum(abs(value) for value in row) for row in tail.tolist()) <= tail_bound
    if width == 1:
        assert tail_bound < sp.Rational(35, 100_000)
    print(f"Truncating to {width} neighboring scales: uniform error constant {tail_bound}")
