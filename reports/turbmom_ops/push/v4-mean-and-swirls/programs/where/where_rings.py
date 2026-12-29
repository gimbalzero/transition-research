"""How many closed rings of four trios does each class touch? Counting only; energies equal in 'strength'. python where_rings.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import where as w, mw, numpy as np
def rings(T):                                                                            # four trios holding each of six waves twice
    K = T.K; s = [frozenset(x % K for x in t) for t in T.trios]; by = {}; out = set()
    for i, t in enumerate(s):
        if len(t) == 3:
            for x in t: by.setdefault(x, []).append(i)
    for i, t in enumerate(s):
        if len(t) < 3: continue
        a, b, c = sorted(t); C = {}
        for m in by[c]:
            if m > i and len(s[m] & t) == 1: C.setdefault(frozenset(s[m] - {c}), []).append(m)
        for j in by[a]:
            if j <= i or len(s[j] & t) != 1: continue
            for k in by[b]:
                if k <= i or len(s[k] & t) != 1 or len(s[j] & s[k]) != 1: continue
                for m in C.get((s[j] ^ s[k]) - t, ()): out.add(tuple(sorted((i, j, k, m))))
    return np.array(sorted(out))
for size in (20, 40):
    n, _ = mw.cell("U", size); T = mw.Tri(n); W = w.weights(T, np.tile(np.eye(3), (T.K, 1, 1))); r = rings(T); print("size %d: %d rings of four trios" % (size, len(r)))
    for a in w.ARMS:
        z = [w.classes(T, W, a, d)[r] for d in (range(1, 9) if a in ("hub", "random", "far", "near") else [1])]; t = [x.any(1).mean() for x in z]; i = [x.all(1).mean() for x in z]
        print("  %-7s touches %.2f (%.2f to %.2f) of them, holds %.4f whole" % (a, np.mean(t), min(t), max(t), np.mean(i)))
