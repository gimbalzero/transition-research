"""Algebra behind ../v2_rolls.md, on made-up fields and constant coefficients. No flow is solved and no data are read.
Cross-plane stress of the small scales: R_ij = iso - A |g|^(m-2) g_i g_j, g = grad of the streamwise velocity (y, z);
m = 2 quadratic law, m = 1 QCR-like. nu_t uniform, roll of height H between free-slip planes, q = pi/H."""
import numpy as np
from scipy.optimize import minimize_scalar

n = 256
y = (np.arange(n) + .5) / n * np.pi
z = np.arange(n) / n * 2 * np.pi
Y, Z = np.meshgrid(y, z, indexing="ij")
rng = np.random.default_rng(1)


def dy(f, odd):                                     # exact for sums of sin(jy) (odd) or cos(jy)
    j = np.arange(1, 9) if odd else np.arange(0, 9)
    B = np.sin(np.outer(y, j)) if odd else np.cos(np.outer(y, j))
    c = np.linalg.lstsq(B, f, rcond=None)[0]
    return (np.cos(np.outer(y, j)) * j) @ c if odd else (-np.sin(np.outer(y, j)) * j) @ c


dz = lambda f: np.fft.irfft(1j * np.arange(n // 2 + 1) * np.fft.rfft(f, axis=1), n, axis=1)
print("B1 budget: work written with (vv-ww), vw equals minus the work done by the stress divergence")
v = sum(rng.normal() * np.sin(a * Y) * np.cos(b * Z + rng.normal()) for a in (1, 2, 3) for b in (1, 2))
w = -np.fft.irfft(np.where(np.arange(n // 2 + 1) > 0, np.fft.rfft(dy(v, True), axis=1) / (1j * np.maximum(np.arange(n // 2 + 1), 1)), 0), n, axis=1)
vv, ww = [sum(rng.normal() * np.sin(a * Y)**2 * (1 + .5 * np.cos(b * Z + rng.normal())) for a in (1, 2) for b in (1, 2)) for _ in range(2)]
vw = sum(rng.normal() * np.sin(a * Y) * np.sin(b * Z + rng.normal()) for a in (1, 2) for b in (1, 2))
lhs = np.mean((vv - ww) * dy(v, True) + vw * (dz(v) + dy(w, False)))
rhs = -np.mean(v * (dy(vv, False) + dz(vw)) + w * (dy(vw, True) + dz(ww)))
print(f"   divergence of the roll {abs(dy(v, True) + dz(w)).max():.1e}; {lhs:.6f} {rhs:.6f}")


def work(m, b, q, s=1e-6):
    """Work of the law's stress on a unit roll with the streak it lifts (U' = nu_t = A = 1), second order in the roll."""
    V, K2 = np.sin(q * Y * 1), b * b + q * q
    c, si = np.cos(Z), np.sin(Z)                    # z scaled so that one period is 2 pi
    vy, vz, wy = q * np.cos(q * Y) * c, -b * V * si, q * q * V / b * si
    uy, uz = -vy / K2, -vz / K2
    gy, gz = 1 + s * uy, s * uz
    f = np.hypot(gy, gz)**(m - 2)
    return np.mean(-f * (gy * gy - gz * gz) * vy - f * gy * gz * (vz + wy)) / s


print("B2 sign and size of the work on a roll by R = -A |g|^(m-2) g g, times 4: numbers against 1 (m = 2), b^2/(b^2+q^2) (m = 1)")
for b, q in ((1.0, 1.0), (2.0, 1.0), (1.3, 2.0)):
    print(f"   b {b} q {q}: m 2 {4*work(2,b,q):.5f} ({1:.5f})   m 1 {4*work(1,b,q):.5f} ({b*b/(b*b+q*q):.5f})")

print("B3 smallest value over b of what must be exceeded, in units of q: ")
for name, f, ex in (("m 2: A U'^2/nu_t^2 > (b^2+q^2)^2/b^2", lambda b: (b*b+1)**2 / b**2, 4),
                    ("m 1: A U'/nu_t^2   > (b^2+q^2)^3/b^4", lambda b: (b*b+1)**3 / b**4, 6.75),
                    ("curvature: N/nu_t^2 > (b^2+q^2)^3/b^2", lambda b: (b*b+1)**3 / b**2, 6.75)):
    r = minimize_scalar(f, bounds=(.2, 5), method="bounded")
    print(f"   {name}: {r.fun:.5f} ({ex}) at b/q {r.x:.4f}")

print("B4 second-order rapid-distortion tensor of D81 in a streamwise-uniform flow, b_ij = c t^2 g_i g_j in the cross-plane")
g = rng.normal(size=2)
G = np.zeros((3, 3)); G[0, 1:] = g
S, W = (G + G.T) / 2, (G - G.T) / 2
T = -4 / 21 * (S @ S - np.trace(S @ S) / 3 * np.eye(3)) - 2 / 15 * (S @ W - W @ S)
C = T[1:, 1:]
print(f"   c from vv-ww {(C[0,0]-C[1,1])/(g[0]**2-g[1]**2):.6f}, from vw {C[0,1]/(g[0]*g[1]):.6f}, -4/35 = {-4/35:.6f}")
