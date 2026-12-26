"""python sanalyse.py OUT.json THEORY_PREFIX S WINDOW_GLOB [WINDOW_GLOB ...]   the readings and words of plan.md, sections 4 and 5. THEORY_PREFIX + clock + .npz from predict.py, clocks 0.7, 1.0, 1.4.
c   = area under the first-order part of the tensor answer / area under the unsheared answer, same nudges, same lags, up to the lag where the theory's unsheared curve (clock 1) is at 5%.
chi = (c fluid - c size) / (c 1c - c size): 0 = shear acts through linear motion alone, 1 = the change of forgetting is form 1c's. Both theories are read at the clock whose unsheared area equals the fluid's."""
import glob, json, re, sys
import numpy as np
NAME = ["trio L", "trio M", "trio E", "trio S", "single 2.5-5", "single 5-8", "single 8-12.7", "single 16-"]; COL = (1, 2, 3, 5); NB, CLOCKS = 4000, (0.7, 1.0, 1.4); WORDS = {"trio M", "trio E", "single 2.5-5", "single 5-8", "single 8-12.7"}


def load(files, S):
    """{reading: (chain, odd [window, lag, (direction, tensor)], base [window, lag], even [window, lag] or None)}"""
    out = {}
    for f in files:
        z = np.load(f); cl = [str(c) for c in z["cl"]]; s = int(re.findall(r"w_(\d+)_", f)[0]); q = ("p", "m") + (("0",) if "F0" in z.files else ())
        cur = {"trio " + c: [z["F" + x][:, [i for i, v in enumerate(cl) if v == c]].mean(1) for x in q] for c in set(cl)}
        if z["Gp"].size: cur.update({NAME[4 + i]: [z["G" + x][:, :3, k] for x in q] for i, k in enumerate(COL)})
        for nm, v in cur.items(): out.setdefault(nm, []).append((s, (v[0] - v[1])[:, 1:] / 2 / S, v[2][:, 0] if len(v) > 2 else (v[0] + v[1])[:, 0] / 2, (v[0] + v[1] - 2 * v[2])[:, 0] / 2 / S**2 if len(v) > 2 else None))
    return out


def weights(t, base):
    n = next((i + 1 for i, v in enumerate(base) if v <= 0.05), len(t)); w = np.zeros(len(t)); w[:n] = t[1] - t[0]; w[0] /= 2; w[n - 1] /= 2; return w


def groups(s, size=3): return [i[a:a + size] for c in np.unique(s) for i in [np.nonzero(s == c)[0]] for a in range(0, len(i), size)]


class Clock:
    """theory's c at the clock that gives the fluid's unsheared area; quadratic in ln clock through three clocks"""
    def __init__(self, th, j, w):
        self.x = np.log(CLOCKS); ar = [np.log((h["size_base"][j] * w).sum()) for h in th]; self.f = np.polyfit(ar, self.x, 2); self.c = {}
        for way in ("1cX", "size", "label"):
            for v, k in ((0, "direction"), (1, "tensor")): self.c[way, k] = np.polyfit(self.x, [(h[way + "_odd"][j, :, v] * w).sum() / (h[way + "_base"][j] * w).sum() for h in th], 2)

    def ln(self, area): return np.polyval(self.f, np.log(area))
    def __call__(self, way, k, x): return np.polyval(self.c[way, k], x)


def say(lo, hi, lab, on):
    """two words: does shear change the forgetting? is the change form 1c's?"""
    a = "yes, 1c's way" if lo > max(0, lab) else "yes, the other way" if hi < min(0, lab) else "not seen"; b = "about right" if lo >= 0.5 and hi <= 1.5 else "wrong" if hi < 0.5 or lo > 1.5 else "undecided"
    return (a, b) if on else ("clock not matched", "no word")


def main():
    out, S = sys.argv[1], float(sys.argv[3]); th = [np.load("%s%.1f.npz" % (sys.argv[2], c)) for c in CLOCKS]; t = th[1]["t"]; d = load(sorted(f for p in sys.argv[4:] for f in glob.glob(p) if ".tmp." not in f), S); rng = np.random.default_rng(0); res = {}
    for j, nm in enumerate(NAME):
        if nm not in d or nm in ("trio S", "single 16-"): continue                     # not read (plan, section 4)
        s = np.array([x[0] for x in d[nm]]); w = weights(t, th[1]["size_base"][j]); B = np.array([x[2] @ w / 1 for x in d[nm]]); B0 = np.array([x[2][0] for x in d[nm]]); T, D = (np.array([x[1][:, v] @ w for x in d[nm]]) for v in (1, 0)); g = groups(s); q = [np.concatenate([g[i] for i in rng.integers(0, len(g), len(g))]) for _ in range(NB)]
        C = Clock(th, j, w); m = lambda x: np.array([x.mean()] + [x[i].mean() for i in q]); area = m(B) / m(B0); x = C.ln(area); on = bool(np.all(np.abs(np.percentile(x[1:], [2.5, 97.5])) <= np.log(1.45))); r = {"windows": len(s)}; print("%s, %d windows" % (nm, len(s)))
        for k, Z in (("tensor", T), ("direction", D)):
            c = m(Z) / m(B); a, b, l = C("1cX", k, x), C("size", k, x), C("label", k, x); chi = (c - b) / (a - b); lab = (l - b) / (a - b); ci = lambda v: np.percentile(v[1:], [2.5, 97.5]).tolist(); r[k] = {"c": c[0], "c_ci": ci(c), "1c": a[0], "size": b[0], "label": l[0], "chi": chi[0], "chi_ci": ci(chi), "chi_label": lab[0]}
            fixed = [(np.polyval(C.c[y, k], 0.0)) for y in ("1cX", "size")]; f = (c - fixed[1]) / (fixed[0] - fixed[1]); r[k]["chi_unmatched"], r[k]["chi_unmatched_ci"] = f[0], ci(f)
            print("  %-9s c %+.4f [%+.4f, %+.4f]; linear motion alone %+.4f, 1c %+.4f; chi %+.2f [%+.2f, %+.2f]; without matching %+.2f [%+.2f, %+.2f]" % (k, c[0], *ci(c), b[0], a[0], chi[0], *ci(chi), f[0], *ci(f)))
            if k == "tensor" and nm in WORDS: r["words"] = say(*ci(chi), lab[0], on); r["words_unmatched"] = say(*ci(f), (np.polyval(C.c["label", k], 0.0) - fixed[1]) / (fixed[0] - fixed[1]), True); print("  words: change of forgetting %s; form 1c's change %s%s" % (*r["words"], "" if r["words"] == r["words_unmatched"] else " (without matching: %s; %s)" % r["words_unmatched"]))
        if d[nm][0][3] is not None:
            E = np.array([x[3] @ w for x in d[nm]]); e = m(E) / m(B); lo, hi = np.percentile(e[1:], [2.5, 97.5]) * S * S * 100; r["mean"] = [e[0] * S * S * 100, lo, hi]; print("  mean length at this shear: %+.2f%% [%+.2f, %+.2f] %s" % (*r["mean"], "shorter" if hi < 0 else "longer" if lo > 0 else "no change seen"))
        res[nm] = r
    json.dump(res, open(out, "w"))


if __name__ == "__main__": main()
