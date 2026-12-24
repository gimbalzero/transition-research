"""Checks of the exact statements in ../v2_rival.md at arbitrary parameters. No flow data, no benchmark flow."""
import numpy as np
from renewal import grid, isotropic, life, mean_flow, rates

rng = np.random.default_rng(3)

print("E1 pure rotation leaves an isotropic state isotropic")
K, W = grid([0, 0, 1])
R, k0 = life(1.0, np.zeros((3, 3)), np.array([0, 0, 3.0]), K, W)
print(f"   max |R - I/3 tr| {abs(R - np.eye(3) * np.trace(R) / 3).max():.1e}")

print("E2 energy identity: k - k0 = T P")
G, Om = mean_flow(1.3, 0.4, 0.9)
K, W = grid([0, 0.4, 1.3])
R, k0 = life(0.8, G, Om, K, W)
print(f"   {np.trace(R) / 2 - k0:.5f} {-0.8 * np.einsum('ij,ij', R, G):.5f}")

print("E3 one rate for eddies aligned with the total shear: 2 On (2 On + St), On = om s/St")
for _ in range(3):
    dU, s, om = rng.normal(size=3)
    G, Om = mean_flow(dU, s, om)
    St = np.hypot(dU, s)
    e_s, e_n = np.array([0, s, dU]) / St, np.array([0, dU, -s]) / St
    # k along e_n, velocity in the (r, e_s) plane: 2x2 system
    k = e_n[None]
    B = np.array([[(rates(k, np.array([[q]]), G, Om)[1][0, 0] @ p) for q in (np.array([1.0, 0, 0]), e_s)]
                  for p in (np.array([1.0, 0, 0]), e_s)])
    On = om * s / St
    ls = 2 * om * s / St**2 * (s * (s + 2 * om) + dU**2)
    print(f"   -lambda^2 {np.linalg.det(B):+.6f}  formula {2 * On * (2 * On + St):+.6f}  vortex form {ls:+.6f}  trace {np.trace(B):.1e}")

print("E4 axis-aligned eddies (kz = 0): Coriolis drops out; closed forms at age t, a = s t")
n = 4000
p = (np.arange(n) + 0.5) * 2 * np.pi / n
K0 = np.stack([np.cos(p), np.sin(p), 0 * p], 1)
for s, om in ((1.0, 0.0), (1.0, 5.0), (2.5, 1.7)):
    G, Om = mean_flow(1.0, s, om)
    k, U = K0, isotropic(K0)
    k0, U0 = k, U.copy()
    U0[..., 2] = 0                                 # keep the cross-plane motion only
    U = U0
    m, t = 2000, 1.6
    h = t / m
    for _ in range(m):
        a, A = rates(k, U, G, Om)
        b, B = rates(k + h / 2 * a, U + h / 2 * A, G, Om)
        c, C = rates(k + h / 2 * b, U + h / 2 * B, G, Om)
        d, D = rates(k + h * c, U + h * C, G, Om)
        k, U = k + h / 6 * (a + 2 * b + 2 * c + d), U + h / 6 * (A + 2 * B + 2 * C + D)
    S, S0 = np.einsum("api,apj->ij", U, U), np.einsum("api,apj->ij", U0, U0)
    a = s * t
    print(f"   s {s} om {om}: rr/rr0 {S[0,0]/S0[0,0]:.5f} (1)  rtheta/rr0 {S[0,1]/S0[0,0]:+.1e} (0)  "
          f"-rz/(rr0 U') {-S[0,2]/S0[0,0]:.5f} ({2/s*np.arctan(a/2):.5f})  tz/rz {S[1,2]/S[0,2]:+.5f} "
          f"({0.5*np.log(1+a*a/4)/np.arctan(a/2):+.5f})")

print("E5 grid: plane shear, S T = 2, stress over k (12, 23 components) on two grids")
for res in ((48, 64), (96, 128)):
    G, Om = mean_flow(2.0, 0.0, 0.0)
    R, k0 = life(1.0, G, Om, *grid([0, 0, 1], *res))
    print(f"   {res}: -rz/k {-2*R[0,2]/np.trace(R):.6f} rr/k {2*R[0,0]/np.trace(R):.6f} 1-k0/k {1-2*k0/np.trace(R):.6f}")

print("E6 plane shear without rotation, equal lives: S T, S k/eps, -rz/k, rr/k, zz/k, tt/k")
for ST in (1, 2, 3, 4):
    G, Om = mean_flow(float(ST), 0.0, 0.0)
    R, k0 = life(1.0, G, Om, *grid([0, 0, 1]))
    k = np.trace(R) / 2
    print(f"   {ST} {ST/(1-k0/k):6.3f} {-R[0,2]/k:.4f} {R[0,0]/k:.4f} {R[2,2]/k:.4f} {R[1,1]/k:.4f}")
