"""How far apart are the ways of carrying shear, on a given spectrum? Theory only. python separate.py N nu T nt SPECTRUM(.npz glob or 'model') [S]"""
import glob, sys
import numpy as np
from sheory import Sheory
N, nu, T, nt, src = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; S = float(sys.argv[6]) if len(sys.argv) > 6 else 0.5; th = Sheory(N, nu); t = np.linspace(0, T, nt)
if src == "model": k = np.maximum(np.sqrt(np.arange(th.K2 + 1)), 1); U = np.maximum(k, 1.5)**(-11 / 3) * np.exp(-5.2 * k * nu**.75); U[0] = 0; U *= 2.25 / (U * th.cnt).sum()
else: U = np.mean([np.load(f)["spec"] for f in glob.glob(src)], 0) / np.maximum(th.cnt, 1); U[0] = 0
print("dissipation %.2f" % (2 * nu * np.arange(th.K2 + 1) * U * th.cnt).sum()); H = th.rates0(U, t); SH = ((2.5, 5), (5, 8), (8, 12.7), (16, 23.5)); W = tuple(sys.argv[7].split(",")) if len(sys.argv) > 7 else ("1c", "size", "label"); R = {}
for w in W:
    o = {}; print(w, flush=True)
    for s in (S, -S, 0.0):
        G = th.answers(U, s, t, w, H); o[s] = np.array([th.trio(c, G, s, t, U) for c in "LMES"] + [np.array(th.singles(G, U, *q)) [:, :3] for q in SH])
    st = o[0.0][:, :1, :1]; R[w] = ((o[S] - o[-S]) / 2 / S / st, (o[S] + o[-S] - 2 * o[0.0]) / 2 / S**2 / st, o[0.0] / st)
print("lag", " ".join("%6.3f" % x for x in t[::2]))
for j, nm in enumerate(["trio " + c for c in "LMES"] + ["single %g-%g" % q for q in SH]):
    print("%-15s unsheared   " % nm, " ".join("%6.3f" % x for x in R[W[0]][2][j, ::2, 0]))
    for v, lab in ((1, "direction /S"), (2, "tensor /S")):
        for w in W: print("   %-13s %-6s" % (lab, w), " ".join("%7.4f" % x for x in R[w][0][j, ::2, v]))
    for w in W: print("   %-13s %-6s" % ("energy /S^2", w), " ".join("%7.4f" % x for x in R[w][1][j, ::2, 0]))
