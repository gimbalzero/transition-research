"""Plan for our own simulation of stationary uniform shear (reports/turbmom_ops/b1d/v2_hst_plan.md): what the states can tell, and a rehearsal of
the reading rules on made-up statistics. Nothing is simulated, no data file is read.
S = 1, axes 1 stream, 2 gradient, 3 span; R = 2 Omega/S, R = -1 is zero absolute vorticity. Pressure parts over S k; the rapid part includes the Coriolis part.
Rapid model, coefficients c = (g1s, g3s, g4, g5), p = -2 b12:
  phi11 - phi22 = 2 (1+R) g5 b12 - g1s p (b11 - b22);  phi33 = -(2/3) g4 b12 - g1s p b33
  phi12 = 0.4 - g3s |b|/2 + g4 (b11+b22)/2 + g5 (1+R)(b22-b11)/2 - g1s p b12"""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.stats import chi2

SSG, LRR = np.array([1.8, 1.3, 1.25, .40]), np.array([0., 0., 1.945, 1.156])
MID, GAP = (SSG + LRR) / 2, abs(SSG - LRR)
STATES = np.array([.1, 0., 0., -.25, -.5, -.75, -1.])  # R = 0 twice: second box
EB, EP = np.array([.006, .005, .003]), .005            # target errors: b11 b22 b12; every pressure number over S k
SYS = .005                                             # box and resolution, per state and number
P_KEEP, P_REJECT, MATTERS, SHARP = .01, .001, .010, .012   # MATTERS: rms miss beyond the errors; SHARP: largest rms error at which "constant" may be said
# Acceptance, fixed before the rerun: constant world called not constant at most 5%; a variation of half the LRR to SSG difference called not constant
# at least 80% at f = 1; a wrong single quantity named at most 5%. (First version used the largest miss and is replaced: it measured noise.)


def design(b, R):
    """phi (3 numbers) = const + A c"""
    b11, b22, b12 = b
    b33, p = -b11 - b22, -2 * b12
    size = np.sqrt(b11**2 + b22**2 + b33**2 + 2 * b12**2)
    A = np.array([[-p * (b11 - b22), 0, 0, 2 * (1 + R) * b12],
                  [-p * b33, 0, -2 / 3 * b12, 0],
                  [-p * b12, -size / 2, (b11 + b22) / 2, (1 + R) * (b22 - b11) / 2]])
    return np.array([0, 0, .4]), A


def quantities(b, R):
    b11, b22, b12 = b
    return dict(size=np.sqrt(b11**2 + b22**2 + (b11 + b22)**2 + 2 * b12**2), Sk_eps=-1 / (2 * b12), vorticity=1 + R)


def state(R, g1=3.4, g3s=1.3, g4=1.25, g5=.40, g1s=1.8):
    """plausible stresses: SSG's linear part at P/eps = 1"""
    l, m, e = g1 + g1s, (2 - g5 / 2) * (1 + R) - 1, g4 / 2 - 1
    D, E, u = 2 * m / l, -2 / 3 * e / l, .02
    for _ in range(300):
        u = max((4 / 15 + g3s * np.sqrt(D * D / 2 + 1.5 * E * E + 2 * u) / 2 - 2 / l * (m * m - e * e / 3)) / (2 * l), 1e-4)
    return np.array([(E + D) / 2, (E - D) / 2, -np.sqrt(u)])


def fit(y, parts, cov):
    """Weighted least squares over the states. parts: (const, A) per state. Returns coefficients, chi2, misses."""
    N, r, W = 0, 0, [np.linalg.inv(c) for c in cov]
    for yi, (k, A), w in zip(y, parts, W):
        N, r = N + A.T @ w @ A, r + A.T @ w @ (yi - k)
    c = np.linalg.pinv(N) @ r
    miss = np.array([yi - k - A @ c for yi, (k, A) in zip(y, parts)])
    return c, sum(m @ w @ m for m, w in zip(miss, W)), miss


def covariance(b, R, c, f, build):
    """errors of the pressure numbers plus those of b carried through the model at coefficients c"""
    J = np.array([(sum((lambda k, A: (k, A @ c))(*build(b + d, R))) - sum((lambda k, A: (k, A @ c))(*build(b - d, R)))) / 2e-4 for d in 1e-4 * np.eye(3)]).T
    v = (f * EP)**2 * np.diag([2, 1, 1]) + SYS**2 * np.eye(3)
    return v + J @ np.diag((f * EB)**2) @ J.T


def judge(y, b, R, f, build, start):
    c = start
    for _ in range(3):
        cov = [covariance(bi, Ri, c, f, build) for bi, Ri in zip(b, R)]
        c, x2, miss = fit(y, [build(bi, Ri) for bi, Ri in zip(b, R)], cov)
    dof = 3 * len(R) - len(c)
    noise = np.sqrt(np.mean([np.diag(v).mean() for v in cov]))
    excess = np.sqrt(max((miss**2).mean() - noise**2 * dof / (3 * len(R)), 0))
    return chi2.sf(x2, dof), excess, noise


def varying(q):
    """every coefficient a straight line in the quantity q"""
    def build(b, R):
        k, A = design(b, R)
        return k, np.hstack([A, A * quantities(b, R)[q]])
    return build


def read(y, b, R, f):
    pv, excess, noise = judge(y, b, R, f, design, MID)
    if pv > P_KEEP and noise <= SHARP:
        return "constant", None
    if not (pv < P_REJECT and excess >= MATTERS):
        return "no conclusion", None
    return "not constant", [q for q in ("size", "Sk_eps", "vorticity") if judge(y, b, R, f, varying(q), np.append(MID, 0 * MID))[0] > P_KEEP]


def world(kind, amp, f, rng, R=STATES):
    b = np.array([state(r) for r in R]) + rng.normal(0, 1, (len(R), 3)) * [.03, .03, .01]
    z = np.where(np.asarray(R) == 0)[0]
    b[z[1]] = b[z[0]]                                  # the two boxes at R = 0 share their true state
    b[:, 2] = np.minimum(b[:, 2], -.05)
    base = (SSG, LRR, MID)[rng.integers(3)]
    if kind == "constant":
        s = np.zeros(len(R))
    elif kind == "none of them":                       # follows something not measured
        s = np.sin(2 * np.pi * (R - R.min()) / np.ptp(R) + rng.uniform(0, 2 * np.pi)) / 2
    else:
        q = np.array([quantities(bi, ri)[kind] for bi, ri in zip(b, R)])
        s = (q - q.mean()) / np.ptp(q)
    way = np.array([0, *rng.choice([-1, 1], 3)])
    y = np.array([(lambda k, A: k + A @ (base + amp * si * way * GAP))(*design(bi, ri)) for bi, ri, si in zip(b, R, s)])
    y = y + rng.normal(0, 1, y.shape) * f * EP * np.array([np.sqrt(2), 1, 1]) + rng.normal(0, SYS, y.shape)
    return y, b + rng.normal(0, 1, b.shape) * f * EB, R


if __name__ == "__main__":
    print("1. Identifiability of the four rapid coefficients (g1s, g3s, g4, g5); one stationary state gives three numbers")
    for name, R in (("R = 0", [0.]), ("R = 0, -0.5", [0., -.5]), ("R = 0, -1", [0., -1.]), ("R = 0, -0.5, -1", [0., -.5, -1.]), ("the seven states", STATES)):
        s = np.linalg.svd(np.vstack([design(state(r), r)[1] * GAP for r in R]), compute_uv=False)
        s = np.append(s, np.zeros(4 - len(s))) if len(s) < 4 else s
        print(f"   {name:18s} numbers {3*len(R):2d}, singular values over the LRR to SSG differences: " + " ".join("%.3f" % v for v in s[:4]))
    print("   states used for this, b11 b22 b12 and the candidate quantities (SSG's linear part at P/eps = 1; made up)")
    for r in np.unique(STATES)[::-1]:
        b, q = state(r), quantities(state(r), r)
        print(f"      R {r:+.2f}  " + " ".join("%+.3f" % v for v in b) + "   " + "  ".join(f"{k} {v:.2f}" for k, v in q.items()))
    n = int(os.environ.get("HST_SETS", 200))
    print(f"\n2. Rehearsal of the reading rules, {n} sets per line. f: size of the statistical errors over the targets; size of the variation over LRR to SSG")
    print("   world          size  f     constant  not constant  no conclusion |  if not constant, passes: size only  Sk/eps only  vorticity only  several  none")
    for kind in ("constant", "size", "Sk_eps", "vorticity", "none of them"):
        for amp in ((0.,) if kind == "constant" else (1., .5)):
            for f in (1., 2.):
                rng = np.random.default_rng(1)
                r = [read(*world(kind, amp, f, rng), f) for _ in range(n)]
                c = [v[0] for v in r]
                o = [v[1] for v in r if v[1] is not None]
                one = lambda q: sum(v == [q] for v in o) / n
                print(f"   {kind:13s}  {amp:.1f}  {f:.0f}     {c.count('constant')/n:6.1%}      {c.count('not constant')/n:6.1%}       {c.count('no conclusion')/n:6.1%}   |                          "
                      + "   ".join(f"{v:6.1%}" for v in (one("size"), one("Sk_eps"), one("vorticity"), sum(len(v) > 1 for v in o) / n, sum(len(v) == 0 for v in o) / n)))

    print("\n3. Fewer states (some may not become stationary), f = 1, variation 0.5. Right reading: constant; the quantity alone; none")
    for name, R in (("without +0.10 and -0.50", np.array([0., 0., -.25, -.75, -1.])), ("without -0.75 and -1", np.array([.1, 0., 0., -.25, -.5]))):
        row = []
        for kind, amp in (("constant", 0.), ("vorticity", .5), ("Sk_eps", .5), ("none of them", .5)):
            rng = np.random.default_rng(2)
            q = [read(*world(kind, amp, 1., rng, R), 1.) for _ in range(n)]
            c = [v[0] for v in q]
            right = c.count("constant") if kind == "constant" else sum(v[1] == ([] if kind == "none of them" else [kind]) for v in q)
            wrong = c.count("not constant") if kind == "constant" else sum(v[1] is not None and len(v[1]) == 1 and v[1] != [kind] for v in q)
            row.append(f"{kind}: right {right/n:.0%}, wrong {wrong/n:.1%}")
        print(f"   {name}: " + ";  ".join(row))

    print("\n4. Slow part plus uneven dissipation, L = -g1 x b with x = -2 b12: three numbers and one constant per state; f = 1 and 2")
    lump = lambda b, R: (np.zeros(3), np.array([[-(b[0] - b[1])], [b[0] + b[1]], [-b[2]]]) * -2 * b[2])
    for name, own, drift in (("one g1 for all", 1., 0.), ("g1 changes by 30% over the states", 1., .3), ("b12 lost 30% faster than the rest", 1.3, 0.)):
        for f in (1., 2.):
            rng, c = np.random.default_rng(3), []
            for _ in range(n):
                b = np.array([state(r) for r in STATES]) + rng.normal(0, 1, (7, 3)) * [.03, .03, .01]
                b[:, 2] = np.minimum(b[:, 2], -.05)
                g = rng.uniform(2.5, 4.) * (1 + drift * (STATES - STATES.mean()) / np.ptp(STATES))
                y = np.array([lump(bi, 0)[1][:, 0] * gi * [1, 1, own] for bi, gi in zip(b, g)])
                y = y + rng.normal(0, 1, y.shape) * f * EP * np.array([np.sqrt(2), 1, 1]) + rng.normal(0, SYS, y.shape)
                pv, excess, noise = judge(y, b + rng.normal(0, 1, b.shape) * f * EB, STATES, f, lump, np.array([3.2]))
                c.append("constant" if pv > P_KEEP and noise <= SHARP else "not constant" if pv < P_REJECT and excess >= MATTERS else "no conclusion")
            print(f"   {name:36s} f {f:.0f}: constant {c.count('constant')/n:4.0%}, not constant {c.count('not constant')/n:4.0%}, no conclusion {c.count('no conclusion')/n:4.0%}")

    print("\n5. Averaging time for the error targets, if box averages fluctuate as assumed here and decorrelate over 20 shear times (assumptions, from memory)")
    for name, s, e in (("b11", .05, EB[0]), ("b22", .03, EB[1]), ("b12", .02, EB[2]), ("a pressure number", .03, EP)):
        print(f"   {name:18s} fluctuation {s:.3f}, target {e:.3f}: S t = {20*(s/e)**2:5.0f}")
    print("   Size estimate from |uv| = 0.015 (S Lz)^2, S k/eps = 3.5, box 3:2:1, spacing 2 eta (3 eta along x), 3/2 rule:")
    for Rez in (1000, 2000):
        eta = (Rez**-3 / .015)**.25
        N = [int(np.ceil(1.5 * L / (a * eta) / 16) * 16) for L, a in ((3, 3), (2, 2), (1, 2))]
        print(f"      S Lz^2/nu {Rez}: Re_lambda {np.sqrt(20/3*.0525**2/.015*Rez):.0f}, grid {N[0]} x {N[1]} x {N[2]} = {np.prod(N)/1e6:.2f} million points")

