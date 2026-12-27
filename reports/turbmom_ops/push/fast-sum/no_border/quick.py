"""The present cap (tightened to 1e-14) as the start, cap_factor's certificate as the judge, its finish where the certificate fails.  Same 72 maps.  Added after solver.md's lines; same limits."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time
from pathlib import Path
import numpy as np
sys.argv = sys.argv[:1]; sys.path.insert(0, str(Path(__file__).resolve().parent)); from solver import case, F, N, h
good = lambda x: x[0] >= -1e-8 and x[1] <= 1e-8 and x[2] <= 1e-3
for n in (4, 8, 16, 29):
    for low in (1e-4, 1e-8, 1e-12):
        out = []
        for seed in range(3):
            a, E = case(n, low, seed); K = np.eye(n)
            for age in ("first", "later"):
                B = E @ (a[:, None] * K); S = B @ h(B); t = time.time(); M, sure, V, _ = N.cap(a**2, (S + h(S)) / 2, 1e-14); W = a[:, None] * V; D = W @ h(W); now = F.certificate(a, B, D); first = good(now); t1 = time.time() - t
                if not first: D, now = F.finish(a, B, D, int((np.linalg.svd(V, compute_uv=False) > 1e-5).sum()))
                out.append((first, good(now), now[0], now[1], now[2], t1, time.time() - t)); K = now[3]
        c = list(zip(*out)); print(f"size {n:2d}, weakest r {low:.0e}: certified at once {sum(c[0])}, after the finish {sum(c[1])} of 6; room {min(c[2]):+.0e}, price {max(c[3]):.0e}, gap {max(c[4]):.0e}; mean s {np.mean(c[5]):.3f}, with finish {np.mean(c[6]):.3f}", flush=True)
