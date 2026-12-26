"""Where do the rounds with the cap swing (K2b, T1's push, B = 5, rough net)?  Goes on with full steps from the saved state of the swing and records, round by round, what the cap cuts.  Nothing is tuned.
usage: swing.py state.npz rounds"""
import os
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path[:0] = [__file__.rsplit("/reports/", 1)[0] + "/src", __file__.rsplit("/", 1)[0]]
import turbmom.loglayer as L  # noqa: E402
from turbmom.loglayer import Ages, Exchange, Heights, Memory, Pairs, herm  # noqa: E402
from turbmom.loglayer_rounds import BANDS, Rounds  # noqa: E402


class Cap(L.Cap):
    """the same cap, writing down what it does.  Axes: motions of R (its eigenvectors).  cut[direction]: energy taken from every motion, summed over the march; now: cut motions at every step"""

    def __init__(self, R, border):
        super().__init__(R, border)
        self.vec = [np.linalg.eigh((r + herm(r)) / 2) for r in R]
        self.lost = [np.zeros(len(r)) for r in R]
        self.dirs, self.count = [np.zeros_like(r) for r in R], [[] for r in R]
        self.birth = [1 - np.trace(v.conj().T @ r @ v).real / np.trace(abs(r) * np.eye(len(r))).real for r, (e, v, _) in zip(R, self.axes)]

    def __call__(self, G, R):
        new = super().__call__(G, R)
        for t in range(len(R)):
            d = G[t] @ R[t] @ herm(G[t]) - new[t] @ R[t] @ herm(new[t])
            d = (d + herm(d)) / 2
            v = self.vec[t][1]
            self.lost[t] += np.einsum("an,ab,bn->n", v.conj(), d, v, optimize=True).real
            self.dirs[t] = self.dirs[t] + d
            self.count[t].append(int((np.linalg.eigvalsh(d) > 1e-6 * np.trace(R[t]).real).sum()))
        return new


L.Cap = Cap
np.set_printoptions(precision=3, suppress=True, linewidth=190)
t0 = time.time()
say = lambda s: print(f"{s}   [{time.time()-t0:.0f} s]", flush=True)
h = Heights(0.01, 20, 0.24, 1.2)
P = Pairs(h, 3, dp=0.14, far=0.2, plow=h.yr[0])
X = Exchange(P, Ages(0.01, 0.35, 8), Ages(0.05, 0.35, 800), 0.03, 3, workers=2, low=True)
M = Memory(X, 0.2, True, 1e-6, 2)
go = Rounds(X, M, say=say, htol=1e-3)
y = h.yf
amp = y * np.exp(-y)
T = np.exp(-(y[:, None] - y) ** 2 / 2) * amp[:, None] * amp
T = sum(herm(h.u[c]) @ ((h.w[:, None] * T * h.w) @ h.u[c]) for c in range(3))
z = np.load(sys.argv[1])
R = z["R"]
if "h" in z:                                                             # else h is repeated from nothing (swing_start_R.npz holds R only)
    M.h = z["h"]
go.Q = np.broadcast_to(10 * (T + herm(T)) / 2, R.shape)
kinds = []                                                               # per round and direction: dropped space, taken operator
for n in range(int(sys.argv[2])):
    ev = go.evaluate(R)
    m, c = go.measure(R, ev), M.capped
    say(f"round {n}: I {m['I']:.4f}, off E1 {m['total']:.2f} of production, energy by band of ky {go.cells(R).sum(0)}")
    now = []
    for t in range(len(R)):
        e, v = c.vec[t]
        drop = e <= 1e-6 * e[-1]
        D = c.dirs[t]
        w, u = np.linalg.eigh(D)
        band = np.einsum("bmn,nm->b", go.on, D).real / np.trace(R[t]).real
        main = u[:, w > 0.02 * w[-1]]
        line = f"  direction {P.tin[t]:.2f}: dropped at birth {drop.sum()} of {len(e)} (negative {(e < 0).sum()}, below -1e-4: {(e < -1e-4*e[-1]).sum()}); taken {np.trace(D).real/np.trace(R[t]).real:.4f}, by band {band}; cut motions a step, first five and most {c.count[t][:5]} {max(c.count[t])}"
        for back in (1, 2):
            if n >= back:
                od, om, oD, oe, ov = kinds[n - back][t]
                same = lambda a, b: np.linalg.norm(a.conj().T @ b) ** 2 / max(min(a.shape[1], b.shape[1]), 1)
                line += f"; against {back} back: dropped space shared {same(v[:, drop], od):.2f}, cut space shared {same(main, om):.2f}, taken operator alike {np.vdot(D, oD).real/np.linalg.norm(D)/np.linalg.norm(oD):.2f}"
                big_neg = ov[:, oe < -1e-4 * oe[-1]]
                if big_neg.shape[1]:
                    line += f", what was clearly negative then holds now {np.einsum('an,ab,bn->', big_neg.conj(), R[t], big_neg).real/e[-1]:+.1e} (then {oe[oe < -1e-4*oe[-1]].sum()/oe[-1]:+.1e})"
        say(line)
        now.append((v[:, drop], main, D, e, v))
    kinds.append(now)
    dG = [np.linalg.norm(g[1:]) for g in np.swapaxes(ev[3], 0, 1)]
    say(f"  size of G over ages by direction {np.array(dG)}")
    R, left, used = go.together(R, ev[3], ev, 0.01, 12)
    say(f"  gain and loss together to {left:.1e}")
