"""Made-up data for T-ID and T-ROT (reports/turbmom_ops/b1d/v2_tid.md, section 5): can the rule return each answer?
No measured stress is read. Times, start shear numbers and Reynolds numbers imitate the held sources."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from turbmom_v2_tid_common import (GAP, HALF, LRR, NAMES, NOISE, SP, SR, SSG, TAU, WANDER, Problem, equilibrium, rate, rotation_rule, verdict)

A = np.arange
#        name, group, times, start S k/eps, start Re_lambda, R, noise, start b
RUNS = [(f"run {r}", "RM", A(0, 17, 2.), 2.36, Re, 0., NOISE, (0, 0, 0)) for r, Re in (("u", 30), ("w", 15), ("x", 60))]
RUNS += [("sarkar", "S", A(0, 13, 1.), 2.6, 23, 0., NOISE, (0, 0, 0)), ("lee", "L", A(0, 17, 2.), 16.8, 40, 0., NOISE, (0, 0, 0)),
         ("tunnel", "T", A(13) * .1875, .55, 60, 0., .03, (-.06, -.05, 0))]
BRET = lambda R, group: [(f"Brethouwer {R:+.1f} {a}", group, A(0, n + 1, 2.), 18., 32, R, NOISE, (0, 0, 0)) for a, n in (("A", 8), ("B", 12 if R == 0 else 8))]
RUNS += BRET(0., "B")
STEADY = [("tc", "TC", 1.6, 200), ("tka", "TK", 1.5, 200), ("tkg", "TK", 1.7, 200), ("log layer", "LM", 1., 110)]
MID = np.array([2.6, 1.0, .7, 1.6, .75])


def make(law, seed, f=1., g2=0., rates=(), other=None, fast=None):
    """f scales every error. other: the law that acts in the rotating runs (default the same).
    fast: the law that acts in the runs with a start shear number above 10."""
    rng = np.random.default_rng(seed)
    out, eff = [], {}
    slope = rng.normal(0, 1, 3) * .02 * f
    def paper(group):
        return eff.setdefault(group, rng.normal(0, SP) * f * np.sqrt(1 - WANDER))
    for name, group, t, sk, Re, R, noise, b0 in RUNS + [r for q in rates for r in BRET(q, f"B{q:+.1f}")]:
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


def scaled(src, f, **k):
    """the fit is told the size of the errors it gets"""
    import turbmom_v2_tid_common as T
    T.SP, T.SR = SP * f, SR * f
    for s in src:
        s["noise"] = s["noise"] * f
    return Problem(src, **k)


def one(job):
    law, f, seed, g2, fast = job
    pb = scaled(make(law, seed, f, g2, fast=fast), f)
    c, p, iv = pb.intervals()
    inside = [iv[i, 0] - 1e-3 <= law[i] <= iv[i, 1] + 1e-3 for i in range(5)]
    return c / pb.dof, iv[:, 1] - iv[:, 0], inside, verdict(c / pb.dof, iv), pb.costs[-1] - pb.costs[0]


def two(job):
    law, other, seed = job
    src = make(law, seed, 1., 0., (-.5, -1., -1.5, .5), other)
    plain, both = scaled([s for s in src if s.get("R", 0) == 0], 1.), scaled(src, 1.)
    c0 = plain.best()[0]
    return rotation_rule(plain, both, c0)[2]


if __name__ == "__main__":
    n = int(os.environ.get("TID_SEEDS", 6))
    print("Published values:", *(f"{a} {x:.2f}/{y:.2f}" for a, x, y in zip(NAMES, LRR, SSG)), "(LRR/SSG)")
    cases = [(nm, law, f, 0., None) for nm, law in (("SSG without g2", SSG), ("LRR", LRR), ("between", MID)) for f in (2., 1., .3)]
    cases += [("SSG with g2 4.2", SSG, 1., 4.2, None), ("SSG with g2 4.2", SSG, .3, 4.2, None), ("LRR, fast SSG", LRR, 1., 0., SSG), ("SSG, fast LRR", SSG, 1., 0., LRR)]
    with ProcessPoolExecutor(4) as ex:
        res = list(ex.map(one, [(law, f, 100 + s, g2, fast) for _, law, f, g2, fast in cases for s in range(n)]))
        print(f"T-ID on made-up data, {n} each. Errors as stated on the page times f")
        print("true law          f     chi2/dof     median width g1  g1s  g3s  g4   g5     true value inside   OPEN FIXED MISFIT")
        tot = []
        for i, (nm, law, f, g2, fast) in enumerate(cases):
            r = res[i * n:i * n + n]
            v = [q[3][0] for q in r]
            ins = np.array([q[2] for q in r])
            if g2 == 0 and fast is None:
                tot.append(ins)
            print(f"{nm:16s} {f:4.2f}  {min(q[0] for q in r):.2f} to {max(q[0] for q in r):.2f}        " + " ".join("%4.2f" % w for w in np.median([q[1] for q in r], 0))
                  + f"      {ins.mean():.2f}                {v.count('OPEN')}    {v.count('FIXED')}     {v.count('MISFIT')}")
        print(f"true value inside its 95% interval, laws of the class: {np.mean(tot):.2f}. Largest spread between four starts {max(q[4] for q in res):.1e}")
        print(f"gaps used by the rule: " + " ".join(f"{a} {g:.2f}" for a, g in zip(NAMES[1:], GAP[1:])))
        jobs = [("one law everywhere, SSG", SSG, None), ("one law everywhere, LRR", LRR, None), ("SSG in plain, LRR in rotating shear", SSG, LRR), ("LRR in plain, SSG in rotating shear", LRR, SSG)]
        res = list(ex.map(two, [(l, o, 300 + s) for _, l, o in jobs for s in range(n)]))
        print("T-ROT on made-up data: how often 'no single set fits'")
        for i, (nm, *_ ) in enumerate(jobs):
            r = res[i * n:i * n + n]
            print(f"   {nm:38s} {sum(map(bool, r))}/{n}   " + (r[[bool(q) for q in r].index(True)][0] if any(r) else ""))
