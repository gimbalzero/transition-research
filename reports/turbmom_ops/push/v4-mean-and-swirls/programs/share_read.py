"""Applies share_lines.md. python share_read.py DIR ; python share_read.py --pilot DIR F1 F2 ... prints bars only"""
import sys, os, numpy as np
Q = ("flow rate", "rolls", "streaks", "waves"); T_END = 400
RUNS = {"A": [("true", "true", 1), ("all8", "all", 8), ("share8", "share", 8), ("own8", "own", 8), ("all16", "all", 16), ("share16", "share", 16), ("own16", "own", 16)],
        "B": [("true", "true", 1), ("all8", "all", 8), ("share8", "share", 8), ("border8", "share1", 8)], "C": [("true", "true", 1), ("all8", "all", 8), ("share8", "share", 8)]}
def get(d, name, t0, L):                                                                # block means, or "NOT RUN", or "DIES"
    f = os.path.join(d, name + ".npz")
    if not os.path.exists(f): return "NOT RUN"
    z = np.load(f)["ser"]; t = .5*np.arange(1, len(z)+1); m = t > t0
    if (z[t > 150, 0] < .1).any() or z[-1, 0] < 1e-5: return "DIES"
    if t[-1] < T_END - .01 or not np.isfinite(z).all(): return "NOT RUN"
    x = np.c_[z[m, 3], z[m, 2], z[m, 1] - z[m, 2], z[m, 0] - z[m, 1]]; return [b.mean(0) for b in np.array_split(x, max(2, len(x)//(2*L)))]
def arm(d, names, t0, L):
    b = [get(d, n, t0, L) for n in names]
    if "NOT RUN" in b: return "NOT RUN"
    if "DIES" in b: return "DIES" if b.count("DIES") == len(b) else "DIES IN ONE START"
    x = np.concatenate(b); n = len(x); m = np.log(x.mean(0)); j = np.array([np.log(np.delete(x, i, 0).mean(0)) for i in range(n)]); v = (n-1)/n*((j - j.mean(0))**2).sum(0)
    r = np.log([np.mean(y, 0) for y in b]); return m, (np.maximum(v, r.var(0, ddof=1)/len(b)) if len(b) > 1 else v)
def nearer(a, s, t, c=1.):                                                              # |a - t| - c |s - t| in ln flow rate; the flow's own scatter counted once
    x, y = a[0][0] - t[0][0], s[0][0] - t[0][0]; sa, ss = np.sign(x), np.sign(y); return abs(x) - c*abs(y), 2*np.sqrt(a[1][0] + c*c*s[1][0] + (sa - c*ss)**2*t[1][0])
def close(a, t): return abs(a[0][0] - t[0][0]) + 2*np.sqrt(a[1][0] + t[1][0]) < .05
def compare(a, s, t):                                                                   # is s nearer to the flow than a?
    for x in (t, a, s):
        if isinstance(x, str): return ("THE FLOW " if x is t else "ARM ") + x
    if close(a, t) and close(s, t): return "BOTH CLOSE"
    h, eh = nearer(a, s, t, 2.); g, e = nearer(a, s, t); return "NEARER BY HALF" if h > eh else "NEARER" if g > e else "FARTHER" if g < -e else "SAME"
def main(d, t0, L, say=True):
    p = print if say else (lambda *x: None); R = {(n, k): arm(d, ["%s_%s_M%d_s%d" % (n, a, M, s) for s in (1, 2)], t0, L) for n, l in RUNS.items() for k, a, M in l}; W = {}
    for n, l in RUNS.items():
        T = R[n, "true"]; p("net %s: ln(arm / flow on the same net), bars two standard errors\n  %-9s" % (n, "") + "".join("%-18s" % q for q in Q))
        for k, *_ in l[1:]: x = R[n, k]; p("  %-9s" % k + (x if isinstance(x, str) else "the flow: " + T if isinstance(T, str) else "  ".join("%+.3f +- %.3f " % z for z in zip(x[0] - T[0], 2*np.sqrt(x[1] + T[1])))))
    for n, M in (("A", 16), ("A", 8), ("B", 8), ("C", 8)):
        W[n, M] = compare(R[n, "all%d" % M], R[n, "share%d" % M], R[n, "true"]); p("  share against all, net %s, M %d: %s" % (n, M, W[n, M]))
        if n == "A": W["own", M] = compare(R[n, "own%d" % M], R[n, "share%d" % M], R[n, "true"]); p("  share against own, net %s, M %d: %s" % (n, M, W["own", M]))
    st = {}
    for k in ("share", "own"):                                                          # rolls for endlessly many copies, straight line in 1/M through 8 and 16
        a, b, T = R["A", k+"8"], R["A", k+"16"], R["A", "true"]
        if any(isinstance(x, str) for x in (a, b, T)): st[k] = "NOT READ"; continue
        x, y, t = np.exp(a[0][1]), np.exp(b[0][1]), np.exp(T[0][1]); v = (2*y - x)/t; e = 2*np.sqrt((2*y/t)**2*b[1][1] + (x/t)**2*a[1][1] + v**2*T[1][1]); st[k] = "HOLD" if v - e > .5 else "STARVED" if v + e < .5 else "NO DECISION"
        p("  rolls / flow, many copies, %s: %.2f +- %.2f: %s" % (k, v, e, st[k]))
    rolls = {"NOT READ": "NOT READ", "HOLD": "HOLD", "NO DECISION": "NO DECISION"}.get(st["share"]) or ("STARVED BY SHARING" if st["own"] == "HOLD" else "LOST, NOT SHOWN TO BE BY SHARING")
    X = [R["B", k] for k in ("all8", "share8", "border8", "true")] + [R["A", "share8"], R["A", "true"]]; dial = "NOT READ"
    if not any(isinstance(x, str) for x in X) and W["B", 8].startswith("NEARER"):       # a dial has a meaning only beside a gain
        g, ge = nearer(X[0], X[1], X[3]); mv = []
        for nm, z, v in (("border", X[2][0][0] - X[1][0][0], X[2][1][0] + X[1][1][0]), ("box length", X[4][0][0] - X[5][0][0] - X[1][0][0] + X[3][0][0], sum(x[1][0] for x in (X[4], X[5], X[1], X[3])))):
            q = abs(z) - g; e = np.hypot(2*np.sqrt(v), ge); mv.append("MOVES" if q > e else "STANDS" if q < -e else "NO DECISION"); p("  dial %s: moves ln flow rate by %.3f against a gain of %.3f, bar on the difference %.3f: %s" % (nm, abs(z), g, e, mv[-1]))
        dial = "MOVES" if "MOVES" in mv else "STANDS" if mv == ["STANDS"]*2 else "NO DECISION"
    return W, rolls, dial
def do(w, rolls, dial, bad):                                                            # the table "what we do", first line that fits
    if "NOT RUN" in w: return "REPORT ONLY: not run"
    if w.startswith("THE FLOW"): return "REPORT ONLY: the flow itself dies on this net"
    if bad: return "REPORT ONLY: unconverged"
    if rolls == "STARVED BY SHARING": return "STOP: rolls below half the flow's for many copies, and sharing does it"
    if "DIES" in w: return "STOP ON THESE NETS: an arm dies"
    if w in ("SAME", "FARTHER"): return "STOP ON THESE NETS: no nearer to the flow"
    if w == "BOTH CLOSE": return "REPORT ONLY: this flow can't tell"
    if dial == "MOVES": return "STOP: border or box matters as much as the gain"
    return "GO ON to a new plan" if (w, dial, rolls) == ("NEARER BY HALF", "STANDS", "HOLD") else "REPORT ONLY: nearer, but not by half or with a word open"
def halfstep(d):                                                                        # what moves, and what isn't there; a dead arm is no matter of the step unless only one step kills it
    out, gone = [], []
    for a in ("true_M1", "all_M8", "share_M8"):
        x, y = arm(d, ["A_%s_s1" % a], 150, 50), arm(d, ["A_%s_s1_h0.005" % a], 150, 50)
        if "NOT RUN" in (x if isinstance(x, str) else "", y if isinstance(y, str) else ""): gone.append("half step of " + a)
        elif isinstance(x, str) and isinstance(y, str): pass
        elif isinstance(x, str) or isinstance(y, str): out.append("half step changes whether %s lives" % a)
        elif not abs(x[0][0] - y[0][0]) <= max(.01, 2*np.sqrt(x[1][0] + y[1][0])): out.append("half step moves " + a)
    return out, gone
def everything(d, say=True):
    W, rolls, dial = main(d, 150, 50, say); w = W["A", 16]; bad, gone = halfstep(d)
    for k, k2, v in ((("A", 8), ("A", 16), "M 8 and M 16 differ"), (("C", 8), ("A", 8), "24 motions differ from 16")):
        if "NOT RUN" in W[k]: gone.append("net %s, M %d" % k)
        elif "NOT RUN" not in W[k2] and W[k] != W[k2]: bad.append(v)
    for t0, L in ((150, 25), (250, 50)):
        if main(d, t0, L, False)[0]["A", 16] != w: bad.append("the word turns with the reading (from %d, blocks %d)" % (t0, L))
    act = do(w, rolls, dial, bad) if "NOT RUN" in w or not gone else "REPORT ONLY: checks not run: " + ", ".join(gone)
    return w, W["own", 16], rolls, dial, bad, act
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--pilot":
        for f in a[2:]:
            z = np.load(os.path.join(a[1], f + ".npz"))["ser"]; z = z[len(z)//2:]; y = np.c_[z[:, 3], z[:, 2], z[:, 1] - z[:, 2], z[:, 0] - z[:, 1]]
            for L in (15, 25, 50): b = np.log([q.mean(0) for q in np.array_split(y, max(2, len(y)//(2*L)))]); print("%-16s blocks of %d: bars for 900 units, two standard errors: " % (f, L) + ", ".join("%s %.3f" % (q, s) for q, s in zip(Q, 2*b.std(0, ddof=1)/np.sqrt(900/L))))
        sys.exit()
    w, own, rolls, dial, bad, act = everything(a[0]); print("SHARE AGAINST ALL: %s%s\nSHARE AGAINST OWN: %s\nROLLS: %s\nDIALS: %s\nDO: %s" % (w, "" if not bad else "  UNCONVERGED: " + "; ".join(bad), own, rolls, dial, act))
