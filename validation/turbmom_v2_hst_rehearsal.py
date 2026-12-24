"""Plan for our own simulation of stationary uniform shear at R = 0 (two boxes) and R = -1 (reports/turbmom_ops/b1d/v2_hst_plan.md): exact
relations and a rehearsal of the reading rules on made-up statistics. Nothing is simulated, no data file is read.
Earlier versions: seven states in commit 99600705; these states without rules 1 to 7 of the second gate in 97fe8efb.
S = 1, axes 1 stream, 2 gradient, 3 span; Omega_3 = -R S/2, R = -1 is zero absolute vorticity. Terms over S k; the rapid part includes the Coriolis part.
Raw numbers per state: q = (b11, b22, b12, phi_d, phi_33, phi_12), phi_d = phi_11 - phi_22, phi the rapid part. The budget gives L = slow part - deviator of
dissipation from q exactly, with eps/(S k) = P/(S k) = p = -2 b12. Coefficients c = (g1s, g3s, g4, g5, g1)."""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import fsolve
from scipy.stats import f as fdist

SSG, LRR = np.array([1.8, 1.3, 1.25, .40]), np.array([0., 0., 1.945, 1.156])
MID, GAP = (SSG + LRR) / 2, abs(SSG - LRR)
RS = np.array([0., 0., -1.])                              # A1, A2, E
SD = np.array([.006, .005, .003, .005 * 2**.5, .005, .005])  # target statistical errors of q
BOX = np.array([0, 0, 0, .005, .005, .005])               # box and resolution, on the rapid part at given stresses
KEEP, REJECT = .01, .001
SHARP1, MATTERS1 = .015, .020     # reading 1, on b33 and |b|: largest error for "equal"; smallest rms difference for "unequal"
SHARP2, MATTERS2 = .015, .010     # reading 2, over S k: the same for the misfits


def A_rapid(b, R):
    b11, b22, b12 = b
    b33, p, size = -b11 - b22, -2 * b12, np.sqrt(b11**2 + b22**2 + (b11 + b22)**2 + 2 * b12**2)
    return np.array([[-p * (b11 - b22), 0, 0, 2 * (1 + R) * b12], [-p * b33, 0, -2 / 3 * b12, 0],
                     [-p * b12, -size / 2, (b11 + b22) / 2, (1 + R) * (b22 - b11) / 2]])


def rapid(b, R, c):
    return np.array([0, 0, .4]) + A_rapid(b, R) @ c


def L_dir(b):
    return 2 * b[2] * np.array([b[0] - b[1], -b[0] - b[1], b[2]])         # L = g1 * this


def L_of(q, R):
    """from the exact budget of a stationary state"""
    b11, b22, b12, *phi = q
    made = np.array([-4 * (1 + 2 * R) * b12, 0, -2 / 3 - 2 * (1 + R) * b22 + 2 * R * b11])
    return -made - np.array(phi) + np.array([0, 2 / 3 * -2 * b12, 0])


def state(R, c, g1, own=1.):
    """stresses that satisfy the budget; own: factor on the loss of b12"""
    F = lambda b: L_of([*b, *rapid(b, R, c)], R) - g1 * L_dir(b) * [1, 1, own]
    for b0 in ((.18, -.13, -.15), (-.17, .21, -.10), (0, 0, -.2), (-.25, .28, -.2)):
        b, _, ok, _ = fsolve(F, b0, full_output=True)
        e = np.linalg.eigvalsh([[b[0] + 1/3, b[2], 0], [b[2], b[1] + 1/3, 0], [0, 0, 1/3 - b[0] - b[1]]])
        if ok == 1 and -.3 < b[2] < -.04 and e.min() > .01:
            return b
    return None


size = lambda b: np.sqrt(b[0]**2 + b[1]**2 + (b[0] + b[1])**2 + 2 * b[2]**2)


def jac(fun, q):
    return np.array([(fun(q + d) - fun(q - d)) / 2e-5 for d in 1e-5 * np.eye(len(q))]).T


def pval(x2, k, nu):
    """k checks, covariance estimated from nu + 1 blocks (rule 4): Hotelling's form of the F test"""
    return fdist.sf(x2 * (nu - k + 1) / (nu * k), k, nu - k + 1)


def test(q, cov, lin, nu):
    """lin(q) gives y, A for the stacked states. Least squares with the errors of q carried through. Returns p, misfit beyond errors, noise, c."""
    c = None
    for _ in range(4):
        y, A = lin(q)
        c0 = c if c is not None else MID if A.shape[1] == 4 else np.array([3.])
        J = jac(lambda z: (lambda y, A: y - A @ c0)(*lin(z)), q)
        V = J @ cov @ J.T
        W = np.linalg.inv(V)
        c = np.linalg.solve(A.T @ W @ A, A.T @ W @ y)
    m, n, k = y - A @ c, len(y), A.shape[1]
    noise = np.sqrt(np.diag(V).mean())
    return pval(m @ W @ m, n - k, nu), np.sqrt(max((m**2).mean() - noise**2 * (n - k) / n, 0)), noise, c


def label(p, excess, noise, sharp, matters):
    return "constant" if p > KEEP and noise <= sharp else "varies" if p < REJECT and excess >= matters else "open"


BOXB = np.array([.003, .003, .003, 0, 0, 0])              # box error seen in b, used in reading 1
def rap(R):
    return lambda z: (np.concatenate([z[6*i+3:6*i+6] - [0, 0, .4] for i in range(len(R))]), np.vstack([A_rapid(z[6*i:6*i+3], r) for i, r in enumerate(R)]))


def los(z):
    return np.concatenate([L_of(z[:6], 0.), L_of(z[6:], -1.)]), np.append(L_dir(z[:3]), L_dir(z[6:9]))[:, None]


def read_pair(qa, qe, Ca, Ce, ka, ke, nu):
    """Ca, Ce: statistical covariances; ka, ke: box error over the assumed one at each rate"""
    q, Z = np.concatenate([qa, qe]), np.zeros((6, 6))
    stack = lambda box: np.block([[Ca + np.diag((ka * box)**2), Z], [Z, Ce + np.diag((ke * box)**2)]])
    d = lambda z: np.array([-(z[6] + z[7]) + z[0] + z[1], size(z[6:9]) - size(z[:3])])
    J, x = jac(d, q), d(q)
    V = J @ stack(BOXB) @ J.T
    one = label(pval(x @ np.linalg.solve(V, x), 2, nu), np.sqrt((x**2).mean()), np.sqrt(np.diag(V).mean()), SHARP1, MATTERS1)
    return [one] + [label(*test(q, stack(BOX), g, nu)[:3], SHARP2, MATTERS2) for g in (rap((0., -1.)), los)]


def box_factor(q, C, nu):
    """rule 2: 1 unless A1 and A2 differ beyond their statistical errors (joint test on the three rapid misfits, p < 0.01)"""
    Z = np.zeros((18, 18))
    for i in range(3):
        Z[6*i:6*i+6, 6*i:6*i+6] = C[i]
    g = rap(RS)
    c = test(q.ravel(), Z + np.diag(np.tile(BOX**2, 3)), g, nu)[3]           # one set fitted to A1, A2, E
    m = lambda z: (lambda y, A: y - A @ c)(*g(z))
    d = lambda z: m(z)[:3] - m(z)[3:6]
    J, x = jac(d, q.ravel()), d(q.ravel())
    V = J @ Z @ J.T
    if pval(x @ np.linalg.solve(V, x), 3, nu) >= .01:
        return 1.
    return max(1., np.sqrt(max((x**2).mean() - np.diag(V).mean(), 0) / 2) / BOX[3])


def read(q, C, nu):
    """rules 2, 3, 4 and the agreement of A1 with E and A2 with E"""
    k = box_factor(q, C, nu)
    out = []
    a, b = (read_pair(q[i], q[2], C[i], C[2], k, k, nu) for i in (0, 1))
    if "varies" in a + b:
        a2, b2 = (read_pair(q[i], q[2], C[i], C[2], k, 2 * k, nu) for i in (0, 1))
        a, b = ([("open" if u == "varies" and v != "varies" else u) for u, v in zip(x, y)] for x, y in ((a, a2), (b, b2)))
    return [u if u == v else "open" for u, v in zip(a, b)]


NUM = .003                                                # allowed numerical part of the difference between the two grids, per number
def grids_agree(q, Cq, w, Cw, nu):
    d = q - w
    return pval(d @ np.linalg.solve(Cq + Cw + NUM**2 * np.eye(6), d), 6, nu) > .01


def with_mode(q, s, R, T):
    """share s of k in the mode uniform along x and y (no pressure strain); T: one component over the other"""
    b = np.array([T * T, 1, -T]) / (T * T + 1) if R == 0 else np.array([1, T * T, -T]) / (T * T + 1)
    return np.concatenate([(1 - s) * q[:3] + s * (b - [1/3, 1/3, 0]), (1 - s) * q[3:]])


def campaign(true, f, ka, ke, shared, shares, coarse, rng, nu=36):
    """all rules together. ka, ke: true box error over the assumed one; shares: of the mode at R = 0 and -1; coarse: true shift of the coarse grid"""
    com = rng.normal(0, 1, 6)
    meas, C, meas0, C0, ok = [], [], [], [], True
    s = np.array([shares[0], shares[0], shares[1]])
    T = rng.uniform(10, 25)
    for i, q in enumerate(true):
        q = q + (ke if i == 2 else ka) * BOX * (com if shared else rng.normal(0, 1, 6))
        tot = with_mode(q, s[i], RS[i], T)
        e = rng.normal(0, 1, 6) * f * SD
        est = lambda scale: (lambda g: g.T @ g / nu)(rng.normal(0, 1, (nu, 6)) * f * SD * scale)
        meas.append(tot + e); C.append(est(1.))
        meas0.append(q + e / (1 - s[i])); C0.append(C[-1] / (1 - s[i])**2)
        if i != 1:
            ok &= grids_agree(meas[-1], C[-1], tot + coarse * rng.choice([-1, 1], 6) + rng.normal(0, 1, 6) * f * SD, est(1.), nu)
    if not ok:
        return ["open"] * 3
    r = read(np.array(meas), C, nu)
    if s.max() > .10 or abs(shares[0] - shares[1]) > .0501:                  # rule 1: reading 1 has no recipe
        r0 = read(np.array(meas0), C0, nu)
        r = ["open"] + [u if u == v else "open" for u, v in zip(r[1:], r0[1:])]
    return r


def world(kind, amp, rng):
    """true raw numbers of A1, A2, E"""
    while True:
        base, g1 = (SSG, LRR, MID)[rng.integers(3)] + rng.normal(0, .1, 4) * GAP, rng.uniform(2.6, 4.2)
        ce, ge, own = base, g1, 1.
        if kind in ("rapid", "both"):
            ce = base + amp * rng.choice([-1, 1], 4) * GAP
        if kind in ("L", "both"):
            ge = g1 * (1 + amp * rng.choice([-.6, .6]))
        if kind == "L not along b":
            own = 1 + .6 * amp
        s = [state(0., base, g1, own), state(-1., ce, ge, own)]
        if all(v is not None for v in s):
            return np.array([[*s[0], *rapid(s[0], 0., base)]] * 2 + [[*s[1], *rapid(s[1], -1., ce)]])


def accept(x, block=40, alpha=.01):
    """no drift: Hotelling's two-sample test on the halves' block means. x: samples every shear time, columns are the numbers"""
    m = x[:len(x) // block * block].reshape(-1, block, x.shape[1]).mean(1)
    a, b = m[:len(m) // 2], m[len(m) // 2:]
    n1, n2, p = len(a), len(b), x.shape[1]
    S = ((n1 - 1) * np.cov(a.T) + (n2 - 1) * np.cov(b.T)) / (n1 + n2 - 2)
    d = a.mean(0) - b.mean(0)
    t2 = n1 * n2 / (n1 + n2) * d @ np.linalg.solve(S, d)
    return fdist.sf(t2 * (n1 + n2 - p - 1) / (p * (n1 + n2 - 2)), p, n1 + n2 - p - 1) > alpha


def record(T, drift, skew, rng, p=7, tau=10.):
    """correlated samples, one independent sample every 2 tau = 20 shear times; drift: change over the record in units of the fluctuation"""
    e, a = rng.normal(0, 1, (T + 100, p)), np.exp(-1 / tau)
    e = e @ np.linalg.cholesky(.5 * np.eye(p) + .5).T
    x = np.zeros_like(e)
    for i in range(1, len(e)):
        x[i] = a * x[i - 1] + np.sqrt(1 - a * a) * e[i]
    x = np.exp(.7 * x[100:]) / .9 if skew else x[100:]
    return x + drift * np.linspace(0, 1, T)[:, None] * (np.arange(p) == 0)


if __name__ == "__main__":
    n = int(os.environ.get("HST_SETS", 300))
    print("1. If every part is constant, b33 and |b| are the same at R = 0 and -1 (states solved from the full budget)")
    for name, c, g1 in (("SSG's linear part", SSG, 3.4), ("LRR", LRR, 3.6), ("the middle", MID, 3.5)):
        for R in (0., -1.):
            b = state(R, c, g1)
            print(f"   {name:18s} R {R:+.0f}  " + ("no state" if b is None else "b11 b22 b12 " + " ".join("%+.3f" % v for v in b) + f"   b33 {-b[0]-b[1]:+.4f}  |b| {size(b):.4f}  b11 - b22 {b[0]-b[1]:+.3f}, -2/(g1+g1s) {-2/(g1+c[0]):+.3f}"))
    print("\n2. The mode uniform along x and y: v constant, u growing in proportion to S t at R = 0 (the two exchanged at R = -1), times exp(-4 pi^2 S t nu/(S Lz^2))")
    for Rez in (1000,):
        r = 4 * np.pi**2 / Rez
        print(f"   S Lz^2/nu {Rez}: decays at {r:.3f} S in the end, but first grows to {1/(np.e*r):.1f} times the starting v at S t {1/r:.0f}")
    print(f"\n3. Rehearsal of all rules together, {n} sets per line, errors estimated from 37 blocks (75 where f is 0.7: records twice as long). f: errors over targets; box: true box error over the assumed one at R = 0 / -1")
    print("   shares of the mode in % of k at R = 0 / -1; shift: of every number on the coarse grid. Outcomes in %: constant/varies/open")
    std = dict(f=1., ka=1, ke=1, shared=0, shares=(0, 0), coarse=0.)
    cases = [("all constant", 0., d) for d in ({}, dict(shared=1), dict(f=1.4), dict(ka=2, ke=2), dict(ka=2, ke=2, shared=1), dict(ke=2), dict(ke=3), dict(coarse=.005), dict(coarse=.01),
             dict(shares=(.05, .10)), dict(shares=(.10, .05)), dict(shares=(0, .10)), dict(shares=(.10, .20)), dict(shares=(.20, .10)), dict(shares=(.20, .20)))]
    cases += [(k, a, {}) for k in ("rapid", "L", "L not along b", "both") for a in (1., .5, .25)]
    cases += [("rapid", 1., d) for d in (dict(ka=2, ke=2), dict(shares=(.10, .20)), dict(shares=(.20, .10)))] + [("L", 1., d) for d in (dict(ka=2, ke=2), dict(shares=(.10, .20)), dict(shares=(.20, .10)))]
    twice = dict(f=.5**.5, nu=74)                         # records twice as long
    cases += [("all constant", 0., {**twice, **d}) for d in ({}, dict(ka=2, ke=2), dict(ka=2, ke=2, shared=1), dict(ke=3), dict(shares=(.05, .10)), dict(shares=(.10, .05)))]
    cases += [(k, a, twice) for k in ("rapid", "L", "L not along b", "both") for a in (1., .5, .25)]
    for kind, amp, d in cases:
        rng, g = np.random.default_rng(1), {**std, **d}
        o = [campaign(world(kind, amp, rng), rng=rng, **g) for _ in range(n)]
        cell = lambda i: "/".join("%3.0f" % (100 * np.mean([v[i] == w for v in o])) for w in ("constant", "varies", "open"))
        r, l = np.array([v[1] == "varies" for v in o]), np.array([v[2] == "varies" for v in o])
        print(f"   {kind:13s} size {amp:.2f} f {g['f']:.1f} box {g['ka']}/{g['ke']}{' shared' if g['shared'] else '       '} shares {100*g['shares'][0]:2.0f}/{100*g['shares'][1]:2.0f} shift {g['coarse']:.3f}"
              f"  1: {cell(0)}  rapid: {cell(1)}  L: {cell(2)}  any part varies {np.mean(r | l):4.0%}")
    print("\n4. Acceptance of a state: no difference between the halves, seven numbers together (Hotelling, blocks of 40 shear times, p > 0.01)")
    for T in (1500, 3000):
        for skew in (0, 1):
            for drift in (0., .5, 1.):
                rng = np.random.default_rng(2)
                print(f"   S t {T}, {'skewed ' if skew else 'normal '} drift of one number {drift:.1f} of its fluctuation: accepted {np.mean([accept(record(T, drift, skew, rng)) for _ in range(300)]):4.0%}")
    print("\n5. Averaging time S t = 20 (fluctuation/target)^2 with fluctuations assumed from memory: "
          + ", ".join(f"{k} {20*(s/e)**2:.0f}" for k, s, e in (("b11", .05, .006), ("b22", .03, .005), ("b12", .02, .003), ("a pressure number", .03, .005))))
