"""Exploration, screen-grade, paper only: checks of form 1b's class (src/turbmom/v2_capped.py) for the alive test.  No result of that test is computed or printed here.
Marks, pushed first: reports/turbmom_ops/pieces/exact_motion/page.md (test 3, checks before that run)."""
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.v2_alive import Box, Kept, chain, dag, exact_chain, net, proj, step  # noqa: E402
import turbmom.v2_capped as C  # noqa: E402
from turbmom.v2_capped import Capped, run  # noqa: E402

rng = np.random.default_rng(7)
good = []


def say(text, ok):
    good.append(bool(ok)); print("%-100s %s" % (text, "holds" if ok else "FAILS"))


def random_state(b, k):
    a = rng.normal(size=(b.W, 3, 3)) + 1j * rng.normal(size=(b.W, 3, 3))
    R = proj(k) @ a @ dag(a) @ proj(k)
    return R + R[b.mirror].conj()


k, tri, m = net(2.0)
b = Box(k, tri, 0.02)
R = random_state(b, k) * 1e-3

a, c = Kept(8), Capped(8, twin=True)
for f in (a, c):
    f.begin(b, .1); f.exchange(R, k); f.advance(R, k, k, .1)
x, y = a.exchange(50 * R, k), c.exchange(50 * R, k)                       # averages far above every survivor: nothing to hold
print("largest squared coefficient there %.2f" % c.top)
say("cap never reached: the eighth form's exchange, to rounding", c.top < 1 and abs(x - y).max() < 1e-13 * abs(x).max())

c = Capped(8, twin=True); c.begin(b, .1)
for i in range(5):
    c.exchange(R, k); c.advance(R, k, k, .1)
R2 = random_state(b, k) * 3e-4                                            # another, weaker state: the cap has to act
N = c.exchange(R2, k)
e = np.trace(N, axis1=1, axis2=2).real
low = np.linalg.eigvalsh(R2[None] - c.M @ c.S @ dag(c.M)).min() / np.linalg.eigvalsh(R2).max()
print("largest squared coefficient %.1f, share %.2f, largest M before it is held %.12f" % (c.top, c.last_share, c.size))
say("cap at work: energy of the exchange zero, 1e-12", abs(e.sum()) < 1e-12 * abs(e).sum())
say("cap at work: M <= 1 and M S M <= R, 1e-9", np.linalg.norm(c.M, 2, axis=(-1, -2)).max() < 1 + 1e-9 and low > -1e-9 and c.size < 1 + 1e-9)
say("mirror waves get conjugate maps, exactly", (c.M[:, b.mirror].conj() == c.M).all())
sheared = Box(k, tri, 0.02, 1.0)                                          # wave vectors that move, whole steps
h = Capped(8); h.begin(sheared, .1); Q = R.copy(); worst = 0.0
for i in range(6):
    Q, N = step(sheared, h, Q, i * .1, .1)
    e = np.trace(N, axis1=1, axis2=2).real
    worst = max(worst, abs(e.sum()) / max(abs(e).sum(), 1e-300))
say("moving wave vectors, six steps: energy of the exchange zero, 1e-12", worst < 1e-12)

g = [c.S[:, tri[:, a]] for a in range(3)]
one = np.einsum("jtax,jtby,jtcz,jtxyz->jtabc", *g, c.T, optimize=True)
four = c.legs(c.S, c.T); C.THREADS = 1; single = c.legs(c.S, c.T); C.THREADS = 4
say("compiled product of the three legs: right to 1e-13, the same digits with one thread and four", abs(one - four).max() < 1e-13 * abs(one).max() and np.array_equal(four, single))

S0 = c.S.copy()
c.remap(m)
kn = k.copy(); kn[:, 1] += 2 * kn[:, 0]                                   # where each new wave was before the net was put back
ok = all((np.array_equal(c.S[:, i], S0[:, j]) and np.allclose(k[j], kn[i])) if j >= 0 else not c.S[:, i].any() for i, j in enumerate(m["wave"]))
say("putting the net back moves the survivors with their wave", ok)

fine = []
for q in ((.4, 0, 0), (.8, .5, .5)):                                      # Emeka's P3 for this class
    kc, tc, _ = chain(*q)
    bc = Box(kc, tc, 0.0)
    Rs = np.zeros((bc.W, 3, 3), complex); Rs[:2, 0, 0] = .25
    R0 = random_state(bc, kc); R0[:2] = 0
    A, n = exact_chain(*q, 0.0), 9
    D = np.zeros((3 * n, 3 * n), complex)
    for i in range(n):
        D[3*i:3*i+3, 3*i:3*i+3] = R0[2 + i]
    H = A + A.conj().T
    second = np.trace(H @ A @ D + D @ A.conj().T @ H).real
    f = Capped(4); f.begin(bc, .002); Q = Rs + 1e-9 * R0; got = []
    for i in range(6):
        Q, _ = step(bc, f, Q, 0, .002); Q[:2] = Rs[:2]
        got.append(np.trace(Q[2:11], axis1=1, axis2=2).real.sum() * 1e9)
    g = 2 * (got[2] - np.trace(D).real) / .006**2
    print("   waves %s: exact %.5f, form 1b %.5f, largest squared coefficient - 1: %.1e" % (q, second, g, f.top - 1)); fine.append(abs(g / second - 1) < .02)
say("P3 energy gained from a streak at short time, 2%", all(fine))
with tempfile.TemporaryDirectory() as d:                                  # a small case, numbers not printed
    small = dict(K=1.5, nu=0.05, dt=0.2, memory=2, cycles=3)
    whole = run(None, **small)
    run(d + "/a.npz", **small, stop=1); run(d + "/a.npz", **small, stop=2)
    parts = run(d + "/a.npz", **small)
say("stopped and taken up again twice: bit-identical", all(np.array_equal(x, y) for x, y in zip(whole, parts)))
print("all hold" if all(good) else "NOT all hold")
