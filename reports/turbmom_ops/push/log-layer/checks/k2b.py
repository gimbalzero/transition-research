"""K2b: do the rounds come back to a known state?  Not form 1c solved: a push Q isn't zero.
PLAN set: the rounds of plan.md (only the memory held); else my first ones, which hold gain and loss too.
MAKE=0: r* is T3's made-up state, made steady by a push computed once.  MAKE=q: r* is the state that q times the positive push of T1 keeps up, found by the rounds and saved; Q is then computed once from r*.  WHITE: a push that feeds every motion, in place of T1's.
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
    c = float(os.environ.get("CUT", max(0.03, 3 * y0)))
    X = Exchange(P, ages, clock, c or None, 3 if c else 2, workers=int(os.environ.get("WORK", "1")), low="LOW" in os.environ)
    M = Memory(X, 1 / B, cap, 1e-6, 2)
    r = state(h, P.tin, strength)
    say("net " + " ".join(a) + f": heights {h.N}, partner sizes {len(P.lp)}, ratios {P.nl}, ages {len(ages.s)}, clock {len(clock.s)}")
    go = Rounds(X, M, save=os.environ.get("SAVE"), say=say, htol=1e-3, hfew=int(os.environ.get("HFEW", "0")) or None)
    keep = int(os.environ.get("KEEP", "0"))
    q = float(os.environ.get("MAKE", "0"))
    if q:
        y = h.yf
        amp = y * np.exp(-y)
        T = np.exp(-(y[:, None] - y) ** 2 / 2) * amp[:, None] * amp
        T = sum(herm(h.u[c]) @ ((h.w[:, None] * T * h.w) @ h.u[c]) for c in range(3))
        if "WHITE" in os.environ:                                        # a push without memory in height, e^(-y/2): it feeds every motion, fine ones and those at the wall too
            T = np.einsum("cya,y,cyb->ab", h.u.conj(), h.w * np.exp(-y / 2), h.u, optimize=True)
        go.Q = np.broadcast_to(q * (T + herm(T)) / 2, r.shape)
        # way in: from T3's state, first without the cap
        plan, most = "PLAN" in os.environ, int(os.environ.get("MOST", "40"))
        fine = (1e-3, 3e-3, 1e-3)
        if "START" in os.environ:                                        # go on from a saved round
            z = np.load(os.environ["START"])
            r = z["R"]
            if "h" in z:
                M.h = z["h"]
        r, _, done = go.follow_plan(r, most, fine, cap_from=float(os.environ.get("CAPFROM", "0.01")), part=part) if plan else go.run(r, most, dt, part, stop=fine, keep=keep)
        say(f"r* made: settled {done}")
        if os.environ.get("SAVE"):
            np.savez(os.environ["SAVE"] + ".made.npz", R=r, h=M.h)
        if plan and not done:
            say("no known state found: no return tried")
            raise SystemExit
    ev = go.evaluate(r)
    go.Q = None                                                          # change() adds Q: the push that made r* has to be off here, or the new one comes out as zero
    go.Q = -go.change(r, ev)[0]
    assert go.cells(go.Q).sum() > 0.1 * 2 * abs(go.stress(r)), "no push left: this would be the closure by itself, which the plan forbids"
    m = go.measure(r, ev)
    E0 = go.cells(r)
    say(f"r*: I {m['I']:.6f} energy {m['energy']:.5f}; with its push off E1 by {m['total']:.1e}; push energy over production {go.cells(go.Q).sum()/(2*m['I']):+.2f}, its lowest over its highest eigenvalue {min(np.linalg.eigvalsh(a)[0]/np.linalg.eigvalsh(a)[-1] for a in go.Q):+.1e}, of r* {m['low']:+.1e}")
    # the start is off in size and in shape: small waves by `off`, large ones by the other sign
    q = h.u.conj(), h.w * np.sqrt(np.maximum(1 + off * np.tanh(2 * np.log(h.yf)), 0.05)), h.u
    D = np.einsum("cya,y,cyb->ab", *q, optimize=True)
    R = D @ r @ herm(D)
    R, m1, done = go.follow_plan(R, rounds, cap_from=float(os.environ.get("CAPFROM", "0.01")), part=part) if "PLAN" in os.environ else go.run(R, rounds, dt, part, keep=keep)
    E1 = go.cells(R)
    big = E0 > 1e-3 * E0.sum()
    say(f"{'settled' if done else 'not settled'}: I off r* by {m1['I']/m['I']-1:+.2e}; energy by direction and band off by at most {abs(E1/E0-1)[big].max():.2e}")
