"""fp4: the numbers of the loop conjecture, exactly as frozen in LOOP_FREEZE.md (commit c48eaea).

Owner sandbox, 2026-12-13. Screen-grade. Computes c and a* (Rayleigh's equation for a sinusoidal streak), g (closed
form from Kelvin's solution), the two frozen predictions P1, P2 and the reported product kappa*b, and compares P1, P2
with the log layer of the committed channel DNS at Re_tau 5200. Exits non-zero if the frozen criterion FAILS.
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.join(HERE, "..", "..", "..", "data", "wall_budget_dns", "channel_lee_moser", "LM_Channel_5200_%s_prof.dat")


def load(path):
    return np.array([[float(t) for t in ln.split()] for ln in open(path) if ln.strip() and not ln.lstrip().startswith("%")])


def growth(a, mu, M):
    """Largest growth rate / (k u) for U = cos z, streamwise wavenumber a, Floquet exponent mu, modes -M..M."""
    n = np.arange(-M, M + 1)
    lap = -((n + mu)**2 + a**2)
    sh = 0.5 * (np.eye(2 * M + 1, k=1) + np.eye(2 * M + 1, k=-1))      # multiplication by cos z
    A = (sh * lap[None, :] + sh) / lap[:, None]                        # Lap^-1 [U Lap - U'']
    return a * np.max(np.linalg.eigvals(A).imag)


def scan(M):
    best = (0.0, 0.0, 0.0)
    for mu in np.linspace(0.0, 0.5, 11):
        for a in np.linspace(0.02, 1.2, 119):
            s = growth(a, mu, M)
            if s > best[0]:
                best = (s, a, mu)
    return best


c1, a1, mu1 = scan(24)
c2, a2, mu2 = scan(48)
print(f"c: {c2:.5f} at a* = kx/k = {a2:.3f}, Floquet exponent {mu2:.2f}  (24 modes: {c1:.5f} at {a1:.3f}, {mu1:.2f})")
conv = abs(c1 - c2) < 1e-4
print(f"c converged: {'PASS' if conv else 'FAIL'}")
print("   growth rate by Floquet exponent (48 modes): " + ", ".join(
    f"mu {mu:.1f}: {max(growth(a, mu, 48) for a in np.linspace(0.02, 1.2, 119)):.4f}" for mu in (0.0, 0.1, 0.3, 0.5)))
c, a = c2, a2
alpha = 0.5
g = (2 / np.pi) * a / np.sqrt(a**2 + 1)
sig = alpha / g - g
print(f"g = (2/pi) a*/sqrt(a*^2+1) = {g:.4f};  sigma/S = alpha/g - g = {sig:.4f}")
P1, P2 = sig, alpha * sig / g
real = sig > 0 and P1**2 <= P2
print(f"P1  -uv/uu = {P1:.3f}")
print(f"P2   vv/uu = {P2:.3f}")
print(f"realisable (sigma > 0 and uv^2 <= uu vv): {real}  (uv^2/(uu vv) = {P1**2/P2:.3f})")
kb = sig**1.5 / c if sig > 0 else float('nan')
print(f"P3  kappa*b = {kb:.3f} (not scored); with kappa 0.39: b = {kb/0.39:.2f}, lambda_z/y = {2*np.pi*0.39/kb:.2f}")

f = load(CH % "vel_fluc")
yp, uu, vv, ww, uv = f[:, 1], f[:, 2], f[:, 3], f[:, 4], f[:, 5]
sel = (yp > 3 * np.sqrt(5200)) & (yp < 0.15 * 5200)
m1, m2 = np.median(-uv[sel] / uu[sel]), np.median(vv[sel] / uu[sel])
print(f"measured (channel 5200, {sel.sum()} points, y+ {yp[sel].min():.0f}-{yp[sel].max():.0f}): -uv/uu = {m1:.3f}, "
      f"vv/uu = {m2:.3f}, ww/uu = {np.median(ww[sel]/uu[sel]):.3f}")
e1, e2 = P1 / m1 - 1, P2 / m2 - 1
ok = conv and real and abs(e1) <= 0.25 and abs(e2) <= 0.25
print(f"P1 error {e1:+.0%}, P2 error {e2:+.0%} (criterion: both within 25%)")
print("VERDICT: " + ("PASS" if ok else "FAIL (this three-rate version of the loop is dead)"))
sys.exit(0 if ok else 1)
