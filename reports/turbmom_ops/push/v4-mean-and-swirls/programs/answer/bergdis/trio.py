"""One stirred trio: does the law at one time hold the answer to a nudge? python trio.py
dx_a = (A_a x_b x_c - n_a x_a) dt + sqrt(2 n_a F_a) dW, A summing to zero. Solved in products of Hermite polynomials up to total degree D (stationary law and
exp(L t) exact but for D); nudged twins by drawing. S = -grad ln P. Answers compared: true; P with cuts of ln P; P with 'Gaussian given one swirl's state'."""
import numpy as np, itertools, sys
from scipy.linalg import expm, null_space
from numpy.polynomial import hermite_e as H
from math import factorial
class Trio:
    def __init__(s, A, n, F, D):
        s.A, s.n, s.F = map(np.array, (A, n, F)); s.D = D; s.I = [i for i in itertools.product(range(D+1), repeat=3) if sum(i) <= D]; s.ix = {i: k for k, i in enumerate(s.I)}
        s.sc = np.sqrt(np.full(3, np.mean(F)*1.)); N = len(s.I); s.L = np.zeros((N, N))                        # basis: normalised He_i(x/sc); L acts on functions: column = image
        for k, i in enumerate(s.I):
            def put(j, v):
                j = tuple(j); 
                if min(j) >= 0 and sum(j) <= D: s.L[s.ix[j], k] += v
            for a in range(3):
                if i[a] == 0: continue
                b, c = (a+1) % 3, (a+2) % 3; r = i[a]**.5; e = s.sc[a]
                put([i[m] for m in range(3)], -s.n[a]*i[a])                                                    # -n x d/dx
                d = list(i); d[a] -= 2
                if d[a] >= 0: put(d, -s.n[a]*(i[a]*(i[a]-1))**.5 + s.n[a]*s.F[a]/e**2*(i[a]*(i[a]-1))**.5)     # noise and the rest of -n x d/dx
                for sb in (1, -1):                                                                              # A x_b x_c d/dx_a ; x He_m = sqrt(m+1) up + sqrt(m) down
                    for sd in (1, -1):
                        j = list(i); j[a] -= 1; v = r/e*s.A[a]*s.sc[b]*s.sc[c]
                        v *= (j[b] + (sb > 0))**.5*(j[c] + (sd > 0))**.5; j[b] += sb; j[c] += sd; put(j, v)
        s.p = np.linalg.solve(np.vstack([np.eye(N)[0], s.L.T[1:]]), np.eye(N)[0])                        # averages of the basis under the steady law
    def poly(s, f):                                                                                             # dict {(i,j,k): coefficient in x^i y^j z^k} -> basis
        out = np.zeros(len(s.I))
        for m, c in f.items():
            q = [H.poly2herme(np.eye(p+1)[p])*s.sc[a]**p for a, p in enumerate(m)]
            for i in itertools.product(*[range(len(x)) for x in q]):
                if sum(i) <= s.D: out[s.ix[i]] += c*np.prod([q[a][i[a]]*factorial(i[a])**.5 for a in range(3)])
        return out
    def d(s, v, a):                                                                                              # d/dx_a of a function in the basis
        o = np.zeros_like(v)
        for k, i in enumerate(s.I):
            if i[a]: j = list(i); j[a] -= 1; o[s.ix[tuple(j)]] += i[a]**.5/s.sc[a]*v[k]
        return o
    def mean(s, m): return float(s.p @ s.poly({m: 1.}))
    def ev(s, X):
        V = [np.stack([H.hermeval(X[:, a]/s.sc[a], np.eye(s.D+1)[m])/factorial(m)**.5 for m in range(s.D+1)]) for a in range(3)]
        return np.stack([V[0][i]*V[1][j]*V[2][k] for i, j, k in s.I])
if __name__ == "__main__":
    e = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]; ts = np.array([.25, .5, 1., 1.5, 2., 3.])
    for g in (.5, 1., 2.):
        A, n, F = g*np.array([1., .6, -1.6]), [1., 1.5, 2.], [1.5, 1., .5]; R = [Trio(A, n, F, D) for D in (14, 18)]
        for t in R: t.U = [expm(t.L*x) for x in ts]
        t = R[-1]; m = [t.mean(tuple(2*np.array(q))) for q in e]; T = t.mean((1, 1, 1)); print("\ncoupling %.1f: E %s, <xyz> %.4f, E at D 14 differs by %.0e; energy account %.0e" % (g, np.round(m, 4), T, max(abs(m[a] - R[0].mean(tuple(2*np.array(e[a])))) for a in range(3)), max(abs(A[a]*T - n[a]*(m[a] - F[a])) for a in range(3))))
        k4 = [t.mean(tuple(4*np.array(q)))/m[a]**2 - 3 for a, q in enumerate(e)]; print("  fourth order beyond Gaussian <x^4>/E^2 - 3: %s" % np.round(k4, 3))
        for a in range(3):
            f = t.poly({e[a]: 1.}); G = [t.p @ t.d(U @ f, a) for U in t.U]; G0 = [R[0].p @ R[0].d(U @ R[0].poly({e[a]: 1.}), a) for U in R[0].U]
            def two(q): v = t.poly({q: 1.}); return v
            M = {}                                                                                              # <x_a(t) phi(0)> for phi a monomial of low degree
            def cross(q, U):
                h = U @ f; low = {i: h[t.ix[i]] for i in t.I if sum(i) <= t.D - sum(q)}; tot = 0.
                for i, c in low.items():
                    if abs(c) < 1e-14: continue
                    P = np.array([1.]); acc = None
                    pr = [H.hermemul(np.eye(i[b]+1)[i[b]]/factorial(i[b])**.5, H.poly2herme(np.eye(q[b]+1)[q[b]])*t.sc[b]**q[b]) for b in range(3)]
                    for j in itertools.product(*[np.nonzero(abs(x) > 1e-13)[0] for x in pr]):
                        if sum(j) <= t.D: tot += c*np.prod([pr[b][j[b]]*factorial(j[b])**.5 for b in range(3)])*t.p[t.ix[tuple(int(z) for z in j)]]
                return tot
            b, c = (a+1) % 3, (a+2) % 3; C = [cross(e[a], U)/m[a] for U in t.U]; yz = [cross(tuple(np.array(e[b])+e[c]), U) for U in t.U]; vyz = t.mean(tuple(2*(np.array(e[b])+e[c])))
            # best S among 1, x_a, x_b x_c (projection; exact by <phi S> = <d phi>)
            gram = np.array([[m[a], T], [T, vyz]]); co = np.linalg.solve(gram, [1., 0.]); G3 = [co[0]*C[i]*m[a] + co[1]*yz[i] for i in range(len(ts))]
            print("  swirl %d  t = %s" % (a+1, "  ".join("%.2f " % x for x in ts))); [print("    %-46s %s" % (nm, "  ".join("%.4f" % x for x in v))) for nm, v in (("true answer (D 18)", G), ("   change from D 14", np.array(G)-G0), ("pairs only: C/E", C), ("pairs, trio and <x_b^2 x_c^2>: S = c1 x + c2 yz", G3))]
