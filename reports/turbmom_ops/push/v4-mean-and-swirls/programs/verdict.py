"""Applies lines.md (second edition), written before any run of the candidate.  python verdict.py RUNDIR
rows: t, A, EU, EC, live, Em, s, effective number (full runs of the first program have only the first six columns)."""
import sys, os, numpy as np
R = sys.argv[1] + "/"; get = lambda f: np.load(R + f + ".npz")["rows"]
def blocks(names):
    A, E = [], []
    for f in names:
        r = get(f); r = r[r[:,0] > 200]
        for b in np.array_split(r, len(r)//100): A.append(b[:,1].mean()); E.append((b[:,2] + b[:,3]).mean())
    A, E = np.array(A), np.array(E); se = lambda x: x.std(ddof=1)/np.sqrt(len(x))
    return A.mean(), se(A), E.mean() - A.mean()**2/4, np.hypot(se(E), A.mean()*se(A)/2), len(A)
def rel(m, f, i): d = m[i]/f[i] - 1; return d, 2*np.hypot(m[i+1]/f[i], m[i]*f[i+1]/f[i]**2)
def state(f):
    r = get(f); t = r[-1,0]; a = r[r[:,0] > t-200]; b = r[(r[:,0] > t-400) & (r[:,0] <= t-200)]; s = a[:,6].mean()
    st = "dead" if (a[:,3]/(a[:,2]+a[:,3])).mean() < 1e-3 else "one" if s < 1e-3 else "several" if s > .02 and s >= .5*b[:,6].mean() else "not clear"
    settled = all(a[:,i].std() < 1e-3*abs(a[:,i].mean()) for i in (1, 2, 3))
    print("%-16s t %5.0f state %-9s s %.4f (before %.4f) effective number %.2f spread's share of energy %.3f settled %s" % (f, t, st, s, b[:,6].mean(), a[:,7].mean(), (a[:,3]/(a[:,2]+a[:,3])).mean(), settled)); return st
def show(n, m): print("%-28s A %.3f +- %.3f  E %.3f +- %.3f  blocks %d" % ((n,) + m))
F24 = blocks(["full_24_.053333_1", "full_24_.053333_2"]); F32 = blocks(["full_32_.053333_1", "full_32_.053333_2"])
show("full 24", F24); show("full 32", F32)
if not os.path.exists(R + "c8_1.npz"): sys.exit("no candidate runs")
base = blocks(["base_1", "base_2"]); show("baseline", base); main = ["c8_1", "c8_2", "c16_1", "c8_1_big"]
st = [state(f) for f in main]; each = [blocks([f]) for f in main]; [show(f, m) for f, m in zip(main, each)]
C = blocks(main); show("candidate, pooled", C)
dA, bA = rel(C, F24, 0); dE, bE = rel(C, F24, 2); b, bb = rel(base, F24, 0)
print("d_A %.3f +- %.3f   d_E %.3f +- %.3f   baseline d_A %.3f +- %.3f" % (dA, bA, dE, bE, b, bb))
differ = any(abs(x[0]/y[0]-1) > max(.05, 2*np.hypot(x[1], y[1])/y[0]) for x in each for y in each)
num = []
for f, ref in (("c8_1_half", F24), ("c8_1_32", F32)):
    if os.path.exists(R + f + ".npz"):
        state(f); m = blocks([f]); show(f, m); d, e = rel(m, ref, 0); num.append(abs(d-dA) <= max(.02, np.hypot(e, bA))); print("   d_A %.3f +- %.3f" % (d, e))
if "not clear" in st or max(bA, bE) > .05: v = "GO ON to 2000 once; if already there: UNDECIDED"
elif len(set(st)) > 1 or differ: v = "STOPPED: the end depends on the start or M"
elif st[0] in ("dead", "one"): v = "THE FLOW ITSELF"
elif abs(dA) - bA > .2: v = "FORM STOPPED"
elif abs(dA) + bA < .05 and abs(dE) + bE < .05: v = "LIVES HERE" if abs(b) > .05 + bb else "UNDECIDED: baseline can't be told from the flow"
else: v = "UNDECIDED"
if len(num) < 2: v += " (numerical checks missing)"
elif not all(num): v = "UNCONVERGED (would be: %s)" % v
print("VERDICT:", v)
