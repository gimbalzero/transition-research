"""Copy of ../k3.py on the nets of B = 100 (args: d step nt dp far fine y0 y1 age-step cut); partners down to the lowest row; the cut also in part (a).
K3: uniform slip.  State and memory of k5.py.
(a) Partners p << 1/y act as a uniform slip: their gain and loss must cancel, and their part of h must vanish, for every wave k.
(b) A wave with ky << 1 that is itself a uniform slip: the loss must not act on it, and h neither; compared with the same wave given a slope over the same heights.
K6: with u = 0 below the net the same numbers must miss.  """
import sys

import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import k5  # noqa: E402
from k5 import Ages, Exchange, Heights, Pairs, herm, np

d, step, nt, dp, far, fine, y0, y1, da, cut = (float(v) for v in sys.argv[1:11])
h = Heights(y0, y1, d, step)
P = Pairs(h, int(nt), dp=dp, far=far, fine=fine, plow=h.yr[0])
ages, clock = (Ages(a, da, b) for a, b in ((0.02, 12.0), (0.05, 12.0 / h.y[0])))
R, G = k5.state(h, P.tin), k5.memory(h, P.tin, ages, 0.3)
X = Exchange(P, ages, clock, cut or None)
C, K = X.tables(G, R)
near = np.einsum("cya,y,cyb->ab", h.u.conj(), h.w * ((h.yf > 0.3) & (h.yf < 5)), h.u, optimize=True)
size = lambda a: np.sqrt(np.einsum("t,tmn->", P.W.wt, abs(near @ a @ near) ** 2))
print(f"nets d {d} step {step} to {y1}, directions {nt:.0f}, cut in (a) {cut}: heights {h.N}, partner sizes {len(P.lp)}, ages {len(ages.s)}, clock {len(clock.s)}", flush=True)


def exchange(C, K):
    return X.balance(*X.run(C, K), G, R)


F0, S0 = exchange(C, K)
for top in (0.03, 0.01, 0.003):
    slow = (1 / (1 + (P.p / top) ** 6)).astype(np.float32)[:, None]
    F1, S1 = exchange(C * (1 - slow), K)
    g, s = F0 - F1, S0 - S1
    tr = lambda a: 2 * np.einsum("t,tmn,nm->", P.W.wt, a, near).real
    print(f"(a) partners below p y = {top}: gain {size(g+herm(g)):.4e} loss {size(s+herm(s)):.4e} sum {size(g+s+herm(g+s)):.2e}: ratio {size(g+s+herm(g+s))/size(g+herm(g)):.1e} (heights 0.3 < ky < 5);  energy of waves 0.3 < ky < 5: gain {tr(g):.4e}, sum {tr(g+s):+.2e}, ratio {tr(g+s)/tr(g):+.1e}", flush=True)

# (b) M u for u = slip and for u = a slope, tested by a bump at height y1 << 1.  Slow partners mix a slip along the wall at the rate k, as they should: the partners are held to p y > 0.5 or so
F, S = Exchange(P, ages, clock, 0.5, 2)(G, R)
M = np.einsum("a,atmn->tmn", ages.w, S)                                  # on such a slow wave the memory on the right changes nothing
y = h.yf
field = lambda w: h.coefficients(np.stack([0 * w, 0 * w, w])[:, :, None] + 0j)[:, 0]
box = 1 / (1 + (y / 3.0) ** 6)
for y1 in (0.03, 0.06, 0.12, 0.24):
    test = field(np.exp(-0.5 * (np.log(y / y1) / 0.5) ** 2))
    slip, slope = field(box), field(box * np.log(1 + (y / y1)))
    a, b = (np.array([test.conj() @ m @ f for m in M]) for f in (slip, slope))
    print(f"(b) test at ky = {y1}: loss on a slip / loss on a slope, by direction: " + " ".join(f"{abs(p/q):.1e}" for p, q in zip(a, b)), flush=True)
