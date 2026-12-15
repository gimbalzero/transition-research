"""Verdict script for rival (a⁗) (DERIV_LRA_T 9.14; to be frozen with it).  Written before any a⁗ kappa is evaluated.
Applied mechanically to fp67_a4_<tag>.log and states_a6/a4_<tag>_run.npz.  Answers judge/lra_t_9_13_freeze.md:
- finding 3: one copy per tag (no fine2/fine3 fork); rules 3-5 are evaluated and reported whatever the headline
  (they only downgrade a PASS or an edge, as 9.6 rule 7); each log's first line must name FROZEN_SHA and the exact
  frozen settings, else that run is INVALID; the g change is read as printed (".0e"), and "< 1e-8" means the printed
  value is at most 9e-09.
- rule 1 as 9.9 F8; rules 2-7 as 9.6, with the a⁗ grids below (same Delta s = ln(3000)/47 within rounding).
FROZEN_SHA is set in the freeze commit; until then every run is INVALID by construction."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.driver import kappa_of
from lra_t.markov import production_total
HERE = os.path.dirname(os.path.abspath(__file__)); LO, HI = 0.37, 0.43
FROZEN_SHA = "TBD"
RUNS = {"coarse": (48, 0.01, 30.0, 0.256), "fine": (64, 0.01, 30.0, 0.256), "cs0195": (48, 0.01, 30.0, 0.195),
        "cs015": (48, 0.01, 30.0, 0.15), "ximin003": (56, 0.003, 30.0, 0.256), "ximax60": (52, 0.01, 60.0, 0.256),
        "alt": (48, 0.01, 30.0, 0.256)}
ENV = ["SHEAR=1", "G7FORM=sbp4", "LFORM=galerkin", "AAM=6", "NT=8", "NPSI=8", "OMP_NUM_THREADS=1"]


def valid(tag):
    n, xmin, xmax, Cs = RUNS[tag]
    f = os.path.join(HERE, f"fp67_a4_{tag}.log"); s = os.path.join(HERE, "states_a6", f"a4_{tag}_run.npz")
    if not (os.path.exists(f) and os.path.exists(s)):
        return False, "missing"
    L = open(f).read().splitlines()
    head = L[0] if L else ""
    cmd = f"fp67_a6m_solve.py {n} 80 1.0 96 {Cs:g} {xmax:g} {xmin:g}"
    if FROZEN_SHA == "TBD" or FROZEN_SHA not in head or cmd not in head or not all(e in head for e in ENV) \
            or ("ALT=1" in head) != (tag == "alt"):
        return False, f"header does not match the frozen commit/settings ({cmd})"
    its = [l for l in L if l.startswith("it ")]; steps = [l for l in L if "g solve" in l]
    if not its or not steps:
        return False, "no iterations"
    m = re.search(r"dr ([\d.e+-]+) maxRe\(B\) ([\d.e+-]+) min eig ([\d.e+-]+) (?:E [\d.e+-]+ )?T/noise ([\d.e+-]+)", its[-1])
    dr, b, me, tn = (float(x) for x in m.groups())
    gc = float(re.search(r"change ([\d.e+-]+)\)", steps[-1]).group(1)); gs = float(re.search(r"g at s_max ([\d.e+-]+)", steps[-1]).group(1))
    ok = dr < 1e-3 and b < 0 and me >= -1e-8 and -0.05 <= tn <= 0.01 and gc < 1e-8 and gs < 1e-6
    return ok, f"dr {dr:.1e} B {b:+.2e} min eig {me:.1e} T/noise {tn:+.4f} g change {gc:.0e} g(s_max) {gs:.0e}"


def kappa(tag):
    n, xmin, xmax, Cs = RUNS[tag]
    r = np.load(os.path.join(HERE, "states_a6", f"a4_{tag}_run.npz"))["r"]; g = UniformLog(n, xmin, xmax); g.below = "zero"
    Iw = kappa_of(g, r)[1]; Ia = Cs * max(production_total(g, r, r.shape[0]), 0) ** (1 / 3) * xmax ** (-4 / 3)
    return np.sqrt(Iw + Ia)


K, V = {}, {}
for tag in RUNS:
    ok, why = valid(tag); V[tag] = ok
    print(f"rule 1 {tag}: {'VALID' if ok else 'INVALID/UNCONVERGED/absent'} ({why})")
    if ok:
        K[tag] = kappa(tag); print(f"   kappa {tag}: {K[tag]:.4f}")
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
labels, down = [], False
for rule, tags in (("3 (A7)", ["cs0195", "cs015"]), ("4 (window)", ["ximin003", "ximax60"]), ("5 (uniqueness)", ["alt"])):
    for t in tags:
        if not V[t]:
            down = True; print(f"rule {rule}: {t} invalid -> INCONCLUSIVE (rule 6)"); continue
        rel = abs(K[t] / K["coarse"] - 1) if V["coarse"] else float("nan")
        msg = f"rule {rule}: {t} kappa {K[t]:.4f}, {'inside' if inside(K[t]) else 'outside'} the band, move from coarse {rel:.2%}"
        if rule.startswith("5"):
            if not rel <= 0.02:
                down = True; msg += " -> INCONCLUSIVE (multiple fixed points)"
            elif not inside(K[t]):
                down = True; msg += " -> INCONCLUSIVE (point value outside the band)"
        elif not inside(K[t]):
            down = True; msg += " -> INCONCLUSIVE"
        elif rel > 0.02:
            labels.append(f"{rule.split()[1][1:-1]}-dependent")
        print(msg)
if down and head in ("PASS", "INCONCLUSIVE (edge)"):
    head = "INCONCLUSIVE"
print("HEADLINE:", head, ("[" + ", ".join(sorted(set(labels))) + "]") if labels and head == "PASS" else "")
