"""Closed form behind reports/turbmom_ops/b1d/what_a_rule_needs.md, section 3. No fit, no flow solved.

Class: phi = -(g1 eps + g1* P) b + k[(g3 - g3*|b|) S + g4 (..) + g5 (..)], g3 = 0.8, one P/eps (Pi) in every equilibrium.  S = 1, R = 2 Omega/S, x = eps/k.
D = b11 - b22, E = b11 + b22, l = [g1 + g1* Pi + 2(Pi - 1)]/Pi, m = (2 - g5/2)(1 + R) - 1, e = g4/2 - 1. Steady stresses:
    D = 2 m/l,   E = -(2/3) e/l,   (l/2)(Pi x)^2 = 4/15 + g3*|b|/2 - (2/l)(m^2 - e^2/3),   Pi x = -2 b12
An equilibrium exists only for m^2 < M^2; ends of the window: R = -1 + (1 -+ M)/(2 - g5/2). It reaches R = -1 if and only if M >= 1.
Given plain shear (D, E, B = |b12|):  g5 = 2 - l D,  g4 = 2 - 3 l E,  g3* = (2/|b|)(l Q - 4/15),  Q = D^2/2 - 3 E^2/2 + 2 B^2: one number, l, is left.
Exact symmetry line g4 = 24/7 - 9/7 g5 fixes it: l = 8/(9 D + 21 E).  Pipe fraction at N = 1: 0.655 - l (D/4 + 0.2325 E)."""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from turbmom_v2_route_a_screen import PUB, SHEAR, rate, sources, steady


def constants(D, E, B, l):
    Q = D**2 / 2 - 1.5 * E**2 + 2 * B**2
    size = np.sqrt(D**2 / 2 + 1.5 * E**2 + 2 * B**2)
    return 2 - l * D, 2 - 3 * l * E, 2 / size * (l * Q - 4 / 15)     # g5, g4, g3*


def window(D, E, B, l):
    """M and the two ends; at an end b12 = 0, so |b|^2 = 2 M^2/l^2 + 3 E^2/2 =: s^2 and l^2 s^2/2 - J s - K = 0."""
    g5, g4, g3s = constants(D, E, B, l)
    return ends(g5, E, g3s, l)


def ends(g5, E, g3s, l):
    J, K = l * g3s / 4, 1.5 * l**2 * E**2 + 2 * l / 15
    s = (J + np.sqrt(J**2 + 2 * l**2 * K)) / l**2
    M = np.sqrt(np.maximum((s**2 - 1.5 * E**2) * l**2 / 2, 0))
    return M, -1 + (1 - M) / (2 - g5 / 2), -1 + (1 + M) / (2 - g5 / 2)


def settles(R, b, pi, g, T=600, h=0.05):
    """Independent check: march the stress equations of the screen script in the rotating frame, eps/k = P/(k Pi), and return |b12| at the end."""
    C = np.array([[0, R, 0], [-R, 0, 0], [0, 0, 0]]) / 2
    f = lambda q: rate(q, SHEAR + C, max(-2 * q[0, 1], 0) / pi, g) - (C @ q + q @ C.T)
    for _ in range(int(T / h)):
        b = b + h * f(b + h / 2 * f(b))
        if -b[0, 1] < 2e-3:
            return 0.0
    return -b[0, 1]


line = lambda D, E: 8 / (9 * D + 21 * E)
pipe = lambda D, E, l: 0.655 - l * (D / 4 + 0.2325 * E)

if __name__ == "__main__":
    src = np.array(list(sources().values()))
    D, E, B, Pi = src[:, 0] - src[:, 1], src[:, 0] + src[:, 1], -src[:, 2], src[:, 3]
    mean = src.mean(0)
    Dm, Em, Bm = mean[0] - mean[1], mean[0] + mean[1], -mean[2]
    rng = np.random.default_rng(1)
    worst, n, right = 0.0, 0, 0
    while n < 12:
        d, e, b, l, pi = rng.uniform(0.25, 0.55), rng.uniform(0, 0.1), rng.uniform(0.13, 0.2), rng.uniform(1.2, 7), rng.uniform(1.2, 2)
        g5, g4, g3s = constants(d, e, b, l)
        g = dict(g1=l * pi - 2 * (pi - 1), g1s=0.0, g3s=g3s, g4=g4, g5=g5)
        if g["g1"] <= 0 or not 0 <= g3s < 4 * np.sqrt(2):
            continue
        n += 1
        b0 = np.array([[(d + e) / 2, -b, 0], [-b, (e - d) / 2, 0], [0, 0, -e]])
        worst = max(worst, abs(rate(b0, SHEAR, 2 * b / pi, g)).max())
        M, lo, hi = window(d, e, b, l)
        for R, alive in ((lo + 0.04, 1), (hi - 0.04, 1), (lo - 0.04, 0), (hi + 0.04, 0)):
            m = (2 - g5 / 2) * (1 + R) - 1
            st = np.array([[m / l + e / 2, -0.05, 0], [-0.05, -m / l + e / 2, 0], [0, 0, -e]])
            right += (settles(R, st, pi, g) > 0) == bool(alive)
    print(f"1. Closed form against the screen's own stress equations, 12 random sets: balance of plain shear closed to {worst:.0e}; turbulence kept just inside and lost just outside the predicted ends in {right} of 48 marches")
    b, _ = steady(PUB, 0.83 / 0.44)
    lp = (3.4 + 1.8 * 0.83 / 0.44 + 2 * (0.83 / 0.44 - 1)) / (0.83 / 0.44)
    a = b[0, 0] - b[1, 1], b[0, 0] + b[1, 1], -b[0, 1], lp
    print(f"   published SSG pair: from its own plain shear and l {lp:.2f} the formulas return g5 {constants(*a)[0]:.3f} g4 {constants(*a)[1]:.3f} g3* {constants(*a)[2]:.3f} (0.40, 1.25, 1.30) and the window {window(*a)[1]:+.2f} to {window(*a)[2]:+.2f} (record -1.04 to +0.15; own scan -1.02 to +0.12)")
    print("\n2. Exact symmetries kept (LRR form, with or without the size term). M must reach 1 for R = -1")
    for nme, d, e, b in [("mean", Dm, Em, Bm)] + [(k, *v) for k, v in zip(sources(), zip(D, E, B))]:
        l = line(d, e)
        M, lo, hi = window(d, e, b, l)
        print(f"   {nme:<22} l {l:.2f} g5 {2 - l * d:.2f} g3* {constants(d, e, b, l)[2]:+.2f}: M {M:.2f}, window {lo:+.2f} to {hi:+.2f}, pipe {pipe(d, e, l):.2f}")
    g = np.meshgrid(np.linspace(src[:, 0].min(), src[:, 0].max(), 201), np.linspace(src[:, 1].min(), src[:, 1].max(), 201), indexing="ij")
    d, e = g[0] - g[1], g[0] + g[1]
    ok = e >= 0                                                        # b33 <= 0, as in every source
    d, e = d[ok], e[ok]
    bx = B.max()
    M, lo, hi = window(d, e, bx, line(d, e))
    i = M.argmax()
    print(f"   whole range of the sources (b11, b22; |b12| at its largest, {bx:.3f}; M grows with |b12|): largest M {M.max():.2f} at b11 {(d[i] + e[i]) / 2:+.3f} b22 {(e[i] - d[i]) / 2:+.3f}; lowest end {lo.min():+.2f}, highest end {hi.max():+.2f}")
    # |b12| at which M = 1 on the line
    bs = np.linspace(0.1, 1, 9001)
    need = lambda a, c: bs[np.argmax(window(a, c, bs, line(a, c))[0] >= 1)]
    print(f"   |b12| needed for R = -1: at the mean normal stresses {need(Dm, Em):.2f}; realisable there: at most {np.sqrt((mean[0] + 1 / 3) * (mean[1] + 1 / 3)):.2f}; over the range needed/realisable is at least {min(need(a, c) / np.sqrt(((a + c) / 2 + 1 / 3) * ((c - a) / 2 + 1 / 3)) for a, c in zip(d[::97], e[::97])):.2f}")
    print("\n3. Symmetry dropped (SSG form): g4, g5 free, plain shear still met. One number l left")
    L = np.linspace(0.8, 60, 60000)
    for nme, a, c, b in [("mean", Dm, Em, Bm)] + [(k, *v) for k, v in zip(sources(), zip(D, E, B))]:
        M, lo, hi = window(a, c, b, L)
        j = np.argmax(M >= 1)
        far = window(a, c, b, 1e6)
        print(f"   {nme:<22} R = -1 needs l >= {L[j]:.2f}: g5 {2 - L[j] * a:+.2f} g4 {2 - 3 * L[j] * c:.2f} g3* {constants(a, c, b, L[j])[2]:.2f}; there the upper end is {hi[j]:+.2f} and the pipe fraction {pipe(a, c, L[j]):+.2f}; upper end at most {max(hi.max(), far[2]):+.2f} for any l (g5 >= 0: {hi[2 - L * a >= 0].max():+.2f})")
    t = -1e9
    for b in (B.min(), bx):
        for a, c in zip(d[::37], e[::37]):
            M, lo, hi = window(a, c, b, L[::60])
            k = M >= 1
            if k.any():
                t = max(t, pipe(a, c, L[::60][k]).max())
    print(f"   whole range: with R = -1 kept the pipe fraction is at most {t:.2f}; for any constants at all it is below 0.655 (l > 0). Needed: 0.95 to 1.05")
    print("\n4. P/eps free to fall with rotation (l depends on it), constants fixed: upper end of the window")
    lr = line(Dm, Em)
    gm = constants(Dm, Em, Bm, lr)
    for nme, g1, g1s, g5, g4, g3s in (("published SSG pair", 3.4, 1.8, 0.4, 1.25, 1.3), ("exact line, mean plain shear", lr * mean[3] - 2 * (mean[3] - 1), 0.0, gm[0], gm[1], gm[2])):
        out = []
        for pi in (1.886, 1.0, 0.5, 0.25):
            l = (g1 + g1s * pi + 2 * (pi - 1)) / pi
            out.append(f"P/eps {pi:.2f}: " + (f"{ends(g5, (2 - g4) / (3 * l), g3s, l)[1]:+.2f} to {ends(g5, (2 - g4) / (3 * l), g3s, l)[2]:+.2f}" if l > 0 else "none (l < 0)"))
        print(f"   {nme}: " + "; ".join(out))
