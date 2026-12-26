"""K2b: do the rounds come back to a known state?  r* is T3's made-up state (viscosity 1/B y), made steady under form 1c's equations by a push Q computed once.  Not form 1c solved: Q isn't zero.
usage: k2b.py d step y0 y1 nt dp far da last B strength cap(0|1) off rounds dt part [save]"""
import os
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path[:0] = [__file__.rsplit("/reports/", 1)[0] + "/src", __file__.rsplit("/", 1)[0]]
from k7 import state  # noqa: E402
from turbmom.loglayer import Ages, Exchange, Heights, Memory, Pairs, herm  # noqa: E402
from turbmom.loglayer_rounds import Rounds  # noqa: E402

if __name__ == "__main__":
    a = sys.argv[1:]
    d, step, y0, y1, dp, far, da, last, B, strength, off, dt, part = (float(a[i]) for i in (0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 12, 14, 15))
    nt, cap, rounds = int(a[4]), a[11] == "1", int(a[13])
    t0 = time.time()
    say = lambda s: print(f"{s}   [{time.time()-t0:.0f} s]", flush=True)
    h = Heights(y0, y1, d, step)
    P = Pairs(h, nt, dp=dp, far=far, plow=h.yr[0])
    ages, clock = Ages(y0, da, last), Ages(0.05, da, last / y0)
    X = Exchange(P, ages, clock, max(0.03, 3 * y0), 3, workers=int(os.environ.get("WORK", "1")))
    M = Memory(X, 1 / B, cap, 1e-6, 2)
    r = state(h, P.tin, strength)
    say("net " + " ".join(a) + f": heights {h.N}, partner sizes {len(P.lp)}, ratios {P.nl}, ages {len(ages.s)}, clock {len(clock.s)}")
    go = Rounds(X, M, say=say, htol=1e-3, hfew=int(os.environ.get("HFEW", "0")) or None)
    ev = go.evaluate(r)
    go.Q = -go.change(r, ev)[0]
    m = go.measure(r, ev)
    E0 = go.cells(r)
    say(f"r*: I {m['I']:.6f} energy {m['energy']:.5f}; with its push off E1 by {m['total']:.1e}; push energy over production {go.cells(go.Q).sum()/(2*m['I']):+.2f}")
    # the start is off in size and in shape: small waves by `off`, large ones by the other sign
    q = h.u.conj(), h.w * np.sqrt(np.maximum(1 + off * np.tanh(2 * np.log(h.yf)), 0.05)), h.u
    D = np.einsum("cya,y,cyb->ab", *q, optimize=True)
    R, m1, done = go.run(D @ r @ herm(D), rounds, dt, part, keep=int(os.environ.get("KEEP", "0")))
    E1 = go.cells(R)
    big = E0 > 1e-3 * E0.sum()
    say(f"{'settled' if done else 'not settled'}: I off r* by {m1['I']/m['I']-1:+.2e}; energy by direction and band off by at most {abs(E1/E0-1)[big].max():.2e}")
