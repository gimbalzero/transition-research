"""Made-up outcomes through sizes_read.py; and the hand formula on a small function of signs, all signs counted out"""
import sys, os, io, contextlib, tempfile, itertools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sizes as z, sizes_read as r, numpy as np
g = np.random.default_rng(1); O = [g.choice(9, m, replace=False) for m in (4, 4, 6, 8)]; c = g.normal(size=4)
f = lambda s: 1/(3 + np.tanh(sum(a*s[o].prod() for a, o in zip(c, O))))                  # not a polynomial; only closed sets enter
A = np.array(list(itertools.product((1., -1.), repeat=9))); V = np.array([f(s) for s in A]); size = {}
for k in A: size[int((k < 0).sum())] = size.get(int((k < 0).sum()), 0) + (V*A[:, k < 0].prod(1)).mean()
for p in (.18, .5): pr = np.prod(np.where(A < 0, p/2, 1 - p/2), 1); print("p = %.2f: average over all draws %.12f, by the sizes %.12f" % (p, (pr*V).sum(), sum(x*(1-p)**m for m, x in size.items())))
def fake(d, w, sd, off=0.):
    g = np.random.default_rng(sd); tw = {}
    for j in z.jobs():
        o = r.OLD[j[0]]; p = z.P.get(j[2], 0.); D = -o[1]*o[0]*-1*(1 - sum(x*(1-p)**m for m, x in w.items())); t = 0 if p == 0 else tw.setdefault(j[:4], .0035*g.normal()*(1 if p == 1 else 1.2)); b = z.length(j[2])[1]
        np.savez(os.path.join(d, z.w.key(j) + ".npz"), uv=o[0] + D + t + off*(j[2] == "flip") + .0075*(1 if b == 8 else .65)*g.normal(size=b), E=np.ones(b), bal=1e-4)
for nm, w, kw in (("fours only", {4: 1}, {}), ("sixes only", {6: 1}, {}), ("half fours, half sixes", {4: .5, 6: .5}, {}), ("half fours, half tens", {4: .5, 10: .5}, {}), ("fours 1.5, sixes -.5", {4: 1.5, 6: -.5}, {}), ("fours -.5, sixes 1.5", {4: -.5, 6: 1.5}, {}), ("flipped flow off by .03", {6: 1}, dict(off=.03))):
    out = {}
    for sd in range(20):
        with tempfile.TemporaryDirectory() as d:
            fake(d, w, sd, **kw); s = io.StringIO()
            with contextlib.redirect_stdout(s): r.main(d)
        l = " | ".join(s.getvalue().strip().split("\n")[-2:]); out[l] = out.get(l, 0) + 1
    print("%-26s" % nm + ("\n" + " "*26).join("%2d of 20  %s" % (c, l) for l, c in sorted(out.items(), key=lambda x: -x[1])))
print(s.getvalue())
