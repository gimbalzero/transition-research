"""K5: the made-up case of reports/turbmom_ops/push/exact-check/second_code.md with src/turbmom/exact_check.py.
This side was written and committed (7694e8d) before the second program's numbers were seen; the comparison and the finest net (64 modes, ages by 1.07) were added after.
U and R are given; nothing is solved.  SECOND: Benedetta's extrapolated numbers, from a program that shares no code (reports/turbmom_ops/push/exact-check/second_code/).
The page wrote the fading with the pressure at wave k+p beside R_p(y,y').  Averages that don't depend on x and z ask for k-p (or k+p beside conj R_p): the second program found this and gave both."""
import os
import sys
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import exact_check as ec  # noqa: E402
from turbmom.v2_bench import RY, Channel, Even, herm, mean_profile  # noqa: E402

SECOND = {                                                               # T(1,0), T(0,1), T(1,1); B at the heights; the two moments
    ("k-p", "with M"): ((-2.159269, 0.567070, 0.796100), (-0.13772, -0.45360, 0.12057, 0.51886, 0.24422), (-0.039787, 0.009691)),
    ("k-p", "without M"): ((-1.945856, 0.511025, 0.717415), (-0.26071, -0.27813, 1.17636, 0.73102, -0.04038), (-0.179464, -0.026386)),
    ("k+p", "with M"): ((-2.048286, 0.727640, 0.660323), (-0.11386, -0.34766, 0.14707, 0.44363, 0.19539), (-0.041406, 0.005584)),
    ("k+p", "without M"): ((-1.968226, 0.706753, 0.630737), (-0.18711, -0.19223, 0.89854, 0.55321, -0.05764), (-0.137157, -0.020994))}
HEIGHTS = np.array([-0.9, -0.7, -0.5, -0.3, -0.1])


def given(ch):
    """R of the page in the bench's coefficients"""
    y, R = ch.y, np.zeros((2, ch.nw, ch.n, ch.n), complex)
    for w in range(1, ch.nw):
        kx, kz, K2 = ch.kx[w], ch.kz[w], ch.k2[w]
        for j in range(4):
            p = y**j * (1 - y**2) ** 2
            dp = (j * y ** (j - 1) if j else 0) * (1 - y**2) ** 2 - 4 * y ** (j + 1) * (1 - y**2)
            e = y**j * (1 - y**2)
            for f in (np.stack([1j * kx * dp, K2 * p + 0j, 1j * kz * dp]) / K2, np.stack([-1j * kz * e, 0j * e, 1j * kx * e]) / K2**0.5):
                for s in (0, 1):
                    F = np.concatenate([ch.f[s][w], (RY * (1 - 2 * s))[:, None, None] * ch.f[s][w][:, ::-1]], 1)
                    c = np.einsum("cya,cy,y->a", F.conj(), f, ch.w)
                    R[s, w] += 2.0 * 3.0**-j / (1 + K2 / 8) * np.outer(c, c.conj())
    return R


class Uncut(ec.Form1c):
    """the same without the least change M; the projection on the range of R stays"""
    def start(self, ch, Um, R):
        G = super().start(ch, Um, R)
        cap, self.cap = self.cap, self
        self.V, self.maps, self.bad, self.cuts = cap.V, 0, 0, []
        return G

    def __call__(self, G):
        G = G.copy()
        for (s, w), v in self.V.items():
            G[s, w] = v @ (herm(v) @ G[s, w])
        return G


def run(Nv, first, ratio, last, memory):
    ch = Channel(Even(1, 1, np.pi, np.pi / 2), Nv, 1 / 20, 1)
    um, R = mean_profile(ch, lambda y: 5 * (1 - y**4)), given(ch)
    s, d = [0.0, first], first
    while s[-1] < last:
        d = min(d * ratio, 0.04)
        s.append(s[-1] + d)
    s = np.array(sorted({*s, 0.1, 0.3, 1.0}))
    s = np.r_[0, s[1:][np.diff(s) > 1e-9]]
    N, = ec.form(ch, memory, um, R, (s, [np.arange(len(s))]))
    T = np.einsum("swaa->w", N).real
    ny, leg = len(ch.y), np.polynomial.legendre.legvander                  # the fields themselves at the page's heights: polynomials, exact
    to = leg(HEIGHTS, ny - 1) @ ((leg(ch.y, ny - 1) * ch.w[:, None]).T * (np.arange(ny) + 0.5)[:, None])
    B = 0
    for z in (0, 1):
        f = np.concatenate([ch.f[z], (RY * (1 - 2 * z))[None, :, None, None] * ch.f[z][:, :, ::-1]], 2)
        f = np.einsum("qy,wcyn->wcqn", to, f)
        B = B + np.einsum("w,wqa,wab,wqb->q", ch.mult, f[:, 0], N[z], f[:, 1].conj()).real
    uv = ec.tables(ch, N)[1].sum(0)                                       # moments of B over the whole gap, weight zero at the walls; B is odd
    m = [float(2 * (ch.w * np.r_[uv, 0 * uv] * ch.y**q * (1 - ch.y**2) ** 2).sum()) for q in (1, 3)]
    cuts = [memory.cap.cuts[int(np.argmin(np.abs(s - t))) - 1] for t in (0.1, 0.3, 1.0)] if memory.cap.cuts else None
    # waves (1,0), (0,1), (1,1): index iz * 2 + ix
    return dict(T=np.array([T[1], T[2], T[3]]), total=float((ch.mult * T).sum()), B=B, m=m, cuts=cuts, energy=ch.total(R))


def row(v):
    """four decimals: with M the solver of the cap stops at a line of its own, which leaves up to 3e-5 to the processor (second_code/cap_line.py);
    fixed digits, because numpy drops trailing zeros and the replay then sees another line"""
    return "[" + " ".join(f"{x:.4f}" for x in v) + "]"


if __name__ == "__main__":
    for name, make in (("with M", ec.Form1c), ("without M", Uncut)):
        for set_ in ((16, 0.004, 1.15, 6.0), (24, 0.004, 1.15, 6.0), (36, 0.004, 1.15, 6.0), (16, 0.002, 1.07, 6.0), (16, 0.004, 1.15, 9.0), (64, 0.002, 1.07, 3.0)):
            o = run(*set_, make())
            print(f"{name:9} {set_}: T {row(o['T'])}  sum {o['total']:.1e}  B {row(o['B'])}  moments {o['m'][0]:.5f} {o['m'][1]:.5f}  cuts {o['cuts']}", flush=True)
        for way in ("k-p", "k+p"):                                       # the last, finest set against the second program; lines of the page
            t, b, m = map(np.array, SECOND[way, name])
            miss = np.abs(o["T"] - t).max() / np.abs(t).max(), np.abs(o["B"] - b).max() / np.abs(b).max(), np.abs(np.array(o["m"]) / m - 1).max()
            print(f"    against the second program, pressure at {way}: T {100 * miss[0]:.2f}%, B {100 * miss[1]:.2f}%, moments {100 * miss[2]:.2f}%  (line 1%): {'agrees' if max(miss) <= 0.01 else 'DIFFERS'}", flush=True)
