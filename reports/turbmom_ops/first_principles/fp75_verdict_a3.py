"""DERIV_LRA_T 9.11 verdict for rival (a'''), applied mechanically from fp67_<tag>.log and states_a6/a3_<tag>.npz (fine:
the first valid of fine, fine2, fine3).  Rule 1 as 9.9 F8; rules 2-7 as 9.6.  Committed before any a''' kappa is
evaluated."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.driver import kappa_of
from lra_t.markov import production_total
HERE = os.path.dirname(os.path.abspath(__file__)); LO, HI = 0.37, 0.43
RUNS = {"coarse": (32, 0.01, 30.0, 0.256), "fine": (40, 0.01, 30.0, 0.256), "cs0195": (32, 0.01, 30.0, 0.195),
        "cs015": (32, 0.01, 30.0, 0.15), "ximin003": (37, 0.003, 30.0, 0.256), "ximax60": (35, 0.01, 60.0, 0.256),
        "alt": (32, 0.01, 30.0, 0.256)}


def valid(tag):
    f = os.path.join(HERE, f"fp67_{tag}.log"); s = os.path.join(HERE, "states_a6", f"a3_{tag}.npz")
    if not (os.path.exists(f) and os.path.exists(s)):
        return False, "missing"
    L = open(f).read().splitlines(); its = [l for l in L if l.startswith("it ")]; steps = [l for l in L if "g solve" in l]
    if not its or not steps:
        return False, "no iterations"
    m = re.search(r"dr ([\d.e+-]+) maxRe\(B\) ([\d.e+-]+) min eig ([\d.e+-]+) (?:E [\d.e+-]+ )?T/noise ([\d.e+-]+)", its[-1])
    dr, b, me, tn = (float(x) for x in m.groups())
    gc = float(re.search(r"change ([\d.e+-]+)\)", steps[-1]).group(1)); gs = float(re.search(r"g at s_max ([\d.e+-]+)", steps[-1]).group(1))
    ok = dr < 1e-3 and b < 0 and me >= -1e-8 and -0.05 <= tn <= 0.01 and gc < 1e-8 and gs < 1e-6
    return ok, f"dr {dr:.1e} B {b:+.2e} min eig {me:.1e} T/noise {tn:+.4f} g change {gc:.0e} g(s_max) {gs:.0e}"


def kappa(tag, n, xmin, xmax, Cs):
    r = np.load(os.path.join(HERE, "states_a6", f"a3_{tag}.npz"))["r"]; g = UniformLog(n, xmin, xmax); g.below = "zero"
    Iw = kappa_of(g, r)[1]; Ia = Cs * max(production_total(g, r, r.shape[0]), 0) ** (1 / 3) * xmax ** (-4 / 3)
    return np.sqrt(Iw + Ia)


K, V = {}, {}
for tag in RUNS:
    tags = [tag] if tag != "fine" else ["fine", "fine2", "fine3"]
    V[tag] = False
    for t in tags:                      # every copy is shown; the first valid one is used (as fp65)
        ok, why = valid(t); print(f"rule 1 {t}: {'VALID' if ok else 'UNCONVERGED/absent'} ({why})")
        if ok:
            k = kappa(t, *RUNS[tag]); print(f"   kappa {t}: {k:.4f}")
            if not V[tag]:
                V[tag] = True; K[tag] = k
inside = lambda x: LO <= x <= HI
if not (V["coarse"] and V["fine"]):
    head = "UNCONVERGED (rule 6: coarse or fine invalid)"
else:
    d = abs(K["fine"] - K["coarse"]); print(f"rule 2: delta {d:.4f} ({d / K['fine']:.2%} of fine)")
    if d > 0.02 * K["fine"]:
        head = "UNCONVERGED (rule 2)"
    elif inside(K["fine"] - d) and inside(K["fine"] + d):
        head = "PASS"
    elif K["fine"] + d < LO or K["fine"] - d > HI:
        head = "FAIL"
    else:
        head = "INCONCLUSIVE (edge)"
labels = []
if head in ("PASS", "INCONCLUSIVE (edge)"):
    for rule, tags in (("3 (A7)", ["cs0195", "cs015"]), ("4 (window)", ["ximin003", "ximax60"]), ("5 (uniqueness)", ["alt"])):
        for t in tags:
            if not V[t]:
                head = "INCONCLUSIVE"; print(f"rule {rule}: {t} invalid -> INCONCLUSIVE (rule 6)"); continue
            rel = abs(K[t] / K["coarse"] - 1)
            if rule.startswith("5"):
                if rel > 0.02:
                    head = "INCONCLUSIVE"; print(f"rule 5: alt differs by {rel:.2%} -> INCONCLUSIVE (multiple fixed points)")
                elif not inside(K[t]):
                    head = "INCONCLUSIVE"; print("rule 5/7: alt point value outside the band -> INCONCLUSIVE")
            elif not inside(K[t]):
                head = "INCONCLUSIVE"; print(f"rule {rule}: {t} outside the band -> INCONCLUSIVE")
            elif rel > 0.02:
                labels.append(f"{rule.split()[1][1:-1]}-dependent")
print("HEADLINE:", head, ("[" + ", ".join(sorted(set(labels))) + "]") if labels else "")
