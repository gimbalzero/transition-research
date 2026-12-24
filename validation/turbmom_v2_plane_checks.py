"""Exact checks of src/turbmom/v2_plane.py (fifth form between plane walls), step 1 of reports/turbmom_ops/ideas/v2_first_channel_plan.md.  Made-up states, no flow solved, no data.
Demands written before the run:
 (a) linear part: vorticity modes decay at nu (k^2 + (n pi/2)^2), the slowest v-modes at nu (k^2 + m^2) with m tan m = -k tanh k or m cot m = k coth k (1e-6);
 (b) exchange = the same thing summed triad by triad from the plain definition, own code without transforms (1e-9);   (c) it conserves energy (1e-10 of what is received);
 (d) h Hermitian and non-negative (1e-12);   (e) streaks 5 times stronger change neither h of waves with kx = 0 nor what the cross-flow motion there gets, if nothing varies along x (1e-12);
 (f) no negative energy after 100 steps with shear (1e-12 of the largest);   (added after the first run, which passed (a) to (f): the fading rate against a plain sum in (b), and the control in (e))
 (h) (with the faster code) mirror symmetry 1e-10, single precision 1e-4;   (g) the sum over s gives 1/x: error on the range used (printed; below 1%)."""
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from turbmom.v2_plane import Plane, expsum, herm  # noqa: E402

say = lambda t, e, tol: print("%-78s %s" % (t, "holds" if e < tol else "FAILS (%.1e)" % e))
rng = np.random.default_rng(3)


def state(p, streaky=1.0, only_kx0=False):
    """random smooth positive R with R(-k) = conj R(k)"""
    R = np.zeros((p.nw, p.M, p.M), complex)
    at = {(a, b): m for m, (a, b) in enumerate(zip(p.ix, p.iz))}
    fall = np.r_[np.exp(-0.5 * np.arange(p.M - p.Nd)), np.exp(-0.5 * np.arange(p.Nd))]
    for m in range(p.nw):
        if p.iz[m] == 0 and p.ix[m] < 0:
            continue
        x = (rng.normal(size=(p.M, 4)) + 1j * rng.normal(size=(p.M, 4))) * fall[:, None] / (1 + p.k2[m])
        if only_kx0 and p.ix[m] != 0:
            x = 0 * x
        R[m] = x @ x.conj().T
        if p.iz[m] == 0:
            R[at[-p.ix[m], 0]] = R[m].conj()
    return R


p = Plane(6, 6, 5.0, 3.0, 20, 0.02, ns=6)
L = p.linear(np.zeros(p.Nd))
err = 0
for m in (0, p.nw - 1):
    k = np.sqrt(p.k2[m])
    ev = np.sort(-np.linalg.eigvals(L[m]).real) / p.nu
    f = [lambda x: x * np.sin(x) + k * np.tanh(k) * np.cos(x), lambda x: x * np.cos(x) - k / np.tanh(k) * np.sin(x)]
    ex = [k * k + (n * np.pi / 2) ** 2 for n in (1, 2, 3)] + [k * k + brentq(f[0], np.pi / 2, np.pi) ** 2, k * k + brentq(f[1], np.pi, 1.5 * np.pi) ** 2]
    err = max(err, max(np.abs(ev / e - 1).min() for e in ex))
say("(a) decay of Stokes modes without flow", err, 1e-6)

p = Plane(6, 6, 5.0, 3.0, 5, 0.02, ns=3)
R = state(p)
hh = state(p)[:, :p.Nd, :p.Nd]
p.h = hh
D, Q, hn = p.exchange(R)


def brute(p, R):
    """sum over all pairs of waves, from b_a(k) = sum_{p+q=k} int (d_j F_i)^* u_i u_j;  kernels kept as plain tensors"""
    ny = len(p.y)
    F, dF = {}, {}
    allR, allA = {}, {}
    P = np.einsum("wcna,wnm,wcmb->wab", p.U.conj(), p.h, p.U) + p.stokes
    lam, X = np.linalg.eigh(P)
    T = p.h + p.V[:, :, None] * np.eye(p.Nd)
    le, Y = np.linalg.eigh(T)
    s, g = p.nodes(np.r_[lam.ravel(), le.ravel()])
    for m in range(p.nw):
        for sg in (1, -1):
            c = (lambda a: a) if sg == 1 else np.conj
            key = (sg * p.ix[m], sg * p.iz[m])
            F[key] = c(p.F[m].reshape(3, ny, p.M))
            dF[key] = c(np.stack([d[m] for d in p.dF]))                    # (j, i, y, a)
            allR[key] = c(R[m])
            allA[key] = [c((X[m] * np.exp(-t * lam[m] / 2)) @ X[m].conj().T) for t in s]
    D, Q = np.zeros_like(R), np.zeros_like(R)
    for m in range(p.nw):
        k = (p.ix[m], p.iz[m])
        for a in F:
            b = (k[0] - a[0], k[1] - a[1])
            if b not in F:
                continue
            # coefficient of c_a(p) c_b(q) in b(k), symmetrised over the two factors
            t = np.einsum("jiyn,y,iya,jyb->nab", dF[k].conj(), p.w, F[a], F[b]) + np.einsum("jiyn,y,jya,iyb->nab", dF[k].conj(), p.w, F[a], F[b])
            # and of c_{-a} c_k in b(b)
            na = (-a[0], -a[1])
            u = np.einsum("jiyn,y,iya,jyb->nab", dF[b].conj(), p.w, F[na], F[k]) + np.einsum("jiyn,y,jya,iyb->nab", dF[b].conj(), p.w, F[na], F[k])
            for l, gl in enumerate(g):
                Ak, Aa, Ab = allA[k][l], allA[a][l], allA[b][l]
                Sa, Sb = Aa @ allR[a] @ Aa, Ab @ allR[b] @ Ab
                Q[m] += gl * Ak @ np.einsum("nab,ac,bd,mcd->nm", t, Sa, Sb, t.conj(), optimize=True) @ Ak
                D[m] += gl * Ak @ np.einsum("nab,ac,bd,dcm->nm", t, Sa, Ab @ Ab, u, optimize=True) @ Ak
    return D, Q


Db, Qb = brute(p, R)
say("(b) what is received, against the plain sum over triads", np.abs(Q - Qb).max() / np.abs(Qb).max(), 1e-9)
say("(b) damping, against the plain sum over triads", np.abs(D - Db).max() / np.abs(Db).max(), 1e-9)


def brute_h(p, R, m):
    """h of wave m from its definition: sum over stirrers of <D^H D>, D = e_q (ln L (a.grad) - (a.grad) ln L) A... e_k, q = 0 left out"""
    P = np.einsum("wcna,wnm,wcmb->wab", p.U.conj(), p.h, p.U) + p.stokes
    lam, X = np.linalg.eigh(P)
    le, Y = np.linalg.eigh(p.h + p.V[:, :, None] * np.eye(p.Nd))
    s, g = p.nodes(np.r_[lam.ravel(), le.ravel()])
    out, at = 0, {(a, b): n for n, (a, b) in enumerate(zip(p.ix, p.iz))}

    def get(a, b):
        """index, conjugated or not"""
        return (at[a, b], False) if (a, b) in at else (at[-a, -b], True) if (-a, -b) in at else (None, None)

    for a in range(-p.Kx, p.Kx + 1):
        for b in range(-p.Kz, p.Kz + 1):
            i, ci = get(a, b)
            j, cj = get(p.ix[m] + a, p.iz[m] + b)
            if i is None or j is None:
                continue
            ca, cq = (np.conj if ci else np.array), (np.conj if cj else np.array)
            ev, W = np.linalg.eigh(ca(R[i]))
            for l, gl in enumerate(g):
                A = ca((X[i] * np.exp(-s[l] * lam[i] / 2)) @ X[i].conj().T)
                eq = cq((Y[j] * np.exp(-s[l] * le[j] / 2)) @ Y[j].conj().T)
                ek = (Y[m] * np.exp(-s[l] * le[m] / 2)) @ Y[m].conj().T
                for n in np.nonzero(ev > 1e-13 * ev.max())[0]:                       # R = sum of single fields
                    f = (ca(p.F[i]) @ (A @ W[:, n] * np.sqrt(ev[n]))).reshape(3, -1)
                    G = (p.phi.T * p.w) @ (np.einsum("jy,jyn->yn", f, p.dphi3[m]))
                    C = eq @ (p.lnL[j][:, None] * G - G * p.lnL[m]) @ ek
                    out = out + gl * C.conj().T @ C
    return out


ms = [0, p.nw // 2, p.nw - 1]
hb = [brute_h(p, R, m) for m in ms]
say("(b) fading rate, against the plain sum over stirrers (three waves)", max(np.abs(hn[m] - b).max() / np.abs(b).max() for m, b in zip(ms, hb)), 1e-9)
gain, loss = p.energy(Q), 2 * p.energy(D @ R)
say("(c) energy received = energy given away", abs(gain + loss) / gain, 1e-10)
ev = np.linalg.eigvalsh(hn)
say("(d) h Hermitian and non-negative", max(-ev.min() / ev.max(), np.abs(hn - herm(hn)).max() / np.abs(hn).max()), 1e-12)

p.h = 0 * p.h
z = p.ix == 0
R0 = state(p, only_kx0=True)
nv = p.M - p.Nd
R0[:, :nv, nv:] = 0
R0[:, nv:, :nv] = 0
R5 = R0.copy()
R5[:, nv:, nv:] *= 5
(D1, Q1, h1), (D5, Q5, h5) = p.exchange(R0), p.exchange(R5)
say("(e) stronger streaks don't change h", np.abs((h5 - h1)[z]).max() / np.abs(h1[z]).max(), 1e-12)
c = lambda D, Q, R: (Q + D @ R + herm(D @ R))[z][:, :nv, :nv]
say("(e) stronger streaks don't feed the cross-flow motion", np.abs(c(D5, Q5, R5) - c(D1, Q1, R0)).max() / np.abs(Q1[z][:, :nv, :nv]).max(), 1e-12)

Rb = state(p)
Rc = Rb.copy()
Rc[:, nv:, nv:] *= 5
Rc[:, :nv, nv:] = Rb[:, :nv, nv:] = Rc[:, nv:, :nv] = Rb[:, nv:, :nv] = 0
ha, hc = p.exchange(Rb)[2], p.exchange(Rc)[2]
d = np.abs((hc - ha)[z]).max() / np.abs(ha[z]).max()
print("(e) control that must fail, the same with motion varying along x: %s (h changes by %.0f%%)" % ("fails, as it must" if d > 0.01 else "DOESN'T FAIL", 100 * d))

p = Plane(6, 6, 5.0, 3.0, 7, 0.02, ns=6)
um = (p.phi.T * p.w) @ (10 * (1 - p.y ** 2))
R = state(p)
for _ in range(100):
    R, um = p.step(R, um, 0.01)
ev = np.linalg.eigvalsh(R)
say("(f) no negative energy after 100 steps with shear", -ev.min() / ev.max(), 1e-12)
q = [Plane(6, 6, 5.0, 3.0, 7, 0.02, ns=6, mirror=m, single=o) for m, o in ((False, False), (True, False), (True, True))]
R = state(q[0]) * (q[1].keepF > 0)
for a in q:
    a.h = (state(a)[:, :a.Nd, :a.Nd] if a is q[0] else q[0].h) * (q[1].keepS > 0)
o = [a.exchange(R) for a in q]
dif = lambda a, b: max(np.abs(x - y).max() / np.abs(x).max() for x, y in zip(a, b))
say("(h) using the mirror symmetry of a channel changes nothing", dif(o[0], o[1]), 1e-10)
say("(h) single precision products", dif(o[0], o[2]), 1e-4)
x = np.geomspace(1, 1e4, 400)
for n in (8, 12, 16, 24):
    s, g = expsum(1, 1e4, n)
    e = np.abs((g * np.exp(-np.outer(x, s))).sum(1) * x - 1).max()
    print("(g) %2d values of s over a range of 1e4: worst error in 1/x %.1e" % (n, e), "" if e < 0.01 else " above 1%")
