"""Checks of partners.py against sheory.py, dashiell's transfer and paper. python check_partners.py DIR(theory.py)"""
import sys, ctypes
import numpy as np
from sheory import Sheory, expm, P_
from partners import Partners
sys.path.insert(0, sys.argv[1]); import theory as D
bad = 0
def ok(name, v, lim):
    global bad; bad += not v <= lim; print("%-86s %.1e  limit %.0e  %s" % (name, v, lim, "pass" if v <= lim else "FAIL"), flush=True)
N, nu, T, nt = 36, 0.03, 0.36, 7; th = Sheory(N, nu); k = np.maximum(np.sqrt(np.arange(th.K2 + 1)), 1); U = np.maximum(k, 1.5)**(-11 / 3) * np.exp(-3 * k * nu**.75); U[0] = 0; U *= 2 / (U * th.cnt).sum()
S = 0.02; p = Partners(th, U, S, T, nt, 6, 40, (1, 1.7, 2.5, 3.6, 5, 7, 9, 11)); a = p.run(False, False)
# 1 linear source: against the exact linear motion of the averages used in way '1c'
k0 = th.kr; q = th.q[th.rep]; P0 = th.proj(k0); r = U[q][:, None, None] * P0
def lin(S):
    M = np.eye(3) + 0 * P0; n = 60; h = T / n
    for i in range(n): kt = th.waves(S, (i + .5) * h, k0); M = expm(h * (th.lin(kt, S) - nu * (((kt**2).sum(1) - q)[:, None, None]) * np.eye(3))) @ M
    return M @ r @ M.transpose(0, 2, 1)
kt = th.waves(S, T, k0); P = th.proj(kt); x = P @ (lin(S)) @ P - U[q][:, None, None] * P; e = np.abs(x - (p.R(nt - 1, a[-1])[2] - U[q][:, None, None] * P)).max((1, 2))
rel = lambda s: np.abs(x[s] - (p.R(nt - 1, a[-1])[2] - U[q][:, None, None] * P)[s]).max() / np.abs(x[s]).max(); [ok("partners' change by linear motion alone, against exact motion, swirls %g to %g" % c, rel((q >= c[0]**2) & (q < c[1]**2)), 3e-2) for c in ((2, 4), (5, 7), (8, 10))]
# 2 unsheared exchange against Dashiell's transfer, on the steady past of m steps
p = Partners(th, U, S, T, 7, 6, 40, (2.5, 5, 7, 9)); p.t = p.t[:1]; p.run(True, False); old = D.Theory(N, nu); t = np.arange(7) * 0.06; G = np.ascontiguousarray(old.memory(U, np.linspace(0, .36, 49))[:, ::8], np.float32); wt = np.full(7, .06, np.float32); wt[[0, -1]] /= 2; g, l = np.zeros(th.K2 + 1), np.zeros(th.K2 + 1); old.lib.transfer(th.K2, 7, 99, P_(np.ascontiguousarray(U)), P_(G), P_(wt), P_(g), P_(l))
s = [np.unique(th.q[p.pick[p.node == i]], return_counts=True) for i in range(len(p.x))]; av = lambda v: np.array([(v[a] * b).sum() / b.sum() for a, b in s]); ok("unsheared gain against Dashiell's transfer", np.abs(p.gain / av(g) - 1).max(), 2e-2); ok("unsheared loss against Dashiell's transfer", np.abs(-p.loss / av(l * U) - 1).max(), 2e-2)
# 3 energy, all waves of a small box, sheared moment, lopsided averages, random answers
th = Sheory(18, .03); U3 = np.ones(th.K2 + 1); p = Partners(th, U3, 0.9, .3, 4, 0, 4, (2, 4)); p.pick = th.rep.astype(np.int32); k, P, R = p.R(3, np.array([[.4, .4], [-.7, -.7]]))
full = lambda G, R, kb: p.exchange(th.waves(.9, .3, th.l), G, R, kb); g = P; kn = th.waves(.9, .3, th.l); X = full([g, g], [R, R], [kn, kn]); e = (np.trace(X, axis1=2, axis2=3) * th.mult[:, None]).sum(0); ok("energy: gain and loss of all waves cancel, lopsided averages in shear", abs(e.sum()) / abs(e[0]), 1e-5)
print("ALL PASS" if not bad else "%d FAILED" % bad)
