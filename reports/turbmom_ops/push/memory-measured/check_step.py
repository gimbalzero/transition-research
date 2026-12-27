"""python check_step.py D1 D2 : same start and nudges, stirring off, step halved. Prints only the largest change of each curve, as a share of its start."""
import glob, os, sys
import numpy as np
a, b = sys.argv[1:3]; f = [x for x in sorted(os.path.basename(p) for p in glob.glob(a + "/w_*_????.npz")) if os.path.exists(b + "/" + x)]
print("%d windows" % len(f)); worst = 0
for key, col in (("dF", range(4)), ("GL", (1, 2, 3, 5)), ("GLfix", (1, 2, 3, 5)), ("QL", (1, 2, 3, 5)), ("GE", (1, 2, 3, 5)), ("QE", (1, 2, 3, 5))):
    x, y = (np.array([np.load(d + "/" + q)[key] for q in f])[..., list(col)] for d in (a, b)); e = np.abs(x - y).max((0, 1)) / np.abs(y[:, 0]).min(0); worst = max(worst, e.max()); print("%-6s" % key, " ".join("%.1e" % v for v in e))
print("limit 1e-2:", "pass" if worst <= 0.01 else "FAIL")
