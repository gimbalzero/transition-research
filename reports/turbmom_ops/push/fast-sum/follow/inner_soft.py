"""The softest direction found by inner_look.py with the cap off, tried with other ages (same state 15, no state solved).
usage: inner_soft.py <state's .one file> <closed file> <case whose .soft file lies beside the closed file>"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import runpy, sys, pickle
from pathlib import Path
import numpy as np
case = sys.argv[3]; sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2]]; m = runpy.run_path(str(Path(__file__).with_name("inner_look.py"))); System, solve_waves, R = m["System"], m["solve_waves"], m["R"]
d = pickle.load(open(Path(sys.argv[2]).with_suffix(f".{case}.soft"), "rb")); d = (d + np.conj(np.swapaxes(d, -1, -2))) / 2
for cap in (0, 1):
    for t in ("plan", "half", "twice"):
        X = System(cap, t); size = lambda x: np.sqrt(X.dot(x, x)); y = X(d, True); own = X(d, True, "gain mean loss"); r = X.dot(y, own) / size(own)**2
        print(f"cap {'on ' if cap else 'off'}, ages '{t}': linear(d) over the wave's own part of it {size(y) / size(own):.4f}, along that part {r:+.4f}; over d {size(y) / size(d):.2e}", flush=True)
