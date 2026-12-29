"""Applies share_lines.md. python share_read.py DIR [--from 150] [--block 50] ; python share_read.py --pilot DIR F1 F2 ... prints bars only"""
import sys, os, numpy as np
Q = ("flow rate", "rolls", "streaks", "waves")
def get(d, name, t0, L):
    z = np.load(os.path.join(d, name + ".npz"))["ser"]; t = .5*np.arange(1, len(z)+1); m = t > t0
    if t[-1] < 599 or z[m, 0].min() < .1: return None                                  # died, or not finished
    x = np.c_[z[m, 3], z[m, 2], z[m, 1] - z[m, 2], z[m, 0] - z[m, 1]]; n = max(2, len(x)//(2*L)); return [b.mean(0) for b in np.array_split(x, n)]
def arm(d, names, t0, L):
    b = [get(d, n, t0, L) for n in names]
    if any(x is None for x in b): return None
    x = np.concatenate(b); n = len(x); m = np.log(x.mean(0)); j = np.array([np.log(np.delete(x, i, 0).mean(0)) for i in range(n)]); v = (n-1)/n*((j - j.mean(0))**2).sum(0)
    r = np.log([np.mean(y, 0) for y in b])                                              # start-to-start (and sign draw) spread as well
    if len(b) > 1: v = np.maximum(v, r.var(0, ddof=1)/len(b))
    return m, v
def diff(a, b): return (a[0] - b[0], 2*np.sqrt(a[1] + b[1]))
def gain(eA, eS):                                                                       # |miss of all| - 2 |miss of share| on the flow rate
    d = abs(eA[0][0]) - 2*abs(eS[0][0]); e = np.hypot(eA[1][0], 2*eS[1][0])
    if abs(eA[0][0]) + eA[1][0] < .05: return "NOTHING TO GAIN", d, e
    return ("GAIN" if d > e else "NO GAIN" if d < -e else "NO DECISION"), d, e
def main(d, t0, L, say=True):
    p = print if say else (lambda *x: None); R = {}
    for net, runs in (("A", [("true", "true", 1), ("all8", "all", 8), ("share8", "share", 8), ("own8", "own", 8), ("all16", "all", 16), ("share16", "share", 16), ("own16", "own", 16)]),
                      ("B", [("true", "true", 1), ("all8", "all", 8), ("share8", "share", 8), ("border8", "share1", 8)]), ("C", [("true", "true", 1), ("all8", "all", 8), ("share8", "share", 8)])):
        for key, a, M in runs: R[net, key] = arm(d, ["%s_%s_M%d_s%d" % (net, a, M, s) for s in (1, 2)], t0, L)
        if R[net, "true"] is None: p("net", net, ": the flow itself dies: NOT RUN"); continue
        p("net %s: ln(arm / flow on the same net), bars two standard errors\n  %-9s" % (net, "") + "".join("%-18s" % q for q in Q))
        for key, *_ in runs[1:]:
            if R[net, key] is None: p("  %-9s dies" % key); continue
            m, e = diff(R[net, key], R[net, "true"]); p("  %-9s" % key + "  ".join("%+.3f +- %.3f " % x for x in zip(m, e)))
    E = lambda n, k: None if R[n, k] is None or R[n, "true"] is None else diff(R[n, k], R[n, "true"]); W = {}
    for n, M in (("A", 16), ("A", 8), ("B", 8), ("C", 8)):
        a, b = E(n, "all%d" % M), E(n, "share%d" % M); W[n, M] = ("NOT RUN" if R[n, "true"] is None else "SHARE DIES" if b is None else "ALL DIES" if a is None else gain(a, b)[0])
        p("  gain, net %s, M %d: %s" % (n, M, W[n, M]) + ("" if a is None or b is None else "  (d %.3f +- %.3f)" % gain(a, b)[1:]))
    st = {}
    for k in ("share", "own"):                                                          # rolls for endlessly many copies, straight line in 1/M through 8 and 16
        a, b, T = R["A", k+"8"], R["A", k+"16"], R["A", "true"]
        if a is None or b is None or T is None: st[k] = "DIES"; continue
        x, y, t = np.exp(a[0][1]), np.exp(b[0][1]), np.exp(T[0][1]); v = (2*y - x)/t; e = 2*np.sqrt((2*y/t)**2*b[1][1] + (x/t)**2*a[1][1] + v**2*T[1][1]); st[k] = "HOLD" if v - e > .5 else "STARVED" if v + e < .5 else "NO DECISION"
        p("  rolls / flow, many copies, %s: %.2f +- %.2f: %s" % (k, v, e, st[k]))
    rolls = {"DIES": "ROLLS: NOT READ", "HOLD": "ROLLS HOLD", "NO DECISION": "ROLLS: NO DECISION"}.get(st["share"]) or ("ROLLS STARVED BY SHARING" if st["own"] == "HOLD" else "ROLLS LOST, NOT SHOWN TO BE BY SHARING")
    dial = "NOT READ"
    if all(E("B", k) is not None for k in ("all8", "share8", "border8")) and E("A", "share8") is not None:
        g = abs(E("B", "all8")[0][0]) - abs(E("B", "share8")[0][0]); ge = np.hypot(E("B", "all8")[1][0], E("B", "share8")[1][0]); mv = []
        for nm, (x, e) in (("border", diff(R["B", "border8"], R["B", "share8"])), ("box length", (E("A", "share8")[0] - E("B", "share8")[0], np.hypot(E("A", "share8")[1], E("B", "share8")[1])))):
            z = abs(x[0]) - g; ze = np.hypot(e[0], ge); mv.append("MOVES" if z > ze else "STANDS" if z < -ze else "NO DECISION"); p("  dial %s: moves ln flow rate by %.3f +- %.3f against a gain of %.3f +- %.3f: %s" % (nm, abs(x[0]), e[0], g, ge, mv[-1]))
        dial = "MOVES" if "MOVES" in mv else "STANDS" if mv == ["STANDS"]*2 else "NO DECISION"
    return W, rolls, dial
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--pilot":
        x = {f: np.load(os.path.join(a[1], f + ".npz"))["ser"] for f in a[2:]}
        for f, z in x.items():
            z = z[len(z)//2:]; y = np.c_[z[:, 3], z[:, 2], z[:, 1] - z[:, 2], z[:, 0] - z[:, 1]]
            for L in (15, 25, 50): b = np.log([q.mean(0) for q in np.array_split(y, max(2, len(y)//(2*L)))]); print("%-16s blocks of %d: bars for 900 units, two standard errors: " % (f, L) + ", ".join("%s %.3f" % (q, s) for q, s in zip(Q, 2*b.std(0, ddof=1)/np.sqrt(900/L))))
        sys.exit()
    W, rolls, dial = main(a[0], 150, 50); bad = []
    if W["A", 8] != W["A", 16]: bad.append("M 8 and M 16 differ")
    if W["C", 8] != W["A", 8]: bad.append("the finer net differs")
    for t0, L in ((150, 25), (150, 100), (250, 50)):
        if (main(a[0], t0, L, False)[0]["A", 16]) != W["A", 16]: bad.append("the word turns with the reading (from %d, blocks %d)" % (t0, L))
    print("WORD: %s%s | %s | DIALS: %s" % (W["A", 16], "" if not bad else " -> UNCONVERGED: " + "; ".join(bad), rolls, dial))
