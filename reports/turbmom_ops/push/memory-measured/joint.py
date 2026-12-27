"""python joint.py OUT1.json OUT2.json OUT3.json (a missing set: '-') : the words of section 5 with conditions C1 to C3."""
import json, sys
import numpy as np
S = [json.load(open(p)) if p != "-" else None for p in sys.argv[1:4]]; END = np.log(4) - 1e-9
ci = lambda d: np.percentile(d, [2.5, 97.5])
RANK = {"fails": 1, "fails badly": 2}


def word(d):
    lo, hi = ci(d)
    for w, a, b in (("fails badly", 0.67, 1.5), ("fails", 0.87, 1.15)):
        if hi < np.log(a): return w, "too short"
        if lo > np.log(b): return w, "too long"
    return ("holds", "") if lo >= np.log(0.87) and hi <= np.log(1.15) else ("undecided", "")


def alike(r, x):
    e, o = np.array(r[key("E", r)]["draws"]), np.array(r[key(x, r)]["draws"]); d = e - o; lo, hi = ci(d)
    if all(max(abs(ci(q))) >= END for q in (e, o)): return ("undecided", ""), lo, hi
    if lo > 0.14 or hi < -0.14: return ("not alike", "E longer" if lo > 0 else "E shorter"), lo, hi
    return (("alike", "") if lo >= -0.14 and hi <= 0.14 else ("undecided", "")), lo, hi


key = lambda c, r: next(k for k in r if k.startswith("trio " + c))
short = lambda k: k.split(", waves")[0] + " " + ["2.5-5", "5-8", "8-12.7", "16-"][[" 2.5 ", " 5 ", " 8 ", " 16 "].index(" " + k.split("waves ")[1].split(" to")[0] + " ")] if "waves" in k else k


def joint(a, b):
    if a == b: return a
    if a[0] in RANK and b[0] in RANK and a[1] == b[1]: return ("fails", a[1])
    return ("no joint word", "")


for i, s in enumerate(S):
    if s: print("set %d: dissipation/stirring %.3f %s, kmax eta %.2f %s" % (i + 1, s["steady"], "ok" if abs(s["steady"] - 1) <= 0.1 else "NOT STEADY: no word", s["kmax_eta"], "ok" if s["kmax_eta"] >= 1.4 else "TOO LOW"))
R = [{short(k): v for k, v in s["rows"].items()} if s else None for s in S]; marked = [k for k in R[0] if k.startswith("trio") or k.startswith("answer 1") or k.startswith("answer 2") or k.startswith("answer 5") or k.startswith("answer 8") or k.startswith("two-time average ")]
good = R[2] is not None
if good:
    for k in marked:
        d = np.array(R[0][k]["draws"]) - np.array(R[2][k]["draws"])[np.random.default_rng(1).permutation(2000)]; lo, hi = ci(d); p = R[0][k]["lnf"] - R[2][k]["lnf"]; o = abs(p) < 0.10 or lo <= 0 <= hi; good &= o
        print("resolution, %-34s ln f set 1 - set 3 = %+.3f [%+.3f, %+.3f] %s" % (k, p, lo, hi, "ok" if o else "DIFFERS"))
print("set 1 against set 3:", "resolved" if good else ("resolution not checked: no word anywhere" if R[2] is None else "NOT RESOLVED: set 1 gives no word"))
for k in marked:
    w = [word(r[k]["draws"]) if r else None for r in R[:2]]; print("%-36s set 1 f %.2f: %s   %s   joint: %s" % (k, np.exp(R[0][k]["lnf"]), " ".join(w[0]), "set 2 f %.2f: %s" % (np.exp(R[1][k]["lnf"]), " ".join(w[1])) if w[1] else "set 2 missing", " ".join(joint(*w)) if w[1] and good else "none"))
for x in "LS":
    w = [alike(r, x) if r else None for r in R[:2]]; print("D_%s = ln f(E) - ln f(%s):" % (x, x), "; ".join("set %d [%+.3f, %+.3f] %s" % (i + 1, v[1], v[2], " ".join(v[0])) for i, v in enumerate(w) if v), "  joint:", " ".join(joint(w[0][0], w[1][0])) if w[1] and good else "none")
