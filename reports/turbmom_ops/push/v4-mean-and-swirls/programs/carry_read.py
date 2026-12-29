"""Applies carry_lines.md.
python carry_read.py FULL1,FULL2 BASE1,BASE2 [NETFULL NETBASE]     values, word, and with a second net the numerical lines
python carry_read.py FULL1,FULL2 BASE1,BASE2 --bars --block 100    error bars only, never a value"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carry import TERMS as T0
TERMS = [t.replace(" on", " carried in y") for t in T0]      # summed over waves, "handing on" is exactly carrying across y (gate, finding 1)
nT = len(TERMS); keptB = [i for i in range(nT) if i not in (9, 10)]
NAMES = ["loss rate, full", "loss rate, restricted", "gap", "gap / restricted", "share: pressure, swirls on swirls", "share: carried across y", "share: indirect", "sum of terms / production, full", "same, restricted"]
def load(names, L):                                          # block means of [S, terms summed over all waves], from t = 200, runs of one model side by side
    out = []
    for f in names.split(","):
        z = np.load(f + ".npz"); t = z["row"][:, 0]; m = t > 200; x = np.c_[z["row"][m, 1], z["kx"][m, :nT].sum(2)]
        if not np.isfinite(x).all(): sys.exit("NOT RUN: " + f)
        if z["kx"][t > t[-1] - 200, 0].sum() < .5*z["kx"][m, 0].sum()*200/m.sum(): sys.exit("NOT RUN: swirls die in " + f)    # change f
        out += [b.mean(0) for b in np.array_split(x, len(x)//L)]
    return np.array(out)
def read(f, b):
    r, q = f[1:]/f[0], b[1:]/b[0]; dG = r[0] - q[0]
    return np.r_[r[0], q[0], dG, dG/q[0], -r[10]/dG, -r[9]/dG, 1 + (r[10] + r[9])/dG, r.sum()/r[0], q[keptB].sum()/q[0], r, q]
def jack(F, B):                                              # leave one block out; keeps every correlation inside a block
    v = read(F.mean(0), B.mean(0)); s2 = 0
    for X, g in ((F, lambda x: read(x, B.mean(0))), (B, lambda x: read(F.mean(0), x))):
        n = len(X); j = np.array([g(np.delete(X, i, 0).mean(0)) for i in range(n)]); s2 = s2 + (n-1)/n*((j - j.mean(0))**2).sum(0)
    return v, 2*np.sqrt(s2)
def word(v, e):
    if v[2] <= 0 or v[3] - e[3] < .05: return "NO GAP SHOWN" if v[3] + e[3] >= .05 else "NO GAP OF .05"
    sh = dict(zip(("PRESSURE", "CARRIED ACROSS Y", "INDIRECT"), range(4, 7))); top = max(sh, key=lambda k: v[sh[k]]); i = sh[top]
    return top if v[i] - e[i] > .5 and all(abs(v[j]) <= .5*v[i] for j in sh.values() if j != i) else "MIXED"
def show(f, b, L=100, bars=False):
    F, B = load(f, L), load(b, L); v, e = jack(F, B)
    print("%s against %s: blocks %d and %d of %d units; bars are two standard errors" % (*[" ".join(os.path.basename(q) for q in x.split(",")) for x in (f, b)], len(F), len(B), L))
    for i, n in enumerate(NAMES[:7] if bars else NAMES): print("  %-36s %s+- %.3f" % (n, "" if bars else "%+.3f " % v[i], e[i]))
    if bars: return v, e
    print("  each term per unit of S:      full                restricted"); o = len(NAMES)
    for i, n in enumerate(TERMS): print("  %-14s %+.4f +- %.4f   " % (n, v[o+i], e[o+i]) + ("dropped" if i in (9, 10) else "%+.4f +- %.4f" % (v[o+nT+i], e[o+nT+i])))
    h = [np.load(q + ".npz") for q in f.split(",")]; h = np.concatenate([z["kh"][z["row"][:, 0] > 200] for z in h]).mean(0)/F[:, 0].mean()
    print("  full flow by horizontal wave number 0, 1, 2 ... (description only)")
    for i in (0, 2, 10, 9, 11, 12)[:len(h) - 7 if len(h) > 12 else 5]: print("  %-14s " % (TERMS + ["redistribution"])[i] + " ".join("%+.3f" % x for x in h[i][:12]))
    if len(h) > 12: print("  dropped pressure per unit of S: whole %+.4f = redistribution %+.4f + transport by pressure %+.4f" % (h[10].sum(), h[12].sum(), h[10].sum() - h[12].sum()))
    print("  word here:", word(v, e)); return v, e
if __name__ == "__main__":
    a = sys.argv[1:]; bars = "--bars" in a; L = 100
    if "--block" in a: i = a.index("--block"); L = int(a[i+1]); del a[i:i+2]
    a = [x for x in a if x != "--bars"]; v, e = show(a[0], a[1], L, bars)
    if bars: sys.exit()
    w = word(v, e); bad = []
    if max(e[4:7]) > .1 and not w.startswith("NO GAP"): bad.append("a bar on a share is over .1")
    if any(abs(v[i]) > max(.01, 2*e[i]) for i in (7, 8)): bad.append("terms don't add up to zero")
    if any(word(*jack(load(a[0], n), load(a[1], n))) != w for n in (50, 200)): bad.append("the word depends on the block length")
    if len(a) > 2:
        V, E = show(a[2], a[3], L)
        if not w.startswith("NO GAP") and max(E[4:7]) > .15: bad.append("a bar on the finer net is over .15")
        if word(V, E) != w: bad.append("the finer net gives " + word(V, E))
        if not w.startswith("NO GAP") and any(abs(V[i] - v[i]) > max(.1, np.hypot(E[i], e[i])) for i in (4, 5, 6)): bad.append("a share moves with the net")
    else: bad.append("no finer net given")
    print("WORD:", w if not bad else "UNCONVERGED (would be: %s): %s" % (w, "; ".join(bad)))
