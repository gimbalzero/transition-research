"""Same law at one time, different answers; and what the steady equations fix at the next order. python equal.py   (worked out by Bergdis; written again here)
1. Stirring that gives each swirl the same energy: the steady law is the same Gaussian at every coupling. 2. ln P to second order in the coupling g, first power and square:
 ln P = Gaussian + g k xyz - g^2 sum_a k (A_a - k n_a F_a)/(2 (n_b + n_c)) u_b^2 u_c^2 + (change of the quadratic part), k = sum(A/F)/sum n, against joint cumulants of the program."""
import numpy as np, trio
from scipy.linalg import expm
A0, n = np.array([1., .6, -1.6]), np.array([1., 1.5, 2.]); e = np.eye(3, dtype=int); ts = [.25, .5, 1., 2.]
print("equal energies F = 1: answers at t =", ts)
for g in (0., .5, 1., 2.):
    o = []
    for D in (12, 16):
        t = trio.Trio(g*A0, n, [1., 1., 1.], D); o.append([[t.p @ t.d(expm(t.L*u) @ t.poly({tuple(e[a]): 1.}), a) for u in ts] for a in range(3)])
    print("  coupling %.1f: E %s, <xyz> %+.0e, <x^4>-3 %s; answers of swirls 1, 2, 3: %s; change from degree 12 to 16 %.0e" % (g, np.round([t.mean(tuple(2*x)) for x in e], 6), t.mean((1, 1, 1)), np.round([t.mean(tuple(4*x)) - 3 for x in e], 6), "  ".join(str(np.round(x, 4)) for x in o[1]), abs(np.array(o[1])-o[0]).max()))
F = np.array([1.5, 1., .5]); k = (A0/F).sum()/n.sum(); print("unequal energies: k %.4f; first order <xyz>/g = %.4f" % (k, k*F.prod()))
for g in (.05, .5):
    t = trio.Trio(g*A0, n, F, 14); E = [t.mean(tuple(2*x)) for x in e]; T = t.mean((1, 1, 1)); print("  coupling %.2f: <xyz>/g %.4f" % (g, T/g))
    m = [t.mean(tuple(2*(e[b]+e[c]))) for b, c in ((1, 2), (2, 0), (0, 1))]; print("     exact demand sum A <u_b^2 u_c^2> - (sum n) <xyz> = %.0e" % (g*A0 @ m - n.sum()*T))
    for a in range(3):
        b, c = (a+1) % 3, (a+2) % 3; q = -k*(A0[a] - k*n[a]*F[a])/(2*(n[b]+n[c])); pred = 4*q*F[b]**2*F[c]**2 + 2*k*k*F.prod()*F[b]*F[c]
        print("     swirls %d, %d: coefficient of u^2 u^2 %.3f g^2; <u_b^2 u_c^2> - E_b E_c by hand %.4f g^2, program %.4f g^2" % (b+1, c+1, q, pred, (m[a] - E[b]*E[c])/g**2))
