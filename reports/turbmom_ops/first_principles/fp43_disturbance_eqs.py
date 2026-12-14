"""fp43 (seconds): check of the exact linearised Lagrangian disturbance equations (8.1)-(8.3) of DERIV_LRA_T.
2D periodic box; total velocity W = U(y) e_1 + u with U = A sin y (an exact steady Euler flow, U'' != 0).
Two nearby states: (u, particle at a) and (u + e du, particle at a + e da). The exact Lagrangian accelerations come
from Euler: dW/dt = -grad P, Lap P = -d_i d_j (W_i W_j); the fluctuation acceleration is F = -grad P - U'(a_2) u_2 e_1.
Prediction (8.1)-(8.3), with dv = [u'(a') - u(a)]/e and the Eulerian du:
  [F'(a') - F(a)]/e -> -U' dv_2 e1 - U'' da_2 v_2 e1 - (da.grad) grad P (a) - grad dp (a),
        Lap dp = -2U' d_1 du_2 - 2 d_i d_j (u_i du_j)
  [W'(a') - W(a)]/e -> dv + U' da_2 e1            (8.1)
  du(a) = dv - (da.grad) u (a)                     (8.3)
Evaluation off the grid is by exact Fourier interpolation; e -> 0 by Richardson."""
import numpy as np

N = 32
x = 2 * np.pi * np.arange(N) / N
X, Y = np.meshgrid(x, x, indexing="ij")
k = np.fft.fftfreq(N, 1 / N)
KX, KY = np.meshgrid(k, k, indexing="ij")
K2 = KX**2 + KY**2; K2i = np.where(K2 == 0, 0, 1 / np.where(K2 == 0, 1, K2))
Aamp = 0.8
U = Aamp * np.sin(Y); Up = lambda y: Aamp * np.cos(y); Upp = lambda y: -Aamp * np.sin(y)
rng = np.random.default_rng(11)


def rand_solenoidal(scale):
    psi_h = np.zeros((N, N), complex)
    for (a, b) in [(1, 2), (2, -1), (3, 1), (-1, 3), (2, 2)]:
        c = (rng.normal() + 1j * rng.normal()) * scale
        psi_h[a % N, b % N] += c * N * N; psi_h[-a % N, -b % N] += np.conj(c) * N * N
    psi = np.real(np.fft.ifft2(psi_h))
    ph = np.fft.fft2(psi)
    return np.real(np.fft.ifft2(1j * KY * ph)), np.real(np.fft.ifft2(-1j * KX * ph))


def d(f, kk):
    return np.real(np.fft.ifft2(1j * kk * np.fft.fft2(f)))


def poisson(rhs):
    return np.real(np.fft.ifft2(-np.fft.fft2(rhs) * K2i))


def interp(f, p):
    fh = np.fft.fft2(f) / N**2
    return np.real(np.sum(fh * np.exp(1j * (KX * p[0] + KY * p[1]))))


def accel(u1, u2, p):
    W1, W2 = U + u1, u2
    rhs = -(d(d(W1 * W1, KX), KX) + 2 * d(d(W1 * W2, KX), KY) + d(d(W2 * W2, KY), KY))
    P = poisson(rhs)
    gx, gy = interp(d(P, KX), p), interp(d(P, KY), p)
    return np.array([-gx - Up(p[1]) * interp(u2, p), -gy]), P


u1, u2 = rand_solenoidal(0.3)
du1, du2 = rand_solenoidal(1.0)
a = np.array([1.3, 2.1]); da = np.array([0.7, -0.4])
F0, P = accel(u1, u2, a)
v = np.array([interp(u1, a), interp(u2, a)])

def diff(e):
    Fe, _ = accel(u1 + e * du1, u2 + e * du2, a + e * da)
    ve = np.array([interp(u1 + e * du1, a + e * da), interp(u2 + e * du2, a + e * da)])
    We = ve + np.array([Aamp * np.sin((a + e * da)[1]), 0]); W0 = v + np.array([Aamp * np.sin(a[1]), 0])
    return (Fe - F0) / e, (ve - v) / e, (We - W0) / e

r1, r2 = diff(1e-4), diff(2e-4)
lhsF = 2 * r1[0] - r2[0]; dv = 2 * r1[1] - r2[1]; dW = 2 * r1[2] - r2[2]

# prediction
rhs_dp = -2 * Up(Y) * d(du2, KX) - 2 * (d(d(u1 * du1, KX), KX) + d(d(u1 * du2, KX), KY)
                                       + d(d(u2 * du1, KY), KX) + d(d(u2 * du2, KY), KY))
dp = poisson(rhs_dp)
hess = np.array([[interp(d(d(P, KX), KX), a), interp(d(d(P, KX), KY), a)],
                 [interp(d(d(P, KY), KX), a), interp(d(d(P, KY), KY), a)]])
pred = (np.array([-Up(a[1]) * dv[1] - Upp(a[1]) * da[1] * v[1], 0.0]) - hess @ da
        - np.array([interp(d(dp, KX), a), interp(d(dp, KY), a)]))
gradu = np.array([[interp(d(u1, KX), a), interp(d(u1, KY), a)], [interp(d(u2, KX), a), interp(d(u2, KY), a)]])
du_at_a = np.array([interp(du1, a), interp(du2, a)])
print("fp43: exact linearised Lagrangian disturbance equations, 2D, U = 0.8 sin y")
print(f"   (8.2) acceleration: finite difference {np.round(lhsF, 7)}  prediction {np.round(pred, 7)}  "
      f"rel diff {np.abs(lhsF - pred).max() / np.abs(pred).max():.1e}")
p81 = dv + np.array([Up(a[1]) * da[1], 0])
print(f"   (8.1) trajectory:   finite difference {np.round(dW, 7)}  prediction {np.round(p81, 7)}  "
      f"rel diff {np.abs(dW - p81).max() / np.abs(p81).max():.1e}")
p83 = dv - gradu @ da
print(f"   (8.3) Eulerian du:  field value       {np.round(du_at_a, 7)}  prediction {np.round(p83, 7)}  "
      f"rel diff {np.abs(du_at_a - p83).max() / np.abs(p83).max():.1e}")
