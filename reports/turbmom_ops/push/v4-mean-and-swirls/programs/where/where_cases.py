"""Made-up outcomes through where_read.py: known gap shares, the noise of the committed draws"""
import sys, os, io, contextlib, tempfile, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import where, where_read as r
def fake(d, phi, flowoff=0., seed=1):
    g = np.random.default_rng(seed); tw = {}
    for n, s, a, k, h in where.jobs():
        o = r.OLD[n, s]; D = 0 if a == "flow" else o[1]*phi[a]; b = 8 if s == 20 else (12 if a == "flow" else 3); t = 0 if a == "flow" else tw.setdefault((n, s, a, k), .006*g.normal())
        np.savez(os.path.join(d, where.key((n, s, a, k, h))), uv=o[0]*np.exp(D + t + flowoff*(a == "flow") + .012*g.normal(size=b)), E=np.ones(b), bal=1e-4)
base = dict(all=1, streak=.45, others=.98, hub=.45, random=.45, far=.45, near=.45)
for nm, ch, kw in (("spread evenly", {}, {}), ("streaks special, not enough alone", dict(streak=.9), {}), ("streak trios alone carry it", dict(streak=1, others=.1), {}), ("streaks less", dict(streak=.1), {}), ("half and half", dict(others=.65), {}), ("far trios", dict(far=.9, near=.1), {}), ("no gap at all", {k: 0 for k in base}, {}), ("flow off by 3%", {}, dict(flowoff=.03))):
    out = {}
    for sd in range(20):
        with tempfile.TemporaryDirectory() as d:
            fake(d, {**base, **ch}, seed=sd, **kw); f = io.StringIO()
            with contextlib.redirect_stdout(f): r.main(d)
        l = f.getvalue().strip().split("\n")[-1]; out[l] = out.get(l, 0) + 1
    print("%-36s" % nm + "\n".join("%s%2d of 20  %s" % (" "*36*(i > 0), c, l) for i, (l, c) in enumerate(sorted(out.items(), key=lambda x: -x[1]))))
