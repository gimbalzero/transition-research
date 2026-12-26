"""K4 on a net of B = 100: gain, loss, h (Honorine's ../k4.py, unchanged, imported), and by themselves the memory G and the viscous loss, round field far from the wall.
usage: k4_e.py part d step y1 nt dp far fine Kd ky ...     part: trios | G | visc"""
import copy
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path.insert(0, __file__.rsplit("/", 2)[0])
sys.path.insert(0, __file__.rsplit("/reports/", 1)[0] + "/src")
import k4  # noqa: E402
from turbmom.loglayer import MULT, SYM, Heights, Pairs  # noqa: E402

part = sys.argv[1]
d, step, y1 = (float(a) for a in sys.argv[2:5])
nt, dp, far, fine, Kd = int(sys.argv[5]), *(float(a) for a in sys.argv[6:10])
asked = [float(a) for a in sys.argv[10:]]
h = Heights(float(os.environ.get("Y0", 0.02)), y1, d, step)
plow = lambda: h.yr[0] if os.environ.get("PLOW") == "row" else 5e-3        # PLOW=row: lowest partner at the lowest row
print(f"net: d {d} step {step} to {y1}, heights {h.N}; directions {nt}, dp {dp}, far {far}, fine {fine}, viscous wave number {Kd}", flush=True)


def trios():
    P = Pairs(h, nt, dp=dp, far=far, fine=fine, plow=plow())
    print(f"partner sizes {len(P.lp)}, ratios {P.nl}", flush=True)
    P.gspace = P.pressure_partner(k4.longer(P.p))
    C, D = k4.tables(P, Kd)
    # diagnostics only (not the net as it is): TOP1=1 takes away the program's taper P.top; ANSTOP=x builds the test side's memory from plane waves up to x (k4.py: up to y1)
    if os.environ.get("TOP1"):
        P.top = np.ones_like(P.top)
    keep = k4.vertical
    if os.environ.get("ANSTOP"):
        x = float(os.environ["ANSTOP"])
        k4.vertical = lambda _: (np.arange(-x, x + 0.05, 0.1), np.full(int(round(20 * x)) + 1, 0.1))
    A = k4.answers(h, P)
    k4.vertical = keep
    wide = lambda T: np.repeat(T, nt, 0)
    for ky in asked:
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
            pol = np.array([[kv, -k, 0], [0, 0, K]]).T / K
            grad = 1j * np.array([k, kv, 0.0])
            sg = np.array([(grad[a] * pol[b] + grad[b] * pol[a]) / 2 for a, b in SYM])
            sl = np.array([grad[a] * pol[b] for a in range(2) for b in range(3)])
            e = np.exp(1j * kv * (P.ratio - 1)) * P.wlag * (P.ratio < 2.5)
            m = MULT[:, None]
            got = (np.einsum("ae,abtl,be,l->t", (sg * m).conj(), F[:, :, :, 0], sg * m, e) / (2 * np.pi),
                   np.einsum("ae,abtl,be,l->t", (sg * m).conj(), S[:, :, :, 0], pol, e),
                   2 * np.einsum("ae,abtl,be,l->t", sl.conj(), H[:, :, :, 0], sl, e))
            ref, finer = k4.round_program(k, kv, Kd), k4.round_program(k, kv, Kd, 54, 20)
            Q = k4.spectrum(K, Kd)
            err = [abs(a - b).max() / abs(b) for a, b in zip(got, finer)]
            net, scale = (got[0] + got[1] * Q).real, finer[0] + finer[1] * Q
            print(f"ky {k:6.2f} vertical/k {r}: gain off {err[0]:.2e}  loss off {err[1]:.2e}  h off {err[2]:.2e}  gain+loss*Q off {abs(net - scale).max() / abs(finer[0]):.2e} of gain;"
                  f"  reference 40/16 against 54/20: {max(abs(ref / finer - 1)):.1e}", flush=True)


def memory():
    """G_net = sum over plane waves of (basis coefficients) g(K) (same)^H, as k4.answers builds it; read back through the program's velocity() and tried with plane waves; must give g(K)"""
    base = Pairs(h, nt, dp=dp, far=far, fine=fine, plow=plow())
    for ky in asked:
        p = float(h.yr[np.argmin(abs(h.yr - ky))])
        q = copy.copy(base)
        Lp = h.design(np.array([np.log(p)]))
        q.Rp = h.design(np.log(p) + base.lag)[:, None]
        q.yp = p * base.ratio[None]
        S, S1, S2 = (Lp[m] @ h.CV for m in range(3))
        q.left_dv, q.left_v, q.left_ddv = S + S1, p * S, (S1 + S2) / p
        q.left_w, q.left_wy = Lp[0] @ h.CW, Lp[1] @ h.CW / p
        y = h.yf / p
        out = {}
        for top in (40.0, 80.0, 160.0):                                  # largest vertical wave number of the plane waves the memory is built from
            kv = np.arange(-top, top + 0.05, 0.1)
            w = np.full(len(kv), 0.1)
            E = np.exp(1j * np.outer(y, kv)) * np.exp(-(((y - 1) / float(os.environ.get("WIDTH", 0.75))) ** 8))[:, None]   # WIDTH: diagnostic
            a = np.einsum("cym,y,yk->cmk", h.u.conj(), h.w, E, optimize=True)
            K = np.sqrt(p**2 + kv**2)
            G = np.einsum("cmk,k,cnk->mn", a, k4.g(K) * w / (2 * np.pi) / p, a.conj(), optimize=True)
            out[top] = p * q.velocity(G)[:, :, 0]                        # [3, 3, ratio]
        for r in (0.0, 0.5, 1.0, 2.0):
            k_v = r * p
            K1 = np.hypot(p, k_v)
            pol = np.array([[k_v, -p, 0], [0, 0, K1]]).T / K1
            e = np.exp(1j * k_v * (base.ratio - 1)) * base.wlag * (base.ratio < 2.5)
            line = []
            for top, V in out.items():
                off = abs(np.einsum("as,abl,bs,l->s", pol, V, pol, e) / k4.g(K1) - 1)
                line.append(f"plane waves to {top:.0f}: in-plane {off[0]:.2e} across {off[1]:.2e}")
            print(f"ky {p:6.2f} vertical/k {r}: G = {k4.g(K1):.4e}  off; " + "; ".join(line), flush=True)


def packet(y, y0, kv, kind):
    """../k4_net.py's packet: v (kind 0) or w (kind 1) = envelope exp(i kv y)"""
    b = 0.25 * y0
    a = np.exp(-(((y - y0) / b) ** 2) + 1j * kv * y)
    q = -2 * (y - y0) / b**2 + 1j * kv
    a1, a2 = a * q, a * (q * q - 2 / b**2)
    o = 0 * a
    if kind:
        return np.array([o, o, a]), np.array([o, o, o, o, 0.5j * a, 0.5 * a1])
    return np.array([1j * a1, a, o]), np.array([-a1, a1, o, 0.5j * (a + a2), o, o])


def viscous():
    """round field Q(K) seen through a window at height ky (shell units: wave number 1, height Y = ky y): energy and 2 nu S:S on the net's basis against quadrature, summed over vertical wave numbers"""
    x, w = np.polynomial.legendre.leggauss(4000)
    z, wz = np.polynomial.legendre.leggauss(160)
    for ky in asked:
        Y, ww = ky + ky * x, ky * w
        for top, n in ((np.arcsinh(12 * Kd / 2), 160), (np.arcsinh(16 * Kd / 2), 240)):
            z, wz = np.polynomial.legendre.leggauss(n)
            z = top * (z + 1) / 2
            kvs, wk = 2 * np.sinh(z), wz * top * np.cosh(z)              # kv >= 0, counted twice by symmetry (dropped from the ratio)
            net, ex = np.zeros((2, 2)), np.zeros((2, 2))                   # [energy, viscous] x [kind]
            high = 0.0
            for kv, c_w in zip(kvs, wk):
                r = kv / ky
                weight = c_w * k4.spectrum(np.hypot(ky, kv), Kd)
                for kind in (0, 1):
                    amp2 = 1.0 if kind else 1 / (1 + r * r)
                    u, S = packet(Y, ky, r, kind)
                    c = h.coefficients(packet(h.yf, ky, r, kind)[0][:, :, None])[:, 0]
                    e = (ww * abs(u) ** 2).sum()
                    v = 2 * (ww * Y * MULT[:, None] * abs(S) ** 2).sum()
                    ex[:, kind] += weight * amp2 * np.array([e, v])
                    net[:, kind] += weight * amp2 * np.array([(c.conj() @ c).real, (c.conj() @ h.visc @ c).real])
                    if r > 3:
                        high += weight * amp2 * v
            off = net.sum(1) / ex.sum(1) - 1
            print(f"ky {ky:6.2f}, {n} vertical wave numbers: energy off {off[0]:+.2e}  viscous loss off {off[1]:+.2e}  (viscous loss {ex[1].sum():.6e}; share from vertical/k > 3: {high / ex[1].sum():.3f})", flush=True)


{"trios": trios, "G": memory, "visc": viscous}[part]()
