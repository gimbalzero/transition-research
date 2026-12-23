"""Line 13 of the production rule (reports/turbmom_ops/b1d/v2_hst_plan.md, section 8), rehearsed on made-up records. Nothing is simulated.
Formula: block length = the larger of 40 shear times and M x the longest independence time of the seven numbers, measured on the production record itself
(1 + 2 x autocorrelation summed to its first zero), one length per record. The same blocks give the stationarity test, the errors of all readings, the grid test and the
box test. At least 8 whole blocks per half; below that the state is "not decided" = unmet. All five runs (A1, A2, E, A1c, Ec) must be met, else nothing is read.
Unlike turbmom_v2_hst_rehearsal.py, every error here is estimated from a correlated record, not drawn from its known distribution."""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

from turbmom_v2_hst_drift import independence, records
from turbmom_v2_hst_rehearsal import RS, BOX, SD, accept, grids_agree, read, with_mode, world

LEAST = 8


def blocks_of(x, M):
    """x: one record, seven numbers. Returns (state met?, covariance of the mean, number of blocks)"""
    L = max(40, int(np.ceil(M * independence(x[None])[0].max())))
    n = len(x) // L
    if n < 2 * LEAST:
        return False, None, n
    m = x[:n * L].reshape(n, L, -1).mean(1)
    return bool(accept(x, L)), np.cov(m[:, :6].T) / n, n


def campaign(true, x, shares, M, rng):
    """x: five records (A1, A2, E, A1c, Ec) of seven numbers, zero mean"""
    b = [blocks_of(r, M) for r in x]
    if not all(v[0] for v in b):
        return None
    s = np.array([shares[0], shares[0], shares[1], shares[0], shares[1]])
    T, R, nu = rng.uniform(10, 25), np.append(RS, [0., -1.]), min(v[2] for v in b) - 1
    q = [true[i] + BOX * rng.normal(0, 1, 6) for i in range(3)]
    q += [q[0], q[2]]                                     # the coarse grids share the box
    e = x.mean(1)[:, :6]
    meas = [with_mode(q[i], s[i], R[i], T) + e[i] for i in range(5)]
    if not (grids_agree(meas[0], b[0][1], meas[3], b[3][1], nu) and grids_agree(meas[2], b[2][1], meas[4], b[4][1], nu)):
        return ["open"] * 3
    C = [v[1] for v in b[:3]]
    r = read(np.array(meas[:3]), C, nu)
    if s.max() > .10 or abs(shares[0] - shares[1]) > .0501:
        r0 = read(np.array([q[i] + e[i] / (1 - s[i]) for i in range(3)]), [C[i] / (1 - s[i])**2 for i in range(3)], nu)
        r = ["open"] + [u if u == v else "open" for u, v in zip(r[1:], r0[1:])]
    return r


def run(kind, apart, slow_only, f, shares, M, n, T=3000, seed=1):
    """f: true statistical error over the target. slow_only: only ln k has this time, the six read numbers are independent every 20"""
    rng, out = np.random.default_rng(seed), []
    for _ in range(0, n, 50):
        x = records(250, T, apart, rng, 7)
        if slow_only:
            x[:, :, :6] = records(250, T, 20, rng, 6)
        t = np.r_[np.full(6, 20 if slow_only else apart), apart]
        x *= np.r_[f * SD, 1.] * np.sqrt(T / t)
        out += [campaign(world(kind, 0. if kind == "all constant" else 1., rng), x[5*i:5*i+5], shares, M, rng) for i in range(50)]
    return out


CASES = ((20, 0), (40, 1), (40, 0), (80, 1), (80, 0))
name = lambda apart, slow: f"time {apart} for {'ln k only' if slow else 'all seven'}"


if __name__ == "__main__":
    M = 2.
    print(f"M = {M:g}. Time: shear times per independent sample (true). S t 3000 unless stated")
    print("\n1. Everything constant. met: share of campaigns in which all five steady runs are accepted. False 'varies' among the campaigns read; f: true error of a mean over its target")
    for apart, slow in CASES:
        for f in (.7, 1.):
            for shares, n in (((0, 0), 300), ((.10, .05), 1000), ((.05, .10), 300)):
                if f == 1. and n == 300:
                    continue
                o = run("all constant", apart, slow, f, shares, M, n)
                r = [v for v in o if v is not None]
                fa = "nothing read" if not r else "reading 1 {:.1%}, rapid {:.1%}, L {:.1%}, any {:.1%}".format(*(np.mean([v[i] == "varies" for v in r]) for i in range(3)), np.mean(["varies" in v for v in r]))
                print(f"   {name(apart, slow)}, f {f:.1f}, mode shares {100*shares[0]:2.0f}/{100*shares[1]:2.0f}, {n} campaigns: met {len(r)/n:4.0%}; false 'varies': {fa}", flush=True)
    print("\n2. Full-size variation named, f 0.7, mode shares 0/0, 200 campaigns: among the campaigns read / among all")
    for apart, slow in CASES[:4]:
        row = []
        for kind, i in (("rapid", 1), ("L", 2)):
            o = run(kind, apart, slow, .7, (0, 0), M, 200, seed=2)
            r = [v for v in o if v is not None]
            hit = sum(v[i] == "varies" for v in r)
            row.append(f"{kind} {hit/max(len(r), 1):4.0%} / {hit/200:4.0%}")
        print(f"   {name(apart, slow)}: " + ";  ".join(row), flush=True)
    print("\n3. One run accepted (600 records): steady; ln k drifting by 1 and by 2 of its fluctuations over the record. In brackets: 'not decided' when steady")
    for T in (3000, 4000):
        for m in (2., 3.):
            for apart, slow in CASES:
                row = []
                for d in (0, 1, 2):
                    rng = np.random.default_rng(3)
                    x = records(600, T, apart, rng, 7)
                    if slow:
                        x[:, :, :6] = records(600, T, 20, rng, 6)
                    x[:, :, 6] += d * np.linspace(0, 1, T)
                    v = [blocks_of(r, m) for r in x]
                    row.append(np.mean([u[0] for u in v]))
                    if d == 0:
                        few = np.mean([u[1] is None for u in v])
                print(f"   S t {T}, M {m:g}, {name(apart, slow)}: {row[0]:4.0%} [{few:4.0%}]; {row[1]:4.0%}; {row[2]:4.0%}", flush=True)
