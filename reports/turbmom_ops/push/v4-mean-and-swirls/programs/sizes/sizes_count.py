"""Closed sets of trios by size: which sizes can exist on the net? Counting only. python sizes_count.py"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "where"))
import mw, numpy as np
from collections import Counter
for size in (4, 10, 20, 40):
    n, _ = mw.cell("U", size); T = mw.Tri(n); K = T.K
    v = []                                                          # each trio as the set of waves it holds an odd number of times
    for t in T.trios: c = Counter(x % K for x in t); v.append(sum(1 << k for k, m in c.items() if m % 2))
    dbl = sum(len({x % K for x in t}) < 3 for t in T.trios); same = len(v) - len(set(v)); zero = v.count(0); r = Counter(v)
    basis = {}
    for x in v:
        while x:
            h = x.bit_length()
            if h not in basis: basis[h] = x; break
            x ^= basis[h]
    pairs = Counter()                                               # closed sets of four: two pairs of trios with the same odd set
    for i in range(len(v)):
        for j in range(i): pairs[v[i] ^ v[j]] += 1
    four = sum(m*(m-1)//2 for x, m in pairs.items() if x)//3 if not same else None
    odd = sum(1 for x in v if bin(x).count("1") % 2 == 0)
    leg = [len({T.canon(tuple(t)) for t in T.trios})]
    print("size %d: %d waves, %d trios, %d with a doubled wave; two trios with the same waves: %d; trios closed alone: %d; closed sets of four: %s; independent closed sets: %d; trios with an even number of odd waves: %d" % (size, K, len(v), dbl, same, zero, four, len(v) - len(basis), odd))
