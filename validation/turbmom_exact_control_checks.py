"""Checks of the exact channel cut to few waves (src/turbmom/exact_control.py), before any production run.  Plan: reports/turbmom_ops/push/exact-control/plan.md.
Printed: differences between programs and misses only; no energy, stress, profile or speed of the flow at Re_tau 150.  Under a minute on 4 cores."""
import os
import sys
import tempfile
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from exact_control_run import load, save, word  # noqa: E402
from turbmom import chdns  # noqa: E402
from turbmom.exact_control import Exact, bench_start, draw, herm  # noqa: E402

BAD = []


def line(name, text, ok):
    print("%-4s %s  %s" % (name, "ok  " if ok else "MISS", text), flush=True)
    if not ok:
        BAD.append(name)


small = lambda x: "below 1e-11" if x < 1e-11 else "%.1e" % x  # noqa: E731
BOX = (7, 7, np.pi, np.pi / 2)
s = Exact(*BOX, 28, 30, 1 / 150, 4)
U0, R, miss, (ch, Um, Rb) = bench_start(s)
line("K1", "same waves, same fields as the bench: largest miss of the two bases %s; %d waves (one of each pair), %d fields" % (small(miss), s.nw, s.M), miss < 1e-11)

# K2: linear motion of the program, column by column, against the bench's operator (its own eigenvalues, wave by wave)
lin = Exact(*BOX, 28, 30, 1 / 150, s.M, frame=0.0, swirls=False)
N, _ = lin.rates(np.broadcast_to(np.eye(s.M) + 0j, (s.nw, s.M, s.M)).copy(), U0)
L = N - np.eye(s.M) * lin.lam[:, None]
Lb, worst = ch.linear(Um), 0.0
rng = np.random.default_rng(5)
for m in np.where(s.ix >= 0)[0]:
    o = s.iz[m] * 8 + s.ix[m]
    for p in (1, 2, 3):                                                  # traces of powers: the same operator in two bases
        a, b = np.trace(np.linalg.matrix_power(L[m] / 100, p)), sum(np.trace(np.linalg.matrix_power(Lb[i, o] / 100, p)) for i in (0, 1))
        worst = max(worst, abs(a - b) / max(abs(b), 1))
line("K2", "exact linear operator against the bench's on the start profile, traces of its first three powers: %s" % small(worst), worst < 1e-10)

# K3: energy, trio by trio: three waves that close a triangle, everything else empty
worst, tested = 0.0, 0
place = {(a, b): i for i, (a, b) in enumerate(zip(s.ix, s.iz))}
one = Exact(*BOX, 28, 30, 1 / 150, 1, frame=0.0)
while tested < 40:
    a, b = rng.integers(0, s.nw, 2)
    c = (s.ix[a] + s.ix[b], s.iz[a] + s.iz[b])
    if c not in place or a == b:
        continue
    x = np.zeros((s.nw, s.M, 1), complex)
    i = [a, b, place[c]]
    x[i] = rng.standard_normal((3, s.M, 1)) + 1j * rng.standard_normal((3, s.M, 1))
    N, _ = one.rates(x, np.zeros(30))
    give = 2 * (x[i].conj() * N[i]).real.sum((1, 2))
    worst, tested = max(worst, abs(give.sum()) / np.abs(give).max()), tested + 1
line("K3", "energy handed round inside a trio, sum over the largest share, worst of %d trios: %s" % (tested, small(worst)), worst < 1e-11)
s.c = draw(s, R, 7)
N, g = s.rates(s.c, U0)
gain, lost = 2 * (s.c.conj() * N).real.sum() / s.draws, (g - s.force) @ U0
line("K3b", "energy from the mean flow to the swirls, both sides, all waves: %s" % small(abs(gain + lost) / abs(lost)), abs(gain + lost) < 1e-11 * abs(lost))

# K4: one draw against Bertrand's program, same waves, same polynomials, no plane-average sideways flow (theirs allows 29 functions across the wave, so both use 29)
diff = []
x, wide = Exact(*BOX, 28, 29, 1 / 150, 1, mirror=False), Exact(*BOX, 28, 30, 1 / 150, 1)
full, P = draw(wide, R, 11), (x.f * x.w[:, None]).T @ wide.f             # projection of 30 functions across the wave on theirs
start, U29 = np.concatenate([full[:, :28], P @ full[:, 28:]], 1), P @ U0
his = []
x.c, x.U = start.copy(), U29.copy()
x.set_step(0.00025)                                                      # K6: its own error is then below theirs
for _ in range(400):
    x.step()
ours = x.c, x.U
for dt in (0.001, 0.0005, 0.00025, 0.000125):                            # their step, third order
    x.c, x.U = start, U29
    d = chdns.Channel(150, np.pi, np.pi / 2, 7, 7, 31, frame=8.0)
    B = d.basis
    y, psi, chi = B.y, B.psi, B.chi
    assert np.allclose(y, x.y)

    def over(sim):
        """state of Exact as amplitudes of v and of vorticity across the wall at the points, in Bertrand's order"""
        _, v, _, _, oy, _ = sim.fields(sim.c)
        V, O = (np.zeros((len(y), d.nz, d.nx), complex) for _ in range(2))
        for m in range(sim.nw):
            for A, h in ((V, v), (O, oy)):
                if sim.ix[m] >= 0:
                    A[:, sim.iz[m], sim.ix[m]] = h[m, :, 0]
                if sim.ix[m] <= 0:
                    A[:, -sim.iz[m], -sim.ix[m]] = h[m, :, 0].conj()
        return V, O
    V, O = over(x)
    d.a = np.linalg.lstsq(psi, V.reshape(len(y), -1), rcond=None)[0].reshape(d.a.shape) + 0j
    d.b = np.linalg.lstsq(chi, O.reshape(len(y), -1), rcond=None)[0].reshape(d.b.shape) + 0j
    d.U = np.linalg.lstsq(chi, x.f @ x.U, rcond=None)[0]

    def cut(sim, u, o, H):
        """their exact term, without the plane-average sideways flow that ours leaves out"""
        speed = sim.cross(u, o, H)
        H[2, :, 0, 0] = 0
        return speed
    there = max(np.abs(np.tensordot(psi, d.a, 1) - V).max(), np.abs(np.tensordot(chi, d.b, 1) - O).max())
    for _ in range(int(round(0.1 / dt))):
        d.step(dt=dt, nonlinear=cut)
    x.c, x.U = ours
    V, O = over(x)
    size = lambda A: np.sqrt((np.abs(A) ** 2).sum())                     # noqa: E731
    his.append([np.tensordot(psi, d.a, 1), np.tensordot(chi, d.b, 1), chi @ d.U])
    far = lambda q: max(size(a - b) / size(b) for a, b in zip(q, (V, O, x.f @ x.U)))            # noqa: E731
    diff.append(far(his[-1]))
limit = far([b + (b - a) / 7 for a, b in zip(*his[-2:])])                # their answer at step zero, from their last two steps
line("K4", "one draw against Bertrand's program to t = 0.1, start carried over to %s; largest relative distance of v, vorticity, mean flow at their steps 0.001 and three halvings: %.1e %.1e %.1e %.1e; at their step zero below 1e-6: %s" % (small(there), *diff, limit < 1e-6),
     all(6 < a / b < 10 for a, b in zip(diff, diff[1:])) and limit < 1e-6)

# K5: laminar flow.  Re_tau 20: the parabola stays; small swirls follow exp(L t) of the bench's operator, energy of the draws
from turbmom import v2_bench as BB  # noqa: E402
e = Exact(2, 2, np.pi, np.pi / 2, 12, 14, 1 / 20, 3, mirror=False)
_, Re, _, (c2, _, _) = bench_start(e, 1.0, 2, 2)
lam = np.linalg.solve(e.f.T @ (e.w[:, None] * e.f), e.f.T @ (e.w * 10 * (1 - e.y ** 2)))
e.U, e.c = lam.copy(), 1e-6 * draw(e, Re, 3)
first = e.c.copy()
e.set_step(0.005)
for _ in range(200):
    e.step()
q = Exact(2, 2, np.pi, np.pi / 2, 12, 14, 1 / 20, e.M, mirror=False, swirls=False)
N, _ = q.rates(np.broadcast_to(np.eye(e.M) + 0j, (e.nw, e.M, e.M)).copy(), lam)
grow = BB.expm(N - np.eye(e.M) * q.lam[:, None])
line("K5", "laminar flow, Re_tau 20, to t = 1: change of the parabola %s; small swirls against the exponential of the linear operator %.1e" % (small(np.abs(e.U - lam).max() / np.abs(lam).max()), np.linalg.norm(e.c - grow @ first) / np.linalg.norm(e.c)),
     np.abs(e.U - lam).max() < 1e-9 * np.abs(lam).max() and np.linalg.norm(e.c - grow @ first) < 1e-5 * np.linalg.norm(e.c))
Lb = c2.linear((c2.phi.T * c2.w) @ (10 * (1 - c2.y ** 2)))
worst = max(np.abs(np.sort(np.linalg.eigvals(N[m] - np.diag(q.lam[m])).real)[-3:] - np.sort(np.concatenate([np.linalg.eigvals(Lb[i, e.iz[m] * 3 + e.ix[m]]).real for i in (0, 1)]))[-3:]).max() for m in np.where(e.ix >= 0)[0])
line("K5b", "slowest three decay rates of every wave against the bench's operator: %s" % small(worst), worst < 1e-8)

# K6: order of the time step, full net, common mean flow, 4 draws, to t = 0.1
ends = []
for dt in (0.004, 0.002, 0.001, 0.0005):
    s = Exact(*BOX, 28, 30, 1 / 150, 4)
    s.U, s.c = U0.copy(), draw(s, R, 7)
    s.set_step(dt)
    for _ in range(int(round(0.1 / dt))):
        s.step()
    ends.append(s.c)
d = [np.linalg.norm(a - ends[-1]) / np.linalg.norm(ends[-1]) for a in ends[:-1]]
line("K6", "distance from step 0.0005 at t = 0.1, steps 0.004, 0.002, 0.001: %.1e %.1e %.1e" % tuple(d), d[0] / d[1] > 10 and d[1] / d[2] > 10)

# K7: images.  A draw turned over (y -> -y, z -> -z) moves as the turned draw, on the symmetric mean flow that all share
def image(sim, c):
    out = np.zeros_like(c)
    par = lambda A: np.sign(np.einsum("...ya,...ya,y->...a", A[..., ::-1, :], A, sim.w))            # noqa: E731
    sq, sf = par(sim.q), par(sim.f)
    for m in range(sim.nw):
        a, b = c[m, :28] * -sq[m][:, None], c[m, 28:] * sf[:, None]      # y -> -y: v changes sign and height, u and w height only
        b = -b                                                           # z -> -z: the field across the wave turns, k -> (kx, -kz)
        o, flip = ((-sim.ix[m], sim.iz[m]), True) if sim.iz[m] else ((sim.ix[m], 0), False)
        z = np.concatenate([a, b])
        out[place[o]] = np.conj(z) if flip else z
    return out


s = Exact(*BOX, 28, 30, 1 / 150, 2)
s.c = draw(s, R, 9)
s.c[..., 1] = image(s, s.c)[..., 0]
s.U = U0.copy()
s.set_step(0.002)
for _ in range(25):
    s.step()
far = np.linalg.norm(image(s, s.c)[..., 0] - s.c[..., 1]) / np.linalg.norm(s.c[..., 1])
line("K7", "a draw and its image turned over in y and z, 25 steps: distance %s" % small(far), far < 1e-10)

# K8: the draws have the averages R (4000 draws of a small net), and R is the bench's.  The same seed gives another sample on another class of processor (the eigenvectors
# behind fields and draws come out turned differently), so the distance of <uv>, pure sampling error (1.2 to 3.0% on three), is tested but not printed
b = Exact(2, 2, np.pi, np.pi / 2, 12, 14, 1 / 20, 4000, swirls=False)
_, Rs, _, (cb, _, Rbb) = bench_start(b, 6.0, 2, 2)
b.c = draw(b, Rs, 1)
S = b.c @ herm(b.c) / b.draws
tr = np.einsum("waa->w", Rs).real
z = np.sqrt((np.abs(S - Rs) ** 2).sum((1, 2)) * b.draws) / tr            # expected 1 for each wave
uv = np.abs(b.rates(b.c, np.zeros(14)) and b.uv[: b.ny // 2] - np.interp(b.y[: b.ny // 2], cb.y[: cb.nh], cb.stress(Rbb))).max() / np.abs(cb.stress(Rbb)).max()
line("K8", "4000 draws, averages against R in units of the expected scatter: mean over waves %.2f, largest %.2f; energy of R off by %s; <uv> of the draws within 10%% of the bench's stress: %s" % (z.mean(), z.max(), small(abs(tr.sum() - 6) / 6), uv < 0.1),
     0.8 < z.mean() < 1.2 and z.max() < 1.6 and abs(tr.sum() - 6) < 1e-10 and uv < 0.1)

# K9: stop and resume
with tempfile.TemporaryDirectory() as tmp:
    def run(n, s):
        for _ in range(n):
            s.step()
        return s
    def new():
        s = Exact(2, 2, np.pi, np.pi / 2, 12, 14, 1 / 20, 5)
        s.c, s.U = b.c[..., :5].copy(), 5 * lam
        s.set_step(0.004)
        return s
    whole, half = run(20, new()), run(9, new())
    save(half, Path(tmp) / "x.npz")
    again = new()
    load(again, Path(tmp) / "x.npz")
    run(11, again)
    same = np.array_equal(whole.c, again.c) and np.array_equal(whole.U, again.U) and np.array_equal(whole.track, again.track)
line("K9", "stopped after 9 of 20 steps and resumed: end state and track bit-identical: %s" % same, same)

# K10: budget line on a run with swirls that decay (small net, Re_tau 20)
from exact_control_run import budget  # noqa: E402
s = Exact(2, 2, np.pi, np.pi / 2, 12, 14, 1 / 20, 5)
s.c, s.U = b.c[..., :5].copy(), 5 * lam
s.set_step(0.001)
run(2000, s)
s.finish()
m = budget(np.array(s.track), 1)
line("K10", "energy budget over the work of the driving, two time units: %.1e %.1e" % tuple(m), max(map(abs, m)) < 1e-5)

# K11: the words, on made-up tracks
t = np.arange(0, 20.0001, 0.01)
made = lambda e, u: np.stack([t, e, u, 0 * t, 0 * t, 0 * t, 0 * t + 1], 1)                          # noqa: E731
wave = 1 + 0.03 * np.sin(2 * np.pi * t / 3.3)
flat = np.zeros(20)
cases = [("level with swings", made(3 * wave, 0.6 * wave), flat, "lives for 20 units"), ("falls 4% a unit", made(3 * np.exp(-0.04 * t), 0.6 * np.exp(-0.04 * t)), flat, "still fading"),
         ("grows 3.5% a unit", made(3 * np.exp(0.035 * t), 0.4 * np.exp(0.035 * t)), flat, "still growing"), ("dies", made(6 * np.exp(-0.8 * t), np.exp(-0.8 * t)), flat, "died"),
         ("weak stress", made(3 * wave, 0.05 * wave), flat, "no answer"), ("budget", made(3 * wave, 0.6 * wave), np.r_[0.0, 0.011, np.zeros(18)], "didn't count"),
         ("not a number", made(np.where(t > 12, np.nan, 3.0), 0.6 * wave), flat, "didn't count"), ("at rest", made(3 + 0 * t, 0.6 + 0 * t), flat, "came to rest"),
         ("blows up", made(np.where(t > 12, 2e4, 3.0), 0.6 * wave), flat, "blew up"), ("energy level, stress falls", made(3 * wave, 0.9 * np.exp(-0.05 * t)), flat, "still fading"),
         ("one falls slower than the other grows", made(3 * np.exp(0.05 * t), 0.6 * np.exp(-0.02 * t)), flat, "still fading")]
got = [(n, word(q, 1.0 + 0 * t, b)[0], w) for n, q, b, w in cases]
line("K11", "words on %d made-up tracks: %s" % (len(got), "all as they should be" if all(a == w for _, a, w in got) else [g for g in got if g[1] != g[2]]), all(a == w for _, a, w in got))
print("ALL CHECKS PASS" if not BAD else "MISSED: " + " ".join(BAD))
sys.exit(bool(BAD))
