"""Made-up outcomes through where_read.py: known gap shares, the noise of the committed draws"""
import sys, os, io, contextlib, tempfile, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import where, where_read as r
def fake(d, phi, flowoff=0., seed=1):
    g = np.random.default_rng(seed); tw = {}
    for n, s, a, k, h in where.jobs():
        o = r.OLD[n, s]; D = 0 if a == "flow" else o[1]*phi[a]; b = where.batches(s, a); t = 0 if a == "flow" else tw.setdefault((n, s, a, k), .006*g.normal())
        np.savez(os.path.join(d, where.key((n, s, a, k, h))), uv=o[0]*np.exp(D + t + flowoff*(a == "flow") + .012*g.normal(size=b)), E=np.ones(b), bal=1e-4)
base = dict(all=1, streak=.3, others=.98, hub=.25, random=.45, far=.7, near=.15)
for nm, ch, kw in (("as rings are counted", {}, {}), ("others at .9", dict(others=.9), {}), ("streaks special, not enough alone", dict(streak=.9), {}), ("streak trios alone carry it", dict(streak=1, others=.1), {}), ("streaks less", dict(streak=.1), {}), ("half and half", dict(others=.65), {}), ("overshoot", dict(others=-1), {}), ("no gap at all", {k: 0 for k in base}, {}), ("flow off by 3%", {}, dict(flowoff=.03))):
    out = {}
    for sd in range(20):
        with tempfile.TemporaryDirectory() as d:
            fake(d, {**base, **ch}, seed=sd, **kw); f = io.StringIO()
            with contextlib.redirect_stdout(f): r.main(d)
        l = " | ".join(f.getvalue().strip().split("\n")[-3::2]); out[l] = out.get(l, 0) + 1
    print("%-36s" % nm + "\n".join("%s%2d of 20  %s" % (" "*36*(i > 0), c, l) for i, (l, c) in enumerate(sorted(out.items(), key=lambda x: -x[1]))))
