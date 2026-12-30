"""The loop when all three legs are read along ONE fluid path (../one_path.md).   python one_path.py N q FIRST_SEED DRAWS OUT | read EXACT_b_over_a ... (see bottom)
v(x,t) = u(x + rho(t), t), rho the path of one particle, start x0 uniform:  dv/dt = B(v,v) + (v(0).grad) v, so B is replaced by B1(a,b) = B(a,b) + [ (a(x0).grad) b + (b(x0).grad) a ]/2.
Same trees, same pairings, same sorting as together.py.  New: a branch that closes in itself needn't vanish, since the particle's point is special; those graphs are kept apart ("closed")."""
import sys
from collections import Counter

import numpy as np
from together import PERM, label, pairings, relabel, size, trees, weight


def terms():
    out = {"loop": Counter(), "lines": Counter(), "closed": Counter()}
    for i, f in ((0, 1.0), (1, 1.0), (2, 0.5)):
        for L in trees(i):
            for R in trees(4 - i):
                where, edges, c = [], [], [0]

                def walk(t, up):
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
                    if any(where[x] == where[y] for x, y in P):          # both leaves on one B1: <B(a,a)> = 0 and <(a(x0).grad) a> = div R = 0
                        continue
                    nm = [""] * 6
                    for d, (x, y) in zip("abc", P):
                        nm[x] = nm[y] = d
                    l, r = label(L, nm[:n]), label(R, nm[n:])
                    e = [tuple(sorted(x)) for x in edges + [(where[x], where[y]) for x, y in P if where[x] is not None and where[y] is not None]]
                    # closed: cutting one inner line of a tree leaves a part that no outer end touches
                    ends = {1, size(L) + 1} if i else {where[y] if where[x] is None else where[x] for x, y in P if None in (where[x], where[y])} | {1}
                    kind = "closed" if tadpole(e, ends) else ("lines" if max(Counter(e).values()) > 1 else "loop")
                    best = min((str((relabel(l, p), relabel(r, p))), (relabel(l, p), relabel(r, p))) for p in PERM)[1]
                    out[kind][best] += f * weight(L) * weight(R)
    return out


def tadpole(e, ends):
    nodes = {1, 2, 3, 4}
    for j in range(len(e)):
        rest, seen, todo = e[:j] + e[j + 1 :], set(ends), list(ends)
        while todo:
            x = todo.pop()
            for a, b in rest:
                for y in ((b,) if a == x else (a,) if b == x else ()):
                    if y not in seen:
                        seen.add(y), todo.append(y)
        if seen != nodes:
            return True
    return False


if __name__ == "__main__":
    W = terms()
    if sys.argv[1] == "count":
        print({k: (len(v), round(sum(v.values()), 6)) for k, v in W.items()})
        sys.exit()
    import flowD
    from taylor import B

    N, q, s0, nd = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    ride = 1.0 if len(sys.argv) < 7 else float(sys.argv[6])               # 0: together.py's loop again
    f = flowD.Flow(N, q, False)
    w3 = f.w * f.m
    o = []
    for s in range(s0, s0 + nd):
        F = {c: f.start(3 * s + i, 0) for i, c in enumerate("abc")}
        z = np.random.default_rng(10**8 + s).random(3) * 2 * np.pi / q
        ph = np.exp(1j * (f.k[0] * z[0] + f.k[1] * z[1] + f.k[2] * z[2])) * w3
        P0 = {}

        def pt(t):
            if t not in P0:
                P0[t] = (ev(t) * ph).real.sum((1, 2, 3))
            return P0[t]

        def ev(t):
            if t not in F:
                x, y = ev(t[0]), ev(t[1])
                r = B(f, x, y, t[0] == t[1])
                if ride:
                    a, b = pt(t[0]), pt(t[1])
                    ka, kb = (sum(f.k[i] * v[i] for i in range(3)) for v in (a, b))
                    r = r + ride * 0.5j * (ka * y + kb * x) * f.m
                F[t] = r
            return F[t]

        o.append([sum((w * f.rings((np.conj(ev(l)) * ev(r)).real.sum(0)) for (l, r), w in W[c].items()), np.zeros(f.nr)) for c in ("loop", "lines", "closed")])
    np.savez(sys.argv[5], o=np.array(o), q=q)
