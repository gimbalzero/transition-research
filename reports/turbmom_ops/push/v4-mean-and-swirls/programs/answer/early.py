"""The n-th change of the answer at time 0 needs averages of degree n at most: G^(n)(0) = <d/dx_a (L^n x_a)>. Which averages enter, counted; three swirls. python early.py"""
from sympy import symbols, diff, expand, Poly
x = symbols("x y z"); A = symbols("A1:4"); n = symbols("n1:4"); F = symbols("F1:4")
L = lambda f: expand(sum((A[a]*x[(a+1) % 3]*x[(a+2) % 3] - n[a]*x[a])*diff(f, x[a]) + n[a]*F[a]*diff(f, x[a], 2) for a in range(3)))
f = x[0]; h = x[0]
for k in range(6):
    g = Poly(diff(f, x[0]), *x); m = sorted({sum(q) for q in g.monoms()}); c = Poly(expand(h*x[0]), *x); even = lambda P: sorted({q for q in P.monoms() if len({i % 2 for i in q}) == 1})
    print("order %d: answer needs averages %s ; two-time average up to degree %d" % (k, even(g) if k else "none", max(sum(q) for q in c.monoms()))); f = L(f); h = f
