"""The held-state law solved by ITS OWN equations on the stirred trio (nothing taken from the true law). python heldown.py
Hold q = x_h; claim: the other two (b, c) Gaussian about zero given q, pairs M(q) = [bb, cc, bc]. With D_a = n_a F_a, exact but for the claim, m any of the pairs:
  w = p'/p = (-n_h q + A_h bc)/D_h ;  j_m = A_h (Q_m - m bc) - D_h m' ;  j_m' = R_m - w j_m ;  Q_m = <x_b x_c m|q>, R_m = the pair's own change given q.
Ends: q = 0 by symmetry (bc = 0, j_bb = j_cc = 0); far end L: j = R/w (the solution that doesn't run away); L is a numerical limit, two values shown.
Answers of three kinds, each against the truth: [M] average over a law of d x_a(t)/d x_a(0) with the TRUE motion. CONTROL: the same with a plain Gaussian law of the stirring's or the true energies."""
import numpy as np, trio
from scipy.linalg import expm
from scipy.integrate import solve_bvp
from numpy.polynomial import hermite_e as H
A0, n, F = np.array([1., .6, -1.6]), np.array([1., 1.5, 2.]), np.array([1.5, 1., .5]); D = n*F; e3 = np.eye(3, dtype=int); xi, wi = H.hermegauss(30); wi = wi/wi.sum()
def rhs(A, h):
    b, c = (h+1) % 3, (h+2) % 3
    def parts(q, y):
        bb, cc, bc = y[:3]; w = (-n[h]*q + A[h]*bc)/D[h]; J = A[h]*np.array([2*bb*bc, 2*cc*bc, bb*cc + bc**2])
        return w, J, np.array([-2*n[b]*bb + 2*A[b]*q*bc + 2*D[b], -2*n[c]*cc + 2*A[c]*q*bc + 2*D[c], -(n[b]+n[c])*bc + q*(A[b]*cc + A[c]*bb)])
    def f(q, y): w, J, R = parts(q, y); return np.vstack([(J - y[3:6])/D[h], R - w*y[3:6], w[None]])
    def bc_(ya, yb, L): w, J, R = parts(L, yb); return np.array([ya[2], ya[3], ya[4], *(yb[3:6]*w - R), ya[6]])
    return f, bc_
def run(h, L, gs):
    b, c = (h+1) % 3, (h+2) % 3; x = np.linspace(0, L, 201); y = np.zeros((7, 201)); y[0], y[1] = F[b], F[c]; y[6] = -x**2/2/F[h]; out = {}
    for g in gs:
        f, bc_ = rhs(g*A0, h); r = solve_bvp(f, lambda a, z: bc_(a, z, L), x, y, tol=1e-6, max_nodes=4000)
        if not r.success: out[g] = None; break
        x, y = r.x, r.y; out[g] = r.sol
    return out
if __name__ == "__main__":
    import sys; HS = [int(x)-1 for x in sys.argv[1:]] or range(3)                                             # which swirls to hold
    ts = [.25, .5, 1., 2.]; gs = [round(.05*k, 2) for k in range(1, 41)]; S = {(h, L): run(h, L*F[h]**.5, gs) for h in HS for L in (4., 5.)}
    for g in (.5, 1., 2.):
        A = g*A0; t = trio.Trio(A, n, F, 18); E = np.array([t.mean(tuple(2*x)) for x in e3]); U = [expm(t.L*u) for u in ts]; dU = [[t.d(u @ t.poly({tuple(e3[a]): 1.}), a) for u in U] for a in range(3)]
        G = np.array([[t.p @ v for v in x] for x in dU]); err = lambda X, W: np.round(abs(np.array([[(t.ev(X) @ W) @ v for v in x] for x in dU]) - G).max(1), 4)
        print("\ncoupling %.1f   true: E %s  <xyz> %.4f" % (g, np.round(E, 4), t.mean((1, 1, 1)))); X3 = np.stack(np.meshgrid(xi, xi, xi, indexing="ij"), -1).reshape(-1, 3); W3 = np.einsum("i,j,k->ijk", wi, wi, wi).ravel()
        for nm, V in (("the stirring's", F), ("the true", E)): print("  CONTROL Gaussian law with %s energies, true motion: largest error of the answers, swirl 1 2 3: %s" % (nm, err(X3*V**.5, W3)))
        for (h, L), o in S.items():
            if o.get(g) is None: print("  held %d, end %.0f: no solution past coupling %s" % (h+1, L, max([k for k in o if o[k]], default=0))); continue
            q = np.linspace(0, L*F[h]**.5, 161); y = o[g](q); p = np.exp(y[6]); p[0] /= 2; p /= p.sum(); b, c = (h+1) % 3, (h+2) % 3; det = y[0]*y[1] - y[2]**2; e = np.zeros(3); e[h], e[b], e[c] = p @ q**2, p @ y[0], p @ y[1]
            i = np.nonzero((p > 1e-10) & (det > 0) & (y[0] > 0))[0][::2]; P = p[i]/p[i].sum(); X = np.zeros((len(i), 30, 30, 3)); X[..., h] = q[i][:, None, None]; l = np.sqrt(y[0][i])
            X[..., b] = l[:, None, None]*xi[:, None]; X[..., c] = (y[2][i]/l)[:, None, None]*xi[:, None] + np.sqrt(det[i]/y[0][i])[:, None, None]*xi; T = p @ (q*y[2])
            print("  held %d, end %.0f: E %s <xyz> %.4f, weight where M isn't positive %.0e, energy account %.0e; largest error of the answers, swirl 1 2 3: %s" % (h+1, L, np.round(e, 4), T, p[det <= 0].sum(), max(abs(A*T - n*(e - F))), err(X.reshape(-1, 3), (P[:, None, None]*np.outer(wi, wi)).ravel())))
