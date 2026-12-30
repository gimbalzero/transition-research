"""Applies twins_lines.md. python twins_read.py DIR | made"""
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scipy.stats import t as student
import twins as w
FROM, LINE = 400., .5
def left(P, A): c = (A.conj()*P).sum(0)/np.maximum((abs(A)**2).sum(0), 1e-300); return P - c*A      # the part in step with A taken out, height by height
def agree(x, y): x = x - x.mean(0); y = y - y.mean(0); return float((x.conj()*y).sum().real/np.sqrt((abs(x)**2).sum()*(abs(y)**2).sum()))
def one(X, dt):
    i = int(FROM/dt); A, P, T, C = (X[:, j].reshape(len(X), -1) for j in range(4)); a = A[i:]; p, t, c = left(P[i:], a), left(T[i:], -a), left(C[i:], a)
    first = agree(P[:20], T[:20]); return agree(p, t), agree(p, c), first
def word(v): m, e = np.mean(v), student.ppf(.975, len(v)-1)*np.std(v, ddof=1)/len(v)**.5; return ("PART" if m + e < LINE else "STAY" if m - e >= LINE else "NOT TOLD"), m, e
def main(d):
    W = []
    for c in w.CELLS:
        R = []; dead = 0
        for k in range(1, 5):
            f = os.path.join(d, w.name(c, k))
            if not os.path.exists(f) or not bool(np.load(f)["done"]): print("%s not there\nDO: REPORT ONLY: not run" % w.name(c, k)); return
            z = np.load(f); dead += z["E"].min() < 1e-3; R.append(one(z["X"], float(z["dt"])))
            if not np.isfinite(z["E"]).all(): dead += 1
        R = np.array(R); t, s = word(R[:, 0]), word(R[:, 1]); W.append((t[0], s[0], dead))
        print("Re %d, K %d, %-7s step %.2f: twins %.3f +- %.3f %s; copies under the same wave %.3f +- %.3f %s; twins' agreement in the first 10 time units %.2f; runs that died %d" % (*c, t[1], t[2], t[0], s[1], s[2], s[0], R[:, 2].mean(), dead))
    print("DO: " + do(W))
def do(W):
    if any(x[2] for x in W): return "REPORT ONLY: a run died"
    if (W[0][0], W[0][1]) != (W[4][0], W[4][1]): return "REPORT ONLY: the two steps differ"
    if all(x[0] == x[1] == "PART" for x in W): return "STOP small boxes by twins run forward: in this net they can't stand for 4 patches or more"
    if any("STAY" in x[:2] for x in W): return "GO ON with the wave that stays: say which, work out what it allows"
    return "REPORT ONLY: not told"
def made():
    g = np.random.default_rng(3); n = 4001
    def series(rho_t, rho_c, ans, seed):
        g = np.random.default_rng(seed); r = np.exp(-.5/8)
        def ou(): z = g.normal(size=(n, 7)) + 1j*g.normal(size=(n, 7)); [z.__setitem__(i, r*z[i-1] + (1-r*r)**.5*z[i]) for i in range(1, n)]; return z
        A, x, y, q = ou(), ou(), ou(), ou(); mix = lambda rho, o: rho*x + (1 - rho*rho)**.5*o; return np.stack([A, x + ans*A, mix(rho_t, y) - ans*A, mix(rho_c, q) + ans*A], 1)
    for nm, a in (("strangers", (0, 0, 1)), ("twins agree .3", (.3, 0, 1)), ("twins agree .7", (.7, 0, 1)), ("settled", (1, 1, 1)), ("strangers, strong answer", (0, 0, 5)), ("twins agree .5", (.5, 0, 1))):
        c = {}
        for j in range(5): R = np.array([one(series(*a, 100*j + k), .5) for k in range(4)]); l = "twins %s, copies %s" % (word(R[:, 0])[0], word(R[:, 1])[0]); c[l] = c.get(l, 0) + 1
        print("%-26s" % nm, c, "last: %.3f %.3f" % tuple(R[:, :2].mean(0)))
if __name__ == "__main__": made() if sys.argv[1] == "made" else main(sys.argv[1])
