"""Two classes at the small sizes, for the question class S can't answer: same waves, same reading, only the partner differs. Nothing of the frozen programs is changed; this module adds to them.
   T, like-sized:          all three legs in S = [16, 23.5)
   s, partner much larger: two legs in S, one in A = [5, 8)          (the trios and the nudge of class S)
Both read the energy handed to O = [19.4, 23.5), the upper part of S: three legs in one band hand it nothing in sum. 19.4 = sqrt(16 x 23.5); class E is cut in the same way, 8 = sqrt(5 x 12.7)."""
import numpy as np
import box, theory, trio
from box import Box
CUT = 19.4
box.EDGE["O"] = (CUT, trio.STOP); theory.SHELLS[:] = theory.SHELLS[:5] + [(16.0, CUT), (CUT, trio.STOP), (trio.STOP, 1e9)]
A, LO, UP = 2, 5, 6
NAME = {"s": "partner much larger, small waves", "T": "like-sized, small waves"}; OUT = {"s": UP, "T": UP}


class Small(Box):
    def nudge(self, c, u):
        if c == "s": return super().nudge("S", u)
        if c == "T": s = self.cut(u, "S"); return self.cut(self.B(s, s), "S")
        return super().nudge(c, u)

    def reading(self, c, u, d=None):
        if c not in "sT": return super().reading(c, u, d)
        f = lambda v: (self.cut(v, "S"),) * 2 if c == "T" else (self.cut(v, "A"), self.cut(v, "S")); m = 1 if c == "T" else 2; a, b = f(u); N = self.B(a, b)
        if d is None: return m * self.ip(self.cut(u, "O"), N)
        da, db = f(d); dN = 2 * self.B(da, a) if c == "T" else self.B(da, b) + self.B(a, db)
        return m * (self.ip(self.cut(d, "O"), N) + self.ip(self.cut(u, "O"), dN))


def members(c):
    from itertools import permutations, product
    H = (LO, UP); return sorted({q for x in (product(H, H, H) if c == "T" else product((A,), H, H)) for q in permutations(x)})


def direct(c, g, l):
    F = np.zeros((g.shape[0], g.shape[-1]))
    for K, P, Q in members(c): F[K] += g[K, P, Q] + 2 * l[K, P, Q]
    return F
