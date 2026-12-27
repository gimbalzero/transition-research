"""python compare2.py DIR KNOWN.json : the two questions the failed lines of compare.py left. Lines written before these runs, after compare.log.
early   without viscosity a Gaussian start has corrections in t^2 only: value / (sigma t^3/18) = r0 + r2 t^2 over lags 0.024 to 0.096, weighted by the draws' own covariance. Pass: r0 within 3 standard errors of 1 and that error below 0.10. A miss means that the paper's start or this reading is wrong, and the plan can't use the start.
fine    the change by a uniform flow, half the time step. Pass: below 0.0003 for every reading, field and size (the old line), and at least 4 times smaller than before in the size that failed. A miss means that carrying does fake a turning.
Then, no line: the viscous Gaussian box's value over v sigma t^3/18 at lags 1 to 4, to see how early the start line of the plan must be read."""
import glob, json, sys
import numpy as np
D, J = sys.argv[1], json.load(open(sys.argv[2])); NM = ("2.5-5", "5-8", "8-12.7"); bad = 0; w = np.full(11, .048); w[[0, -1]] /= 2
def load(k): z = [np.load(x) for x in sorted(glob.glob("%s/%s_*.npz" % (D, k))) if ".tmp." not in x]; return {q: np.concatenate([x[q] for x in z]) for q in z[0].files}
z = load("ear"); n = len(z["G"]); t = np.linspace(0, .096, 5)[1:]; lin = -.038 * .25 * t**3
for j in range(3):
    K = z["B"].mean(0)[:, j]; y = (z["G"][:, 1:, 3, j] - (K / K[0])[1:] * z["L"][:, 1:, 3, j]) / K[0]; kn = J["box"][NM[j]]["sigma"] * t**3 / 18; q = (y - lin) / kn; m, C = q.mean(0), np.cov(q.T) / n; X = np.stack([1 + 0 * t, t**2], 1); I = np.linalg.inv(C); V = np.linalg.inv(X.T @ I @ X); r = V @ X.T @ I @ m; e = np.sqrt(np.diag(V)); chi = (m - X @ r) @ I @ (m - X @ r); ok = abs(r[0] - 1) < 3 * e[0] and e[0] < .1; bad += not ok
    print("early  %-7s %d draws: value over exact at ages .024 .048 .072 .096: %s; at age 0: %.3f +- %.3f; misfit %.1f for 2; %s" % (NM[j], n, " ".join("%.2f+-%.2f" % x for x in zip(m, np.sqrt(np.diag(C)))), r[0], e[0], chi, "pass" if ok else "FAIL"))
def ch(k): z = load(k); a = lambda q: np.einsum("nlrj,l->nrj", z[q], w) / (z["B"].transpose(0, 2, 1) @ w)[:, None]; return np.abs(a("Gv") - a("G")).max(0)[1:]
a, b = ch("car"), ch("fin"); ok = b.max() < 3e-4 and (a[:, 2] / b[:, 2]).min() > 4; bad += not ok
for j in range(3): print("fine   %-7s largest change, step .012 -> .006: direction %.1e -> %.1e, xy %.1e -> %.1e, turning %.1e -> %.1e" % (NM[j], *np.stack([a[:, j], b[:, j]], 1).ravel()))
print("fine   ", "pass" if ok else "FAIL"); z = load("gau"); T = np.linspace(0, .48, 11)[1:5]; V = z["LB"].mean(0) / z["LB"][:, 0].mean(0); K = z["B"].mean(0)
for j in range(3): y = (z["G"][:, 1:5, 3, j] - (K / K[0] / V)[1:5, j] * z["L"][:, 1:5, 3, j]) / K[0, j] / (V[1:5, j] * J["box"][NM[j]]["sigma"] * T**3 / 18); print("viscous %-7s value over v sigma t^3/18 at lags 1 to 4: %s" % (NM[j], " ".join("%.2f+-%.2f" % x for x in zip(y.mean(0), y.std(0, ddof=1) / len(y)**.5))))
print("ALL PASS" if not bad else "%d FAILED" % bad)
