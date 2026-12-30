"""CLOSED to Marit, Ermengild, Hallveig. Scores by plan.md, sections 4 to 6.
python score.py error DRAWS OUT.json         from the draws' files: e per quantity, checks H and G, hash of the values; prints no value
python score.py words OUT.json HASH CLOSURES.log [FORMS.log]     lines as closures.py prints them: who case dk dt hump E(0) E(.5) E(1)
python score.py test"""
import hashlib
import json
import os
import sys

import numpy as np

SEEDS = range(61001, 61007)
CASES = ("M", "LM", "MS", "LMS")
Q = {"M alone, t = 1": ("M", None, 2), "larger added, t = 1": ("LM", "M", 2), "smaller added, t = 1": ("MS", "M", 2),
     "both added, t = .5": ("LMS", "M", 1), "both added, t = 1": ("LMS", "M", 2)}
BESIDE = {"M alone, t = .5": ("M", None, 1), "larger added, t = .5": ("LM", "M", 1), "smaller added, t = .5": ("MS", "M", 1)}
STUDENT, LINE = 4.0, .01


def quant(E, q):
    c, d, i = q
    return E[c][i] / (E[d][i] if d else E[c][0])


def band(f, N, q, fine=1.):
    z = np.load(f)
    assert int(z["N"]) == N and abs(float(z["q"]) - q) < 1e-12 and float(z["fine"]) == fine, "not the grid or step this check reads"
    k = np.sqrt(np.arange(z["E"].shape[1])) * q
    w = np.where((k > 1.5 + 1e-9) & (k < 6 - 1e-9), 1., 0) + np.where((abs(k - 6) < 1e-9) | (abs(k - 1.5) < 1e-9), .5, 0)
    return z["E"] @ w


def digest(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True).encode()).hexdigest()


def error(W, out):
    p = lambda *a: os.path.join(W, "_".join(map(str, a)) + ".npz")
    D = {c: np.array([band(p(s, c), 256, 1 / 3) for s in SEEDS]) for c in CASES}
    H = {c: (band(p(61101, c, "lo"), 128, 2 / 3), band(p(61101, c, "fine"), 128, 2 / 3, 2.)) for c in CASES}
    G = {c: (band(p(61101, c, "fine"), 128, 2 / 3, 2.), band(p(61101, c, "hi"), 192, 2 / 3, 2.)) for c in CASES}
    e, val, bad = {}, {}, False
    for nm, q in {**Q, **BESIDE}.items():
        all_ = {c: D[c].sum(0) for c in CASES}
        r = quant(all_, q)
        lo = np.array([quant({c: all_[c] - D[c][i] for c in CASES}, q) for i in range(6)])
        J = (5 / 6 * ((lo - lo.mean()) ** 2).sum()) ** .5 / r
        h, g = (abs(quant({c: x[c][0] for c in CASES}, q) / quant({c: x[c][1] for c in CASES}, q) - 1) for x in (H, G))
        e[nm], val[nm] = (J * J + h * h + g * g) ** .5, round(float(r), 6)
        fail = nm in Q and max(h, g) > LINE
        bad |= fail
        print(f"{nm:24s} scatter {100 * J:.2f}%  step {100 * h:.2f}%  cut {100 * g:.2f}%  e {100 * e[nm]:.2f}%{'  CHECK FAILED' if fail else ''}")
    if bad:
        sys.exit("A CHECK FAILED: nothing written, no scoring")
    json.dump(dict(e={k: float(x) for k, x in e.items()}, values=val), open(out, "w"))
    print("hash of the values", digest(val))


def answers(lines):
    A = {}
    for x in lines:
        w, c, dk, dt, hump, *E = x.split()
        A.setdefault(w, {}).setdefault((str(float(dk)), str(float(dt)), hump), {})[c] = [float(y) for y in E]
    out = {}
    for w, r in A.items():
        base, coarse, step, nar = (r.get(s, {}) for s in (("0.05", "0.025", "broad"), ("0.1", "0.025", "broad"), ("0.1", "0.0125", "broad"), ("0.05", "0.025", "narrow")))
        out[w] = {}
        for nm, q in {**Q, **BESIDE}.items():
            try:
                b, c, s = (quant(z, q) for z in (base, coarse, step))
                k = quant({**base, **nar}, q)
                if "L" in q[0]:
                    nar[q[0]]
                n = (abs(b - c) + abs(c - s) + abs(b - k)) / b
                out[w][nm] = (b, n) if np.isfinite([b, n]).all() else None
            except KeyError:
                out[w][nm] = None
    return out


def words(val, e, A):
    res, usable = {}, {}
    for nm in Q:
        p, f = A["pairs"][nm], A["form"][nm]
        usable[nm] = abs(p[0] - f[0]) / 2 / val[nm]                       # half the gap: pairs and 2.2 can't both be nearer than this
    for w, a in A.items():
        res[w] = {}
        for nm in Q:
            if a[nm] is None:
                res[w][nm] = ("CANNOT RUN", None, None)
                continue
            d, L = a[nm][0] / val[nm] - 1, STUDENT * e[nm] + a[nm][1]
            T = usable[nm]
            res[w][nm] = ("NO WORD" if L > T else "FAILS" if abs(d) > T else "MISSES" if abs(d) > L else "NONE SEEN", d, L)
        v = [x[0] for x in res[w].values()]
        res[w]["all"] = "FAILED" if "FAILS" in v else "NOT DECIDED" if any(x in ("NO WORD", "CANNOT RUN") for x in v) else "NOT FAILED, MISSES SEEN" if "MISSES" in v else "NOT FAILED, NO MISS SEEN"
    return res, usable


def show(val, e, A):
    r, T = words(val, e, A)
    for nm in Q:
        print(f"{nm}: draws {val[nm]:.4f} (e {100 * e[nm]:.2f}%), line T {100 * T[nm]:.1f}%" + "".join(f" | {w} {100 * x[nm][1]:+.1f}% (L {100 * x[nm][2]:.1f}) {x[nm][0]}" if x[nm][1] is not None else f" | {w} {x[nm][0]}" for w, x in r.items()))
    for w, x in r.items():
        print("WORD:", w, x["all"])
    for nm in BESIDE:
        print("beside, no word:", nm, f"draws {val[nm]:.4f}", *(f"{w} {100 * (a[nm][0] / val[nm] - 1):+.1f}%" for w, a in A.items() if a[nm]))
    for g, h in (("no partner matters", dict.fromkeys(Q, 1.)), ("both = larger x smaller, from the draws themselves", {"both added, t = 1": val["larger added, t = 1"] * val["smaller added, t = 1"], "both added, t = .5": val["larger added, t = .5"] * val["smaller added, t = .5"]})):
        print("beside, no closure at all,", g + ":", *(f"{nm} {100 * (x / val[nm] - 1):+.1f}%{'' if abs(x / val[nm] - 1) > T[nm] else ' INSIDE T: this quantity says little'}" for nm, x in h.items() if nm != "M alone, t = 1"))
    return r


def test():
    rng = np.random.default_rng(1)
    nms = list(Q) + list(BESIDE)
    val, e = dict.fromkeys(nms, 1.), dict.fromkeys(nms, .005)
    A = {"pairs": dict.fromkeys(nms, (1.08, .002)), "form": dict.fromkeys(nms, (.96, .002))}
    for x, want in ((1.01, "NOT FAILED, NO MISS SEEN"), (1.04, "NOT FAILED, MISSES SEEN"), (1.061, "FAILED"), (.93, "FAILED")):
        got = words(val, e, {**A, "new": dict.fromkeys(nms, (x, .002))})[0]["new"]["all"]
        print("ok " if got == want else "BAD", x, got)
    print("ok " if words(val, e, {**A, "new": dict.fromkeys(nms, (1., .05))})[0]["new"]["all"] == "NOT DECIDED" else "BAD", "unconverged")
    print("ok " if words(val, e, {**A, "new": dict.fromkeys(nms, None)})[0]["new"]["all"] == "NOT DECIDED" else "BAD", "cannot run")
    both = 0
    for _ in range(100000):                                              # the two old closures can never both stay unfailed where the noise allows a word
        p, f, v = rng.uniform(.7, 1.3, 3)
        T = abs(p - f) / 2 / v
        both += abs(p / v - 1) < T and abs(f / v - 1) < T
    print("ok " if both == 0 else "BAD", "both old ones inside T:", both, "of 100000")


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "test":
        test()
    elif a[1] == "error":
        error(a[2], a[3])
    else:
        o = json.load(open(a[2]))
        assert digest(o["values"]) == a[3], "the values aren't those of the pushed hash"
        show(o["values"], o["e"], answers([x for f in a[4:] for x in open(f) if len(x.split()) == 8 and x.split()[1] in CASES]))
