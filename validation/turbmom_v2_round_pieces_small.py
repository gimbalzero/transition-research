"""Exploration, screen-grade, NOT blind (the measured values were read before the algebra).  Small eddies in weak shear: what "the pieces of a broken eddy start round" predicts.
Page: reports/turbmom_ops/ideas/v2_round_pieces.md.
Exact, first order in the mean gradient A_mn = dU_m/dx_n, acting on a round spectrum phi(k) P_ij, phi = Ko e^(2/3) k^(-11/3) / (4 pi):  the forcing
    F_ij = -phi [ P_im P_jn + P_in P_jm + (11/3) P_ij k_m k_n / k^2 ] A_mn .
Assumption: pieces are born round at one rate 1/life(k), so the lopsided part is F x life, with life = I e^(-1/3) k^(-2/3).  In the notation of Yoshida, Ishihara & Kaneda
(2003), eqs 43-47:  A1 = -I Ko/(4 pi),  A2 = (11/3) A1.  The ratio needs no life and no constant.  I = 1.187, Ko = 1.722 are derived numbers of the LRA (line D); that the life
of an eddy equals the LRA's memory time is a second assumption.
Measured (their eqs 64, 65, 67): simulation A1 -0.16 +- 0.03, A2 -0.40 +- 0.06; wind tunnel -0.17, -0.45; larger simulation, eq 78, read later the same night: -0.15 +- 0.01, -0.48 +- 0.02; C1 0.14 from two other experiments."""
import numpy as np

rng = np.random.default_rng(1)
A = rng.normal(size=(3, 3))
A -= np.eye(3) * np.trace(A) / 3


def P(k):
    return np.eye(3) - np.outer(k, k) / (k @ k)


def Q(k):
    return (k @ k) ** (-11 / 6) * P(k)


worst = 0
for _ in range(50):
    k = rng.normal(size=3)
    kk = k @ k
    L = -A + 2 * np.outer(k, k @ A) / kk
    h = 1e-5
    adv = sum((k @ A)[n] * (Q(k + h * np.eye(3)[n]) - Q(k - h * np.eye(3)[n])) / (2 * h) for n in range(3))
    F = L @ Q(k) + Q(k) @ L.T + adv
    p = P(k)
    form = -kk ** (-11 / 6) * (p @ (A + A.T) @ p + 11 / 3 * p * (k @ A @ k) / kk)
    worst = max(worst, np.abs(F - form).max() / np.abs(F).max())
print("exact forcing against the closed form, 50 random waves and a random gradient: agree to 1e-6:", bool(worst < 1e-6))
I, Ko = 1.187, 1.722
A1 = -I * Ko / (4 * np.pi)
A2 = 11 / 3 * A1


def C1(a, b):
    return 36 * np.pi / 1729 * (-33 * a + 7 * b)


def row(name, a, b):
    print("%-34s A1 %7.3f  A2 %7.3f  A2/A1 %5.2f  direction part A2-A1 %7.3f  stress (7 A1 - A2)/15 %7.4f  C1 %6.3f" % (name, a, b, b / a, b - a, (7 * a - b) / 15, C1(a, b)))


row("round pieces, no fitted number", A1, A2)
row("measured, simulation", -0.16, -0.40)
row("measured, wind tunnel", -0.17, -0.45)
row("measured, larger simulation", -0.15, -0.48)
row("the published theory itself (LRA)", -0.120, 0.009)
s = np.hypot(0.03 / 0.16, 0.06 / 0.40) * 2.5
r = 0.48 / 0.15 * np.hypot(0.01 / 0.15, 0.02 / 0.48)
print("in units of the larger simulation's stated error: A1 %.1f, A2 %.1f, ratio %.1f" % (abs(A1 + 0.15) / 0.01, abs(A2 + 0.48) / 0.02, (11 / 3 - 3.2) / r))
print("in units of the smaller simulation's stated error: A1 %.1f, A2 %.1f, ratio %.1f (errors taken as independent)" % (abs(A1 + 0.16) / 0.03, abs(A2 + 0.40) / 0.06, (11 / 3 - 2.5) / s))
print("life needed over the life used: stretching part %.2f, direction part %.2f (simulation); %.2f, %.2f (wind tunnel); %.2f, %.2f (larger simulation)" % (0.16 / -A1, 0.24 / (A1 - A2), 0.17 / -A1, 0.28 / (A1 - A2), 0.15 / -A1, 0.33 / (A1 - A2)))
