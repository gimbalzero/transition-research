"""Where the memory of one h repetition goes (old path), coarse net of B = 100 on r*: numpy allocations by tracemalloc, step by step; `held` = alive after the step, `peak` = most during it"""
import sys
import time
import tracemalloc

sys.path[:0] = [__file__.rsplit("/", 2)[0], __file__.rsplit("/reports/", 1)[0] + "/src"]
import numpy as np  # noqa: E402

import k7  # noqa: E402
from turbmom.loglayer import Ages, Exchange, Heights, Memory, Pairs  # noqa: E402

h = Heights(0.01, 60.0, 0.14, 0.7)
tracemalloc.start()
P = Pairs(h, 7, dp=0.1, far=0.09, fine=0.75, plow=h.yr[0])
ages, clock = Ages(0.01, 0.3, 12.0), Ages(0.05, 0.3, 1200.0)
X = Exchange(P, ages, clock, 0.03, 3)
R = k7.state(h, P.tin, 1.0)
mem = Memory(X, 0.01, True, 1e-6, 2)
P.gspace = P.pressure_partner()
last = time.time()


def note(text):
    global last
    held, peak = tracemalloc.get_traced_memory()
    print(f"{text:55s} held {held/1e9:5.2f} GB  peak {peak/1e9:5.2f} GB  {time.time()-last:4.0f} s", flush=True)
    tracemalloc.reset_peak()
    last = time.time()


note("set up (net, partners, R, h)")
J = mem.survivors(R)
note("survivors J")
D = [P.slopes(j).astype(np.complex64) for j in J]
note("slopes of every age, as a list")
D = np.array(D)
note(f"np.array of the list {D.shape}")
Z = np.empty((len(clock.s), 7, 6, h.nr, h.n), np.complex64)
note("Z (clock)")
A = ages.at(P.p * clock.s[0], hold=True)
on = np.where(np.abs(A).max(0) > 0)[0]
for b in range(len(clock.s)):
    A = ages.at(P.p * clock.s[b], hold=True)
    on_b = np.where(np.abs(A).max(0) > 0)[0]
    if len(on_b) > len(on):
        on, most = on_b, b
B = D[on]
note(f"D[on], {len(on)} ages")
del B
M = np.einsum("pa,atcdpl->tcdpl", A[:, on], D[on], optimize=True) / P.p[:, None]
note("the mix over ages (einsum, D[on] included)")
H = P.fading(M)
note("Pairs.fading")
P.right(H, "slopes")
note("Pairs.right")
