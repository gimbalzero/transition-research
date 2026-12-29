"""Made-up runs with a known answer, through share_read.py. ln(arm/flow) of (flow rate, rolls) per arm; noise with a memory of 5 units. Cases 6 to 11 are the gate's."""
import tempfile, os, numpy as np, share_read as r
def make(d, v, die=(), cut=()):
    g = np.random.default_rng(4)
    for net, l in r.RUNS.items():
        for _, a, M in l:
            for s in ("s1", "s2", "s1_h0.005"):
                a_ = "%s_M%d" % (a, M); nm = net + a_ + s
                if "h" in s and (net != "A" or a_ not in ("true_M1", "all_M8", "share_M8")): continue
                n = 2*r.T_END; x = np.zeros((n, 4)); e = g.normal(size=(n, 4))
                for i in range(1, n): x[i] = .9*x[i-1] + .01*e[i]
                f, ro = v.get(net + a_, v.get(a_, (0, 0))); R = .5*np.exp(ro + x[:, 1]); S = 3*np.exp(x[:, 2]); W = 2*np.exp(x[:, 3]); z = np.c_[R + S + W, R + S, R, 15*np.exp(f + .2*x[:, 0])]
                if any(nm.startswith(q) for q in die): z[500:, :3] *= np.exp(-np.arange(n-500)/20)[:, None]
                if any(nm.startswith(q) for q in cut): z = z[:600]
                np.savez(os.path.join(d, "%s_%s_%s.npz" % (net, a_, s)), ser=z)
def V(all_, share, own=None, rs=0., ro=0., **k): o = share if own is None else own; return {"all_M8": (all_, -.1), "all_M16": (all_, -.1), "share_M8": (share, rs), "share_M16": (share, rs), "share1_M8": (share + .002, 0), "own_M8": (o, ro), "own_M16": (o, ro), **k}
L = np.log
C = [("1 nearer by half, all stands", V(.2, .05, .15), {}, ("NEARER BY HALF", "NEARER BY HALF", "HOLD", "STANDS", "GO ON")), ("2 hardly nearer", V(.2, .15), {}, ("NEARER", None, "HOLD", "STANDS", "REPORT ONLY")),
     ("3 same", V(.2, .2), {}, ("SAME", None, None, "NOT READ", "STOP ON")), ("4 overshoot by as much", V(.2, -.2), {}, ("SAME", None, None, "NOT READ", "STOP ON")), ("5 both close", V(.01, .02), {}, ("BOTH CLOSE", None, None, "NOT READ", "REPORT")),
     ("6 all close, share far", V(.04, .4), {}, ("FARTHER", None, None, "NOT READ", "STOP ON")), ("7 farther, nothing moves", V(.1, .3), {}, ("FARTHER", None, None, "NOT READ", "STOP ON")),
     ("8 own = share: not by sharing", V(.4, .1, .1), {}, ("NEARER BY HALF", "SAME", "HOLD", "STANDS", "GO ON")), ("9 45% nearer", V(.4, .22), {}, ("NEARER", None, None, "STANDS", "REPORT ONLY")),
     ("10 a run not finished", V(.2, .05), dict(cut=("Ashare_M16s2",)), ("ARM NOT RUN", None, "NOT READ", None, "REPORT ONLY: not run")), ("11 the flow not finished", V(.2, .05), dict(cut=("Atrue_M1s1",)), ("THE FLOW NOT RUN", None, "NOT READ", None, "REPORT ONLY: not run")),
     ("12 one start dies", V(.2, .05), dict(die=("Ashare_M16s2", "Ashare_M8s2")), ("ARM DIES IN ONE START", None, "NOT READ", None, "REPORT")), ("13 the flow dies", V(.2, .05), dict(die=("Atrue_M1",)), ("THE FLOW DIES", None, "NOT READ", None, "REPORT ONLY: the flow")),
     ("14 rolls as 1/M, own holds", V(.2, .05, share_M8=(.05, L(.35)), share_M16=(.05, L(.2))), {}, ("NEARER BY HALF", None, "STARVED BY SHARING", None, "STOP: rolls below half")), ("15 rolls lost in own too", V(.2, .05, rs=L(.2), ro=L(.2)), {}, (None, None, "LOST, NOT SHOWN TO BE BY SHARING", None, "REPORT ONLY")),
     ("16 border moves", V(.2, .05, share1_M8=(.35, 0)), {}, (None, None, None, "MOVES", "STOP: border")), ("17 box moves", V(.3, .1, Bshare_M8=(-.13, 0)), {}, (None, None, None, "MOVES", "STOP: border")),
     ("18 M changes the word", V(.2, .05, share_M8=(.2, 0)), {}, ("NEARER BY HALF", None, None, None, "REPORT ONLY: unconverged")),
     ("19 share dies everywhere", V(.2, .05), dict(die=("Ashare_", "Bshare_", "Cshare_")), ("ARM DIES", "ARM DIES", "NOT READ", "NOT READ", "STOP ON THESE NETS: an arm dies")), ("20 all dies everywhere", V(.2, .05), dict(die=("Aall", "Ball", "Call")), ("ARM DIES", "SAME", "HOLD", "NOT READ", "STOP ON THESE NETS: an arm dies")),
     ("21 net C not finished", V(.2, .05), dict(cut=("C",)), ("NEARER BY HALF", None, "HOLD", "STANDS", "REPORT ONLY: checks not run: net C")), ("22 half step not finished", V(.2, .05), dict(cut=("Ashare_M8s1_h",)), ("NEARER BY HALF", None, None, None, "REPORT ONLY: checks not run: half")),
     ("23 only the half step dies", V(.2, .05), dict(die=("Ashare_M8s1_h",)), ("NEARER BY HALF", None, None, None, "REPORT ONLY: unconverged"))]
ok = 0
for name, v, k, want in C:
    with tempfile.TemporaryDirectory() as d: make(d, v, **k); w, own, ro, di, bad, act = r.everything(d, False)
    got = (w, own, ro, di, act); good = all(q is None or (g.startswith(q) if i == 4 else g == q) for i, (q, g) in enumerate(zip(want, got))); ok += good; print("%-32s %s  %s" % (name, " | ".join(got) + ("  [" + "; ".join(bad) + "]" if bad else ""), "ok" if good else "WRONG, want %s" % (want,)))
print("%d of %d as expected" % (ok, len(C)))
