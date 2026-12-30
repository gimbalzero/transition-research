"""first_order.py's closed form summed over a crowd: trios, energies, loss k^2, ball and unit 1/n of version 9's crowd_lines.md. X = first correction of version 2.2's form; read X.P/P.P with
P, X the three legs' energy transfers. Bent swirls may lie outside the ball (they answer, with no energy). python crowd_paths.py"""
import numpy as np, time
from first_order import P, parts, source, transfer, legs
def vparts(k, lam, Q, E):
    k = np.asarray(k, float); K = k @ k; D = lam + K; Pk = P(k); m = k + Q; mm = (m*m).sum(1); ok = mm > 1e-9; Q, E, m, mm = Q[ok], E[ok], m[ok], mm[ok]
    a = (Q*Q).sum(1); b = mm; v = k - Q*((Q @ k)/a)[:, None]; s = v @ k; w = Q @ Pk; B, A = lam + b, lam + a; pm = lambda u: u - m*((m*u).sum(1)/mm)[:, None]; pq = lambda u: u - Q*((Q*u).sum(1)/a)[:, None]
    H = -np.einsum("q,qa,qb->ab", 2*E*s/mm/(D*(D+a)), w, w); g = -E*(b - K)*(1/(D+a) + 1/(B+a))/(B*D)
    S = Pk @ (g.dot(s)*np.eye(3) - np.einsum("q,qa,qb->ab", g*s/mm, m, m) + np.einsum("q,qa,qb->ab", g, pm(v), Q)) @ Pk
    z = E*(a - K)/(D*A); Z = np.einsum("q,qa,qb->ab", z/(D+a), v, w) + np.einsum("q,qa,qb->ab", z/(A+b), v, pm(Q)) + np.einsum("q,qa,qb->ab", z/(A+b), pq(pm(Q)), Q)
    return H, S, Pk @ Z @ Pk
if __name__ == "__main__":
    U = {"U1": lambda k2: k2*np.exp(-k2), "U2": lambda k2: np.exp(-2*np.sqrt(k2))}; N = lambda k: k @ k; c0 = time.process_time()
    trios = [((1, 0, 0), (1, 1, 1)), ((1, 0, 0), (0, 1, 0)), ((1, 0, 0), (0, 0, 3)), ((2, 1, 0), (0, 2, 1))]
    rng = np.random.default_rng(1); q = rng.normal(size=(20, 3)); e = rng.random(20); k = np.array([1., .3, -.2]); print("sum over arrays against first_order.py, 20 random partners: %.0e" % max(abs(x - y).max() for x, y in zip(vparts(k, 1.7, q, e), parts(k, 1.7, q, e, N))))
    print("read along P; columns: loss h, scattered S, nudged partners Z, all X, then |X|/|P| of the three transfers")
    for n, rad in ((2, 4), (4, 4), (8, 4), (8, 5), (12, 4)):
        r = np.arange(-n*rad, n*rad+1); g = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3)/n; k2 = (g*g).sum(1); g = g[(k2 > 0) & (k2 <= rad**2 + 1e-9)]; k2 = (g*g).sum(1)
        for i, (x, y) in enumerate(trios):
            x, y = np.array(x, float), np.array(y, float); k = [x, y - x, -y]; o = []
            for nm, u in U.items():
                Ek = [u(a @ a) for a in k]; T0 = source(k, Ek)/sum(a @ a for a in k); lam = [sum(b @ b for b in k) - a @ a for a in k]; pc = [vparts(k[a], lam[a], g, u(k2)/n**3) for a in range(3)]
                p = transfer(k, T0); X = [transfer(k, sum(legs(T0, [pc[a][j] for a in range(3)]))) for j in range(3)]; o.append("%s: %+.4f %+.4f %+.4f  %+.4f  %.3f" % (nm, *[t @ p/(p @ p) for t in X], sum(X) @ p/(p @ p), np.linalg.norm(sum(X))/np.linalg.norm(p)))
            print("n %2d radius %d waves %6d trio %d  %s" % (n, rad, len(g), i+1, "   ".join(o)), flush=True)
    print("core minutes %.1f" % ((time.process_time() - c0)/60))
