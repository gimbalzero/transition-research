"""fp54 (seconds): module 6 parts.
(1) The solenoidal basis S spans range(P): P S = S and S^+ S = I.
(2) solve_R: with random Gam_t, G_t (solenoidal) and N, the projected residual of
    L R + R L^+ + sum (Gam R G^+ + G R Gam^+) + N + N^+ vanishes, and R is Hermitian and solenoidal.
(3) response() with no background (S1 = 0) equals the RDT response expm(L tau) P (fp46).
(4) response() with one background mode: Magnus midpoint error falls like h^2 (substeps 4, 8, 16 against 32)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.linalg import expm
from lra_t.grid import HalfLine
from lra_t.ops import Ops
from lra_t.field import Field
from lra_t.assemble import ModeCache
from lra_t.solve import sol_basis, solve_R, response

print("fp54: module 6 parts")
rng = np.random.default_rng(54)
n = 16; g = HalfLine(n); th = 0.5; ops = Ops(g, th)
S, Sl = sol_basis(ops)
print(f"  (1) |P S - S| = {np.abs(ops.P @ S - S).max():.1e}, |S^+ S - I| = {np.abs(Sl @ S - np.eye(S.shape[1])).max():.1e}")
rc = lambda: rng.normal(size=(3 * n, 3 * n)) + 1j * rng.normal(size=(3 * n, 3 * n))
P = ops.P
Gam = np.array([0.3 * P @ rc() for _ in range(3)]); Gk = np.array([P @ rc() @ P * 0.2 for _ in range(3)])
N = P @ rc() @ P.conj().T
R = solve_R(ops, S, Sl, N, Gam, Gk)
E = ops.L @ R + R @ ops.L.conj().T + N + N.conj().T
for t in range(3):
    E += Gam[t] @ R @ Gk[t].conj().T + Gk[t] @ R @ Gam[t].conj().T
res = np.abs(Sl @ E @ Sl.conj().T).max() / np.abs(Sl @ N @ Sl.conj().T).max()
print(f"  (2) projected residual {res:.1e}; |R - R^+| = {np.abs(R - R.conj().T).max():.1e}; |P R - R| = {np.abs(P @ R - R).max():.1e}")

tg = HalfLine(6)
B = S[:, :6]
r = [B @ np.diag(rng.uniform(0.5, 1, 6)) @ B.conj().T for _ in range(4)]
gop = [[B @ (0.1 * rng.normal(size=(6, 6))) @ Sl[:6] * np.exp(-t) for t in tg.xi] for _ in range(4)]
F = Field(g, tg, r, gop)
taus = np.linspace(0, 2.0, 9)
c0 = ModeCache(F, taus)
G0 = response(ops, c0, taus, ([], np.array([])), np.arange(9))
print(f"  (3) no background: max |G - expm(L tau) P| = {max(np.abs(G0[l] - expm(ops.L * t) @ P).max() for l, t in enumerate(taus)):.1e}")
qq = ([(0.7, -0.4)], np.array([2e-3]))   # small weight: random tables are not a consistent covariance, and only the order is tested
def run(m):
    tf = np.linspace(0, 2.0, 8 * m + 1)
    return response(ops, ModeCache(F, tf), tf, qq, np.arange(0, 8 * m + 1, m))
ref = run(32)
for m in (4, 8, 16):
    print(f"  (4) substeps {m:2d}: max |G - G_ref| / max |G_ref| = {np.abs(run(m) - ref).max() / np.abs(ref).max():.2e}")
# (5) the backward-Euler step: residual of (R - R0)/dt = op(R) + N + N^+ in the solenoidal subspace
R0 = solve_R(ops, S, Sl, N, Gam, Gk)
R1 = solve_R(ops, S, Sl, N, Gam, Gk, Rold=0.5 * R0, dt=0.3)
E1 = ops.L @ R1 + R1 @ ops.L.conj().T + N + N.conj().T - (R1 - 0.5 * R0) / 0.3
for t in range(3):
    E1 += Gam[t] @ R1 @ Gk[t].conj().T + Gk[t] @ R1 @ Gam[t].conj().T
print(f"  (5) backward-Euler step residual {np.abs(Sl @ E1 @ Sl.conj().T).max() / np.abs(Sl @ N @ Sl.conj().T).max():.1e}")
