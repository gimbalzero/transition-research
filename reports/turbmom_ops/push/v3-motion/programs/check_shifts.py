"""Shifts carried through a stretch: exact algebra behind ../stretch_and_repeat.md.  g: (x, z, t) -> (s x + c t, s z, s t); shift p = (X, Z, T)."""
import sympy as sp

x, z, t, X, Z, T, c = sp.symbols("x z t X Z T c", real=True)
s = sp.symbols("s", positive=True)
n = sp.symbols("n", integer=True, nonnegative=True)


def g(q):
    return (s * q[0] + c * q[2], s * q[1], s * q[2])


def back(q):
    return ((q[0] - c * q[2] / s) / s, q[1] / s, q[2] / s)


def through(p):
    q = back(tuple(a + b for a, b in zip(g((x, z, t)), p)))
    return tuple(sp.simplify(a - b) for a, b in zip(q, (x, z, t)))


one = through((X, Z, T))
print("g^-1 p g shifts by", one)
form = lambda k: (s**-k * (X - k * c * T / s), Z / s**k, T / s**k)  # noqa: E731
print("rule after k goes, by induction:", all(sp.simplify(a - b) == 0 for a, b in zip(through(form(n)), form(n + 1))), form(0) == (X, Z, T))
print("limit of the shift, s = 2:", [sp.limit(e.subs(s, 2), n, sp.oo) for e in form(n)])
print("x part over t part, k goes:", sp.simplify(form(n)[0] / form(n)[2]))
