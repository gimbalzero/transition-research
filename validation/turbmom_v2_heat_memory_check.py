"""Exploration, screen-grade: brute-force check of the heat-flux exchange in turbmom_v2_heat_memory.py.
Gaussian fields on all waves |k|^2 <= 5 with a given <u theta*> along a gradient in z; for them d2<u_i theta*>/dt2 at t = 0 is known exactly from the truncated equations,
by differentiating twice (averaged over samples), and must equal the exchange terms with every memory integral set to 1.  Also the energy and the variance exchange, and the part from the gradient.
Pass: every wave shell within 4 standard errors, and the summed size within 3%."""
import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_heat_memory import proj, source_uut, source_uuu  # noqa: E402

ks = np.array([k for k in itertools.product(range(-2, 3), repeat=3) if 0 < sum(x * x for x in k) <= 5], float)
ix = {tuple(k): i for i, k in enumerate(ks.astype(int))}
n = len(ks)
tri = np.array([(ix[tuple(k)], ix[tuple(p)], ix[tuple(k - p)]) for k in ks.astype(int) for p in ks.astype(int) if tuple(k - p) in ix])
neg = np.array([ix[tuple(-k)] for k in ks.astype(int)])
P = proj(ks)
U = lambda k: k ** -2.0
f = lambda k: -0.5 * k ** -3.0
rng = np.random.default_rng(11)
kk = np.sqrt((ks ** 2).sum(1))
Gather = np.zeros((n, len(tri))); Gather[tri[:, 0], np.arange(len(tri))] = 1


def carry(u, b):
    """-i k_j sum u_j(p) b(q); b (samples, waves, comps)"""
    c = np.einsum("tj,stj->st", ks[tri[:, 0]], u[:, tri[:, 1]])
    return -1j * np.einsum("nt,stc->snc", Gather, c[:, :, None] * b[:, tri[:, 2]], optimize=True)


press = lambda a: np.einsum("nij,snj->sni", P, a)


def gauss(S, c):
    a = (rng.normal(size=(S, n, c)) + 1j * rng.normal(size=(S, n, c))) / np.sqrt(2)
    return (a + a[:, neg].conj()) / np.sqrt(2)


def sample(S):
    u = press(gauss(S, 3)) * np.sqrt(U(kk))[None, :, None]
    th = (f(kk) / U(kk))[None, :, None] * u[:, :, 2:3] + 0.4 * gauss(S, 1) / kk[None, :, None]
    G = 0.7                                                                            # mean gradient: theta' gains -G u_z
    u1, t1 = press(carry(u, u)), carry(u, th)
    u2, t2 = press(carry(u1, u) + carry(u, u1)), carry(u1, th) + carry(u, t1)
    F = lambda a, b: a[:, :, 2] * b[:, :, 0].conj()
    flux2 = F(u2, th) + 2 * F(u1, t1) + F(u, t2)
    en2 = ((u2 * u.conj()).sum(2) * 2 + 2 * (u1 * u1.conj()).sum(2))
    va2 = 2 * t2[:, :, 0] * th[:, :, 0].conj() + 2 * np.abs(t1[:, :, 0]) ** 2
    # third derivative, part linear in G and without theta: from theta1 = -G u_z
    g1 = -G * u[:, :, 2:3]; g2 = carry(u, g1) - G * u1[:, :, 2:3]; g3 = carry(u, g2) + 2 * carry(u1, g1) - G * u2[:, :, 2:3]
    flux3 = 3 * F(u2, g1) + 3 * F(u1, g2) + F(u, g3)
    return np.stack([flux2.real, en2.real, va2.real, flux3.real])


k, p, q = (ks[tri[:, i]] for i in range(3))
sumk = lambda a: Gather @ a
uut = sumk(np.einsum("tm,tn,tmn->t", -1j * k, P[tri[:, 0]][:, 2], source_uut(p, q, -k, U, f)[..., 2]) + np.einsum("tj,tj->t", 1j * k, source_uut(k, -p, -q, U, f)[:, 2, :, 2]))
en = sumk(2 * np.einsum("tm,tin,tmni->t", -1j * k, P[tri[:, 0]], source_uuu(p, q, -k, U)))
Qv = lambda a: f(a) ** 2 / U(a)
qk = lambda v: 0.16 / (v ** 2).sum(1) + f(np.sqrt((v ** 2).sum(1))) ** 2 / U(np.sqrt((v ** 2).sum(1))) * proj(v)[:, 2, 2]
F1 = lambda v: proj(v)[:, :, 2] * f(np.sqrt((v ** 2).sum(1)))[:, None]
UU = lambda v: proj(v) * U(np.sqrt((v ** 2).sum(1)))[:, None, None]
# <u_j(p) theta(q) theta(-k)>: all three members feed it, products of two heat fluxes included
from turbmom_v2_heat_memory import M  # noqa: E402
qF = lambda a, v: np.einsum("tm,tm->t", a, F1(v))[:, None]
uth = -1j * (np.einsum("tjmn,tm,tn->tj", M(p), F1(q), F1(k)) + np.einsum("tm,tmj->tj", q, UU(p)) * qk(k)[:, None] + qF(q, k) * F1(p)
             - np.einsum("tm,tmj->tj", k, UU(p)) * qk(q)[:, None] - qF(k, q) * F1(p))
va = sumk(2 * np.einsum("tj,tj->t", -1j * k, uth))
# gradient inside the memory, by hand: theta leg gains -G u_z at rate 1 while the source acts.  T(s) = sigma s + ..., so the third derivative of the flux holds
#   -G * [ L(sigma_uuu, last leg z) ] once from the memory, and the supply -G <u_z u_z> differentiated twice (exchange of energy tensor), and the exchange acting on the flux just gained
G = 0.7
g = lambda a: -G * U(a)
gain = sumk(np.einsum("tm,tn,tmn->t", -1j * k, P[tri[:, 0]][:, 2], source_uuu(p, q, -k, U)[..., 2]) + np.einsum("tj,tj->t", 1j * k, source_uuu(k, -p, -q, U)[:, 2, :, 2]))
onflux = sumk(np.einsum("tm,tn,tmn->t", -1j * k, P[tri[:, 0]][:, 2], source_uut(p, q, -k, U, g)[..., 2]) + np.einsum("tj,tj->t", 1j * k, source_uut(k, -p, -q, U, g)[:, 2, :, 2]))
zz = sumk(2 * np.einsum("tm,tn,tmn->t", -1j * k, P[tri[:, 0]][:, 2], source_uuu(p, q, -k, U)[..., 2]))
third = -G * gain + onflux - G * zz

if __name__ == "__main__":
    B, S = 150, 200
    X = np.array([sample(S).mean(1) for _ in range(B)])
    m, e = X.mean(0), X.std(0) / np.sqrt(B)
    rows = [("heat flux", uut, 0), ("energy", en, 1), ("temperature variance", va, 2), ("heat flux, part made by the gradient during the memory", third, 3)]
    sh = np.rint(kk ** 2).astype(int)
    for name, form, i in rows:
        # shells by |k|^2 and |k_z|
        keys = sorted({(a, abs(int(b))) for a, b in zip(sh, ks[:, 2])})
        w = np.array([[(sh[j] == a) and abs(ks[j, 2]) == b for j in range(n)] for a, b in keys], float)
        M_, F_ = X[:, i] @ w.T, w @ form.real
        mm, ee = M_.mean(0), M_.std(0) / np.sqrt(B)
        dev = np.abs(mm - F_) / np.maximum(ee, 1e-12 + 1e-9 * np.abs(F_).max())
        size = np.abs(mm - F_).sum() / np.abs(F_).sum()
        print("%-55s worst shell %.1f standard errors, summed difference %.1f%% (noise %.1f%%): %s" % (name, dev.max(), 100 * size, 100 * ee.sum() / np.abs(F_).sum(), "holds" if dev.max() < 4 and size < 0.03 else "FAILS"))
