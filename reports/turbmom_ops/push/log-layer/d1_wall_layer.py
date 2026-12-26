"""Model problem, not a closure: one wave |k| = 1 over a wall, eddy viscosity c*y put in by hand, carrying by U = ln y, noise at y ~ 1.
    0 = A R + R A^H + Q,   A u = d/dy(c y du/dy) - i cos(t) ln(y) u - c y u
How does the wall layer y << 1 look, and how fast is the limit 'no slip at y_v -> 0' reached?  Scale-free wall: zero flux."""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap


def solve(xv, cos, c=0.4, wall="noslip", dx=0.05, top=2.5):
    n = int(round((top - xv) / dx))
    x = xv + dx * np.arange(1, n)                        # u = 0 at the top; at x = xv: u = 0 or no flux
    y = np.exp(x)
    D = (np.diag(np.ones(n - 2), 1) + np.diag(np.ones(n - 2), -1) - 2 * np.eye(n - 1)) / dx**2
    if wall == "free":
        D[0, 0] += 1 / dx**2
    A = np.diag(c / y) @ D - np.diag(1j * cos * x + c * y)
    f = y * np.exp(-y)
    Q = np.outer(f, f) * np.exp(-(x[:, None] - x) ** 2)
    R = lyap(A, -Q.astype(complex))
    return x, (R + R.conj().T) / 2


at = lambda x, v: int(np.argmin(abs(x - v)))
print("slip^2: R at y = e^-8 (first table), e^-3 (second)")
for cos in (0.0, 1.0):
    for dx in (0.05, 0.025):
        x, R = solve(-9.0, cos, wall="free", dx=dx)
        i1, i0 = at(x, 0), at(x, -8.0)
        free, slip = R[i1, i1].real, R[i0, i0].real
        print(f"cos {cos}  dx {dx}  free wall: R(1,1) = {free:.5f}  slip^2 = {slip:.5f}")
    print("   y      Re[R(y,y0)/R(y0,y0)]-1   Im     (Re)/y     Im/(y ln y)   [y0 = e^-8]")
    for v in (-6, -5, -4, -3, -2):
        q = R[at(x, v), i0] / R[i0, i0] - 1
        y = np.exp(v)
        print(f"  {y:.4f}  {q.real:+.3e}  {q.imag:+.3e}  {q.real / y:+.3f}  {q.imag / (y * v):+.3f}")
    print("   ln(1/y_v)   R(1,1)/free - 1   times ln    slip^2/free - 1   times ln   extra slope du/dln y over u at e^-3, times ln(e^-3/y_v)")
    x, F = solve(-19.0, cos, wall="free")
    slope = lambda x, R: ((R[at(x, -3) + 1, at(x, 0)] - R[at(x, -3) - 1, at(x, 0)]) / 0.1 / R[at(x, -3), at(x, 0)]).real
    g = lambda x, R, v: R[at(x, v), at(x, v)].real
    for L in (5, 7, 10, 14, 18):
        x2, R = solve(-float(L), cos)
        a, b = g(x2, R, 0) / g(x, F, 0) - 1, g(x2, R, -3) / g(x, F, -3) - 1
        print(f"  {L:4d}   {a:+.4f}   {a * L:+.3f}   {b:+.4f}   {b * L:+.3f}   {(slope(x2, R) - slope(x, F)) * (L - 3):+.3f}")
