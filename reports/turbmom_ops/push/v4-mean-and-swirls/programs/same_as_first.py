"""The faster program against the first one (copies.py of commit 4fd5cde, saved as copies_old.py in the folder given): same start, same right-hand side, same path over 2 time units."""
import sys, numpy as np, time; sys.path.insert(0, sys.argv[1]); from copies_old import Box as Old; from copies import Box
for N, xm in ((24, False), (32, False), (24, True)):
    o, s = Old(N, .0533, xmean=xm), Box(N, .0533, xmean=xm); K = (N-1)//3; I = np.r_[0:K+1, N-K:N]; cut = lambda a: a[..., I, :, :][..., I, :][..., :K+1]
    a, b = o.random(np.random.default_rng(1), 1 if xm else 9, 1.), s.random(np.random.default_rng(1), 1 if xm else 9, 1.)
    r = abs(cut(o.rhs(a)) - s.rhs(b)).max()/abs(s.rhs(b)).max(); st = abs(cut(a)-b).max()
    t = time.process_time(); [s.step(b, .01) for _ in range(5)]; t1 = (time.process_time()-t)/5; t = time.process_time(); [o.step(a, .01) for _ in range(5)]; t0 = (time.process_time()-t)/5
    for _ in range(50): a, b = o.advance(a, .04), s.advance(b, .04)
    print("N", N, "baseline" if xm else "M = 8", "start %.1e  right side %.1e  after 2 units %.1e  ms a step %.1f was %.1f" % (st, r, abs(cut(a)-b).max()/abs(b).max(), 1e3*t1, 1e3*t0))
