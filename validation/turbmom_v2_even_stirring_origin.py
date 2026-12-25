"""Exploration, screen-grade, algebra only: where the term of form W stands in the exact equations.
Page: reports/turbmom_ops/pieces/shapes/page.md, part 16"""
import sympy as sp

X = x, y, z = sp.symbols("x y z")
f, g, s, t = [sp.Function(n) for n in "fgst"]
c, W = sp.symbols("c W")
M = sp.Matrix
lap = lambda v: M([sum(sp.diff(u, q, 2) for q in X) for u in v])
along = lambda a, v: M([sum(a[i] * sp.diff(v[j], X[i]) for i in range(3)) for j in range(3)])
curl = lambda v: M([v[2].diff(y) - v[1].diff(z), v[0].diff(z) - v[2].diff(x), v[1].diff(x) - v[0].diff(y)])
mixed = lambda a, v: sum((along(a.diff(q), v.diff(q)) for q in X), sp.zeros(3, 1))
zero = lambda v: sp.simplify(v) == sp.zeros(3, 1)

TERMS = {                                                                        # the six cross terms of lap(u.grad u), u = a + v
    "a carries source of v": lambda a, v: along(a, lap(v)),
    "v carries source of a": lambda a, v: along(v, lap(a)),
    "a deforms source of v": lambda a, v: along(lap(v), a),
    "v deforms source of a (W)": lambda a, v: along(lap(a), v),
    "both gradients, a.grad v": lambda a, v: 2 * mixed(a, v),
    "both gradients, v.grad a": lambda a, v: 2 * mixed(v, a),
}


def general(names):
    p = [sp.Function(n)(x, y, z) for n in names]
    return curl(M(p))


def main():
    a, v = general(("a1", "a2", "a3")), general(("b1", "b2", "b3"))
    whole = lap(along(a, v) + along(v, a))
    parts = sum((T(a, v) for T in TERMS.values()), sp.zeros(3, 1))
    print("1. lap(a.grad v + v.grad a) = sum of the six terms, for general solenoidal fields:", (whole - parts).applyfunc(sp.expand) == sp.zeros(3, 1))
    streak, cross = lambda h: M([h(y, z), 0, 0]), M([0, s(y, z).diff(z), -s(y, z).diff(y)])
    eddy = M([t(x, y, z).diff(y), -t(x, y, z).diff(x), 0])
    even = [M([c, 0, 0]), M([-W * y, W * x, 0]), M([c * x, -c * y, 0])]
    p = sp.exp(-y * 2) * M([sp.I * 0 + sp.cos(2 * x), -sp.sin(2 * x), 0])          # vorticity-free stirrer
    assert zero(curl(p)) and sp.simplify(sum(p[i].diff(X[i]) for i in range(3))) == 0
    print("2. term alone is zero when:       a uniform | a even | v uniform | streaks on streak and cross-flow | a without vorticity, any v")
    for name, T in TERMS.items():
        row = (zero(T(even[0], eddy)), all(zero(T(e, eddy)) for e in even), zero(T(eddy, even[0])),
               zero(T(streak(f), streak(g))) and zero(T(streak(f), cross)), zero(T(p, eddy)))
        print(f"   {name:27s} " + " | ".join(str(r) for r in row))
    vort = lambda a, v: along(curl(a), v)
    row = (zero(vort(even[0], eddy)), all(zero(vort(e, eddy)) for e in even), zero(vort(eddy, even[0])),
           zero(vort(streak(f), streak(g))) and zero(vort(streak(f), cross)), zero(vort(p, eddy)))
    print("   same with vorticity as source " + " | ".join(str(r) for r in row))
    r, C = sp.symbols("r C")                                                     # r = p^2/q^2, C = p.q/q^2, k = q - p, times a.k
    k2 = 1 - 2 * C + r
    print("3. unevenness by Taylor expansion about the source, times a.k:", sp.expand(1 - k2 * (1 + 2 * C)), "  against W:", r)


if __name__ == "__main__":
    main()
