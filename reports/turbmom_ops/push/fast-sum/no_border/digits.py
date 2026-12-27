"""The certificate worked out with 60 digits for size 4 (solver.md): the program's D is taken as it is, everything else is computed anew."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys
from pathlib import Path
import mpmath as mp, numpy as np
sys.argv = ["", ]; sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "src"))
from solver import case, F
mp.mp.dps = 60; to = lambda X: mp.matrix([[mp.mpc(complex(x)) for x in row] for row in np.atleast_2d(X)]); worst = [mp.mpf(0)] * 4
for low in (1e-4, 1e-8, 1e-12):
    for seed in range(3):
        a, E = case(4, low, seed); K = np.eye(4)
        for age in ("first", "later"):
            B = E @ (a[:, None] * K); K, D, ok, now, _ = F.cap(a, B); d, b, A = to(D), to(B), mp.diag([mp.mpf(float(x)) for x in a]); d = (d + d.H) / 2; Z = A * A + d; k = mp.lu_solve(Z, A * b[:, 0]) 
            k = mp.matrix(4, 4)
            for j in range(4): k[:, j] = mp.lu_solve(Z, A * b[:, j])
            P = mp.eye(4) - k * k.H; P = (P + P.H) / 2; X = d * P; row = lambda M, i: mp.sqrt(sum(abs(M[i, j])**2 for j in range(4))); c = [mp.sqrt(mp.re(Z[i, i])) for i in range(4)]
            room, posi = min(mp.eigh(P, eigvals_only=True)), min(mp.eigh(mp.matrix(4, 4) + mp.matrix([[d[i, j] / c[i] / c[j] for j in range(4)] for i in range(4)]), eigvals_only=True))
            price, gap = max(row(X, i) / row(Z, i) for i in range(4)), abs(mp.re(sum(X[i, i] for i in range(4)))) / mp.mpf(float(a.min()))**2
            print(f"{low:.0e} {seed} {age}: room {float(room):+.0e}, price {float(price):.0e}, gap over weakest r {float(gap):.0e}, lowest eigenvalue of D in its own units {float(posi):+.0e} | program said {now[0]:+.0e} {now[1]:.0e} {now[2]:.0e}"); worst = [max(worst[0], -room), max(worst[1], price), max(worst[2], gap), max(worst[3], -posi)]
print("worst: room -%.0e, price %.0e, gap %.0e, D below zero by %.0e" % tuple(map(float, worst)))
