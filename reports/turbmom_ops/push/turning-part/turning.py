"""python turning.py SETS_DIR RIVALS.json WIDEN.json OUT.json : the one reading of plan.md. SETS_DIR holds setA.npz and setC.npz. It opens the fourth column, so it refuses to run on the true sets unless GO names the judge's file.
c     = area over ages 0 to 0.48 of the first-order turning part, [(y - x) at +S minus (y - x) at -S] / 2S, over the area of the unsheared trace. The known part of every nudge's own unevenness is taken out (nudge.py).
start = the same at lag 1 only (LG = 1), over the trace at birth, against v sigma t^3 / 18.
Groups of three successive windows of a chain, 4000 resamples, percentiles 2.5 and 97.5, then moved outward by the paired checks' largest mean change: as in the judged reading."""
import json, os, re, sys
import numpy as np
from nudge import *
from sbox import SBox
S, NB, LG = 0.5, 4000, 1; NAMES = ("2.5-5", "5-8", "8-12.7"); BOX = {"A": (96, .0169), "C": (128, .0118)}; T = np.linspace(0, .48, 11); W = np.full(11, .048); W[[0, -1]] /= 2


def groups(s, size=3): return [i[a:a + size] for c in np.unique(s) for i in [np.nonzero(s == c)[0]] for a in range(0, len(i), size)]


def known_part(s, name, spec):
    """per window: exact linear motion's turning of that nudge, minus its mean for a round nudge; viscous trace. From names and spectra only, so it can be made before the reading (nudges_<set>.npz)."""
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nudges_%s.npz" % s)
    if os.path.exists(f):
        z = np.load(f)
        if np.array_equal(z["name"], name) and np.allclose(z["spec0"], spec[:, 1:40], rtol=1e-6): return z["L"].astype(float), z["V"].astype(float)
    N, nu = BOX[s]; b = SBox(N, nu); geo = pick(b); L, V = [], []
    for i, n in enumerate(name): _, seed, w = n.split("_"); l, v = linear(remake(b, int(seed), int(w), spec[i]), geo, PLANES[int(w) % 3], S, nu, T); L.append(l[:, 3]); V.append(v)
    L, V = np.array(L), np.array(V); m = spec.mean(0); o, e = expected(np.pad(m, (0, int(b.k20.max()) + 2 - len(m))), b, geo, S, nu, T); L = L - o[:, 3] / e[0] * V[:, 0].mean(0); np.savez_compressed(f, name=name, spec0=spec[:, 1:40], L=L, V=V); return L, V


def reduce(s, name, odd, base, spec):
    """turning [window, lag, band] with every nudge's own unevenness taken out; mean unchanged"""
    L, V = known_part(s, name, spec); K = base.mean(0); v = V.mean(0) / V[:, 0].mean(0); return odd - K / K[0] / v * L, np.abs(base[:, 0] / V[:, 0] - 1).max(), v


def word(lo, hi, zero, m):
    """zero: the lowest value of the ways without a turning (cubic rest of S = 0.5); m: half the smallest value a rival with a turning gives"""
    a = lo > -m and hi < m; return ("positive" if lo > 0 else "negative" if hi < zero else "") + (", " if a and (lo > 0 or hi < zero) else "") + ("small" if a else "") or "undecided"


def read(s, name, odd, base, spec, riv, wide, say=print):
    ch = np.array([int(n.split("_")[1]) for n in name]); red, miss, v = reduce(s, name, odd, base, spec); g = groups(ch); r = np.random.default_rng(0); q = [np.arange(len(ch))] + [np.concatenate([g[i] for i in r.integers(0, len(g), len(g))]) for _ in range(NB)]; out = {}
    say("\nSET %s: %d windows in %d groups; nudges remade, trace at birth within %.1e (limit 1e-3): %s" % (s, len(ch), len(g), miss, "ok" if miss < 1e-3 else "WRONG NUDGES, no word"))
    for j, n in enumerate(NAMES):
        R = riv[s][n]; val = {k: x[0] for k, x in R["values"].items()}; zero = min(val[k] for k in ("1c", "size", "label")); m = min(abs(val["fresh"]), val["ii bounded"]) / 2; mean = lambda X: np.array([X[i].mean(0) for i in q]); K = mean(base[:, :, j]); ci = lambda x: np.percentile(x[1:], [2.5, 97.5])
        A = K @ W; c, raw = mean(red[:, :, j]) @ W / A, mean(odd[:, :, j]) @ W / A; lo, hi = ci(c) + np.array([-1, 1]) * wide[n]; rl, rh = ci(raw) + np.array([-1, 1]) * wide[n]
        kn = v[:, j] * R["sigma"] / R["clock"]**2 * T**3 / 18; a = mean(red[:, 1:LG + 1, j]).sum(1) / K[:, 0]; e = a[1:].std(); k0 = kn[1:LG + 1].sum(); off = abs(a[0] - k0); st = "MISSED, measurement in doubt" if off > 3 * e + .5 * k0 else "met" if a[0] > 3 * e else "not contradicted, not resolved"
        wd, wr = word(lo, hi, zero, m), word(rl, rh, zero, m); ok = miss < 1e-3; e_in = (mean(odd[:, 1:LG + 1, j]).sum(1) / K[:, 0])[1:].std(); ok &= bool(e < e_in)
        out[n] = dict(c=c[0], ci=[lo, hi], raw=raw[0], raw_ci=[rl, rh], word=wd if ok else "no word", word_raw=wr, start=a[0], start_known=k0, start_error=e, start_error_left_in=e_in, start_word=st, rivals=val, curve=(mean(red[:, :, j])[0] / K[0, 0]).tolist(), curve_error=(mean(red[:, :, j])[1:] / K[1:, :1]).std(0).tolist())
        say("%-7s c %+.4f [%+.4f, %+.4f] -> %s   | nudge's part left in: %+.4f [%+.4f, %+.4f] %s%s\n        rivals: %s\n        start (lag %d): %.2e +- %.1e (nudge's part left in +- %.1e: %s), known %.2e: %s\n        curve, 1e-4: %s\n        error, 1e-4: %s" % (n, c[0], lo, hi, out[n]["word"], raw[0], rl, rh, wr, " (HANGS ON IT)" if {sign(wd), sign(wr)} == {"positive", "negative"} else "", ", ".join("%s %+.4f" % x for x in val.items()), LG, a[0], e, e_in, "smaller, ok" if e < e_in else "WRONG SIGN OR WRONG NUDGES, no word", k0, st, " ".join("%6.1f" % (1e4 * x) for x in out[n]["curve"]), " ".join("%6.1f" % (1e4 * x) for x in out[n]["curve_error"])))
    return out


sign = lambda w: w.split(",")[0] if w.split(",")[0] in ("positive", "negative") else ""


def main_line(R):
    """C1: sign and size judged apart, all six alike. C2: no main word if one of the six has none. C3: marks of the start"""
    c = [R[s][n] for s in "AC" for n in NAMES]; w = [x["word"] for x in c]
    if "no word" in w: return "no main word"
    g = {sign(x) for x in w}; g = g.pop() if len(g) == 1 else ""; small = all(x.endswith("small") for x in w); m = ", ".join([g] * bool(g) + ["small"] * small) or "undecided"; k, u = (sum(x["start_word"][:3] == q for x in c) for q in ("MIS", "not"))
    if k: return m + " | START MISSED in %d of 6: measurement in doubt, no row of section 5" % k
    return m + (" | start not resolved in %d of 6%s" % (u, "" if m == "undecided" or g == "positive" else ", no row of section 5") if u else "")


def gate_ok(f):
    """the judge's report on this plan, by its first line and its verdict line"""
    if not os.path.isfile(f): return False
    x = open(f).read().splitlines(); return x[0] == "JUDGE REPORT  mode=GATE  item=`push/turning-part/plan.md`  commit=04f4aade  (Irmgard)" and sum(q.startswith("**VERDICT: GO WITH CONDITIONS (frozen with limits).**") for q in x) == 1


def load(f):
    z = np.load(f); p, m = z["Gp"][:, :, :, 1:4], z["Gm"][:, :, :, 1:4]; assert np.isfinite(p).all() and np.isfinite(m).all()
    return z["name"], (p[:, :, 3].astype(float) - m[:, :, 3]) / (2 * S), (z["G0"][:, :, 0, 1:4].astype(float) if "G0" in z.files else (p[:, :, 0].astype(float) + m[:, :, 0]) / 2), z["spec"].astype(float)


if __name__ == "__main__":
    d = sys.argv[1]
    if os.path.realpath(d) == os.path.realpath(M_ := os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "memory-sheared")):
        if not gate_ok(os.environ.get("GO", "")): sys.exit("closed: needs GO=<the judge's gate file> and the coordinator's word")
    if os.path.exists(sys.argv[4]): sys.exit("the output exists: the reading is made once")
    print("commit", os.popen("git rev-parse HEAD").read().strip(), "| changed files here:", os.popen("git status --porcelain -- .").read().split() or "none")
    riv, wide = json.load(open(sys.argv[2])), json.load(open(sys.argv[3])); R = {s: read(s, *load("%s/set%s.npz" % (d, s)), riv, wide) for s in "AC"}
    print("\nMAIN LINE (three sizes, both sets): %s" % main_line(R)); json.dump(R, open(sys.argv[4], "w"), default=float)
