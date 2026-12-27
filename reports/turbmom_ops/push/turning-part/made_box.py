"""python made_box.py KIND SEED0 NDRAW OUT.npz : small made-up boxes of my own (Gaussian field at birth, own spectrum, no stirring). None is set A or C, none is developed turbulence.
carry   same field and nudge with and without an added uniform flow V. In a uniform shear a uniform flow moves everything about and changes nothing along the paths (exact, any age, swirls on swirls included): known answer, difference zero.
gauss   Gaussian field and an independent round nudge with its spectrum; turning, direction of the nudge's answer; trace and direction of the two-time average (as stored in the sheared sets).
linear  swirls on swirls off: every single nudge against nudge.linear, turning included and nonzero nudge by nudge: checks sign and size of the fourth column.
early   (after the first results) Gaussian box WITHOUT viscosity at lags of 0.024 up to 0.096, step 0.006: does the start go to its exact value as age goes to 0?
half    (after compare2.log) the first draws of early again, half the time step.
fine    (after the first results) carry again, same fields, half the time step.
paired  N 96, nu .0169, no kicks: base, half step, half S, N 128, from one Gaussian field."""
import os, sys
import numpy as np
from nudge import *
from sbox import SBox
import srun
SP = lambda k: k**4 / (1 + (k / 2)**2)**(17 / 6) * np.exp(-0.1 * k); S, T, NL = 0.5, 0.48, 10
V0 = np.array([1.7, -2.3, 1.1])


class Moving(SBox):
    """keeps the uniform part of the flow, which SBox drops"""
    def proj(self, a): o = super().proj(a); o[:, 0, 0, 0] = a[:, 0, 0, 0]; return o


def pad(a, n, m, ct):
    """as in check_vary.py"""
    o = np.zeros(a.shape[:-3] + (m, m, m // 2 + 1), ct); i = np.r_[0:n // 2, -(n // 2 - 1):0]; o[..., i[:, None], i[None], :n // 2] = a[..., i[:, None], i[None], :n // 2]; return o


def field(b, r):
    u = b.random(r, SP); u = u * b.rt(np.sqrt(1.5 / b.energy(u))); iw = np.rint(b.k20).astype(int); cnt = np.maximum(np.bincount(iw.ravel(), (b.w * b.keep).ravel()), 1)
    sp = np.bincount(iw.ravel(), (b.w * b.keep * 0.5 * (np.abs(u)**2).sum(0)).ravel()); z = b.random(r, lambda k: k**2) * b.rt(b.N**1.5); d = (z * np.sqrt(sp / cnt)[iw]).astype(b.ct); return u, d


def go(b, u, d, plane, s, dt, nl=NL, lag=T / NL): r = srun.window(b, [], u, [d], [], s, plane, None, nl, int(round(lag / dt)), dt)[0]; return r["G"][:, :, 1:4], r["Q"][:, :, 1:4]      # bands 2.5-5, 5-8, 8-12.7


def main():
    kind, s0, n, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; R = {}; t = np.linspace(0, T, NL + 1)
    for q in range(s0, s0 + n):
        plane = PLANES[q % 3]; r = np.random.default_rng([q, 77]); odd = lambda x: (x[0] - x[1]) / (2 * S); a = {}
        if kind in ("carry", "gauss", "fine"):
            N, nu, dt = 64, 0.02, 0.006 if kind == "fine" else 0.012; b = (SBox if kind == "gauss" else Moving)(N, nu); u, d = field(b, r); g = [go(b, u, d, plane, s, dt) for s in (S, -S)]; a["G"] = odd([x[0] for x in g]); a["B"] = (g[0][0] + g[1][0])[:, 0] / 2; a["Q"] = odd([x[1] for x in g]); a["QB"] = (g[0][1] + g[1][1])[:, 0] / 2
            if kind != "gauss": v = u.copy(); v[:, 0, 0, 0] = V0; g = [go(b, v, d, plane, s, dt) for s in (S, -S)]; a["Gv"] = odd([x[0] for x in g]); a["Bv"] = (g[0][0] + g[1][0])[:, 0] / 2
            geo = pick(b); a["L"], a["LB"] = linear(d, geo, plane, S, nu, t); a["Lu"], a["LuB"] = linear(u, geo, plane, S, nu, t)
        if kind in ("early", "half"):
            b = SBox(64, 0.0); u, d = field(b, r); te = np.linspace(0, .096, 5); g = [go(b, u, d, plane, s, .006 if kind == "early" else .003, 4, .024)[0] for s in (S, -S)]; a["G"] = odd(g); a["B"] = (g[0] + g[1])[:, 0] / 2; a["L"], a["LB"] = linear(d, pick(b), plane, S, 0.0, te)
        if kind == "linear":
            N, nu, dt = 64, 0.02, 0.012; b = SBox(N, nu, nonlinear=False); u, d = field(b, r); free = srun.Path.advance; srun.Path.advance = lambda self, u, d, h: free(self, 0 * u, d, 0); a["G"] = odd([go(b, u, d, plane, s, dt)[0] for s in (S, -S)]); srun.Path.advance = free; a["L"], a["LB"] = linear(d, pick(b), plane, S, nu, t)
        if kind.startswith("paired"):
            k2 = kind.split("-")[1]; b = SBox(96, 0.0169); u, d = field(b, r); dt, s = 0.008, S
            if k2 == "step": dt = 0.004
            if k2 == "shear": s = S / 2
            if k2 == "grid": c = SBox(128, 0.0169); u, d = pad(u, 96, 128, c.ct), pad(d, 96, 128, c.ct); b = c
            g = [go(b, u, d, plane, x, dt)[0] for x in (s, -s)]; a["G"] = (g[0] - g[1]) / (2 * s); a["B"] = (g[0] + g[1])[:, 0] / 2
        for x, y in a.items(): R.setdefault(x, []).append(y)
        np.savez(out + ".tmp.npz", seed=np.arange(s0, q + 1), **{x: np.array(y) for x, y in R.items()}); os.replace(out + ".tmp.npz", out)
    print(kind, "done", n)


if __name__ == "__main__": main()
