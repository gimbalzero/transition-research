"""The mode trigger (reports/turbmom_ops/b1d/v2_hst_plan.md, section 6: rule written before this was run). Made-up raw samples through
tools/hst_stationary_readings.py; nothing is simulated, no sealed file is read.
The totals obey the budget with the mode mixed in: the mode (R_line per k of the eddies = 2 s/(1-s) m) is steady, so the eddies give it eps_line - production; the
eddies' state is solved from their own four budgets (11, 22, 33, 12) with that loss, constant coefficients and L = -g1 (eps/(S k)) b."""
import os
import sys
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), str(Path(__file__).resolve().parents[1] / "tools")]
import numpy as np
from scipy.optimize import fsolve
from scipy.stats import beta

import hst_stationary_readings as hst
from turbmom_v2_hst_analysis_check import DELTA, NU, raw
from turbmom_v2_hst_drift import records
from turbmom_v2_hst_rehearsal import BOX, GAP, LRR, MID, SD, SSG, rapid


def made(R4, R):
    """production and Coriolis part of 11 22 33 12"""
    return np.array([-2 * (1 + R) * R4[3], 2 * R * R4[3], 0, -(1 + R) * R4[1] + R * R4[0]])


def gain(share, ratio, R):
    m = np.array([ratio**2, 1, 0, -ratio]) if R == 0 else np.array([1, ratio**2, 0, -ratio])
    line = 2 * share / (1 - share) * m / (ratio**2 + 1)
    return 2 * NU * 4 * np.pi**2 * line - made(line, R)


def rest(phi, b, x, take, R):
    """L of the eddies from their budget, 11-22 33 12, and the trace that has to vanish"""
    L = -made(2 * (np.array([b[0], b[1], -b[0] - b[1], b[2]]) + DELTA / 3), R) + 2 / 3 * x * DELTA + take
    L = L - np.array([(phi[0] - phi[1]) / 2, (-phi[0] - phi[1]) / 2, phi[1], phi[2]])
    return np.array([L[0] - L[1], L[2], L[3]]), L[:3].sum()


def eddies(R, c, g1, share, ratio):
    take = gain(share, ratio, R)

    def F(v):
        L, tr = rest(rapid(v[:3], R, c), v[:3], v[3], take, R)
        return np.append(L + g1 * v[3] * np.array([v[0] - v[1], -v[0] - v[1], v[2]]), tr)
    for b0 in ((.18, -.13, -.15), (-.17, .21, -.10), (0, 0, -.2), (-.25, .28, -.2)):
        v, _, ok, _ = fsolve(F, [*b0, -2 * b0[2]], full_output=True)
        e = np.linalg.eigvalsh([[v[0] + 1/3, v[2], 0], [v[2], v[1] + 1/3, 0], [0, 0, 1/3 - v[0] - v[1]]])
        if ok == 1 and -.3 < v[2] < -.04 and v[3] > .02 and e.min() > .01:
            return v
    return None


def campaign(kind, shares, rng, f=.7, T=3000, apart=20):
    while True:
        base, g1, ratio = (SSG, LRR, MID)[rng.integers(3)] + rng.normal(0, .1, 4) * GAP, rng.uniform(2.6, 4.2), rng.uniform(10, 25)
        ce = base + (rng.choice([-1, 1], 4) * GAP if kind == "rapid" else 0)
        ge = g1 * (1 + (rng.choice([-.6, .6]) if kind == "L" else 0))
        a, e = eddies(0., base, g1, shares[0], ratio), eddies(-1., ce, ge, shares[1], ratio)
        if a is not None and e is not None:
            break
    st, true = {}, {}
    n, sd = records(5, T, apart, rng, 11), np.append(SD, [SD[3], SD[4], SD[5], .005]) * f * np.sqrt(T / apart)
    for i, (name, v, c, R, s) in enumerate((("A1", a, base, 0., shares[0]), ("A2", a, base, 0., shares[0]), ("E", e, ce, -1., shares[1]), ("A1c", a, base, 0., shares[0]), ("Ec", e, ce, -1., shares[1]))):
        if not name.endswith("c"):
            phi = rapid(v[:3], R, c) + BOX[3:] * rng.normal(0, 1, 3)
            true[name] = np.concatenate([v[:3], phi, rest(phi, v[:3], v[3], gain(s, ratio, R), R)[0], [v[3]]])
        y = true[name[:-1] if name.endswith("c") else name] + n[i, :, :10] * sd
        st[name] = hst.State([(np.arange(T, dtype=float), raw(y[:, :6], y[:, 6:9], y[:, 9], .05 * np.exp(.25 * n[i, :, 10]), s, R, ratio))])
    return st


def job(a):
    kind, shares, seed, n, trigger = a
    hst.TRIGGER, rng, out = trigger, np.random.default_rng(seed), []
    for _ in range(n):
        st = campaign(kind, shares, rng)
        if all(s.steady for s in st.values()):
            out.append(hst.readings(st)[0])
    return out


def upper(k, n):
    return 1. if k == n else float(beta.ppf(.975, k + 1, n - k))


def balance():
    """noise-free totals: largest budget residual and P/eps - 1, over 50 states with a mode of 20%"""
    rng, worst = np.random.default_rng(9), [0., 0.]
    for _ in range(50):
        for R in (0., -1.):
            ratio, g1 = rng.uniform(10, 25), rng.uniform(2.6, 4.2)
            v = eddies(R, SSG, g1, .2, ratio)
            if v is None:
                continue
            phi = rapid(v[:3], R, SSG)
            L, _ = rest(phi, v[:3], v[3], gain(.2, ratio, R), R)
            z = raw(np.append(v[:3], phi)[None], L[None], v[3:], np.array([.05]), .2, R, ratio)[0].reshape(6, 4)
            res = made(z[0], R) + z[1] + z[2] - z[3]
            worst = [max(worst[0], abs(res).max() / .05), max(worst[1], abs(-2 * z[0, 3] / z[3, :3].sum() - 1))]
    return worst


if __name__ == "__main__":
    per, workers = int(os.environ.get("HST_SETS", 1000)), int(os.environ.get("HST_WORKERS", 2))
    print("Totals with a mode of 20%%: largest budget residual over S k %.0e, largest |P/eps - 1| %.0e" % tuple(balance()))
    with Pool(workers) as pool:
        for trigger in (.05, .03):
            print(f"\nTrigger {100*trigger:.0f} points. Everything constant, {4*per} campaigns per line (seeds 1 to 4 together). False 'varies' among those read: share, upper end of the 95% interval")
            bad = False
            for shares in ((.10, .05), (.05, .05), (.20, .10)):
                parts = pool.map(job, [("all constant", shares, seed, per, trigger) for seed in (1, 2, 3, 4)], chunksize=1)
                o, cells = sum(parts, []), []
                for i, what in enumerate(("reading 1", "rapid", "L")):
                    k = sum(v[i] == "varies" for v in o)
                    bad |= upper(k, len(o)) > .05
                    cells.append(f"{what} {k/len(o):.1%} ({upper(k, len(o)):.1%})")
                seeds = " ".join("%.1f" % (100 * np.mean([v[2] == "varies" for v in p])) for p in parts)
                print(f"   shares {100*shares[0]:2.0f}/{100*shares[1]:2.0f}: read {len(o)}; " + ", ".join(cells) + f"; L by seed, %: {seeds}", flush=True)
            print("   " + ("a bound exceeds 5%" if bad else "every bound is at most 5%: this trigger stands"))
            if not bad:
                break
        else:
            print("\nBoth triggers exceed 5%: back to the judge")
        print(f"\nPower at {100*trigger:.0f} points, full-size change, {per} campaigns per line: share named among those read")
        for kind, i in (("rapid", 1), ("L", 2)):
            for shares in ((0, 0), (.05, .05), (.10, .05), (.20, .10)):
                o = sum(pool.map(job, [(kind, shares, seed, per // 4, trigger) for seed in (5, 6, 7, 8)], chunksize=1), [])
                print(f"   {kind:5s} varies, shares {100*shares[0]:2.0f}/{100*shares[1]:2.0f}: rapid part {np.mean([v[1] == 'varies' for v in o]):.0%}, L {np.mean([v[2] == 'varies' for v in o]):.0%}", flush=True)
