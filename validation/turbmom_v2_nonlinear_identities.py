"""Algebra behind reports/turbmom_ops/ideas/v2_nonlinear_part.md. No flow is solved, no data are read."""
import numpy as np
import sympy as sp

# T1. Triad coefficients in helical modes (Waleffe 1992): C_k ~ s_q q - s_p p and cyclic. Two exact invariants.
a, b, c = sp.symbols("a b c", real=True)              # a = s_k k, b = s_p p, c = s_q q
Ck, Cp, Cq = c - b, a - c, b - a
print("T1 energy: C_k + C_p + C_q =", sp.simplify(Ck + Cp + Cq))
print("T1 helicity: a C_k + b C_p + c C_q =", sp.expand(a * Ck + b * Cp + c * Cq))

# T2. x_i = s_i cos(theta_i). k + p + q = 0 along the axis gives a x_k + b x_p + c x_q = 0; resonance gives sum x_i = 0.
x = sp.Matrix([1, 1, 1]).cross(sp.Matrix([a, b, c]))
print("T2 resonant x is parallel to the coefficients: residual", list(sp.simplify(x - sp.Matrix([Ck, Cp, Cq]))))
# so x_k = 0 with any other x non-zero forces C_k = 0: a mode uniform along the axis gets nothing from the others.

# T3. steady third moment with exact frequency D and decorrelation m: Re 1/(m + i D)
m, D, h, h0 = sp.symbols("m D h h0", positive=True)
print("T3 Re 1/(m + iD) - m/(m^2 + D^2) =", sp.simplify(sp.re(sp.expand_complex(1 / (m + sp.I * D))) - m / (m**2 + D**2)))
# one rate for all three members: m = 3h/2, h = (3/2) h0^2 m/(m^2 + D^2)  ->  h^2 = h0^2 - 4 D^2/9 for a single D
e = sp.Rational(3, 2) * h0**2 * m / (m**2 + D**2)
print("T3 single frequency: h^2 - h0^2 + 4 D^2/9 =",
      sp.simplify((e.subs(m, 3 * h / 2) - h).subs(h, sp.sqrt(h0**2 - 4 * D**2 / 9)) * 1))

# T4. equal-size triads: only (+,+,-) type carry energy for k; D = 4 Omega n3, n3 = -n/2 + (sqrt3/2) sqrt(1-n^2) cos(phi)
phi = (np.arange(4000) + 0.5) * np.pi / 4000
mu, wm = np.polynomial.legendre.leggauss(64)
n = 0.5 * (mu + 1)
n3 = -0.5 * n[:, None] + np.sqrt(0.75) * np.sqrt(1 - n[:, None]**2) * np.cos(phi)


def rate(r):
    """h/h0 averaged over directions, r = Omega/h0, one rate for all directions."""
    lo, hi = 1e-9, 1.0
    for _ in range(80):
        y = 0.5 * (lo + hi)
        mm = 1.5 * y
        # n3 is uniform on (-1, 1) when k is isotropic, so the average is an arctangent
        g = 1.5 * np.arctan(4 * r / mm) / (4 * r)
        lo, hi = (y, hi) if g > y else (lo, y)
    return y


print("T4 weak limit: mean of n3^2 =", round(float((0.5 * wm * (n3**2).mean(1)).sum()), 6), "(exact 1/3)")
print('T4 strong limit, exact: 3 pi/16 =', round(3 * np.pi / 16, 6))
for r in (0.05, 0.1, 0.2, 0.5, 1, 2, 5, 20):
    y = rate(r)
    print(f"T4 Omega/h0 {r:<5} loss/h0 {y:.4f}   times Omega/h0 {y * r:.4f}   weak form {1 - 32 * r**2 / 27:.4f}")

# T5. stress ratios see only h (1 - f): loss h, return f isotropic + (1 - f - e) own shape + e leaves to small scales
hh, f, ee, C, I = sp.symbols("h f e C I")              # C one component of the state, I the isotropic one of equal energy
print("T5 change of C beyond an overall decay, minus -h f (C - I):",
      sp.expand(-hh * C + hh * (f * I + (1 - f - ee) * C) + hh * ee * C + hh * f * (C - I)))

# T6. loss and return written with projections: positive and energy conserving for any state (random finite example)
rng = np.random.default_rng(1)
N = 24
Q, _ = np.linalg.qr(rng.normal(size=(N, N)))
bands = np.split(np.arange(N), 4)
P = [Q[:, i] @ Q[:, i].T for i in bands]
X = rng.normal(size=(N, N))
Cm = X @ X.T
s = rng.uniform(0.1, 1, size=(4, N))                   # positive local rates s_b(x)
H = sum(0.5 * (np.diag(s[i]) @ P[i] + P[i] @ np.diag(s[i])) for i in range(4))
rho = np.diag(H @ Cm + Cm @ H)
print("T6 total loss positive for this state:", rho.sum() > 0, "; eigenvalues of H all positive:", np.linalg.eigvalsh(H).min() > 0)
B = [P[i] @ np.diag(np.sqrt(s[i])) @ P[i] for i in range(4)]
H2 = sum(x @ x for x in B)
print("T6 H = sum (P sqrt(s) P)^2: smallest eigenvalue positive:", np.linalg.eigvalsh(H2).min() > 0)

# T7. long-lived eddies of the pipe (aligned with the total mean shear), loss h, isotropic feed I to u_r and u_e:
#     du_r/dt = 2 Om (A/G) u_e,  du_e/dt = -(G + 2 Om A/G) u_r   (E4). Steady covariance.
Om, A, G, In = sp.symbols("Omega A G I", positive=True)
al, be = 2 * Om * A / G, G + 2 * Om * A / G
rr, re, uu = sp.symbols("rr re uu")
sol = sp.solve([-h * rr + 2 * al * re + In, -h * uu - 2 * be * re + In, al * uu - be * rr - h * re], [rr, re, uu], dict=True)[0]
w2 = 2 * Om * A * (1 + 2 * Om * A / G**2)
print("T7 <u_r u_e> + G I/(h^2 + 4 w^2) =", sp.simplify(sol[re] + G * In / (h**2 + 4 * w2)))
print("T7 (<u_r^2> + <u_e^2>) - (2 I/h)(1 + G^2/(h^2 + 4 w^2)) =",
      sp.simplify(sol[rr] + sol[uu] - 2 * In / h * (1 + G**2 / (h**2 + 4 * w2))))
print("T7 at Omega = 0: <u_r u_e> + G I/h^2 =", sp.simplify(sol[re].subs(Om, 0) + G * In / h**2))
# T8. frequency of any never-turning mode, k = (k_r, k_perp along the third direction): w0^2 k_perp^2/k^2
S_, kr_, kp_ = sp.symbols("S k_r k_p", positive=True)
g = sp.sqrt(S_**2 + A**2)
kt_, kz_ = kp_ * S_ / g, -kp_ * A / g
Bq = (A + 2 * Om) * kz_ - S_ * kt_
print("T8 2 Om k_z B/k^2 - w0^2 k_p^2/k^2 =",
      sp.simplify((2 * Om * kz_ * Bq - w2.subs(G, g) * kp_**2) / (kr_**2 + kp_**2)))

# T9. the same eddies per <u_r^2>, and the extra loss a one-point model would infer. a = 2 Om A/G
aa = sp.Symbol("a", positive=True)
ratio = sp.simplify(sol[re] / sol[rr]).subs(Om, aa * G / (2 * A))
print("T9 <u_r u_e>/<u_r^2> + G h/(h^2 + 2 a G + 4 a^2) =", sp.simplify(ratio + G * h / (h**2 + 2 * aa * G + 4 * aa**2)))
print("T9 its magnitude falls as h falls only if h^2 < 2aG + 4a^2: derivative numerator:",
      sp.factor(sp.numer(sp.together(sp.diff(G * h / (h**2 + 2 * aa * G + 4 * aa**2), h)))))
print("T9 inferred loss rate G <u_r^2>/|<u_r u_e>| - h - 2a(G + 2a)/h =",
      sp.simplify(-G / ratio - h - 2 * aa * (G + 2 * aa) / h))
