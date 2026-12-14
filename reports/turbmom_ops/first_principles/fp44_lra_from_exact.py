"""fp44 (seconds): the LRA response term from the exact disturbance equations (8.1)-(8.3), U = 0, no wall.
Second order in the background amplitude, projected on solenoidal label fields, at a single instant.
Exact evaluation: the disturbance has label field dv = c e^{i p.x} (p.c = 0), and its Eulerian field is
du = dv o a^-1, with a = x + X(x) (delta a = 0 at this instant). Its pressure comes from (8.2) with the
background u: -grad dp = 2i k (k_i k_j (u_i du_j)^)/k^2. That gradient is evaluated at the displaced particle,
read on the labels at wavevector p, and projected with P(p). Background: u = eps (B e^{i(q.y + phi)} + cc) and
X = eps (A e^{i(q.x + phi)} + cc), sharing the phase phi, so <X u> != 0; averaged over phi.
Prediction (DERIV_LRA_T 8.5): P(p) <dv/dt>^(2) = -2 sum_{q' = +-q} p_b p_i C_bi(q') P(p) K' K'^T P(p) c / K'^2,
K' = p + q', with C_bi(q) = <X_b(-q) u_i(q)> = eps^2 A*_b B_i and C(-q) = eps^2 A_b B*_i.
In LRA form this is -2 int_s^t dr sum_q [p.Q(q;t,r).p] P(p) K' K'^T P(p)/K'^2, since <X(t|s) u(t)> = int_s^t Q dr.
The test also confirms that the relabelling of du inside the pressure (T_a) drops out after the projection."""
import itertools
import numpy as np

N = 24
g1 = 2 * np.pi * np.arange(N) / N
Z = np.array(np.meshgrid(g1, g1, g1, indexing="ij"))


def Pm(k):
    return np.eye(3) - np.outer(k, k) / (k @ k)


def run(eps, A, B, q, p, c, phi, nmax=4):
    ph = np.tensordot(q, Z, 1) + phi
    X = eps * 2 * np.real(A[:, None, None, None] * np.exp(1j * ph))
    a = Z + X
    # Fourier coefficients of du = dv o a^-1 at k = p + n q
    du = {}
    for n in range(-nmax, nmax + 1):
        k = p + n * q
        e = np.exp(-1j * np.tensordot(k, a, 1)) * np.exp(1j * np.tensordot(p, Z, 1))
        du[n] = c * np.mean(e)
    um = {1: eps * B * np.exp(1j * phi), -1: eps * np.conj(B) * np.exp(-1j * phi)}
    # -grad dp at k = p + n q, from the products u(+-q) du(p + m q)
    F = {}
    for n in range(-nmax, nmax + 1):
        k = p + n * q
        k2 = k @ k
        if k2 == 0:
            continue
        acc = np.zeros(3, complex)
        for s_, uu in um.items():
            m = n - s_
            if m in du:
                acc += 2j * k * (k @ uu) * (k @ du[m]) / k2
        F[n] = acc
    field = np.zeros((3,) + Z.shape[1:], complex)
    for n, Fk in F.items():
        k = p + n * q
        field += Fk[:, None, None, None] * np.exp(1j * np.tensordot(k, a, 1))
    e = np.exp(-1j * np.tensordot(p, Z, 1))
    lab = np.array([np.mean(field[j] * e) for j in range(3)])
    return Pm(p) @ lab


rng = np.random.default_rng(2)
p = np.array([2.0, -1.0, 1.0]); q = np.array([1.0, 1.0, -2.0])
def sol(v, k):
    return v - k * (k @ v) / (k @ k)
A = sol(rng.normal(size=3) + 1j * rng.normal(size=3), q)
B = sol(rng.normal(size=3) + 1j * rng.normal(size=3), q)
c = sol(rng.normal(size=3) + 1j * rng.normal(size=3), p)
M = 16; phis = 2 * np.pi * np.arange(M) / M
vals = [np.mean([run(e, A, B, q, p, c, f) for f in phis], axis=0) for e in (2e-3, 4e-3)]
exact = (16 * vals[0] - vals[1]) / 12 / 4e-6
pred = np.zeros(3, complex)
for qq, C in ((q, np.outer(np.conj(A), B)), (-q, np.outer(A, np.conj(B)))):
    Kp = p + qq
    pred += -2 * (p @ C @ p) * (Pm(p) @ np.outer(Kp, Kp) @ Pm(p) @ c) / (Kp @ Kp)
print("fp44: LRA response term from the exact disturbance equations (U = 0), coefficient of eps^2")
print("   exact     ", np.round(exact, 6))
print("   prediction", np.round(pred, 6), f"  max diff {np.abs(exact - pred).max():.1e}")
print("   sign check: Re <c, term> / |c|^2 =", round(float(np.real(np.vdot(c, pred)) / np.real(np.vdot(c, c))), 6))
