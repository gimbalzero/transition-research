"""python compare3.py DIR KNOWN.json : why `early` failed. Written after compare2.log, before the run of `half`.
Guess: srun.Path starts with one plain Euler step of length h = 2 dt, a displacement error of h^2/2 times the acceleration, that is a share h^2/t^2 of the t^3 term: 0.25 at age .024, 0.06 at .048, for h = .012.
(1) Same draws, half the step: the change of value over exact at age .024 must be a fall between 0.03 and 0.30, more than 3 of its errors, and at least 3 times the fall at .072. Else the guess is wrong.
(2) Values taken to step 0 (error as h^2), fitted by r0 + r2 t^2 + r4 t^4 (sigma t^2 reaches 0.2, so t^4 counts): r0 within 3 errors of 1, error below 0.10, misfit below 9 for 1. Else the plan doesn't use the start."""
import glob, json, sys
import numpy as np
D, J = sys.argv[1], json.load(open(sys.argv[2])); NM = ("2.5-5", "5-8", "8-12.7"); bad = 0; t = np.linspace(0, .096, 5)[1:]; lin = -.038 * .25 * t**3
def load(k): z = [np.load(x) for x in sorted(glob.glob("%s/%s_*.npz" % (D, k))) if ".tmp." not in x]; return {q: np.concatenate([x[q] for x in z]) for q in z[0].files}
a, h = load("ear"), load("hal"); ix = [int(np.nonzero(a["seed"] == s)[0][0]) for s in h["seed"]]; f = "%.3f+-%.3f"
for j in range(3):
    kn = J["box"][NM[j]]["sigma"] * t**3 / 18; K = a["B"].mean(0)[:, j]; val = lambda z: ((z["G"][:, 1:, 3, j] - (K / K[0])[1:] * z["L"][:, 1:, 3, j]) / K[0] - lin) / kn; A, H = val(a), val(h); d = H - A[ix]; m, e = d.mean(0), d.std(0, ddof=1) / len(d)**.5
    ok = -.30 < m[0] < -.03 and m[0] < -3 * e[0] and m[0] <= 3 * m[2]; bad += not ok; print("half   %-7s %d draws, change by half the step at ages .024 .048 .072 .096: %s; %s" % (NM[j], len(d), " ".join(f % x for x in zip(m, e)), "pass" if ok else "FAIL"))
    q = A.mean(0) + 4 / 3 * m; C = np.cov(A.T) / len(A) + 16 / 9 * np.cov(d.T) / len(d); X = np.stack([1 + 0 * t, t**2, t**4], 1); I = np.linalg.inv(C); V = np.linalg.inv(X.T @ I @ X); r = V @ X.T @ I @ q; e = V[0, 0]**.5; c = (q - X @ r) @ I @ (q - X @ r); ok = abs(r[0] - 1) < 3 * e and e < .1 and c < 9; bad += not ok
    print("       %-7s step 0: %s; at age 0: %.3f +- %.3f; misfit %.1f for 1; %s" % ("", " ".join(f % x for x in zip(q, np.sqrt(np.diag(C)))), r[0], e, c, "pass" if ok else "FAIL"))
print("ALL PASS" if not bad else "%d FAILED" % bad)
