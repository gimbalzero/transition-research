"""Checks for round/three_questions.md. python three_by_hand.py"""
import numpy as np
g = np.random.default_rng(1); e = g.normal(size=(4000000, 3)); e /= np.linalg.norm(e, axis=1)[:, None]
P = lambda i, j: (i == j) - e[:, i]*e[:, j]                       # <u_i u_j> of isotropic swirls per direction of k, k_energy = 1
S = 1.; x, y = 0, 1
prod = -S*np.mean(P(y, y))                                        # -S <v v>
pres = 2*S*np.mean(e[:, x]*e[:, x]*P(y, y)) + 2*S*np.mean(e[:, x]*e[:, y]*P(x, y))   # exact rapid pressure, d/dt <u v>
print("1. d(-<uv>)/dt at the start, in k S: without pressure %.4f (2/3 = %.4f), with %.4f (4/15 = %.4f), ratio %.3f" % (-prod, 2/3, -(prod+pres), 4/15, (prod+pres)/prod))
Y = np.linspace(-.5, .5, 20001); trap = lambda f: np.sum((f[1:]+f[:-1])/2*np.diff(Y))
for W in (-.4, -.2, 0, .2, .4):
    u = Y; M = u - 2*W*Y; a = trap(M) + 2*W*Y; swap = -(2*W)*(2*W - 1)
    print("2. S = 1, Omega = %+.1f: energy freed by full mixing %+.5f (by hand %+.5f); by exchanging two bits a distance 1 apart %+.3f" % (W, trap(u*u - a*a)/2, (1 - 4*W*W)/24, swap))
n = 5; A = g.normal(size=(n, n)) - 4*np.eye(n); B = g.normal(size=(n, n)); F = B@B.T
R = np.linalg.solve(np.kron(np.eye(n), A) + np.kron(A, np.eye(n)), -F.ravel()).reshape(n, n); w, Z = np.linalg.eig(A.T)
print("3. steady A R + R A^T + F = 0: largest error of 2 Re(l) z^H R z + z^H F z over all modes %.1e" % max(abs(2*w[i].real*(Z[:, i].conj()@R@Z[:, i]) + Z[:, i].conj()@F@Z[:, i]) for i in range(n)))
