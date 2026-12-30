"""CLOSED to Marit, Ermengild, Hallveig. Scores by plan.md, sections 4 to 6.
python score.py error DRAWS OUT.json         from the draws' files: e per quantity, checks H and G, hash of the values; prints no value
python score.py words OUT.json HASH SETTINGS.json [FORM.log ..]     lines: who case dk dt hump E(0) E(.5) E(1), made by closures.py (its "line"); SETTINGS: {name: as DEFAULT below}, every form that takes part
python score.py test"""
import hashlib
import json
import os
import sys

import numpy as np

SEEDS = range(61001, 61007)
CASES = ("M", "LM", "MS", "LMS")
JOINT = "JOINT"                                                           # LMS x M / (LM x MS): 1 if the two ends act apart
Q = {"larger added, t = 1": ("LM", 2), "smaller added, t = 1": ("MS", 2), "joint action, t = .5": (JOINT, 1), "joint action, t = 1": (JOINT, 2)}
MID = {"M alone, t = 1": ("M", 2)}
BESIDE = {"both added, t = .5": ("LMS", 1), "both added, t = 1": ("LMS", 2), "M alone, t = .5": ("M", 1), "larger added, t = .5": ("LM", 1), "smaller added, t = .5": ("MS", 1)}
ALL = {**Q, **MID, **BESIDE}
STUDENT, STEP, CUT = 4.0, .0025, .015
DEFAULT = dict(scored=[.05, .025], coarse=[.1, .025], step=[[.1, .025], [.1, .0125]])


def quant(E, q):
    c, i = q
    if c == JOINT:
        return E["LMS"][i] * E["M"][i] / (E["LM"][i] * E["MS"][i])
    return E[c][i] / (E["M"][0] if c == "M" else E["M"][i])


def band(f, N, q, fine=1.):
    z = np.load(f)
    assert int(z["N"]) == N and abs(float(z["q"]) - q) < 1e-12 and float(z["fine"]) == fine, "not the grid or step this check reads"
    k = np.sqrt(np.arange(z["E"].shape[1])) * q
    w = np.where((k > 1.5 + 1e-9) & (k < 6 - 1e-9), 1., 0) + np.where((abs(k - 6) < 1e-9) | (abs(k - 1.5) < 1e-9), .5, 0)
    return z["E"] @ w


def digest(o):
    return hashlib.sha256(json.dumps(o, sort_keys=True).encode()).hexdigest()


def error(W, out):
    p = lambda *a: os.path.join(W, "_".join(map(str, a)) + ".npz")
    D = {c: np.array([band(p(s, c), 256, 1 / 3) for s in SEEDS]) for c in CASES}
    lo, fine, hi = ({c: band(p(61101, c, x), N, 2 / 3, f) for c in CASES} for x, N, f in (("lo", 128, 1.), ("fine", 128, 2.), ("hi", 192, 2.)))
    o, bad = dict(J={}, H={}, G={}, values={}), False
    tot = {c: D[c].sum(0) for c in CASES}
    for nm, q in ALL.items():
        r = quant(tot, q)
        x = np.array([quant({c: tot[c] - D[c][i] for c in CASES}, q) for i in range(6)])
        J, H, G = (5 / 6 * ((x - x.mean()) ** 2).sum()) ** .5 / r, abs(quant(lo, q) / quant(fine, q) - 1), abs(quant(fine, q) / quant(hi, q) - 1)
        fail = nm not in BESIDE and (H > STEP or G > CUT)
        bad |= fail
        for k, v in zip(("J", "H", "G", "values"), (J, H, G, r)):
            o[k][nm] = round(float(v), 6)
        print(f"{nm:22s} scatter J {100 * J:.2f}%  step H {100 * H:.2f}%  cut G {100 * G:.2f}%{'  CHECK FAILED' if fail else ''}")
    if bad:
        sys.exit("A CHECK FAILED: nothing written, no scoring")
    json.dump(o, open(out, "w"))
    print("hash of errors and values together", digest(o))


def answers(files, settings):
    """{name: {quantity: (value, n) or None}}; every expected name appears; a line twice, a wrong line or an unexpected name stops everything"""
    A = {}
    for f in files:
        for x in open(f) if isinstance(f, str) else f:
            if not x.strip() or x.startswith("#"):
                continue
            w, c, dk, dt, hump, *E = x.split()
            assert w in settings and c in (*CASES, "S") and hump in ("broad", "narrow") and len(E) == 3, "line not understood: " + x
            key = (float(dk), float(dt), hump, c)
            assert key not in A.setdefault(w, {}), "line twice: " + x
            A[w][key] = [float(y) for y in E]
    out = {}
    for w, s in settings.items():
        get = lambda st, hump="broad": {c: A.get(w, {})[(*st, hump, c)] for c in CASES}
        try:
            base, coarse, a, b = get(s["scored"]), get(s["coarse"]), get(s["step"][0]), get(s["step"][1])
            nar = {**base, **{c: A[w][(*s["scored"], "narrow", c)] for c in ("LM", "LMS")}}
        except KeyError:
            out[w] = dict.fromkeys(ALL)
            continue
        out[w] = {}
        for nm, q in ALL.items():
            v = quant(base, q)
            n = (abs(v - quant(coarse, q)) + abs(quant(a, q) - quant(b, q)) + abs(v - quant(nar, q))) / abs(v)
            out[w][nm] = (v, n) if np.isfinite([v, n]).all() else None
    return out


def words(o, old, new):
    T = {nm: abs(old["pairs"][nm][0] - old["form"][nm][0]) / 2 / o["values"][nm] for nm in ALL}       # half the gap of the two old ones, from closures.log alone
    res = {}
    for w, a in {"pairs": old["pairs"], "2.2": old["form"], **new}.items():
        r = res[w] = {}
        for nm in {**Q, **MID}:
            if a[nm] is None:
                r[nm] = ("CANNOT RUN", None, None)
                continue
            d, L = a[nm][0] / o["values"][nm] - 1, STUDENT * o["J"][nm] + o["H"][nm] + a[nm][1]
            t = T[nm]
            r[nm] = ("FAILS" if abs(d) > t + L else "NO WORD" if L > t else "FAILS" if abs(d) > t else "MISSES" if abs(d) > L else "NONE SEEN", d, L)
        v = [r[nm][0] for nm in Q]
        miss = [nm for nm in Q if r[nm][0] == "MISSES"]
        r["ends"] = "FAILED" if "FAILS" in v else "NOT DECIDED" if {"NO WORD", "CANNOT RUN"} & set(v) else "NOT FAILED"
        r["ends"] += (", misses seen in: " + "; ".join(miss)) if miss else "" if r["ends"] != "NOT FAILED" else ", no miss seen"
        r["middle"] = r["M alone, t = 1"][0]
    return res, T


def show(o, old, new):
    r, T = words(o, old, new)
    v = o["values"]
    for nm in {**Q, **MID}:
        print(f"{nm}: draws {v[nm]:.4f} (J {100 * o['J'][nm]:.2f}%, H {100 * o['H'][nm]:.2f}%, cut {100 * o['G'][nm]:.2f}%), T {100 * T[nm]:.1f}%")
        for w, x in r.items():
            print(f"    {w}: {x[nm][0]}" + ("" if x[nm][1] is None else f"  d {100 * x[nm][1]:+.1f}%  L {100 * x[nm][2]:.1f}%"))
    for w, x in r.items():
        print(f"WORD for {w}: ends {x['ends']} | middle {x['middle']}")
    for nm in BESIDE:
        print("beside, no word:", nm, f"draws {v[nm]:.4f}", *(f"{w} {100 * (a[nm][0] / v[nm] - 1):+.1f}%" for w, a in {"pairs": old["pairs"], "2.2": old["form"], **new}.items() if a[nm]))
    for nm in Q:
        x = 1 / v[nm] - 1
        print(f"no closure at all, 'nothing happens' (1): {nm} {100 * x:+.1f}%" + ("" if abs(x) > T[nm] else "  INSIDE T: this row says little"))
    return r


def test():
    mk = lambda nm, f: [f"{nm} {c} {dk} {dt} {h} 1.5 {E[1]} {E[2]}" for c, E in f.items() for dk, dt, h in ((.1, .025, "broad"), (.1, .0125, "broad"), (.05, .025, "broad"), (.05, .025, "narrow")) if h == "broad" or c in ("LM", "LMS")]
    mix = lambda t: {c: [1.5, *(p + t * (f - p) for p, f in zip(P[c][1:], F[c][1:]))] for c in CASES}
    P = dict(M=(1.5, .99, .553), LM=(1.5, 1.066, .724), MS=(1.5, .836, .441), LMS=(1.5, .941, .601))
    F = dict(M=(1.5, .974, .481), LM=(1.5, 1.005, .5465), MS=(1.5, .833, .414), LMS=(1.5, .864, .471))
    old = answers([mk("pairs", P) + mk("form", F)], {"pairs": DEFAULT, "form": DEFAULT})
    truth = mix(.5)
    o = dict(J=dict.fromkeys(ALL, .002), H=dict.fromkeys(ALL, 0.), G=dict.fromkeys(ALL, .01), values={nm: quant(truth, q) for nm, q in ALL.items()})
    ask = lambda E, extra=None: words(o, old, answers([extra if extra is not None else mk("new", E)], {"new": DEFAULT}))[0]["new"]
    for nm, got, want in (("right", ask(truth)["ends"], "NOT FAILED, no miss"), ("a quarter off", ask(mix(.1))["ends"], "NOT FAILED, misses"), ("far outside", ask(mix(-1.))["ends"], "FAILED"),
                          ("absent", ask(None, [])["ends"], "NOT DECIDED"), ("middle wrong only", ask({c: [1.5, E[1], 1.2 * E[2]] for c, E in truth.items()})["middle"], "FAILS"),
                          ("same, ends", ask({c: [1.5, E[1], 1.2 * E[2]] for c, E in truth.items()})["ends"], "NOT FAILED, no miss")):
        print("ok " if got.startswith(want) else "BAD", nm, "->", got)
    big = {nm: (3., .5) if x else x for nm, x in answers([mk("new", truth)], {"new": DEFAULT})["new"].items()}
    print("ok " if words(o, old, {"new": big})[0]["new"]["ends"] == "FAILED" else "BAD", "200% off with a coarse program still fails")
    for bad in (mk("form", truth), mk("new", truth) * 2):
        try:
            answers([bad], {"new": DEFAULT})
            print("BAD accepted")
        except AssertionError as x:
            print("ok  refused:", str(x)[:40])


if __name__ == "__main__":
    a = sys.argv
    H = os.path.dirname(os.path.abspath(__file__))
    if a[1] == "test":
        test()
    elif a[1] == "error":
        error(a[2], a[3])
    else:
        o, settings = json.load(open(a[2])), json.load(open(a[4]))
        assert digest(o) == a[3], "errors or values aren't those of the pushed hash"
        assert not {"pairs", "form", "2.2"} & set(settings), "names of the old closures are taken"
        show(o, answers([os.path.join(H, "closures.log")], {"pairs": DEFAULT, "form": DEFAULT}), answers(a[5:], settings))
