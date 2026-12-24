"""Exploration, screen-grade, paper only, no data: can the candidate equation give negative energy?   Page: reports/turbmom_ops/ideas/v2_equation.md, missing item 1.
A wave k that holds no energy can only receive.  What it receives per unit time is a 2 x 2 matrix N over its two helical states; N must have no negative eigenvalue, or the energy of some mixture
of the two goes negative at once.  With the exact turning by spin in all three legs (step 3) and a round surrounding state,
    N_ab = sum over pairs p + q = k of  g_a g_b*  e_p e_q [ 1/(m + i(w_a - w_p - w_q)) + 1/(m - i(w_b - w_p - w_q)) ],     w_s(k) = s 2W cos(angle of k to the axis),  m as in turbmom_v2_breakup_spin.
Remedy known in the literature by type (three-wave memory split between giver and receiver): replace the bracket by  2m/((m + i(w_a - w_pq))(m - i(w_b - w_pq))), positive by construction and
equal to it on the diagonal, so the energy passed down at each size in a round state (the fractions of the spin script) is unchanged.
Demand written before the run: smallest eigenvalue of N >= 0 for every spin and angle, two samples.  A miss kills step 3 as written.  The pairs with a side below 0.2 k are left out (their
share cancels against losses in the full equation); shown for 0.1 as well."""
import numpy as np

Ko = 1.722
c = 0.4918 * np.sqrt(0.75 * Ko)


def helical(k):
    """unit vectors h_s(k), s = +1, -1: i k x h = s |k| h"""
    k = k / np.linalg.norm(k, axis=-1, keepdims=True)
    a = np.where(np.abs(k[..., :1]) < 0.7, np.array([1.0, 0, 0]), np.array([0, 1.0, 0]))
    e1 = np.cross(a, k)
    e1 /= np.linalg.norm(e1, axis=-1, keepdims=True)
    e2 = np.cross(k, e1)
    return {s: (e1 - 1j * s * e2) / np.sqrt(2) for s in (1, -1)}


def matrix(X, angle, low, seed, n=200000):
    rng = np.random.default_rng(seed)
    k = np.array([0, 0, 1.0])
    axis = np.array([np.sin(angle), 0, np.cos(angle)])
    r = np.exp(rng.uniform(np.log(low), np.log(8), n))
    d = rng.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    p = r[:, None] * d
    q = k - p
    qn = np.linalg.norm(q, axis=1)
    ok = qn > low
    p, q, r, qn = p[ok], q[ok], r[ok], qn[ok]
    wt = r ** 3 * r ** (-11 / 3) * qn ** (-11 / 3) / n
    m = c * (1 + r ** (2 / 3) + qn ** (2 / 3))
    hk, hp, hq = helical(k), helical(p), helical(q)
    turn = lambda v, s: s * X * (v @ axis) / np.linalg.norm(v, axis=-1)
    N, M = np.zeros((2, 2), complex), np.zeros((2, 2), complex)
    for sp in (1, -1):
        for sq in (1, -1):
            # nonlinear term P(k) (u x curl u), symmetrised: (sq q - sp p) hp x hq
            f = (sq * qn - sp * r)[:, None] * np.cross(hp[sp], hq[sq])
            g = [f @ hk[s].conj() for s in (1, -1)]
            pq = turn(p, sp) + turn(q, sq)
            z = [m + 1j * (turn(k, s) - pq) for s in (1, -1)]
            for a in (0, 1):
                for b in (0, 1):
                    w = wt * g[a] * g[b].conj()
                    N[a, b] += (w * (1 / z[a] + 1 / z[b].conj())).sum()
                    M[a, b] += (w * 2 * m / (z[a] * z[b].conj())).sum()
    return [np.linalg.eigvalsh((A + A.conj().T) / 2) for A in (N, M)]


worst = {}
print("smallest over largest eigenvalue of what an empty wave receives (negative = negative energy)")
print("   spin X, angle of k:       ", " ".join("%7d" % a for a in (10, 30, 50, 70, 90)))
for low in (0.2, 0.1):
    for X in (0, 1, 3, 10, 30):
        rows = np.array([[matrix(X, np.radians(a), low, s) for a in (10, 30, 50, 70, 90)] for s in (0, 1)])
        ratio = rows[..., 0] / rows[..., 1]
        for name, i in (("as written", 0), ("split    ", 1)):
            print("   X %4g  sides > %.1f  %s" % (X, low, name), " ".join("%7.3f" % v for v in ratio[0, :, i]), "  other sample differs by up to %.3f" % np.abs(ratio[0, :, i] - ratio[1, :, i]).max())
            worst[name] = min(worst.get(name, 1), ratio[..., i].min())
for name, v in worst.items():
    print("demand,", name.strip() + ":", "holds, smallest ratio %.3f" % v if v >= 0 else "FAILS, smallest ratio %.3f" % v)
