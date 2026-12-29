"""Made-up runs with a known answer, through share_read.py. ln(arm/flow) of (flow rate, rolls) per arm; noise with a memory of 5 units."""
import tempfile, os, numpy as np, share_read as r
def make(d, v, die=()):
    g = np.random.default_rng(4)
    for net, arms in (("A", ["true_M1", "all_M8", "share_M8", "own_M8", "all_M16", "share_M16", "own_M16"]), ("B", ["true_M1", "all_M8", "share_M8", "share1_M8"]), ("C", ["true_M1", "all_M8", "share_M8"])):
        for a in arms:
            for s in (1, 2):
                n = 1200; x = np.zeros((n, 4)); e = g.normal(size=(n, 4))
                for i in range(1, n): x[i] = .9*x[i-1] + .02*e[i]
                f, ro = v.get(net + a, v.get(a, (0, 0))); R = .5*np.exp(ro + x[:, 1]); S = 3*np.exp(x[:, 2]); W = 2*np.exp(x[:, 3]); z = np.c_[R + S + W, R + S, R, 15*np.exp(f + .2*x[:, 0])]
                if net + a in die: z[700:, :3] *= np.exp(-np.arange(500)/20)[:, None]
                np.savez(os.path.join(d, "%s_%s_s%d.npz" % (net, a, s)), ser=z)
b = {"all_M8": (.2, -.1), "all_M16": (.2, -.1), "share_M8": (.05, -.2), "share_M16": (.05, -.15), "share1_M8": (.06, 0), "own_M8": (.1, 0), "own_M16": (.1, 0)}
C = [("GAIN, HOLD, STANDS", b, (), ("GAIN", "ROLLS HOLD", "STANDS")), ("NO GAIN", {**b, "share_M8": (.18, -.2), "share_M16": (.18, -.15)}, (), ("NO GAIN", "ROLLS HOLD", None)),
     ("an overshoot as large is no gain", {**b, "share_M8": (-.19, 0), "share_M16": (-.19, 0)}, (), ("NO GAIN", None, None)), ("nothing to gain", {**b, "all_M8": (.01, 0), "all_M16": (.01, 0)}, (), ("NOTHING TO GAIN", None, None)),
     ("rolls go as 1/M, own holds", {**b, "share_M8": (.05, np.log(.35)), "share_M16": (.05, np.log(.2))}, (), ("GAIN", "ROLLS STARVED BY SHARING", None)),
     ("rolls lost in own too", {**b, **{k: (.05, np.log(.2)) for k in ("share_M8", "share_M16", "own_M8", "own_M16")}}, (), (None, "ROLLS LOST, NOT SHOWN TO BE BY SHARING", None)),
     ("border moves", {**b, "share1_M8": (.35, 0)}, (), ("GAIN", None, "MOVES")), ("box moves", {**b, "Bshare_M8": (-.1, 0), "Ball_M8": (.2, 0)}, (), (None, None, "MOVES")),
     ("share dies", b, ("Ashare_M16",), ("SHARE DIES", "ROLLS: NOT READ", None)), ("flow dies", b, ("Atrue_M1",), ("NOT RUN", "ROLLS: NOT READ", "NOT READ"))]
for name, v, die, want in C:
    with tempfile.TemporaryDirectory() as d: make(d, v, die); W, ro, di = r.main(d, 150, 50, False)
    got = (W["A", 16], ro, di); print("%-36s %-70s %s" % (name, " | ".join(got), "ok" if all(w is None or w == g for w, g in zip(want, got)) else "WRONG, want %s" % (want,)))
