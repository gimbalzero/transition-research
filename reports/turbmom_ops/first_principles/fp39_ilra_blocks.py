"""fp39 (building-block tests, seconds): the channel-closure building blocks of the outside derivation (replies 4-5),
coded independently here and tested against exact identities. No solve for kappa.

B1  triad energy identity of the bounded-domain vertex (155) on the half-line, for solenoidal fields with v = 0 at the
    wall but u, w != 0 there (inviscid slip): Re[c*.N_g(a,b) + a*.N_a(c,b~) + b*.N_b(c,a~)] integrated = 0, where
    N_g[f,h] = -(1/2)[(f.D^(h)) h + (h.D^(f)) f] and b~ is the field at -beta (complex conjugate).  Also the
    reply's complex form of (155).
B2  homogeneous limit of the slow-pressure self-energy (119): trace against P(K) equals 2 k^2 p^2 (1-z^2)^2 / q^2,
    the integrand of (69) (which fp36 showed gives K_o = 1.73), on random wavevector triads.
B3  rapid-distortion operator in the velocity basis, (100)-(101): advection by U, stretching -v U' e_x, rapid pressure
    from (D^2 - k^2) p = -2 i k_x U' v with Neumann walls, evolved exactly (matrix exponential) on a Chebyshev grid,
    against the inviscid Orr-Sommerfeld / Squire evolution of the same initial field; U = ln(y)."""
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.linalg import expm

# ---------------- B1 ----------------
y = sp.symbols("y", positive=True)


def field(g1, g3, vexpr, eexpr):
    """solenoidal (u, v, w) at wavevector (g1, g3) from v (v(0) = 0) and eta = i g3 u - i g1 w."""
    g2 = g1**2 + g3**2
    dv = sp.diff(vexpr, y)
    u = (sp.I * g1 * dv - sp.I * g3 * eexpr) / g2
    w = (sp.I * g3 * dv + sp.I * g1 * eexpr) / g2
    return [sp.simplify(u), vexpr, sp.simplify(w)]


def adv(f, h, wh):
    """(f . D^(h)) h_i with D^(h) = (i wh1, d/dy, i wh3)."""
    return [f[0] * sp.I * wh[0] * h[i] + f[1] * sp.diff(h[i], y) + f[2] * sp.I * wh[1] * h[i] for i in range(3)]


def N(f, wf, h, wh):
    A, B = adv(f, h, wh), adv(h, f, wf)
    return [-(A[i] + B[i]) / 2 for i in range(3)]


def dot_conj(c, n):
    return sum(sp.conjugate(c[i]) * n[i] for i in range(3))


def integ(expr):
    fr = sp.lambdify(y, sp.re(expr), "numpy"); fi = sp.lambdify(y, sp.im(expr), "numpy")
    return quad(fr, 0, 80, limit=400)[0] + 1j * quad(fi, 0, 80, limit=400)[0]


al, be = (0.7, 0.4), (-0.3, 0.9)
ga = (al[0] + be[0], al[1] + be[1])
a = field(*al, y * sp.exp(-y) * (1 + sp.Rational(3, 10) * sp.I * y), (1 + sp.I * y / 2) * sp.exp(-y))
b = field(*be, y * (1 - y / 3) * sp.exp(-1.3 * y), (sp.Rational(1, 2) - sp.I * y) * sp.exp(-y))
c = field(*ga, (y + sp.I * y**2) * sp.exp(-0.8 * y), (sp.Rational(1, 3) + y) * sp.exp(-1.1 * y))
conjf = lambda f: [sp.conjugate(fi) for fi in f]
mal, mbe = (-al[0], -al[1]), (-be[0], -be[1])
t1 = integ(dot_conj(c, N(a, al, b, be)))                 # gamma = alpha + beta
t2 = integ(dot_conj(a, N(c, ga, conjf(b), mbe)))          # alpha = gamma - beta
t3 = integ(dot_conj(b, N(c, ga, conjf(a), mal)))          # beta  = gamma - alpha
scale = abs(t1) + abs(t2) + abs(t3)
print("fp39 B1 triad energy, half-line, u,w != 0 at the wall:")
print(f"     terms {t1:.6f}, {t2:.6f}, {t3:.6f}")
print(f"     Re(sum)/scale = {(t1 + t2 + t3).real / scale:.2e}   (exact: 0)")
print(f"     reply's complex form t1 + conj(t2) + conj(t3), /scale = {abs(t1 + np.conj(t2) + np.conj(t3)) / scale:.2e}")
print(f"     wall values u_a(0) = {complex(sp.N(a[0].subs(y, 0))):.3f}, v_a(0) = {complex(sp.N(a[1].subs(y, 0))):.3f}")

# ---------------- B2 ----------------
rng = np.random.default_rng(1)
worst = 0.0
for _ in range(200):
    K = rng.normal(size=3); Pv = rng.normal(size=3); Q = K - Pv
    PK = np.eye(3) - np.outer(K, K) / (K @ K)
    PP = np.eye(3) - np.outer(Pv, Pv) / (Pv @ Pv)
    # (119): Sigma_ib = -2 P_im(K) (iQ_a)(iQ_m)(-1/Q^2)(-iP_b)(iK_c) P_ca(P)
    Sig = -2 * np.einsum("im,a,m,b,c,ca->ib", PK, 1j * Q, 1j * Q, -1j * Pv, 1j * K, PP) * (-1 / (Q @ Q))
    tr = np.trace(Sig @ PK) / 2                    # divide by G_ii = 2
    k, p = np.linalg.norm(K), np.linalg.norm(Pv); z = K @ Pv / (k * p)
    ref = k**2 * p**2 * (1 - z**2) ** 2 / (Q @ Q)
    worst = max(worst, abs(tr - ref) / ref)
print(f"fp39 B2 homogeneous limit of Sigma^(S): max relative difference to the (69) integrand over 200 triads = {worst:.1e}")

# ---------------- B3 ----------------
def cheb(n):
    xg = np.cos(np.pi * np.arange(n + 1) / n)
    cc = np.r_[2, np.ones(n - 1), 2] * (-1) ** np.arange(n + 1)
    X = np.tile(xg, (n + 1, 1)).T
    D = np.outer(cc, 1 / cc) / (X - X.T + np.eye(n + 1))
    return D - np.diag(D.sum(1)), xg


import sys
for n in (96, 128):
  y0, y1 = 0.05, 25.0
  D, xg = cheb(n)
  yy = y0 + (y1 - y0) * (xg + 1) / 2
  D = D * 2 / (y1 - y0); D2 = D @ D
  I = np.eye(n + 1)
  th = 0.6; kx, kz = np.cos(th), np.sin(th)
  U, U1, U2 = np.log(yy), 1 / yy, -1 / yy**2
  # Neumann Helmholtz solve (D^2 - 1) p = s, p'(y0) = p'(y1) = 0
  H = D2 - I
  H[0], H[-1] = D[0], D[-1]
  def solveN(s):
      r = s.copy(); r[0] = r[-1] = 0
      return np.linalg.solve(H, r)
  Pmat = np.linalg.solve(H, np.diag(np.r_[0, np.ones(n - 1), 0]))      # p = Pmat @ s
  Z = np.zeros((n + 1, n + 1))
  S_from_v = np.diag(-2j * kx * U1)                                     # source -2 i kx U' v
  Gp = Pmat @ S_from_v
  Ladv = np.diag(-1j * kx * U)
  L = np.block([[Ladv, -np.diag(U1) - 1j * kx * Gp, Z],
                [Z, Ladv - D @ Gp, Z],
                [Z, -1j * kz * Gp, Ladv]])
  # initial solenoidal field from v (zero at both walls) and eta
  v0 = (yy - y0) ** 2 * (y1 - yy) ** 2 * np.exp(-(yy - 2) ** 2) / 50
  e0 = (1 + 0.5j * yy) * np.exp(-yy / 2)
  dv0 = D @ v0
  u0 = (1j * kx * dv0 - 1j * kz * e0); w0 = (1j * kz * dv0 + 1j * kx * e0)
  st = expm(L * 2.0) @ np.r_[u0, v0, w0]
  uT, vT, wT = st[: n + 1], st[n + 1: 2 * n + 2], st[2 * n + 2:]
  etaT = 1j * kz * uT - 1j * kx * wT
  divT = 1j * kx * uT + D @ vT + 1j * kz * wT
  # Orr-Sommerfeld / Squire: d(Delta v)/dt = -i kx U Delta v + i kx U'' v (v = 0 at walls), d eta/dt = -i kx U eta - i kz U' v
  Dl = D2 - I
  inner = slice(1, n)
  Dli = Dl[inner, inner]
  Aos = np.linalg.solve(Dli, -1j * kx * np.diag(U[inner]) @ Dli + 1j * kx * np.diag(U2[inner]))
  Asq = np.diag(-1j * kx * U)
  Acp = np.zeros((n + 1, n - 1), complex); Acp[inner] = np.diag(-1j * kz * U1[inner])
  M = np.block([[Aos, np.zeros((n - 1, n + 1))], [Acp, Asq]])
  s2 = expm(M * 2.0) @ np.r_[v0[inner], e0]
  vOS = np.r_[0, s2[: n - 1], 0]; eOS = s2[n - 1:]
  print(f"fp39 B3 (n = {n}) rapid distortion, velocity-basis operator (100)-(101) against Orr-Sommerfeld/Squire, t = 2, U = ln y:")
  print(f"     max|v| {np.abs(vT).max():.4f}; max|v - v_OS| = {np.abs(vT - vOS).max():.2e}")
  print(f"     max|eta| {np.abs(etaT).max():.4f}; max|eta - eta_OS| = {np.abs(etaT - eOS).max():.2e}")
  print(f"     divergence after evolution max|div u|/max|u| = {np.abs(divT).max()/np.abs(uT).max():.2e};  v at walls {abs(vT[0]):.1e}, {abs(vT[-1]):.1e}")
