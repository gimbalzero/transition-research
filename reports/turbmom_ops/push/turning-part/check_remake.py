"""python check_remake.py A|C : the nudges made again from their seeds against the stored spectrum of the true ones (`specd`). Opens name, spec, specd only."""
import sys
import numpy as np
from nudge import *
from sbox import SBox
s = sys.argv[1]; N, nu = {"A": (96, .0169), "C": (128, .0118)}[s]; z = np.load("../memory-sheared/set%s.npz" % s); nm, sp, sd = z["name"], z["spec"], z["specd"]; b = SBox(N, nu); iw = np.rint(b.k20).astype(int); m = []
for i in range(0, len(nm), 1 if len(sys.argv) > 2 else 6):
    _, seed, w = nm[i].split("_"); d = remake(b, int(seed), int(w), sp[i]); e = np.bincount(iw.ravel(), (b.w * b.keep * .5 * (np.abs(d)**2).sum(0)).ravel())[:sp.shape[1]]; o = sd[i] > 0; m.append(np.abs(e[o] / sd[i][o] - 1).max())
wrong = remake(b, int(seed), int(w) + 1, sp[i]); e = np.bincount(iw.ravel(), (b.w * b.keep * .5 * (np.abs(wrong)**2).sum(0)).ravel())[:sp.shape[1]]
print("set %s: %d nudges remade, largest miss of any shell's energy %.1e (limit 1e-4): %s; with a wrong window number the miss is %.1f" % (s, len(m), max(m), "pass" if max(m) < 1e-4 else "FAIL", np.abs(e[o] / sd[i][o] - 1).max()))
