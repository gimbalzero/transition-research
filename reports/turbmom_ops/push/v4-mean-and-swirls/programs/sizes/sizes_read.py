"""Applies sizes_lines.md. python sizes_read.py DIR"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sizes as z, numpy as np
from scipy.stats import t as student
OLD = {"U": (-.60066, .0729, .0033), "S": (-.73241, .0551, .0026)}                       # flow's stress, gap in ln, its error: committed, judged
def get(d, j): return np.load(os.path.join(d, z.w.key(j) + ".npz"))
def comb(f, fe, X, c):                                                                   # sum c_a (arm a - flow), draws paired; value, 95% bar
    v = sum(c[a]*X[a] for a in c); g = sum(c.values()); n = len(v); return v.mean() - g*f, np.hypot(student.ppf(.975, n-1)*v.std(ddof=1)/n**.5, 2*g*fe)
def main(d):
    gone = [j for j in z.jobs() if not os.path.exists(os.path.join(d, z.w.key(j) + ".npz"))]
    if gone: print("%d runs not there, the first: %s\nDO: REPORT ONLY: not run" % (len(gone), z.w.key(gone[0]))); return
    W = {}; ok = True
    for n, arms in (("U", ("p07", "p18", "p35", "all")), ("S", ("p18", "all"))):
        F = np.concatenate([get(d, (n, 20, "flow", 0, h))["uv"] for h in (1, 2)]); f, fe = F.mean(), F.std(ddof=1)/len(F)**.5
        X = {a: np.array([np.mean([get(d, (n, 20, a, k, h))["uv"].mean() for h in (1, 2)]) for k in z.DRAWS]) for a in arms}
        G, Ge = comb(f, fe, X, {"all": 1}); o = OLD[n]; b = max(abs(float(get(d, j)["bal"])) for j in z.jobs() if j[0] == n)
        c = [abs(f - o[0]) < .01*abs(o[0]), b < .01, abs(np.log((f + G)/f) - o[1]) < 3*np.hypot(Ge/2/abs(f), o[2])]
        if n == "U": q = np.concatenate([get(d, ("U", 20, "flip", 0, h))["uv"] for h in (1, 2)]); c.append(abs(q.mean() - f) < 3*np.hypot(q.std(ddof=1)/len(q)**.5, fe))
        ok &= all(c); print("%s: flow's stress %.4f +- %.4f (committed %.4f); whole gap %.4f +- %.4f; worst balance %.1e; checks %s" % (n, f, 2*fe, o[0], G, Ge, b, "hold" if all(c) else "FAIL %s" % c))
        for a in arms[:-1]:
            p = z.P[a]; g4 = 1 - (1-p)**4; v, e = comb(f, fe, X, {a: 1}); y, ye = comb(f, fe, X, {a: 1, "all": -g4}); s = np.sign(G); word = "ABOVE" if s*y > ye else "BELOW" if s*y < -ye else "NOT TOLD APART"
            W[n, a] = word; print("  p = %.2f: part of the gap %.3f +- %.3f; sets of four only: %.3f; difference %+.3f +- %.3f, %s; sets of six only: %.3f; if none works against, sets of four carry at most %.2f" % (p, v/G, e/abs(G), g4, y/G, ye/abs(G), word, 1 - (1-p)**6, (1 - v/G)/(1-p)**4))
    u, s = W["U", "p18"], W["S", "p18"]; print("WORD (p = .18): U %s, S %s" % (u, s))
    print("DO: " + ("REPORT ONLY: a check failed" if not ok else "SETS OF SIX OR MORE NEEDED: the closed fours, put in to first order, can't be the whole gap" if u == s == "ABOVE" else "WORKS AGAINST: sets of either sign, report" if u == s == "BELOW" else "FOURS NOT EXCLUDED: say so with the bars" if u == s == "NOT TOLD APART" else "REPORT ONLY: the families differ"))
if __name__ == "__main__": main(sys.argv[1])
