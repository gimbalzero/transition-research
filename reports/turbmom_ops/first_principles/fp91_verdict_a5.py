"""DERIV_LRA_T 9.20 verdict for rival a5 or a6 (DRAFT entry; this script is to be committed before any a5/a6 kappa is
evaluated), applied mechanically from fp67_a5_<tag>.log and states_a6/a5_<tag>.npz (fine: the first valid of fine,
fine2, fine3).  Rule 1 as 9.20 "Validity": at EVERY outer iteration max m <= 1.01, |m(TMAX5)| <= 1e-2, min theta at the
transfer nodes >= 0 (a6: also max m^G <= 1.01, |m^G(TMAX5)| <= 1e-2); at the stop dr < 1e-3, table change < 1e-3, B
stable, min weighted eigenvalue >= -1e-8, T/noise in [-5%, +1%].  Rules 2-7 as 9.6 / fp75, with coarse = n64 and fine
= n80 for delta.  VALIDONLY=1: rule 1 only, no kappa (for testing the parser on smoke logs); LOGS: a glob of logs to
check in that mode; TESTPARSE=1 also skips the "finished" requirement (parser tests on unfinished smokes only)."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LO, HI = 0.37, 0.43
RUNS = {"coarse": (64, 0.01, 30.0, 0.256), "fine": (80, 0.01, 30.0, 0.256), "cs0195": (80, 0.01, 30.0, 0.195),
        "cs015": (80, 0.01, 30.0, 0.15), "ximin003": (92, 0.003, 30.0, 0.256), "ximax60": (87, 0.01, 60.0, 0.256),
        "alt": (80, 0.01, 30.0, 0.256)}
NUM = r"([-+\d.e]+)"


def rule1(f):
    """(ok, reason) from one fp67 MEMFORM=operator/operator2 log."""
    L = open(f).read().splitlines()
    mem = [l for l in L if "operator memory:" in l or "operator memories:" in l]
    its = [l for l in L if l.startswith("it ")]; steps = [l for l in L if "g solve" in l]
    if not its or not mem or not steps:
        return False, "no iterations"
    if not any(l.strip() == "converged" for l in L) and len(its) < 80 and os.environ.get("TESTPARSE") != "1":
        return False, f"not finished ({len(its)} its)"
    for l in mem:                                  # every outer iteration
        mx = float(re.search(r"max m " + NUM, l).group(1))
        tl = float(re.search(r"max \|m\(TMAX\)\| " + NUM, l).group(1))
        mt = re.search(r"transfer nodes " + NUM, l)
        if mt is None:                             # older code printed the S1-node minimum only: not enough
            return False, "theta at the transfer nodes not reported"
        th = float(mt.group(1))
        bad = mx > 1.01 or tl > 1e-2 or th < 0
        if "m^G" in l:
            mg = float(re.search(r"max m\^G " + NUM, l).group(1)); tg = float(re.search(r"\|m\^G\(TMAX\)\| " + NUM, l).group(1))
            bad = bad or mg > 1.01 or tg > 1e-2
        if bad:
            return False, f"memory rule broken: {l.strip()[:160]}"
    m = re.search(r"dr " + NUM + r" maxRe\(B\) " + NUM + r" min eig " + NUM + r" (?:E [\d.e+-]+ )?T/noise " + NUM, its[-1])
    dr, b, me, tn = (float(x) for x in m.groups())
    tc = float(re.search(r"change " + NUM + r"\)", steps[-1]).group(1))
    ok = dr < 1e-3 and tc < 1e-3 and b < 0 and me >= -1e-8 and -0.05 <= tn <= 0.01
    return ok, f"dr {dr:.1e} table change {tc:.0e} B {b:+.2e} min eig {me:.1e} T/noise {tn:+.4f}; memory rules held"


if os.environ.get("VALIDONLY") == "1":
    for f in sorted(glob.glob(os.environ.get("LOGS", os.path.join(HERE, "fp67_a5_*.log")))):
        ok, why = rule1(f); print(f"rule 1 {os.path.basename(f)}: {'VALID' if ok else 'not valid'} ({why})")
    sys.exit(0)

from lra_t.grid import UniformLog
from lra_t.driver import kappa_of
from lra_t.markov import production_total


def kappa(tag, n, xmin, xmax, Cs):
    r = np.load(os.path.join(HERE, "states_a6", f"a5_{tag}.npz"))["r"]; g = UniformLog(n, xmin, xmax); g.below = "zero"
    Iw = kappa_of(g, r)[1]; Ia = Cs * max(production_total(g, r, r.shape[0]), 0) ** (1 / 3) * xmax ** (-4 / 3)
    return np.sqrt(Iw + Ia)


K, V = {}, {}
for tag in RUNS:
    tags = [tag] if tag != "fine" else ["fine", "fine2", "fine3"]
    V[tag] = False
    for t in tags:                      # every copy is shown; the first valid one is used (as fp65, fp75)
        f = os.path.join(HERE, f"fp67_a5_{t}.log"); s = os.path.join(HERE, "states_a6", f"a5_{t}.npz")
        ok, why = rule1(f) if os.path.exists(f) and os.path.exists(s) else (False, "missing")
        print(f"rule 1 {t}: {'VALID' if ok else 'UNCONVERGED/absent'} ({why})")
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
            rel = abs(K[t] / K["fine"] - 1)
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
