"""python scatter_box.py DIR : scatter of one draw of the turning area in my Gaussian boxes, after the nudge's known part is out. No mean, no sign, printed or kept. -> noise.json"""
import glob, json, sys
import numpy as np
z = [np.load(f) for f in glob.glob(sys.argv[1] + "/gau_*.npz") if ".tmp." not in f]; z = {q: np.concatenate([x[q] for x in z]) for q in ("G", "L", "B", "LB")}; w = np.full(11, .048); w[[0, -1]] /= 2; K = z["B"].mean(0); be = K / K[0] / (z["LB"].mean(0) / z["LB"][:, 0].mean(0)); o = {}
for j, n in enumerate(("2.5-5", "5-8", "8-12.7")):
    A = K[:, j] @ w; q = lambda X: (X[:, :, j] @ w / A).std(ddof=1); e = lambda X: (X[:, :, j] / K[0, j]).std(0, ddof=1); X = z["G"][:, :, 3]; Y = X - be * z["L"][:, :, 3]; o[n] = float(q(Y)); o[n + " by lag"] = [float(x) for x in e(Y)]; print("%-7s %d draws: turning as read %.4f, known part out %.4f; xy %.4f, known part out %.4f; by lag, known part out, 1e-4: %s" % (n, len(X), q(X), q(Y), q(z["G"][:, :, 2]), q(z["G"][:, :, 2] - be * z["L"][:, :, 2]), " ".join("%.1f" % (1e4 * x) for x in e(Y)[1:])))
json.dump(o, open("noise.json", "w"))
