"""Copies between walls that share everything uniform along x. Uses ../../walls-by-copies/copies.py.txt unchanged; only the table of signs differs.
arm  true  the flow on the net (M = 1)
     all   every trio signed, one sign per trio of (wave, copy): the pair closure's process as in walls-by-copies
     share |k_x| <= border shared by all copies, unsigned; waves on waves signed, sign from (k_x, copy) of the legs only
     own   as share, but each copy has its own k_x = 0 part and gets the whole push of its own waves (control; border 0)
python share.py checks"""
import os, sys, numpy as np
from pathlib import Path
H = Path(__file__).resolve().parents[2]/"walls-by-copies"
_p = H/"common.py.txt"; exec(open(_p).read().replace("__file__", repr(str(_p))))
def signs(case, M, arm, draw, border):
    K = case.K; kx = np.array([i for i, j in case.net.sig]); sh = abs(kx) <= border + 1e-9; rng = np.random.default_rng([draw, M, 7]); tab = {}
    neg = lambda j: (j + K) % (2*K); I = np.eye(M); out = np.zeros((len(case.trios), M, M*M))
    for t, (k, p, q, _) in enumerate(case.trios):
        if sh[k] or sh[p] or sh[q]:
            if arm == "share" and sh[k]: out[t] = I.ravel()[None]                                   # average push
            else:
                for g in range(M): out[t, g, g*M + g] = M                                          # within one copy, exact
            continue
        for g in range(M):
            for a in range(M):
                for b in range(M):
                    l = ((int(kx[neg(k)]), g), (int(kx[p]), a), (int(kx[q]), b)); x = tuple(sorted(l)); y = tuple(sorted((-i, h) for i, h in l)); key = min(x, y)
                    out[t, g, a*M + b] = tab.setdefault(key, 1. if rng.integers(2) else -1.)
    return out, sh
class Share(cp.Sim):
    def __init__(s, case, M, arm, draw=1, seed=1, border=0):
        super().__init__(case, M, "true" if arm == "true" else draw, seed); s.arm = arm; s.shared = np.zeros(case.K, bool)
        if arm in ("share", "own"):
            sg, sh = signs(case, M, arm, draw, border); s.keep["sg"][:] = sg
            if arm == "share": s.shared = sh[:case.K]
    def set_a(s, a):
        a = a.copy(); a[s.shared] = a[s.shared][:, :, :1]; super().set_a(a)
def field(case, M, seed, E=10.):                                       # random start of energy E, shared part from copy 0
    r = np.random.default_rng([seed, 5]); w = np.exp(-np.r_[np.arange(case.d//2), np.arange(case.d//2)]/3.)[None, :, None]
    x = (r.standard_normal((case.K, case.d, M)) + 1j*r.standard_normal((case.K, case.d, M)))*w; return x*np.sqrt(E/(2*(abs(x)**2).sum()/M))
if __name__ == "__main__" and sys.argv[1:] == ["checks"]:
    import time
    for Mx, a, border in ((2, 1., 0), (4, .5, 0), (4, .5, 1)):
        c = cp.wall_case(90., Mx, 2, 6, 6, a=a, cut=2.0); T = Share(c, 1, "true"); x1 = field(c, 1, 3); T.set_a(x1); T.y[2*T.sz:] = 0; r0 = T.rhs(True)
        print("net kx %g..%g, border %d: %d waves, %d trios" % (a, a*Mx, border, c.K, len(c.trios)))
        for arm in ("share", "own"):
            for M in (1, 4):
                s = Share(c, M, arm, 2, border=border); s.set_a(field(c, M, 3)); r = s.rhs(True); N = (r[:s.sz] + 1j*r[s.sz:2*s.sz]).reshape(c.K, c.d, M); A = s.a
                pay = 2*(A.conj()*N).real.sum()/M; tot = 2*abs(A.conj()*N).sum()/M; same = abs(N[s.shared] - N[s.shared][:, :, :1]).max() if s.shared.any() else 0
                w = s.a*0 + x1; s.set_a(w); r = s.rhs(True); N = (r[:s.sz] + 1j*r[s.sz:2*s.sz]).reshape(c.K, c.d, M); N0 = (r0[:T.sz] + 1j*r0[T.sz:2*T.sz]).reshape(c.K, c.d, 1); z = np.array([i == 0 for i, j in c.net.hv])
                print("  %-5s M %d: exchange pays %.0e of its size; shared part the same in all copies to %.0e; all copies alike: k_x = 0 rate as in the flow to %.0e" % (arm, M, abs(pay)/tot, same, abs(N[z] - N0[z]).max()/abs(N0[z]).max()))
    for Mx, a, nv in ((2, 1., 8), (4, .5, 8), (2, 1., 12)):
        c = cp.wall_case(90., Mx, 2, nv, nv, a=a)
        for M in (1, 4, 8, 16):
            if M == 16 and Mx == 4: continue
            s = Share(c, M, "share" if M > 1 else "true"); s.set_a(field(c, M, 3)); t = time.time(); s.run(100, .01, 50); print("  cost: kx to %d, %d motions, M %d: %.2f s per unit of time" % (Mx, 2*nv, M, time.time() - t), flush=True)
