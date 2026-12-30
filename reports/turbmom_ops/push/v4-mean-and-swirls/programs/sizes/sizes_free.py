"""Signs that keep every closed set of four trios true and are not just waves turned: are there any? Counting only."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "where"))
import mw
from collections import Counter, defaultdict
def rank(rows):
    b = {}
    for x in rows:
        while x:
            h = x.bit_length()
            if h not in b: b[h] = x; break
            x ^= b[h]
    return len(b)
for name in "US":
  for size in (4, 10, 20, 40):
    n, _ = mw.cell(name, size); T = mw.Tri(n); K = T.K; v = []
    for t in T.trios: v.append(sum(1 << k for k, m in Counter(x % K for x in t).items() if m % 2))
    N = len(v); closed = N - rank(v); by = defaultdict(list); four = set()
    for i in range(N):
        for j in range(i): by[v[i] ^ v[j]].append((i, j))
    for l in by.values():
        for a in range(len(l)):
            for b in range(a): four.add(sum(1 << i for i in l[a] + l[b]))
    fours = [x for x in four if bin(x).count("1") == 4]; r = rank(fours); held = 0
    for x in fours: held |= x
    print("%s size %d: %d trios, %d independent closed sets; fours %d, independent %d; free signs left when all fours are kept true: %d; trios in no four: %d; free signs of the other trios: %d" % (name, size, N, closed, len(fours), r, closed - r, N - bin(held).count("1"), (N - rank(v) - r) - (bin(held ^ (1 << N) - 1).count("1") - rank(v) + rank([x for i, x in enumerate(v) if held >> i & 1]))), flush=True)
