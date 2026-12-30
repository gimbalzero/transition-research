"""How large are the closed sets of trios that carry the flow-twin gap? Lines: ../../sizes_lines.md. Uses ../where/where.py unchanged.
python sizes.py checks | list | run DIR | one ..."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "where"))
import where as w, numpy as np
from math import sqrt
P = {"p07": .07, "p18": .18, "p35": .35, "all": 1.}; CODE = ("flow", "p07", "p18", "p35", "all", "flip"); DRAWS = range(1, 25); w.CAP = 10*3600.
def jobs():
    return [(n, 20, "flow", 0, h) for n in "US" for h in (1, 2)] + [("U", 20, "flip", 0, h) for h in (1, 2)] + [(n, 20, a, d, h) for d in DRAWS for n in "US" for a in (("p07", "p18", "p35", "all") if n == "U" else ("p18", "all")) for h in (1, 2)]
def length(arm): return (20000, 32) if arm == "flow" else (2000, 8)
def signs(name, draw, arm, N):                                                          # each trio alone: with chance p its sign is drawn. one draw serves all p
    if arm == "flip": return -np.ones(N)
    g = np.random.default_rng([17, "SU".index(name), draw]); u = g.random(N); s = g.choice([-1., 1.], N); return np.where(u < P[arm], s, 1.)
def put(T, s):
    at = {t: i for i, t in enumerate(T.trios)}
    for e, (i, p, q) in enumerate(T.n.P): T.n.C[e] = T.n.C[e]*s[at[T.canon((T.neg(int(i)), int(p), int(q)))]]
def seed(j): return 10**7*("SU".index(j[0]) + 1) + 10**4*CODE.index(j[2]) + 10*j[3] + j[4]
def one(d, name, size, arm, draw, half, maxb=99):
    j = (name, size, arm, draw, half); lock = open(os.path.join(d, w.key(j) + ".lock"), "w"); w.fcntl.flock(lock, w.fcntl.LOCK_EX | w.fcntl.LOCK_NB)
    n, c = w.mw.cell(name, size); T = w.mw.Tri(n); p = os.path.join(d, w.key(j)); t, nb = length(arm)
    if arm != "flow": put(T, signs(name, draw, arm, len(T.trios)))
    T.trios = []; w.mw.build.write(n, p + ".in"); np.array([0], "i4").tofile(open(p + ".in", "ab"))
    w.subprocess.run([os.path.join(d, "ex"), p + ".in", str(w.H), "100", str(t), str(nb), str(seed(j)), "25", p + ".out", str(.3/sqrt(size)), str(maxb)], check=True, stdout=w.subprocess.DEVNULL, preexec_fn=w.dies_with_parent, pass_fds=(lock.fileno(),))
    if maxb < 99: return
    R = w.moments(p + ".out", T.K); assert len(R) == nb, "wrong number of batches"
    np.savez(p + ".tmp.npz", uv=[w.mw.uv_of(n, r) for r in R], E=[w.mw.E_of(r).sum() for r in R], bal=w.balance(n, c, R.mean(0))); os.replace(p + ".tmp.npz", p + ".npz"); os.remove(p + ".in")
def checks():
    J = jobs(); print("%d runs, %d different noise seeds" % (len(J), len(set(map(seed, J)))))
    n, _ = w.mw.cell("U", 20); T = w.mw.Tri(n); N = len(T.trios); base = n.C.copy(); g = np.random.default_rng(3); x = g.normal(size=(T.K, 3)) + 1j*g.normal(size=(T.K, 3)); X = np.concatenate([x, x.conj()])
    for a in ("p07", "p18", "p35", "all", "flip"):
        n.C = base.copy(); s = signs("U", 1, a, N); put(T, s); o = np.zeros((T.K, 3), complex)
        for (i, p, q), C in zip(n.P, n.C): o[i] += np.einsum("abc,b,c->a", C, X[p], X[q])
        S = np.array([signs("U", d, a, N) for d in DRAWS]) if a != "flip" else s[None]
        print("%-5s energy paid %.0e of its size; minus signs %.4f over the draws, expected %.4f; mean sign %.4f" % (a, abs((o*x.conj()).real.sum())/abs(o*x.conj()).sum(), (S < 0).mean(), P.get(a, 2)/2, S.mean()))
    A = [signs("U", 5, a, N) for a in ("p07", "p18", "p35", "all")]; print("minus signs of a smaller p are among those of a larger one: %s" % all(((a < 0) <= (b < 0)).all() for a, b in zip(A, A[1:])))
    f = np.array([signs("U", d, "p18", N)[:4].prod() for d in range(1, 200001)]) if "deep" in sys.argv else None
    if f is not None: print("mean product of four signs at p = .18: %.4f, by hand %.4f" % (f.mean(), .82**4))
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "checks": checks()
    elif a[0] == "list": print("\n".join(map(w.key, jobs())))
    elif a[0] == "run": w.run(a[1], jobs)
    elif a[0] == "one": one(a[1], a[2], int(a[3]), a[4], int(a[5]), int(a[6]))
