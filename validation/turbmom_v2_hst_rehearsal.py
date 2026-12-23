"""Plan for our own simulation of stationary uniform shear at R = 0 (two boxes) and R = -1 (reports/turbmom_ops/b1d/v2_hst_plan.md): exact
relations and a rehearsal of the reading rules on made-up statistics. Nothing is simulated, no data file is read.
The first plan's rehearsal (seven states) is in commit 99600705.
S = 1, axes 1 stream, 2 gradient, 3 span; Omega_3 = -R S/2, R = -1 is zero absolute vorticity. Terms over S k; the rapid part includes the Coriolis part.
Raw numbers per state: q = (b11, b22, b12, phi_d, phi_33, phi_12), phi_d = phi_11 - phi_22, phi the rapid part. The budget gives L = slow part - deviator of
dissipation from q exactly, with eps/(S k) = P/(S k) = p = -2 b12. Coefficients c = (g1s, g3s, g4, g5, g1)."""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import fsolve
from scipy.stats import chi2, f as fdist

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


def test(res, q, cov, lin):
    """res(q) = y(q) - A(q) c, both states stacked; lin(q) gives y, A. Least squares with errors of q carried through."""
    c = None
    for _ in range(4):
        y, A = lin(q)
        J = jac(lambda z: (lambda y, A: y - A @ (MID if c is None and A.shape[1] == 4 else np.array([3.]) if c is None else c))(*lin(z)), q)
        V = J @ cov @ J.T
        W = np.linalg.inv(V)
        c = np.linalg.solve(A.T @ W @ A, A.T @ W @ y)
    m, n, k = y - A @ c, len(y), A.shape[1]
    noise = np.sqrt(np.diag(V).mean())
    return chi2.sf(m @ W @ m, n - k), np.sqrt(max((m**2).mean() - noise**2 * (n - k) / n, 0)), noise


def label(p, excess, noise, sharp, matters):
    return "constant" if p > KEEP and noise <= sharp else "varies" if p < REJECT and excess >= matters else "open"


def read_pair(qa, qe, f):
    q = np.concatenate([qa, qe])
    cov = np.diag(np.tile((f * SD)**2 + BOX**2, 2))
    d = lambda z: np.array([-(z[6] + z[7]) + z[0] + z[1], size(z[6:9]) - size(z[:3])])
    cb = np.diag(np.tile(np.append((f * SD[:3])**2 + .003**2, [0, 0, 0]), 2))     # .003: the box error seen in b
    J = jac(d, q)
    V, x = J @ cb @ J.T, d(q)
    one = label(chi2.sf(x @ np.linalg.solve(V, x), 2), np.sqrt((x**2).mean()), np.sqrt(np.diag(V).mean()), SHARP1, MATTERS1)
    rap = lambda z: (np.concatenate([z[3:6] - [0, 0, .4], z[9:12] - [0, 0, .4]]), np.vstack([A_rapid(z[:3], 0.), A_rapid(z[6:9], -1.)]))
    los = lambda z: (np.concatenate([L_of(z[:6], 0.), L_of(z[6:], -1.)]), np.append(L_dir(z[:3]), L_dir(z[6:9]))[:, None])
    return one, *(label(*test(None, q, cov, g), SHARP2, MATTERS2) for g in (rap, los))


def read(q, f):
    """A1 with E and A2 with E must give the same answer, else open"""
    return tuple(a if a == b else "open" for a, b in zip(read_pair(q[0], q[2], f), read_pair(q[1], q[2], f)))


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


def measured(q, f, box, shared, rng):
    own, com = rng.normal(0, 1, q.shape), rng.normal(0, 1, q.shape[1])
    return q + rng.normal(0, 1, q.shape) * f * SD + box * BOX * (com if shared else own)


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
    print(f"\n3. Rehearsal, {n} sets per line; target errors times f; box error times k, own to each state or shared by all")
    print("   outcomes in %: reading 1 (b33, |b|) constant/varies/open; rapid part constant/varies/open; L constant/varies/open")
    cases = [("all constant", 0., 1, 1, 0), ("all constant", 0., 1, 1, 1), ("all constant", 0., 1.4, 1, 0), ("all constant", 0., 1, 2, 0), ("all constant", 0., 1, 2, 1)]
    cases += [(k, a, 1, 1, 0) for k in ("rapid", "L", "L not along b", "both") for a in (1., .5, .25)]
    for kind, amp, f, box, shared in cases:
        rng = np.random.default_rng(1)
        o = [read(measured(world(kind, amp, rng), f, box, shared, rng), f) for _ in range(n)]
        cell = lambda i: "/".join("%3.0f" % (100 * np.mean([v[i] == w for v in o])) for w in ("constant", "varies", "open"))
        right = np.mean([(v[1], v[2]) == {"rapid": ("varies", "constant"), "all constant": ("constant",) * 2, "both": ("varies",) * 2}.get(kind, ("constant", "varies")) for v in o])
        print(f"   {kind:14s} size {amp:.2f}  f {f:.1f}  box {box} {'shared' if shared else 'own   '}  1: {cell(0)}   rapid: {cell(1)}   L: {cell(2)}   both parts right {right:4.0%}")
    print("\n4. Acceptance of a state: no difference between the halves, seven numbers together (Hotelling, blocks of 40 shear times, p > 0.01)")
    for T in (1500, 3000):
        for skew in (0, 1):
            for drift in (0., .5, 1.):
                rng = np.random.default_rng(2)
                print(f"   S t {T}, {'skewed ' if skew else 'normal '} drift of one number {drift:.1f} of its fluctuation: accepted {np.mean([accept(record(T, drift, skew, rng)) for _ in range(300)]):4.0%}")
    print("\n5. Averaging time S t = 20 (fluctuation/target)^2 with fluctuations assumed from memory: "
          + ", ".join(f"{k} {20*(s/e)**2:.0f}" for k, s, e in (("b11", .05, .006), ("b22", .03, .005), ("b12", .02, .003), ("a pressure number", .03, .005))))
