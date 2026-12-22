"""Direct measurements behind reports/turbmom_ops/ideas/v2_requirements.md: slow pressure-strain and dissipation tensors in
homogeneous shear at high shear rate (Lee, Kim & Moin 1990; AGARD HOM25, data/agard_ar345_homogeneous). A reading of data; no model
is solved. Axes: 1 stream, 2 gradient, 3 span. e = dissipation of k.

lambda_ij: rate, in units of e/k, at which the nonlinear and viscous terms together remove b_ij from the budget:
    d b_ij/dt (slow + dissipation) = (e/k) (slow_ij/2e - d_ij + b_ij) = -lambda_ij (e/k) b_ij
One loss rate for all eddies with isotropic return makes all four lambda equal.
"""
from pathlib import Path

import numpy as np

T = (Path(__file__).resolve().parents[1] / "data/agard_ar345_homogeneous/HOM25/moonlee.dat").read_text().split("FIELD ID")[2:]


def get(block, name, n):
    return np.array([float(x) for x in block[block.index("\n " + name + "\n") + len(name) + 3:].split()[:n]])


def tensor(v):
    return np.array([[v[0], v[1], v[2]], [v[1], v[3], v[4]], [v[2], v[4], v[5]]])


def axis(M):
    """Angle (degrees) of the principal axis of largest value in the 1-2 plane, from the stream direction."""
    return 0.5 * np.degrees(np.arctan2(2 * M[0, 1], M[0, 0] - M[1, 1]))


print("St  S k/e |  b11    b12    b22    b33  | slow/e 11   12     22     33  | lambda 11  12    22    33 | axis of b, -slow, angle between |"
      " best a b + c b^2 misses slow by")
I = np.eye(3)
closure = 0.0
rows = []
for B in T:
    St = get(B, "TOTAL SHEAR", 1)[0]
    R, D, P, s, r, dR = (tensor(get(B, n, 6)) for n in ("Rij", "Dij", "Pij", "SPSij", "RPSij", "dRij/dt"))
    k, e = np.trace(R) / 2, np.trace(D) / 2
    closure = max(closure, abs(dR - (P + r + s - D)).max() / e)
    if St < 1:
        continue
    b, d, q = R / (2 * k) - I / 3, D / (2 * e) - I / 3, s / e
    lam = -(q / 2 - d + b) / np.where(abs(b) > 1e-9, b, np.nan)
    b2 = b @ b - np.trace(b @ b) / 3 * I
    X = np.stack([b.ravel(), b2.ravel()], 1)
    c = np.linalg.lstsq(X, q.ravel(), rcond=None)[0]
    miss = np.linalg.norm(q.ravel() - X @ c) / np.linalg.norm(q)
    turn = axis(-q) - axis(b)
    rows.append((lam[0, 1] / np.mean([lam[0, 0], lam[1, 1]]), turn, miss))
    f = lambda M: " ".join(f"{M[i]:+.3f}" for i in ((0, 0), (0, 1), (1, 1), (2, 2)))
    print(f"{St:2.0f}  {10 * k / e:5.1f} | {f(b)} | {f(q)} | {f(lam)} | {axis(b):+6.1f} {axis(-q):+6.1f} {turn:+6.1f} | {miss:.2f}")
rows = np.array(rows)
late = rows[3:]
print(f"budget closes within {closure:.1e} e")
print(f"St 8 to 16: lambda_12 over the mean of lambda_11 and lambda_22: {late[:, 0].min():.1f} to {late[:, 0].max():.1f}")
print(f"St 8 to 16: angle between the axes of -slow and b: {late[:, 1].min():.1f} to {late[:, 1].max():.1f} degrees")
print(f"St 8 to 16: share of the slow term that no function of b alone can give: {late[:, 2].min():.2f} to {late[:, 2].max():.2f}")

# Added after the judge's audit: the same with dissipation anisotropy lumped into the slow term, as many closures do
# (slow_ij - 2 e d_ij), the spanwise rate, and shares in squares.
print("St  -uv/k | angle: slow term, lumped | misfit of a b + c b^2, lumped: norm, square | lambda_12 over lambda_11, lambda_22 | lambda_33")
late = []
for B in T:
    St = get(B, "TOTAL SHEAR", 1)[0]
    if St < 1:
        continue
    R, D, s = (tensor(get(B, n, 6)) for n in ("Rij", "Dij", "SPSij"))
    k, e = np.trace(R) / 2, np.trace(D) / 2
    b, d, q = R / (2 * k) - I / 3, D / (2 * e) - I / 3, s / e
    lam = -(q / 2 - d + b) / np.where(abs(b) > 1e-9, b, np.nan)
    L = q - 2 * d
    X = np.stack([b.ravel(), (b @ b - np.trace(b @ b) / 3 * I).ravel()], 1)
    m = np.linalg.norm(L.ravel() - X @ np.linalg.lstsq(X, L.ravel(), rcond=None)[0]) / np.linalg.norm(L)
    v = (axis(-q) - axis(b), axis(-L) - axis(b), m, lam[0, 1] / lam[0, 0], lam[0, 1] / lam[1, 1], lam[2, 2])
    print(f"{St:2.0f}  {-R[0, 1] / k:.2f} | {v[0]:+6.1f} {v[1]:+6.1f} | {m:.2f} {m * m:.2f} | {v[3]:5.1f} {v[4]:5.1f} | {v[5]:+.2f}")
    if St >= 8:
        late.append(v)
late = np.array(late)
print("St 8 to 16, lumped: angle {:.1f} to {:.1f}, misfit {:.2f} to {:.2f}; rate ratio over 11 {:.1f} to {:.1f}, over 22 {:.1f} to {:.1f}".format(
    late[:, 1].min(), late[:, 1].max(), late[:, 2].min(), late[:, 2].max(), late[:, 3].min(), late[:, 3].max(), late[:, 4].min(), late[:, 4].max()))
