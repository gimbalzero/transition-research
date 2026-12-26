"""Gain and loss alone (option low) from the saved G of timing_one.py, fine net of B = 100, with the resident memory after each step.  usage: xonly.py workers scratch"""
import os
import resource
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path[:0] = [__file__.rsplit("/", 2)[0], __file__.rsplit("/reports/", 1)[0] + "/src"]
import k7  # noqa: E402
from turbmom.loglayer import Ages, Exchange, Heights, Pairs  # noqa: E402

workers, scratch = int(sys.argv[1]), sys.argv[2]
last = time.time()


def say(text):
    global last
    now = next(int(line.split()[1]) for line in open("/proc/self/status") if line.startswith("VmRSS")) / 1e6
    print(f"{text}: {time.time()-last:.0f} s, resident now {now:.2f} GB, peak so far {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f} GB", flush=True)
    last = time.time()


h = Heights(0.01, 60.0, 0.1, 0.5)
P = Pairs(h, 10, dp=0.07, far=0.065, fine=0.75, plow=h.yr[0])
ages, clock = Ages(0.01, 0.21, 12.0), Ages(0.05, 0.21, 1200.0)
X = Exchange(P, ages, clock, 0.03, 3, workers=workers, low=True)
R = k7.state(h, P.tin, 1.0)
G = np.load(f"{scratch}/G_fine.npy")
say("set up with G")
C, K = X.tables(G, R)
say("age tables")
out = []
for part, name in ((0, "gain"), (1, "loss")):
    out.append(X.run(C, K, (part,))[0])
    say(name)
