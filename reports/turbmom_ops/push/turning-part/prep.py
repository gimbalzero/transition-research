"""python prep.py A|C : makes nudges_<set>.npz from names and spectra; opens no answer."""
import sys, numpy as np
from turning import known_part, W
s = sys.argv[1]; z = np.load("../memory-sheared/set%s.npz" % s); L, V = known_part(s, z["name"], z["spec"].astype(float)); x = np.einsum("nlj,l->nj", L, W) / (V.mean(0).T @ W)
print("set %s: %d nudges; area of the known part: scatter of one window %s, mean over standard error %s" % (s, len(L), x.std(0, ddof=1).round(4), (x.mean(0) / x.std(0, ddof=1) * len(L)**.5).round(1)))
