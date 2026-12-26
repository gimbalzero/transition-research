"""The theory's readings for one set. python predict.py N nu T nlag S SPECTRUM_GLOB OUT.npz SUB CLOCK : age step T/nlag/SUB, all forgetting CLOCK times as fast at small ages; uses the mean unsheared energy spectrum of the windows at their start, nothing else of them.
Out: for every way the arrays odd [reading, lag, 3] and even [reading, lag] as fractions of the way's own unsheared start, and base [reading, lag]; readings: trios L M E S, then single swirls by size."""
import glob, sys
import numpy as np
from sheory import Sheory
SH = ((2.5, 5.0), (5.0, 8.0), (8.0, 12.7), (16.0, 32.0))


def spectrum(th, files):
    U = np.mean([np.load(f)["spec"] for f in files], 0)[:th.K2 + 1] / np.maximum(th.cnt, 1); U[0] = 0; return U


def predict(th, U, S, T, nlag, ways, sub=1, clock=1.0, top=None, npast=None, ndir=10):
    """clock: the unsheared energies in h multiplied by clock^2 (a control: how much does an answer hang on the theory's own speed of forgetting?)"""
    t = np.linspace(0, T, nlag * sub + 1); V = U * clock**2; H = th.rates0(V, t); out = {}; part = {}
    if "1cX" in ways: from partners import Partners; part = Partners(th, V, S, T, nlag * sub + 1, npast or nlag * sub, ndir); part.run(say=False); print("partners done", flush=True)
    for w in ways:
        o = {}
        for i, s in enumerate((S, -S, 0.0)):
            G = part.answers()[i] if w == "1cX" and s else th.answers(V, s, t, "size" if w in ("1cX", "fresh") else w, H)
            G = (th.fresh(G, V, s, t, H) if w == "fresh" and s else G)[::sub]; tt = t[::sub]
            o[s] = np.stack([np.pad(th.trio(c, G, s, tt, U), ((0, 0), (0, 1))) if w != "fresh" and c != "S" else np.full((len(tt), 4), np.nan) for c in "LMES"] + [th.singles(G, U, a, top if (a == 16.0 and top) else b) for a, b in SH])
        st = o[0.0][:, :1, :1]; out[w] = {"odd": (o[S] - o[-S])[..., 1:] / (2 * S) / st, "even": (o[S] + o[-S] - 2 * o[0.0])[..., 0] / (2 * S * S) / st[..., 0], "base": o[0.0][..., 0] / st[..., 0], "start": st[..., 0, 0]}; print(w, "done", flush=True)
    return t[::sub], out


if __name__ == "__main__":
    N, nu, T, nlag, S, sub, clock = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[8]), float(sys.argv[9])
    th = Sheory(N, nu); U = spectrum(th, sorted(f for f in glob.glob(sys.argv[6]) if ".tmp." not in f)); t, o = predict(th, U, S, T, nlag, ("1cX", "size", "label", "fresh"), sub=sub, clock=clock, top=23.5, npast=5 * sub, ndir=10)
    np.savez(sys.argv[7], t=t, **{w + "_" + k: v for w in o for k, v in o[w].items()})
