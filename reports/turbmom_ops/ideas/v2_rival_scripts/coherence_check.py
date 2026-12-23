"""Averages used in ../v2_coherence.md: triads of three eddies of equal size under pure rotation. No flow data.
Exchange between eddies k and p through a third eddy q turns at D = 4 Om n_q; y = Om/m, m the damping of the third moment."""
import numpy as np

ph = (np.arange(20000) + 0.5) * 2 * np.pi / 20000
x, w = np.polynomial.legendre.leggauss(400)


def factor(n, y):
    """Removal factor of an eddy whose direction cosine on the rotation axis is n (q lies at 60 degrees to -k)."""
    nq = -n / 2 + np.sqrt(3 / 4 * (1 - n * n)) * np.cos(ph)
    return np.mean(1 / (1 + (4 * y * nq)**2))


print("y      mean over n   arctan(4y)/(4y)   n=0      1/sqrt(1+12y^2)   n=1      1/(1+4y^2)   (n=0)/mean")
for y in (0.1, 0.5, 2.0, 20.0):
    f = np.array([factor(n, y) for n in x])
    m = (w * f).sum() / 2
    print(f"{y:<5} {m:10.5f} {np.arctan(4*y)/(4*y):14.5f} {factor(0,y):12.5f} {1/np.sqrt(1+12*y*y):12.5f} {factor(1,y):12.5f} "
          f"{1/(1+4*y*y):11.5f} {factor(0,y)/m:12.3f}")

print("loss rate over h0: damping tied to the loss (m = 3h/2) | damping left at 3 h0/2")
for Om in (0.05, 0.2, 1.0, 5.0, 20.0):
    lo, hi = 1e-6, 1.0
    for _ in range(80):
        h = (lo + hi) / 2
        z = 8 * Om / (3 * h)
        lo, hi = (h, hi) if np.arctan(z) / z / h > h else (lo, h)
    z = 8 * Om / 3
    print(f"   Om/h0 {Om:<5} {h:.4f} | {np.arctan(z)/z:.4f}    coherence time x loss rate, over its value at rest: 1 | {np.arctan(z)/z:.4f}")
