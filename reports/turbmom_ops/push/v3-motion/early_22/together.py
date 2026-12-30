"""The piece T (at fixed places) by itself, not as what is left over (../early_22.md).   python together.py N q FIRST_SEED DRAWS OUT | count
u = sum over binary trees of B's (weight 1 / product of the subtrees' numbers of B's).  t^4 of the energy: 6 starting fields, paired in 15 ways (Gaussian).  Each pairing is a graph of 4 B's.
A graph in which two B's are joined by two lines holds a swirl's own forgetting or a changed energy (all that pairs contain); a graph without such a double line ties all three legs together: T.
Each pairing is averaged with three independent fields a, b, c, one for each pair.  A pair inside one B, or closed within a branch, has wave 0 and gives nothing."""
import sys
from collections import Counter
from functools import lru_cache

import numpy as np


@lru_cache(None)
def trees(n):                                          # ordered binary trees with n B's: "x" or (left, right)
    return ["x"] if n == 0 else [(a, b) for i in range(n) for a in trees(i) for b in trees(n - 1 - i)]


size = lambda t: 0 if t == "x" else 1 + size(t[0]) + size(t[1])
weight = lambda t: 1.0 if t == "x" else weight(t[0]) * weight(t[1]) / size(t)


def pairings(l):
    if not l:
        yield []
        return
    for i in range(1, len(l)):
        for r in pairings(l[1:i] + l[i + 1 :]):
            yield [(l[0], l[i])] + r


def label(t, names):                                   # puts names on the leaves in order; B is symmetric, so branches are sorted
    if t == "x":
        return names.pop(0)
    a, b = label(t[0], names), label(t[1], names)
    return (a, b) if str(a) <= str(b) else (b, a)


def closed(t):                                         # a branch whose leaves pair among themselves
    if isinstance(t, str):
        return False
    leaves = lambda x: [x] if isinstance(x, str) else leaves(x[0]) + leaves(x[1])
    return any(all(v == 2 for v in Counter(leaves(x)).values()) or closed(x) for x in t)


def terms():
    """{(left tree, right tree) with letters: weight}, for T and for the rest"""
    out = {"T": Counter(), "own": Counter()}
    for i, f in ((0, 1.0), (1, 1.0), (2, 0.5)):        # u0 u4 + u1 u3 + u2 u2 / 2
        for L in trees(i):
            for R in trees(4 - i):
                where, edges = [], []                  # where[leaf] = its B; edges between B's

                def walk(t, up, c=[0]):
                    if t == "x":
                        where.append(up)
                        return
                    c[0] += 1
                    me = c[0]
                    if up is not None:
                        edges.append((up, me))
                    walk(t[0], me), walk(t[1], me)

                walk(L, None), walk(R, None)
                n = size(L) + 1
                for P in pairings(list(range(6))):
                    nm = [""] * 6
                    for c, (x, y) in zip("abc", P):
                        nm[x] = nm[y] = c
                    l, r = label(L, nm[:n]), label(R, nm[n:])
                    if closed((l, "z")) or closed((r, "z")) or closed(l) or closed(r):
                        continue
                    e = edges + [(where[x], where[y]) for x, y in P if where[x] is not None and where[y] is not None]
                    double = max(Counter(tuple(sorted(x)) for x in e).values()) > 1
                    best = min((str((relabel(l, p), relabel(r, p))), (relabel(l, p), relabel(r, p))) for p in PERM)[1]
                    out["own" if double else "T"][best] += f * weight(L) * weight(R)
    return out


PERM = [dict(zip("abc", p)) for p in ("abc", "acb", "bac", "bca", "cab", "cba")]


def relabel(t, p):
    if isinstance(t, str):
        return p[t]
    a, b = relabel(t[0], p), relabel(t[1], p)
    return (a, b) if str(a) <= str(b) else (b, a)


if __name__ == "__main__":
    W = terms()
    if sys.argv[1] == "count":
        print({k: (len(v), round(sum(v.values()), 6)) for k, v in W.items()})
        sys.exit()
    import flowD
    from taylor import B

    N, q, s0, nd = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    f = flowD.Flow(N, q, False)
    o = []
    for s in range(s0, s0 + nd):
        F = {c: f.start(3 * s + i, 0) for i, c in enumerate("abc")}

        def ev(t):
            if t not in F:
                x, y = ev(t[0]), ev(t[1])
                F[t] = B(f, x, y, t[0] == t[1])
            return F[t]

        o.append([sum(w * f.rings((np.conj(ev(l)) * ev(r)).real.sum(0)) for (l, r), w in W[c].items()) for c in ("T", "own")])
    np.savez(sys.argv[5], o=np.array(o), q=q)
