"""python sanalyse.py DIR THEORY_DIR VARY.json OUT.json : words of plan.md (sections 5, 6 with the judge's C2 to C5, C7). DIR holds the sets A, B, C; THEORY_DIR holds <set>_<sub>_<clock>.npz of predict.py, sub 1 (coarse) and 2.
c   = area under the first-order tensor answer / area under the unsheared answer, same lags, up to the lag where the theory's unsheared curve (clock 1) is at 5%
chi = (c fluid - c size) / (c 1c - c size) at the clock whose unsheared area is the fluid's.  0: 1c with its partners kept round; 1: 1c; 'fresh': another way with round partners"""
import glob, json, os, re, sys
import numpy as np
NAME = ["trio L", "trio M", "trio E", "trio S", "single 2.5-5", "single 5-8", "single 8-12.7", "single 16-"]; COL = (1, 2, 3, 5); NB, CLOCKS, S, USED = 4000, (0.7, 1.0, 1.4), 0.5, (0, 1, 2, 4, 5, 6)
VOID = not os.environ.get("MADE_UP"); WORDS = {"A": NAME[4:7], "B": ["trio M", "trio E"], "C": NAME[4:7]}; BOX = {"A": (96, 0.0169), "B": (96, 0.0169), "C": (128, 0.0118)}


def load(files):
    """{reading: [(chain, odd [lag, (direction, tensor)], base [lag], even [lag] or None)]}, eps, all finite"""
    out, eps, fin = {}, [], True
    for f in files:
        z = np.load(f); cl = [str(c) for c in z["cl"]]; s = int(re.findall(r"w_(\d+)_", f)[0]); q = ("p", "m") + (("0",) if "F0" in z.files else ()); eps.append(float(z["eps"]) if "eps" in z.files else 1.0); fin &= all(np.isfinite(z[k]).all() for k in z.files if k != "cl")
        cur = {"trio " + c: [z["F" + x][:, [i for i, v in enumerate(cl) if v == c]].mean(1) for x in q] for c in set(cl)}
        if z["Gp"].size: cur.update({NAME[4 + i]: [z["G" + x][:, :3, k] for x in q] for i, k in enumerate(COL)})
        for nm, v in cur.items(): out.setdefault(nm, []).append((s, (v[0] - v[1])[:, 1:] / 2 / S, v[2][:, 0] if len(v) > 2 else (v[0] + v[1])[:, 0] / 2, (v[0] + v[1] - 2 * v[2])[:, 0] / 2 / S**2 if len(v) > 2 else None))
    return out, np.mean(eps), fin


def weights(t, base):
    n = next((i + 1 for i, v in enumerate(base) if v <= 0.05), len(t)); w = np.zeros(len(t)); w[:n] = t[1] - t[0]; w[0] /= 2; w[n - 1] /= 2; return w


def groups(s, size=3): return [i[a:a + size] for c in np.unique(s) for i in [np.nonzero(s == c)[0]] for a in range(0, len(i), size)]
def ci(v): return np.percentile(v[1:], [2.5, 97.5])


class Clock:
    """a theory reading at any clock: quadratic in ln clock through the three computed"""
    def __init__(self, th, j, w): self.x, self.th, self.j, self.w = np.log(CLOCKS), th, j, w; self.f = np.polyfit([np.log(h["size_base"][j] @ w) for h in th], self.x, 2)
    def ln(self, area): return np.polyval(self.f, np.log(area))
    def c(self, way, v, x): h, w = self.j, self.w; return np.polyval(np.polyfit(self.x, [(t[way + "_odd"][h, :, v] @ w) / (t[way + "_base"][h] @ w) for t in self.th], 2), x)
    def shaped(self, way, x, B):
        """the theory's ratio at every lag, weighted with the fluid's own unsheared curve B [draw, lag] (C4)"""
        n = self.w > 0; r = np.array([t[way + "_odd"][self.j, n, 1] / t[way + "_base"][self.j, n] for t in self.th]); p = np.polyfit(self.x, r, 2); R = p[0] * x[:, None]**2 + p[1] * x[:, None] + p[2]; return (R * B[:, n] * self.w[n]).sum(1) / (B[:, n] * self.w[n]).sum(1)


def say(lo, hi, lab, fresh=None):
    """does the answer lie on 1c's side of the round-partner ways? is the change form 1c's?"""
    a = "yes, 1c's way" if lo > max(0, lab) else ("yes, the other way" if fresh is not None and hi < fresh else "below 1c's way, cause open") if hi < min(0, lab) else "not seen"
    edge = min(abs(e - x) for e in (lo, hi) for x in (0.0, lab, 0.5, 1.5)); return [a, "about right" if lo >= 0.5 and hi <= 1.5 else "wrong" if hi < 0.5 or lo > 1.5 else "undecided"], edge < 0.05


def read(name, files, th, coarse, vary):
    d, eps, fin = load(files); t = th[1]["t"]; rng = np.random.default_rng(0); N, nu = BOX[name]; ke = N / 3 * (nu**3 / eps)**.25; sound = abs(eps - 1) <= 0.1 and fin and ke >= 1.4; out = {}
    print("\nSET %s: %d windows, dissipation / stirring %.2f, all finite %s, kmax eta %.2f: %s" % (name, len(files), eps, fin, ke, "sound" if sound else "NOT SOUND, no word"))
    for j in USED:
        nm = NAME[j]
        if nm not in d: continue
        if j < 3 and name == "A" and VOID: print("%s: void (plan, amendment 1)" % nm); continue
        s = np.array([x[0] for x in d[nm]]); w = weights(t, th[1]["size_base"][j]); K = np.array([x[2] for x in d[nm]]); T, D = (np.array([x[1][:, v] for x in d[nm]]) @ w for v in (1, 0)); g = groups(s); q = [np.arange(len(s))] + [np.concatenate([g[i] for i in rng.integers(0, len(g), len(g))]) for _ in range(NB)]
        m = lambda x: np.array([x[i].mean(0) for i in q]); Kb = m(K); B = Kb @ w; C, Co = Clock(th, j, w), Clock(coarse, j, w); x = C.ln(B / Kb[:, 0]); on = bool(np.abs(ci(x)).max() <= np.log(1.45)); r = {"windows": len(s), "clock": float(np.exp(x[0]))}; one = j >= 4; c = m(T) / B
        a, b, l = (C.c(k, 1, x) for k in ("1cX", "size", "label")); chi = (c - b) / (a - b); lab = float(((l - b) / (a - b))[0]); fr = float(((C.c("fresh", 1, x) - b) / (a - b))[0]) if one else None
        z = 0 * x; a0, b0, l0 = (C.c(k, 1, z) for k in ("1cX", "size", "label")); un = (c - b0) / (a0 - b0); a1, b1 = (C.shaped(k, x, Kb) for k in ("1cX", "size")); l1 = C.shaped("label", x, Kb); sh = (c - b1) / (a1 - b1)
        step = max(abs(Co.c(k, 1, x[:1])[0] - C.c(k, 1, x[:1])[0]) for k in ("1cX", "size")) / abs(a[0] - b[0]); wide = vary[nm]["largest"] + step; W = lambda v: (ci(v)[0] - wide, ci(v)[1] + wide)
        r.update(c=c[0], c_ci=ci(c).tolist(), c_1c=a[0], c_size=b[0], chi=chi[0], chi_ci=W(chi), chi_raw_ci=ci(chi).tolist(), label=lab, fresh=fr, widened=wide, theory_step=step, chi_unmatched=un[0], chi_shape=sh[0], start_ratio=float(Kb[0, 0] / th[1]["size_start"][j]))
        print("%s\n  tensor    c %+.4f [%+.4f, %+.4f]; partners round %+.4f, 1c %+.4f; clock %.2f%s; start, fluid / theory %.2f\n  chi %+.2f [%+.2f, %+.2f], widened by %.2f (theory's step %.2f) to [%+.2f, %+.2f]; label %+.2f%s; without matching %+.2f; own shape %+.2f" % (nm, c[0], *ci(c), b[0], a[0], np.exp(x[0]), "" if on else " NOT MATCHED", r["start_ratio"], chi[0], *ci(chi), wide, step, *W(chi), lab, ", fresh %+.2f" % fr if one else "", un[0], sh[0]))
        cd = m(D) / B; p = [C.c(k, 0, x)[0] for k in ("1cX", "size")]; doubt = one and all(abs(cd[0] / v - 1) > 0.25 for v in p); r["direction"] = [cd[0], *ci(cd), *p]; print("  direction c %+.4f [%+.4f, %+.4f]; 1c %+.4f, partners round %+.4f%s" % (*r["direction"], "  MEASUREMENT IN DOUBT" if doubt else ""))
        if nm in WORDS[name]:
            fu = float(((C.c("fresh", 1, z) - b0) / (a0 - b0))[0]) if one else None; fs = float(((C.shaped("fresh", x[:1], Kb[:1]) - b1[:1]) / (a1[:1] - b1[:1]))[0]) if one else None
            wd, weak = say(*W(chi), lab, fr); u, _ = say(*W(un), float(((l0 - b0) / (a0 - b0))[0]), fu); h, _ = say(*W(sh), float(((l1 - b1) / (a1 - b1))[0]), fs)
            mark = [k for k, v in (("hangs on the clock", u != wd), ("hangs on the shape", h != wd), ("paired check not resolved", not vary[nm]["resolved"]), ("measurement in doubt", doubt)) if v]
            if not (sound and on and vary[nm]["passed"]): wd = ["no word", "no word"]
            r.update(words=wd, marks=mark, weak=weak, row=not mark and wd[0] != "no word"); print("  WORDS: change of the answer: %s; form 1c's: %s%s%s" % (*wd, " | " + ", ".join(mark) if mark else "", " | weak" if weak else ""))
            if mark: print("     without matching: %s; %s. own shape: %s; %s" % (*u, *h))
        if d[nm][0][3] is not None and one: e = m(np.array([v[3] for v in d[nm]])) @ w / B * S * S * 100; lo, hi = ci(e); r["mean"] = [e[0], lo, hi]; print("  mean length at S = 0.5: %+.2f%% [%+.2f, %+.2f] %s" % (e[0], lo, hi, "shorter" if hi < 0 else "longer" if lo > 0 else "no change seen"))
        out[nm] = r
    return out


def joint(R):
    """section 6: one line"""
    f = lambda k, n: R.get(k, {}).get(n, {}); g = [f(k, n) for k in "AC" for n in NAME[4:7]]; m = [f("B", n) for n in ("trio M", "trio E")]; same = lambda L: L[0]["words"] if all(x.get("row") for x in L) and all(x["words"] == L[0]["words"] for x in L) else None; one, tri = same(g), same(m)
    print("\nJOINT  singles (three sizes, A and C): %s; trios (M and E): %s" % ("; ".join(one) if one else "no joint word", "; ".join(tri) if tri else "no joint word"))
    if one and tri and one == tri: return "singles and trios alike: %s; %s" % tuple(one)
    if one and tri and (one[1], tri[1]) == ("about right", "wrong"): return "singles right, both M and E wrong"
    if one and tri and (one[1], tri[1]) == ("wrong", "about right"): return "singles wrong, both M and E right"
    return "single swirls: %s; %s" % tuple(one) if one and "B" not in R else "line by line, no joint reading"


def main():
    D, H, vary = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3])); R = {}
    for k in "ABC":
        f = sorted((x for x in glob.glob("%s/%s/w_*.npz" % (D, k)) if ".tmp." not in x), key=lambda s: tuple(map(int, re.findall(r"w_(\d+)_(\d+)", s)[0])))
        if f: R[k] = read(k, f, *([np.load("%s/%s_%d_%.1f.npz" % (H, k, sub, c)) for c in CLOCKS] for sub in (2, 1)), vary)
    print("READING:", joint(R)); json.dump(R, open(sys.argv[4], "w"), default=float)


if __name__ == "__main__": main()
