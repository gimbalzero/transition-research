"""Algebra for ../v2_p3_integral.md. No data file read, no flow solved. Inputs: the measured plain-shear state quoted in
b1d/what_a_rule_needs.md, condition 1 (b11 .212, b22 -.157, spread .049, .035; P/eps 1.28 to 1.84)."""
import numpy as np

print("I1 log layer: any eddy shape enters through one number. tau = A int dh/h G(y/h) q_h^2, q_h = (h/C) <S>_h, <S>_h = int G S dy/h")
s = np.linspace(-14, 6, 40001)                       # s = ln(y/h)
z = np.exp(s)
for name, G in (("box 0 to 1", (z < 1) * 1.), ("y exp(-y)", z * np.exp(-z)), ("y^3 exp(-y^2)", z**3 * np.exp(-z * z)), ("two humps", z * np.exp(-z) + 3 * z**4 * np.exp(-2 * z * z))):
    if name == "box 0 to 1":
        G = G * z                                    # ramp, so that the integral at the wall exists
    m = np.trapezoid(G, s)                           # int G dz/z, both for the mean shear and for the stress
    for y in (1., 37.):                              # direct integration with S = 1/(kappa y), u* = A = C = 1
        kap = m**1.5
        h = y / z
        q = np.array([np.trapezoid(G * (1 / (kap * z * hh)) * z * hh, s) for hh in h[::4000]])
        tau = np.trapezoid(G * q[0]**2, s)
        assert np.ptp(q) < 1e-9 and abs(tau - 1) < 1e-9
    print(f"   {name:14s} m {m:.3f}: kappa = m^1.5 sqrt(A)/C = {kap:.3f}; stress constant and equal to 1 at y 1 and 37")
print("   so a log slope fixes sqrt(A) m^1.5 / C and nothing else about G")

print("I2 every size carries only its own stress; rapid part linear in it with the same constants at each size; slow part any tensor F")
rng = np.random.default_rng(1)
bad = 0
for _ in range(1000):
    a, c, d = rng.uniform(.05, .35), -rng.uniform(.05, .3), -rng.uniform(.1, .2)
    b = np.array([[a, d, 0], [d, c, 0], [0, 0, -a - c]])
    FD, FE = rng.uniform(-3, 3, 2)
    g5, g4 = 2 - FD, 2 - 3 * FE
    # normal-stress balances of the stress equations: production - (2/3) - pressure - F = 0
    P = -2 * d * np.diag([1., 0, 0]) + np.eye(3) * (2 * d / 3)        # over k S: 2 b-production, trace removed
    S = np.zeros((3, 3)); S[0, 1] = S[1, 0] = .5
    W = np.zeros((3, 3)); W[0, 1], W[1, 0] = .5, -.5
    phi = g4 * (b @ S + S @ b - 2 / 3 * np.trace(b @ S) * np.eye(3)) + g5 * (b @ W.T + W @ b.T)
    x = -2 * d                                                        # P/(S k)
    R = 2 * P + phi
    D, E = R[0, 0] - R[1, 1], R[0, 0] + R[1, 1]
    bad = max(bad, abs(D - x * FD), abs(E - x * FE))
print(f"   uu-vv and uu+vv balances with g5 = 2 - F_D, g4 = 2 - 3 F_E: largest residual {bad:.1e} (1000 random states)")
print("   share of the pipe's source cancelled at N = 1: g5/4 + .31 g4/4 = .655 - .25 F_D - .2325 F_E")
print("   F = (slow part)/P + 2 (1 - eps/P) b; the second part is growth and is positive for D and E")
lo = []
for b11 in (.163, .212, .261):
    for b22 in (-.192, -.157, -.122):
        for x in (1.28, 1.84):
            D, E = b11 - b22, b11 + b22
            if E > 0:
                lo.append(.655 - 2 * (1 - 1 / x) * (.25 * D + .2325 * E))
print(f"   slow part zero: share {min(lo):.2f} to {max(lo):.2f}. A slow part that reduces uu-vv and uu+vv lowers it further")
D, E, x = .369, .055, 1.56
need = (.655 - .95) - 2 * (1 - 1 / x) * (.25 * D + .2325 * E)
print(f"   share .95 at the mean state needs .25 s_D + .2325 s_E = {need:.2f}; if s is a rate times b that rate is {need/(.25*D+.2325*E):.1f} times P/k: negative, a slow part that builds anisotropy")

print("I3 mixture of lives: -uv/k of the sum is an energy-weighted mean of the parts")
w, r = rng.dirichlet(np.ones(6), 100000), rng.uniform(0, .281, (100000, 6))
print(f"   parts at most .281 each, 100000 random mixtures: largest {(w*r).sum(1).max():.4f}")
