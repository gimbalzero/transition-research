"""Does a held-state law supply the rest of ln P? python held.py    P from trio.py. Every answer below is the average of [swirl a at time t] with [S_a of a stand-in law] at time 0,
the average taken under the true law and motion. Stand-ins: true P (checks the printed formula); Gaussian with the true E; Gaussian given x_h, with the TRUE law of x_h and true M(x_h)."""
import numpy as np, trio
from scipy.linalg import expm
from numpy.polynomial import hermite_e as H
ts = [.25, .5, 1., 2.]; NQ = 44
x, w = H.hermegauss(NQ); w = w/w.sum()
def fd(f, h, ax): return np.gradient(f, h, axis=ax, edge_order=2)
for g in (.5, 1., 2.):
    t = trio.Trio(g*np.array([1., .6, -1.6]), [1., 1.5, 2.], [1.5, 1., .5], 18); X = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)*t.sc; W = np.einsum("i,j,k->ijk", w, w, w).ravel()
    B = t.ev(X); rat = t.p @ B; P = W*rat                                                       # P / reference Gaussian = sum p_i He_i, on the points of the quadrature
    dB = np.stack([t.d(np.eye(len(t.I))[k], a) for k in range(len(t.I)) for a in range(3)]).reshape(len(t.I), 3, -1); drat = np.stack([(t.p @ dB[:, a]) @ B for a in range(3)])
    print("\ncoupling %.1f: norm %.6f, weight where the expansion of P is negative %.1e" % (g, P.sum(), abs(P[P < 0]).sum()))
    S = {"true P": np.stack([X[:, a]*P/t.sc[a]**2 - W*drat[a] for a in range(3)])}                # S P, no division
    E = np.array([(P*X[:, a]**2).sum() for a in range(3)]); S["Gaussian"] = np.stack([X[:, a]*P/E[a] for a in range(3)])
    Q = P.reshape(NQ, NQ, NQ); z = x*t.sc[0]
    for h in range(3):
        b, c = [a for a in range(3) if a != h]; R = np.moveaxis(Q, h, 0); r = rat.reshape(NQ, NQ, NQ); r = np.moveaxis(r, h, 0); ww = np.einsum("j,k->jk", w, w); zz = np.meshgrid(z, z, indexing="ij")
        # law of x_h and the pairs of the others given x_h, as smooth functions: polynomials in x_h over a polynomial, from the expansion itself
        def marg(f): return np.einsum("ijk,jk->i", r, ww*f)
        p0 = marg(1.); M = np.array([[marg(zz[0]**2), marg(zz[0]*zz[1])], [marg(zz[0]*zz[1]), marg(zz[1]**2)]])/p0; k4 = marg(zz[0]**4)/p0/M[0, 0]**2 - 3
        # derivatives through the polynomial (degree < NQ): exact differentiation matrix on the points
        V = H.hermevander(x, t.D)
        dif = lambda f: H.hermeval(x, H.hermeder(np.linalg.lstsq(V*np.sqrt(w)[:, None], f*np.sqrt(w), rcond=None)[0]))/t.sc[0]
        dp = dif(p0); N = M*p0; dN = np.array([[dif(N[i, j]) for j in (0, 1)] for i in (0, 1)]); dM = (dN - M*dp)/p0
        Mi = np.linalg.inv(np.moveaxis(M, -1, 0)); U = np.stack(zz); y = np.einsum("nij,jkl->nikl", Mi, U)                    # M^-1 u
        quad = .5*np.einsum("nikl,ijn,njkl->nkl", y, dM, y); tr = .5*np.einsum("nij,jin->n", Mi, dM)
        s = np.zeros((3, NQ, NQ, NQ)); sh = z/t.sc[0]**2 - dp/p0; s[h] = np.moveaxis(-quad + (tr + sh)[:, None, None], 0, h); s[b] = np.moveaxis(y[:, 0], 0, h); s[c] = np.moveaxis(y[:, 1], 0, h)
        S["Gaussian given swirl %d" % (h+1)] = s.reshape(3, -1)*P; core = P.reshape(NQ, NQ, NQ).sum(tuple(a for a in range(3) if a != h)); print("  given swirl %d: <x^4>/<x^2>^2 - 3 of a held-out swirl, averaged: %.4f" % (h+1, (core*k4).sum()))
    for a in range(3):
        f = t.poly({tuple(np.eye(3, dtype=int)[a]): 1.}); print("  answer of swirl %d, t = %s" % (a+1, ts)); G = [t.p @ t.d(expm(t.L*u) @ f, a) for u in ts]; print("     %-26s %s" % ("true (nudge)", " ".join("%.4f" % q for q in G)))
        Y = [(expm(t.L*u) @ f) @ B for u in ts]
        for nm, s in S.items(): v = [float((q*s[a]).sum()) for q in Y]; print("     %-26s %s   error %s" % (nm, " ".join("%.4f" % q for q in v), " ".join("%+.4f" % (q - r) for q, r in zip(v, G))))
