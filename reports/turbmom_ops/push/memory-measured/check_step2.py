"""Condition R2: run2.py with the same start and nudges, stirring off, step halved (0.006 and 0.003, path step 0.012 and 0.006). python check_step2.py DIR1 DIR2. Line, that of the plan: every curve moves by at most 1% of its start.
Prints only the largest change of each class, no curve."""
import glob, os, sys
import numpy as np
a, b = sys.argv[1:3]; f = [x for x in sorted(os.path.basename(p) for p in glob.glob(a + "/w_*_????.npz")) if os.path.exists(b + "/" + x)]; x, y = (np.array([np.load(d + "/" + q)["dF"] for q in f]) for d in (a, b))
e = np.abs(x - y).max((0, 1)) / np.abs(y[:, 0]).min(0); print("%d windows; classes L M E S:" % len(f), " ".join("%.1e" % v for v in e)); print("limit 1e-2:", "pass" if len(f) == 4 and e.max() <= 0.01 else "FAIL")
