"""Applies lines.md (second edition with the changes A to G of the second reading), written before any run of the candidate.  python verdict.py RUNDIR
rows: t, A, EU, EC, live, Em, s, effective number (full runs of the first program have only the first six columns)."""
import sys, os, numpy as np
R = sys.argv[1] + "/"; get = lambda f: np.load(R + f + ".npz")["rows"]
def blocks(names):
    A, E = [], []
    for f in names:
        r = get(f); r = r[r[:,0] > 200]
        for b in np.array_split(r, len(r)//100): A.append(b[:,1].mean()); E.append((b[:,2] + b[:,3]).mean())
    A, E = np.array(A), np.array(E); se = lambda x: x.std(ddof=1)/np.sqrt(len(x))
    Eb = E - A**2/4                                            # corrected 29 December after the audit: E block by block, as the lines define it; A and all energy are correlated
    return A.mean(), se(A), Eb.mean(), se(Eb), len(A)
def rel(m, f, i): d = m[i]/f[i] - 1; return d, 2*np.hypot(m[i+1]/f[i], m[i]*f[i+1]/f[i]**2)
def state(f):
    r = get(f); t = r[-1,0]; a = r[r[:,0] > t-200]; b = r[(r[:,0] > t-400) & (r[:,0] <= t-200)]; s = a[:,6].mean()
    st = "flow" if (a[:,3]/(a[:,2]+a[:,3])).mean() < 1e-3 or s < 1e-3 else "several" if s > .02 and s >= .5*b[:,6].mean() else "not clear"
    A0 = r[r[:,0] > 200][:,1].mean(); w = lambda q: q[:,3].mean()/((q[:,2]+q[:,3]).mean() - A0**2/4)       # change A: spread's share of E
    weight = w(a) > .02 and w(a) >= .5*w(b); settled = all(a[:,i].std() < 1e-3*abs(a[:,i].mean()) for i in (1, 2, 3))
    print("%-12s t %5.0f state %-9s s %.4f (before %.4f) spread's share of E %.4f (before %.4f) enough %s effective number %.2f settled %s" % (f, t, st, s, b[:,6].mean(), w(a), w(b), weight, a[:,7].mean(), settled)); return st, weight
def show(n, m): print("%-24s A %.3f +- %.3f  E %.3f +- %.3f  blocks %d" % ((n,) + m))
def agree(d1, d2, name):                                       # larger of 2% and the two bars in squares; no bar over 5%
    tol = max(.02, np.hypot(d1[1], d2[1])); ok = abs(d1[0]-d2[0]) <= tol and max(d1[1], d2[1]) <= .05
    print("   %-30s %+.3f +- %.3f against %+.3f +- %.3f: %s%s" % (name, *d1, *d2, "agree" if ok else "NOT PASSED", " (not converged to 2%)" if ok and tol > .02 else "")); return ok
def there(f, T): return os.path.exists(R + f + ".npz") and len(get(f)) and get(f)[-1,0] >= T - .5 and np.isfinite(get(f)).all()
full = ["full_24_.053333_1", "full_24_.053333_2", "full_32_.053333_1", "full_32_.053333_2"]
if not all(there(f, 1500) for f in full): sys.exit("NO VERDICT: a full run is missing or unfinished")
F24, F32 = blocks(full[:2]), blocks(full[2:]); show("full 24", F24); show("full 32", F32)
one = lambda i: (0., 2*F24[i+1]/F24[i])                         # change D
net = all([agree((F32[i]/F24[i]-1, 2*F32[i+1]/F24[i]), one(i), "full 32 / 24, " + n) for i, n in ((0, "A"), (2, "E"))])
main = ["c8_1", "c8_2", "c16_1", "c8_1_big"]; num = ["c8_1_half", "c8_1_32"]; T = float(sys.argv[2]) if len(sys.argv) > 2 else 1000
miss = [f for f in main + num if not there(f, T)] + [f for f in ("base_1", "base_2") if not there(f, 1000)]
if miss: sys.exit("NO VERDICT, not run or unfinished: " + " ".join(miss))
base = blocks(["base_1", "base_2"]); show("baseline", base)
sw = {f: state(f) for f in main + num}; one_ = {f: blocks([f]) for f in main + num}; [show(f, m) for f, m in one_.items()]
C = blocks(main); show("candidate, pooled", C)
(dA, bA), (dE, bE), (b, bb) = rel(C, F24, 0), rel(C, F24, 2), rel(base, F24, 0)
print("d_A %.3f +- %.3f   d_E %.3f +- %.3f   baseline d_A %.3f +- %.3f" % (dA, bA, dE, bE, b, bb))
st = [sw[f][0] for f in main]; each = [one_[f] for f in main]
differ = any(abs(x[0]/y[0]-1) > max(.05, 2*np.hypot(x[1], y[1])/y[0]) for x in each for y in each)
conv = [net] + [agree(rel(one_[f], ref, i), rel(one_["c8_1"], F24, i), f + " " + n) for f, ref in ((num[0], F24), (num[1], F32)) for i, n in ((0, "d_A"), (2, "d_E"))]
allst = [x[0] for x in sw.values()]; conv.append(all(x == st[0] for x in allst) or "not clear" in allst or len(set(st)) > 1)
if "not clear" in allst or max(bA, bE) > .05: v = "GO ON to 2000 once" if T < 2000 else "UNDECIDED"
elif len(set(st)) > 1 or differ: v = "NO SINGLE END: depends on the start or M; stopped on this flow"
elif st[0] == "flow": v = "THE FLOW ITSELF"
elif abs(dA) - bA > .2: v = "FORM STOPPED"
elif abs(dA) + bA < .05 and abs(dE) + bE < .05:
    v = "UNDECIDED: the spread weighs too little" if not all(x[1] for x in sw.values()) else "LIVES HERE" if abs(b) > .05 + bb else "UNDECIDED: baseline can't be told from the flow"
else: v = "UNDECIDED"
if not all(conv) and not v.startswith("GO ON"): v = "UNCONVERGED (would be: %s)" % v
print("VERDICT:", v)
