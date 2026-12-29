"""Applies where_lines.md. python where_read.py DIR ; reads only the .npz files (stress, energy, balance)"""
import sys, os, numpy as np
from scipy.stats import t as student
ROW = {20: dict(streak=.30, others=.98, hub=.26, random=.45, far=.73, near=.13), 40: dict(streak=.18, hub=.16)}   # rings of four touched: logs/where_rings.log.txt
D8 = range(1, 9); ALL40 = .0612                                                # size 40, all signs drawn: committed, judged (many-waves/run/part1read.log.txt)
OLD = {("S", 20): (-.73241, .0551, .0026), ("U", 20): (-.60066, .0729, .0033), ("U", 40): (-.64514, .0612, .0015)}   # flow's stress, gap in ln, its error
def load(d, n, s, a, k): return [np.load(os.path.join(d, "%s_%d_%s_%d_%d.npz" % (n, s, a, k, h))) for h in (1, 2)]
def table(d, n, s, arms, q="uv"):                                                        # ln stress of each draw; the flow with its error from batches
    f = np.concatenate([z[q] for z in load(d, n, s, "flow", 0)]); F = (np.log(abs(f.mean())), f.std(ddof=1)/np.sqrt(len(f))/abs(f.mean()))
    return F, {a: np.array([np.log(abs(np.mean([z[q].mean() for z in load(d, n, s, a, k)]))) for k in (D8 if s == 20 else range(1, 7))]) for a in arms}
def comb(F, X, c):                                                                       # sum c_a D(arm a), D = ln(arm/flow), draws paired; value and 95% bar
    z = sum(c[a]*X[a] for a in c); g = sum(c.values()); n = len(z); return z.mean() - g*F[0], np.hypot(student.ppf(.975, n-1)*z.std(ddof=1)/np.sqrt(n), 2*g*F[1])
def word1(F, X):
    lo, hi, un = [comb(F, X, {"others": 1, "all": c}) for c in (-.5, -.8, .5)]
    if lo[0] < -lo[1]: return "RESTORES" if un[0] > un[1] else "OVERSHOOTS OR NOT SURE"
    if hi[0] > hi[1]: return "DOESN'T RESTORE"
    return "PARTLY" if lo[0] > lo[1] and hi[0] < -hi[1] else "NO DECISION"
def more(F, X, a, b): v, e = comb(F, X, {a: 1, b: -1}); return ("MORE" if v > e else "LESS" if v < -e else "NO DIFFERENCE SEEN"), v, e
def do(ok, w1, w1s):
    if not ok: return "REPORT ONLY: a check failed"
    if w1 == w1s == "RESTORES": return "GO ON: derive a form with the streak trios exact"
    if w1 == w1s == "DOESN'T RESTORE": return "DON'T DERIVE the form that keeps only the streak trios exact: over four fifths of the gap stays"
    return "REPORT ONLY: word 1 open (%s, %s)" % (w1, w1s)
def main(d):
    import where; gone = [j for j in where.jobs() if not os.path.exists(os.path.join(d, where.key(j) + ".npz"))]; no40 = any(j[1] == 40 for j in gone)
    if gone: print("%d runs not there, the first: %s" % (len(gone), where.key(gone[0])))
    if any(j[1] == 20 for j in gone): print("DO: REPORT ONLY: not run"); return
    for j in where.jobs():
        if j not in gone and len(np.load(os.path.join(d, where.key(j) + ".npz"))["uv"]) != where.batches(j[1], j[2]): print("%s: wrong number of batches\nDO: REPORT ONLY: a check failed" % where.key(j)); return
    ok = True; W = {}
    for n, s, arms in (("U", 20, ("all", "streak", "others", "hub", "random", "far", "near")), ("S", 20, ("all", "streak", "others", "hub")), ("U", 40, ("streak", "hub")))[:2 if no40 else 3]:
        F, X = table(d, n, s, arms); o = OLD[n, s]; A = comb(F, X, {"all": 1})[0] if "all" in X else ALL40
        b = max(abs(float(z["bal"])) for a in ("flow",) + arms for k in ([0] if a == "flow" else D8 if s == 20 else range(1, 7)) for z in load(d, n, s, a, k)); c = [abs(F[0] - np.log(-o[0])) < 3*F[1]*2**.5, b < .01]
        if "all" in X: v = comb(F, X, {"all": 1}); c.append(abs(v[0] - o[1]) < 3*np.hypot(v[1]/2.36, o[2]))
        ok &= all(c) or s == 40; bad40 = s == 40 and not all(c); print("%s, size %d: flow's stress %.4f (committed %.4f); worst balance %.1e; checks %s" % (n, s, -np.exp(F[0]), o[0], b, "hold" if all(c) else "FAIL %s" % c))
        for a in arms: v, e = comb(F, X, {a: 1}); print("  %-7s signs drawn: gap in stress %+.4f +- %.4f, of the whole gap %.2f +- %.2f; draws scatter by %.4f" % (a, v, e, v/A, e/A, X[a].std(ddof=1)))
        for a in arms:
            if a == "all": continue
            c = ROW[s][a]; v, e = comb(F, X, {a: 1, "all": -c}) if "all" in X else (comb(F, X, {a: 1})[0] - c*A, np.hypot(comb(F, X, {a: 1})[1], 2*c*o[2]))
            print("  %-7s against its counted row %.2f: off by %+.2f +- %.2f of the gap, %s" % (a, c, v/A, e/A, "within the bar" if abs(v) <= e else "OUTSIDE the bar"))
        if "others" in X:
            W[n, 1] = word1(F, X); p = [comb(F, X, c) for c in ({"all": 1, "others": -1}, {"all": 1, "streak": -1}, {"streak": 1, "others": 1, "all": -1})]
            print("  exact split of the gap: streak trios alone %+.4f +- %.4f, others alone %+.4f +- %.4f, both together %+.4f +- %.4f\n  word 1, keeping streak trios exact: %s" % (*p[0], *p[1], *p[2], W[n, 1]))
        for a, b in (("streak", "hub"), ("streak", "random"), ("far", "near"), ("far", "random"), ("near", "random")):
            if a in X and b in X and not bad40: W[n, s, a, b] = more(F, X, a, b); print("  %s against %s: %s (%+.4f +- %.4f)" % ((a, b) + W[n, s, a, b]))
    k = ("streak", "hub"); print("WORD 1: U %s, S %s\nWORD 2: U20 %s, S20 %s, U40 %s\nWORD 3, far against near (U20): %s\nDO: %s" % (W["U", 1], W["S", 1], W[("U", 20) + k][0], W[("S", 20) + k][0], "NOT RUN" if no40 else "A CHECK FAILED" if bad40 else W[("U", 40) + k][0], W["U", 20, "far", "near"][0], do(ok, W["U", 1], W["S", 1])))
if __name__ == "__main__": main(sys.argv[1])
