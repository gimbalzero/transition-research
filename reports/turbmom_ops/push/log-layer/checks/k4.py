"""K4: a round field far from the wall.  Averages Q(K) (1 - KK/K^2) per d3K and a memory g(K) known as functions of the full wave vector, in units of the height y = 1.
Program: partners' tables made from them on the net's own splines, summed over partners, tested with plane waves of vertical wave number kv.  Other side: integrals over |P| and one angle, wave vectors written out.
usage: k4.py d step y1 nt dp far fine Kd ky ...   (Kd: viscous wave number times height)"""
import copy
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path.insert(0, __file__.rsplit("/reports/", 1)[0] + "/src")
from turbmom.loglayer import IDX, MULT, SYM, Heights, Pairs  # noqa: E402

K0, AGE = 6.0, 0.15


def spectrum(K, Kd):
    return K**2 * (K**2 + K0**2) ** (-17 / 6) * np.exp(-1.5 * K / Kd - (K / Kd / 3) ** 2)


g = lambda K: np.exp(-0.5 * AGE * K ** (2 / 3) - 0.3 * (AGE * K ** (2 / 3)) ** 2)
stay = lambda K: 0.5 / K0 ** (2 / 3) / (1 + (K / K0) ** (2 / 3))         # age integral of what the fading sees
proj = lambda P: np.eye(3)[:, :, None] - P[:, None] * P[None] / (P**2).sum(0)


def longer(p):
    """answers and pressures of waves longer than the height feel the wall (images, exp(-2p)): left out on both sides"""
    return p**8 / (p**8 + 4.0**8)


# ---- the other side: integrals over wave vectors
def round_program(k, kv, Kd, n=40, na=16):
    """wave (k, kv, 0): traces over the two directions across it: gain, loss, fading.  Three-dimensional, polar around P = 0"""
    x, w = np.polynomial.legendre.leggauss(n)
    a, wa = np.polynomial.legendre.leggauss(3 * n // 2)
    ph = 2 * np.pi * (np.arange(na) + 0.5) / na
    ed = np.linspace(np.log(0.05), np.log(12 * Kd), 6)
    K = np.hypot(k, kv)
    e1, e2, e3 = np.array([k, kv, 0]) / K, np.array([-kv, k, 0]) / K, np.array([0, 0, 1.0])
    Kv, E = K * e1, np.eye(3) - np.outer(e1, e1)
    out = np.zeros(3)
    for lo, hi in zip(ed[:-1], ed[1:]):
        P, c, f = (m.ravel() for m in np.meshgrid(np.exp((lo + hi) / 2 + (hi - lo) / 2 * x), a, ph, indexing="ij"))
        W = (P**3).reshape(n, -1) * (w * (hi - lo) / 2)[:, None]
        W = (W.reshape(n, len(a), na) * wa[None, :, None]).ravel() * 2 * np.pi / na
        s = np.sqrt(1 - c**2)
        pv = P * (np.outer(e1, c) + np.outer(e2, s * np.cos(f)) + np.outer(e3, s * np.sin(f)))
        qv = Kv[:, None] - pv
        q2 = (qv**2).sum(0)
        q = np.sqrt(q2)
        near = q2 / (q2 + P**2)                                          # trios counted at their smaller partner; gain written symmetric in P and Q
        Pp, Pq = proj(pv), proj(qv)
        Cp, Cq = Pp * spectrum(P, Kd) * g(P), Pq * spectrum(q, Kd) * g(q)
        kk = lambda A: np.einsum("i,ijp,j->p", Kv, A, Kv)
        tr = lambda A: np.einsum("ijp,ij->p", A, E)
        gain = kk(Cp) * tr(Cq) / 2 + kk(Cq) * tr(Cp) / 2 + np.einsum("j,jlp,lm,mip,i->p", Kv, Cp, E, Cq, Kv, optimize=True)
        out[0] += (W * 2 * near * gain).sum()
        # loss: slow partner a on P, the answer c on Q: c_m = -i ans_mn Q_s (a*_s u_n + a*_n u_s), force f_i = -i K_j (a_j c_i + a_i c_j); trace over u and i across K
        ans = Pq * g(q) * longer(np.hypot(qv[0], qv[2]))
        Ca, qe = np.einsum("j,jnp->np", Kv, Cp), E @ qv                  # K_j <a_j a*_n>
        t = np.einsum("sp,sp->p", Ca, qv) * tr(ans) + np.einsum("np,inp,ip->p", Ca, ans, qe, optimize=True)
        t += np.einsum("ij,jsp,sp,k,kip->p", E, Cp, qv, Kv, ans, optimize=True) + np.einsum("ip,inp,k,knp->p", qe, Cp, Kv, ans, optimize=True)
        out[1] -= (W * t).sum()
        out[2] += 2 * (W * np.einsum("ip,ij,jp->p", pv, E, pv) * kk(Pp) * spectrum(P, Kd) * stay(P) / q2 * longer(np.hypot(qv[0], qv[2]))).sum()
    return out


# ---- the program's side
def vertical(Kd):
    n = 1200
    k = np.linspace(-1, 1, 2 * n + 1)
    c = np.arcsinh(14 * Kd / 2.0)
    kv = 2.0 * np.sinh(c * k)
    return kv, 2.0 * np.cosh(c * k) * c / n


def tables(P, Kd):
    """partners at height 1 and y' = ratio, local frame, sizes as they are: averages, slopes for the fading"""
    kv, w = vertical(Kd)
    C, D = np.zeros((1, 3, 3, len(P.p), P.nl), complex), np.zeros((1, 6, 6, len(P.p), P.nl), complex)
    wave = np.exp(1j * np.outer(kv, 1 - P.ratio)) * w[:, None]
    for i, p in enumerate(P.p):
        K = np.sqrt(p**2 + kv**2)
        v = np.array([p + 0 * kv, kv, 0 * kv])
        R = proj(v) * spectrum(K, Kd)
        C[0, :, :, i] = np.einsum("abk,kl->abl", R * g(K), wave)
        s = 1j * np.einsum("ik,jnk->ijnk", v[:2], np.eye(3)[:, :, None] + 0 * R).reshape(6, 3, -1)
        D[0, :, :, i] = np.einsum("ank,nmk,bmk,kl->abl", s, R * stay(K) + 0j, s.conj(), wave, optimize=True)
    return C, D


def answers(h, P):
    """each partner's memory g(K) as a matrix on the net of its own shell, then its answer to a flux, as the program reads it"""
    N, x = h.N, h.lny
    out = np.zeros((1, 3, 6, len(P.p), P.nl), complex)
    kv, w = vertical(P.h.y[-1] / 14)
    for i, p in enumerate(P.p):
        y = h.yf / p                                                     # heights in units of the first height
        near = np.exp(-(((y - 1) / 0.75) ** 8))
        E = np.exp(1j * np.outer(y, kv)) * near[:, None]
        a = np.einsum("cym,y,yk->cmk", h.u.conj(), h.w, E, optimize=True)                        # basis against plane waves
        K = np.sqrt(p**2 + kv**2)
        G = np.einsum("cmk,k,cnk->mn", a, g(K) * w / (2 * np.pi) / p, a.conj(), optimize=True)
        q = copy.copy(P)
        s = slice(i, i + 1)
        q.left_dv, q.left_v, q.left_w, q.Rp, q.yp = P.left_dv[s], P.left_v[s], P.left_w[s], P.Rp[:, s], P.yp[s]
        out[0, :, :, i] = q.answer(G)[:, :, 0] * p**2 * P.top[i] * longer(p)
    return out


if __name__ == "__main__":
    d, step, y1 = (float(a) for a in sys.argv[1:4])
    nt, dp, far, fine, Kd = int(sys.argv[4]), *(float(a) for a in sys.argv[5:9])
    h = Heights(0.02, y1, d, step)
    P = Pairs(h, nt, dp=dp, far=far, fine=fine, plow=5e-3)
    print(f"net: d {d} step {step} to {y1}, heights {h.N}, directions {nt}, partner sizes {len(P.lp)}, ratios {P.nl}; viscous wave number {Kd}", flush=True)
    P.gspace = P.pressure_partner(longer(P.p))
    C, D = tables(P, Kd)
    A = answers(h, P)
    wide = lambda T: np.repeat(T, nt, 0)
    for ky in (float(a) for a in sys.argv[9:]):
        i = np.argmin(abs(h.yr - ky))
        k = h.yr[i]
        q = copy.copy(P)
        q.W = copy.copy(P.W)
        q.W.G = {s: m[:, i:i + 1] for s, m in P.W.G.items()}
        q.W.lk = P.W.lk[i:i + 1]
        F, S = q.trios(wide(C), wide(A))
        H = q.fading(wide(D))
        for r in (0.0, 0.5, 1.0):
            kv = r * k
            K = np.hypot(k, kv)
            pol = np.array([[kv, -k, 0], [0, 0, K]]).T / K               # [component, polarisation]
            grad = 1j * np.array([k, kv, 0.0])
            sg = np.array([(grad[a] * pol[b] + grad[b] * pol[a]) / 2 for a, b in SYM])
            sl = np.array([grad[a] * pol[b] for a in range(2) for b in range(3)])
            e = np.exp(1j * kv * (P.ratio - 1)) * P.wlag * (P.ratio < 2.5)                      # nothing is correlated farther than that
            m = MULT[:, None]
            got = (np.einsum("ae,abtl,be,l->t", (sg * m).conj(), F[:, :, :, 0], sg * m, e) / (2 * np.pi),
                   np.einsum("ae,abtl,be,l->t", (sg * m).conj(), S[:, :, :, 0], pol, e),
                   2 * np.einsum("ae,abtl,be,l->t", sl.conj(), H[:, :, :, 0], sl, e))
            ref, finer = round_program(k, kv, Kd), round_program(k, kv, Kd, 54, 20)
            net = (got[0] + got[1] * spectrum(K, Kd) * 1.0).real
            err = [abs(a - b).max() / abs(b) for a, b in zip(got, ref)]
            scale = ref[0] + ref[1] * spectrum(K, Kd)
            print(f"ky {k:6.2f} vertical/k {r}: gain {ref[0]:.4e} off {err[0]:.1e}  loss {ref[1]:.4e} off {err[1]:.1e}  fading {ref[2]:.4e} off {err[2]:.1e}   gain + loss*Q {scale:+.3e} off {abs(net-scale).max()/abs(ref[0]):.1e} of the gain  (the integrals themselves: {abs(finer/ref-1).max():.0e})", flush=True)
