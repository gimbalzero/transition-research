"""Made-up data for T-ID and T-ROT (reports/turbmom_ops/b1d/v2_tid.md, section 5): can the rule return each answer?
No measured stress is read. Times, start shear numbers and Reynolds numbers imitate the held sources."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from turbmom_v2_tid_common import HALF, LRR, NAMES, NOISE, SP, SR, SSG, TAU, WANDER, Problem, equilibrium, rate, stage_one

A = np.arange
#        name, group, times, start S k/eps, start Re_lambda, R, noise, start b
RUNS = [(f"run {r}", "RM", A(0, 17, 2.), 2.36, Re, 0., NOISE, (0, 0, 0)) for r, Re in (("u", 30), ("w", 15), ("x", 60))]
RUNS += [("sarkar", "S", A(0, 13, 1.), 2.6, 23, 0., NOISE, (0, 0, 0)), ("lee", "L", A(0, 17, 2.), 16.8, 40, 0., NOISE, (0, 0, 0)),
         ("tunnel", "T", A(13) * .1875, .55, 60, 0., .03, (-.06, -.05, 0))]
BRET = lambda R, group: [(f"Brethouwer {R:+.1f} {a}", group, A(0, n + 1, 2.), 18., 32, R, NOISE, (0, 0, 0)) for a, n in (("A", 8), ("B", 12 if R == 0 else 8))]
RUNS += BRET(0., "B")
STEADY = [("tc", "TC", 1.6, 200), ("tka", "TK", 1.5, 200), ("tkg", "TK", 1.7, 200), ("log layer", "LM", 1., 110)]
MID = np.array([2.6, 1.0, .7, 1.6, .75])


def make(law, seed, f=1., g2=0., rates=(), other=None, fast=None, slope=None, runs=None):
    """f scales every error. other: the law that acts in the rotating runs (default the same).
    fast: the law that acts in the runs with a start shear number above 10."""
    rng = np.random.default_rng(seed)
    out, eff = [], {}
    small = rng.normal(0, 1, 3) * .02 * f
    slope = small if slope is None else np.array(slope)
    def paper(group):
        return eff.setdefault(group, rng.normal(0, SP) * f * np.sqrt(1 - WANDER))
    for name, group, t, sk, Re, R, noise, b0 in RUNS + (runs or []) + [r for q in rates for r in BRET(q, f"B{q:+.1f}")]:
        g = np.append(other if (other is not None and R != 0) else fast if (fast is not None and sk > 10) else law, g2)
        n = 400
        h = t[-1] / n
        y = np.append(np.array(b0, float), [0., np.log(1 / sk)])      # b, ln k, ln eps/k with Ce1 1.53, Ce2 1.83
        def d(y):
            x, p = np.exp(y[4]), -2 * y[2]
            return np.append(rate(y[:3], x, g, R), [p - x, .53 * p - .83 * x])
        tr = [y]
        for _ in range(n):
            k1 = d(y); k2 = d(y + h / 2 * k1); k3 = d(y + h / 2 * k2); k4 = d(y + h * k3)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            tr.append(y)
        tr = np.array([np.interp(t, A(n + 1) * h, c) for c in np.array(tr).T]).T
        x = np.exp(tr[:, 4])
        Rl = Re * np.sqrt(np.exp(tr[:, 3]) / x / sk)
        q = 1 - np.exp(-t / HALF)
        e = np.outer(q, paper(group) + rng.normal(0, SR, 3) * f) + rng.normal(0, noise, (len(t), 3)) * f + np.outer(q * 32 / Rl, slope)
        w = np.linalg.cholesky(np.exp(-abs(t[:, None] - t) / TAU) + 1e-9 * np.eye(len(t))) @ rng.normal(0, 1, (len(t), 3))
        e += q[:, None] * w * SP * f * np.sqrt(WANDER)
        e[0] = 0
        out.append(dict(name=name, group=group, t=t, b=tr[:, :3] + e, x=x * np.exp(rng.normal(0, .03, len(t)) * f), Re=Rl, R=R, noise=noise))
    for name, group, pe, Re in STEADY:
        b = equilibrium(np.append(law, g2)[:, None, None], np.array([pe]))[:, 0, 0]
        out.append(dict(name=name, group=group, b=b + paper(group) + rng.normal(0, np.sqrt(SR**2 + NOISE**2 + WANDER * SP**2)) * f + slope * 32 / Re, pe=pe, Re=Re, noise=NOISE))
    return out


def scaled(src, f, keep=False, **k):
    """the fit is told the size of the errors it gets"""
    import turbmom_v2_tid_common as T
    T.SP, T.SR = SP * f, SR * f
    if keep:
        return None
    for s in src:
        s["noise"] = s["noise"] * f
    return Problem(src, **k)


def one(job):
    law, f, seed, g2, fast, told, slope = job
    src = make(law, seed, f, g2, fast=fast, slope=slope)
    scaled([], f * told, keep=True)
    for s in src:
        s["noise"] = s["noise"] * f * told
    word, a, b = stage_one(src)
    inside = [a["iv"][i, 0] - 1e-3 <= law[i] <= a["iv"][i, 1] + 1e-3 for i in range(5)]
    return word, a, b["word"], inside


if __name__ == "__main__":
    n = int(os.environ.get("TID_SEEDS", 6))
    TREND = np.array([.10, -.06, -.01])
    laws = (("SSG, linear part", SSG), ("LRR", LRR), ("between", MID))
    cases = [(nm, law, f, 0., None, 1., None) for nm, law in laws for f in (2., 1., .3)]
    cases += [(nm + ", told x 2", law, 1., 0., None, 2., None) for nm, law in laws]
    cases += [(nm + ", trend", law, 1., 0., None, 1., TREND) for nm, law in laws]
    cases += [("SSG with g2 4.2", SSG, 1., 4.2, None, 1., None), ("LRR, fast SSG", LRR, 1., 0., SSG, 1., None), ("SSG, fast LRR", SSG, 1., 0., LRR, 1., None)]
    with ProcessPoolExecutor(4) as ex:
        res = list(ex.map(one, [(law, f, 100 + s, g2, fast, told, sl) for _, law, f, g2, fast, told, sl in cases for s in range(n)]))
    print(f"T-ID on made-up data, the complete rule (gate, changes 1 to 4), {n} sets each. f: size of the errors; 'trend' = {TREND}, otherwise about 0.02")
    print("true law                     f   chi2/dof     slow penalty   largest move   trend fitted (median)   inside   FIXED  OPEN,not counted  OPEN,COUNTED  MISFIT  UNDECIDED")
    for i, (nm, law, f, g2, fast, told, sl) in enumerate(cases):
        r = res[i * n:i * n + n]
        w = [q[0] for q in r]
        g = lambda k: np.array([q[1][k] for q in r])
        mv = [max([q[1]["move"][NAMES.index(c)].max() for c in q[1]["named"]], default=0) for q in r]
        print(f"{nm:27s} {f:.1f}  {g('chi').min():.2f} to {g('chi').max():.2f}  {g('penalty').min():4.1f} to {g('penalty').max():4.1f}   {max(mv):.2f}   " + " ".join("%+.3f" % v for v in np.median(g("trend"), 0))
              + f"   {np.mean([q[3] for q in r]):.2f}     " + "      ".join(str(w.count(k)) for k in ("FIXED", "OPEN, NOT COUNTED", "OPEN, COUNTED", "MISFIT", "UNDECIDED"))
              + "   open: " + (" ".join(sorted({c for q in r for c in q[1]["named"]})) or "-") + ("   with 1/Re^2: " + ", ".join(sorted({q[2] for q in r if q[0] == "UNDECIDED"})) if "UNDECIDED" in w else ""))
    print("'largest move': along the interval of an open constant, the larger of the two measures; 0.15 counts. 'inside': true constants within their 95% interval")
