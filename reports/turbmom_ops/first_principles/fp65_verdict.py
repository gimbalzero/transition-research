"""DERIV_LRA_T 9.6, rules 1-7, applied mechanically (committed before any kappa was evaluated).
Reads fp62_<tag>.log and states_a6/<tag>.npz for the tags below, evaluates kappa as fp63 does, and prints each rule's
outcome and the headline.  The fine pass may come from any of the copies fine, fine2, fine3: the first copy that is
valid under rule 1 is used, and every copy that exists is evaluated and shown (copies should agree to round-off)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.driver import kappa_of
from lra_t.markov import production_total

HERE = os.path.dirname(os.path.abspath(__file__))
LO, HI = 0.37, 0.43
RUNS = {  # tag: (n, xi_min, xi_max, C_s)
    "coarse": (32, 0.01, 30.0, 0.256), "fine": (40, 0.01, 30.0, 0.256), "fine2": (40, 0.01, 30.0, 0.256),
    "fine3": (40, 0.01, 30.0, 0.256), "cs0195": (32, 0.01, 30.0, 0.195), "cs015": (32, 0.01, 30.0, 0.15),
    "ximin003": (37, 0.003, 30.0, 0.256), "ximax60": (35, 0.01, 60.0, 0.256), "alt": (32, 0.01, 30.0, 0.256)}


def rule1(tag):
    """Validity from the log's last iteration line: dr < 1e-3, B stable, min eig >= -1e-8, T/noise in [-0.05, 0.01]."""
    f = os.path.join(HERE, f"fp62_{tag}.log")
    if not os.path.exists(f):
        return None, "missing"
    # Parse fix (2026-12-15, disclosed in NOTES.md): with n = 40 the mu array wraps, so an iteration record can span
    # two lines; each record is the "it " line joined with its continuation line. The rule itself is unchanged.
    lines = open(f).read().split("\n")
    its = [l + " " + (lines[i + 1] if i + 1 < len(lines) and "maxRe" not in l else "")
           for i, l in enumerate(lines) if l.startswith("it ")]
    if not its:
        return False, "no iterations"
    l = its[-1]
    dr = float(re.search(r"dr ([-+0-9.e]+)", l).group(1)); b = float(re.search(r"maxRe\(B\) ([-+0-9.e]+)", l).group(1))
    me = float(re.search(r"min eig ([-+0-9.e]+)", l).group(1)); tn = float(re.search(r"T/noise ([-+0-9.e]+)", l).group(1))
    ok = dr < 1e-3 and b < 0 and me >= -1e-8 and -0.05 <= tn <= 0.01
    return ok, f"{len(its)} its, dr {dr:.1e}, maxRe(B) {b:+.2e}, min eig {me:+.1e}, T/noise {tn:+.4f}"


def kappa(tag):
    n, xmin, xmax, Cs = RUNS[tag]
    r = np.load(os.path.join(HERE, "states_a6", f"{tag}.npz"))["r"]
    g = UniformLog(n, xmin, xmax); g.below = "zero"
    _, Iw = kappa_of(g, r); Pt = production_total(g, r, r.shape[0])
    return float(np.sqrt(Iw + Cs * max(Pt, 0) ** (1 / 3) * xmax ** (-4 / 3)))


K, V = {}, {}
print("Rule 1 (validity):")
for tag in RUNS:
    ok, msg = rule1(tag); V[tag] = ok
    if ok is not None and os.path.exists(os.path.join(HERE, "states_a6", f"{tag}.npz")):
        K[tag] = kappa(tag)
    print(f"  {tag:9s} {('VALID' if ok else 'INVALID') if ok is not None else 'MISSING':8s} {msg}"
          + (f"   kappa {K[tag]:.4f}" if tag in K else ""))

fine = next((t for t in ("fine", "fine2", "fine3") if V.get(t)), None)
head = None
if not V.get("coarse") or fine is None:
    head = "UNCONVERGED (coarse or fine missing or invalid)"
    print("Rule 2: " + head)
else:
    kc, kf = K["coarse"], K[fine]; d = abs(kf - kc)
    print(f"Rule 2: coarse {kc:.4f}, fine ({fine}) {kf:.4f}, delta {d:.4f} ({d / kf:.2%})")
    if d > 0.02 * kf:
        head = "UNCONVERGED (coarse-fine difference > 2%)"
    elif LO <= kf - d and kf + d <= HI:
        head = "PASS"
    elif kf + d < LO or kf - d > HI:
        head = "FAIL"
    else:
        head = "INCONCLUSIVE (edge)"
    print(f"  rule 2 outcome: {head}")
labels = []
if head in ("PASS", "INCONCLUSIVE (edge)"):
    kc = K["coarse"]
    for rule, tags, lab in ((3, ("cs0195", "cs015"), "A7-dependent"), (4, ("ximin003", "ximax60"), "window-dependent"),
                            (5, ("alt",), "multiple fixed points")):
        out = []
        for t in tags:
            if not V.get(t):
                out.append(f"{t}: not valid/missing -> INCONCLUSIVE"); head = "INCONCLUSIVE"; continue
            k = K[t]; inband = LO <= k <= HI; mv = abs(k - kc) / kc
            out.append(f"{t}: kappa {k:.4f}, in band {inband}, move {mv:.2%}")
            if not inband or (rule == 5 and mv > 0.02):
                head = "INCONCLUSIVE"
            elif mv > 0.02 and lab not in labels:
                labels.append(lab)
        print(f"Rule {rule}: " + "; ".join(out))
print(f"HEADLINE (rule 7): {head}" + (f"  [labels: {', '.join(labels)}]" if labels else ""))
