"""Exploration, screen-grade, paper only: a fading rate that counts tearing and not carrying, with no number put in.   Page: reports/turbmom_ops/ideas/v2_equation_2.md.
Idea (Kraichnan's test-field model, 1971, from memory, not re-read): let a swirl be moved by the surrounding velocity a WITHOUT pressure.  Carrying as a whole keeps it solenoidal; tearing turns part of
it into a squeezing (gradient) motion.  The rate of that conversion is the fading rate:   H = M^T M x time,  M = Q (a.grad) P,  P / Q = solenoidal / gradient projection.
No wave number normal to the wall, no dissipation, no order of operators to choose: it exists next to a wall, is positive, and vanishes for a uniform a.  Kraichnan carried a factor g (1.064, set to agree
with another theory); here g = 1, which is the bare definition.
Without walls (isotropic, E = Ko e^(2/3) k^(-5/3), rates hS = A e^(1/3)k^(2/3) for swirls, hC = B e^(1/3)k^(2/3) for squeezing motions):
    hS(k) = int d3p E(p)/(4 pi p^2) k^2 sin^2(k,p) sin^2(k,q)/2 / (hS(k)+hS(p)+hC(q)),    hC(k) = the same without 1/2 and with hC(k)+hS(p)+hS(q),   q = k - p,
closed by: the energy passed down equals the dissipation (exact flux formula of the classical closure).  Three equations, three unknowns A, B, Ko: Ko is an OUTPUT.
Demands written before the run: (a) uniform carrying gives no fading: integrand falls like p^2 E(p) for p -> 0, so the result stays finite when the largest swirls grow (change below 1% from cutting at
1e-3 k instead of 1e-2 k);  (b) a finite positive solution, two grids within 1%;  (c) Ko is printed whatever it is, and is not adjusted.  Known to me before the run: measured Ko is about 1.5 to 1.7;
Kraichnan's model is remembered to give about 1.4."""
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def rates(A, B, n, low=0.0):
    """right sides over Ko, for k = 1"""
    g, w = np.polynomial.legendre.leggauss(n)
    x, wx = (g + 1) / 2, w / 2
    S = C = 0
    for a, b, inv in ((low, 1, False), (0, 1, True)):
        # p from low to 1, and p = 1/r from 1 to infinity; clustered toward the ends
        t = a + (b - a) * x ** 3
        dt = (b - a) * 3 * x ** 2 * wx
        p, dp = (1 / np.maximum(t, 1e-9), dt / np.maximum(t, 1e-9) ** 2) if inv else (t, dt)
        mu, wm = 1 - 2 * x ** 2, 4 * x * wx
        P, M = np.meshgrid(p, mu, indexing="ij")
        W = np.outer(dp, wm)
        q2 = 1 + P * P - 2 * P * M
        s2, sq = 1 - M * M, P * P * (1 - M * M) / q2
        common = W * 0.5 * P ** (-5 / 3) * s2 * sq
        q = np.sqrt(q2) ** (2 / 3)
        S += (common / 2 / (A * (1 + P ** (2 / 3)) + B * q)).sum()
        C += (common / (B + A * (P ** (2 / 3) + q))).sum()
    return S, C


def flux_factor(n):
    """energy passed down = f Ko^2 / A;  f from the classical transfer with unit rates"""
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        import turbmom_v2_breakup_spin as b
    return b.flux(None, n) * b.c / b.Ko ** 2


def solve(n, low=0.0):
    f = flux_factor(min(n, 48))
    A, B = 0.5, 0.7
    for _ in range(200):
        Ko = np.sqrt(A / f)
        S, C = rates(A, B, n, low)
        A, B = np.sqrt(A * Ko * S), np.sqrt(B * Ko * C)
    return A, B, np.sqrt(A / f)


if __name__ == "__main__":
    r = {n: solve(n) for n in (48, 96)}
    cut = [solve(96, l)[2] for l in (1e-2, 1e-3)]
    print("(a) Ko with the largest swirls cut at 0.01 and 0.001 of k: %.3f, %.3f:" % tuple(cut), "holds" if abs(cut[0] / cut[1] - 1) < 0.01 else "FAILS")
    print("(b) two grids: Ko %.4f, %.4f:" % (r[48][2], r[96][2]), "holds" if abs(r[48][2] / r[96][2] - 1) < 0.01 else "FAILS")
    print("(c) OUTPUT, nothing put in:  Kolmogorov constant Ko = %.3f;  swirl rate A = %.3f, squeezing rate B = %.3f (units e^(1/3) k^(2/3))" % (r[96][2], r[96][0], r[96][1]))
