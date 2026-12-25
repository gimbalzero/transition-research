"""Exploration, screen-grade, paper only: a memory that counts only what a stirrer does unevenly.  Page with the tests, pushed before the results:
reports/turbmom_ops/pieces/shapes/page.md, part 15"""
import numpy as np
import sympy as sp
from scipy.integrate import quad

import turbmom_v2_shapes as shapes

WAVES = (np.array([0.0, 1.0]), np.array([1.0, 0.0]), np.array([0.7, 1.1]))
size = lambda q: np.sqrt(q @ q)


def project(L, k, X):
    return X - L.grad0(k, L.poisson(size(k), np.einsum("iiy->y", L.grad(k, X))))


def loss(L, stir, k, v):
    """h v = P E[X^H N^2 X] v,  X_a v = (lap a . grad) v,  N = inverse Laplacian on each component"""
    X = 0
    for p, a in stir:
        q, A = k + p, a @ (L.D @ L.D).T - (p @ p) * a
        w = np.einsum("iy,ijy->jy", A, L.grad(k, v))
        for _ in range(2):
            w = np.array([L.poisson(size(q), c) for c in w])
        X = X - np.einsum("iy,ijy->jy", A.conj(), L.grad(q, w))
    return project(L, k, X)


def outside(L, k, X):
    """vorticity outside: over wave number x local size; over the largest vorticity inside"""
    spin = np.abs(L.curl(k, X))
    return spin[:, L.out].max() / (size(k) * np.abs(X[:, L.out]).max()), spin[:, L.out].max() / spin[:, L.inside].max()


def edge(n):
    shapes.rng = np.random.default_rng(6)
    L = shapes.Layer(n)
    stir = L.stirrers()
    rows = []
    forms = {"even-stirring form W": lambda k, v: loss(L, stir, k, v), "seventh form": lambda k, v: L.loss(stir, k, v)[0]}
    swirls = [(k, L.swirl(k)) for k in WAVES]
    for name, h in forms.items():
        for i, (k, v) in enumerate(swirls):
            k2, b = swirls[(i + 1) % 3]
            pair = lambda u, w: project(L, k + k2, -np.einsum("iy,ijy->jy", u, L.grad(k2, w)) - np.einsum("iy,ijy->jy", w, L.grad(k, u)))
            hv = h(k, v)
            first = h(k + k2, pair(v, b)) + pair(hv, b) + pair(v, h(k2, b))     # A^H B(Aa, Ab) to first order in h
            rows.append((name, k, outside(L, k, hv), outside(L, k + k2, first)))
    return rows


def uniform(n):
    shapes.rng = np.random.default_rng(7)
    L = shapes.Layer(n)
    stir, out = L.stirrers(), []
    for s in (0.04, 0.02, 0.01):
        v = np.zeros((3, L.y.size), complex); v[0] = 1
        out.append(np.abs(loss(L, stir, np.array([0.0, s]), v)[:, L.inside]).max())
    return np.log2(out[0] / out[1]), np.log2(out[1] / out[2])


def zeros():
    X = x, y, z = sp.symbols("x y z")
    c, W = sp.symbols("c W")
    f, g, s, t = [sp.Function(n) for n in "fgst"]
    act = lambda a, v: sp.Matrix([sum(sum(sp.diff(a[i], q, 2) for q in X) * sp.diff(v[j], X[i]) for i in range(3)) for j in range(3)])
    M = sp.Matrix
    streak, cross = lambda h: M([h(y, z), 0, 0]), M([0, s(y, z).diff(z), -s(y, z).diff(y)])
    eddy = M([t(x, y, z).diff(y), -t(x, y, z).diff(x), 0])
    cases = {"streak on streak": (streak(f), streak(g)), "streak on cross-flow": (streak(f), cross), "uniform motion on eddy": (M([c, 0, 0]), eddy),
             "eddy on uniform motion": (eddy, M([c, 0, 0])), "turning on eddy": (M([-W * y, W * x, 0]), eddy), "even stretching on eddy": (M([c * x, -c * y, 0]), eddy),
             "cross-flow on streak": (cross, streak(g)), "eddy on streak": (eddy, streak(g))}
    return [(n, sp.simplify(act(a, v)) == sp.zeros(3, 1)) for n, (a, v) in cases.items()]


def endless(lo, hi):
    """sum over p of E(p) (1 - mu^2) k^2 p^4 / q^4, k = 1; the integral over the angle in closed form"""
    p, m = sp.symbols("p m", positive=True)
    q2 = 1 + p * p                                                              # int (1-m^2)/(q2+2pm)^2 dm over -1..1
    A = q2 / (2 * p)
    angle = sp.lambdify(p, (-4 + 2 * A * sp.log((A + 1) / (A - 1))) / (4 * p * p), "numpy")

    def term(u):
        r = np.exp(u)
        if abs(r - 1) < 1e-9:
            r = 1 + 1e-9
        val = angle(r) if 1e-2 < r < 1e2 else (4 / 3) / (1 + r * r) ** 2
        return r * r ** (-5 / 3) * r ** 4 * val
    return quad(term, np.log(lo), 0, limit=400)[0] + quad(term, 0, np.log(hi), limit=400)[0]


if __name__ == "__main__":
    print("W1. vorticity outside: over (wave number x local size) | over the largest inside.   for the loss h v;  for the whole exchange, first order")
    line = lambda t: "below 1e-6" if t < 1e-6 else ("below 1e-4" if t < 1e-4 else f"{t:.4f}")
    for n in (36, 48):
        for name, k, a, b in edge(n):
            print(f"   {n} points, {name:21s} k = ({k[0]:.1f}, {k[1]:.1f}):  {line(a[0])} | {line(a[1])};   {line(b[0])} | {line(b[1])}")
    print("W2. fades nothing?")
    for name, ok in zeros():
        print(f"   {name:26s} {ok}")
    print("W3. uniform motion, lopsided stirrers, slope of |h v|: {:.2f} {:.2f}".format(*uniform(36)))
    vals = [endless(1e-3, 1e4), endless(1e-4, 1e5)]
    print(f"W4. endless range, two cut-offs: ratio {vals[1] / vals[0]:.4f}")
