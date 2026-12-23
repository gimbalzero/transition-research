"""Exact statements behind reports/turbmom_ops/ideas/v2_foundation.md. Algebra only: no flow is solved, no data are read.

Local frame (r, theta, z), rotating at Om = V/r of the mean at the point. Mean gradients left in that frame:
S = dU_z/dr and A = r d(V/r)/dr. One Fourier mode, wave vector k, velocity u, k.u = 0, no viscosity.
"""
import sympy as sp

Om, S, A, t, c, s = sp.symbols("Omega S A t c s", real=True)
kr, kt, kz, a, b = sp.symbols("k_r k_t k_z a b", real=True)


def rate(k, u, Om, S, A):
    """du/dt of one mode: shear, Coriolis and the exact pressure that keeps k.u = 0 while k turns."""
    G = sp.Matrix([[0, 0, 0], [A, 0, 0], [S, 0, 0]])            # G_ij = dU_i/dx_j
    f = -G * u - 2 * Om * sp.Matrix([-u[1], u[0], 0])
    kdot = -G.T * k
    p = (k.dot(f) + kdot.dot(u)) / k.dot(k)
    return sp.simplify(f - p * k), kdot


def out(name, value):
    print(f"{name}: {sp.simplify(value)}")


# 0. the frame used is the exact cylindrical mean flow: stress production in the local frame
R = sp.Matrix(3, 3, lambda i, j: sp.Symbol("R%d%d" % (min(i, j), max(i, j))))
G = sp.Matrix([[0, 0, 0], [A, 0, 0], [S, 0, 0]])
E = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])
P = -(R * G.T + G * R) - 2 * Om * (E * R + R * E.T)
# inertial cylindrical form (b1d/rsm_equations.md section 3 with V/r = Om, V' = Om + A, frame at rest)
Vr, Vp = Om, Om + A
out("E0 rr", P[0, 0] - 4 * Vr * R[0, 1])
out("E0 tt", P[1, 1] + 2 * (Vp + Vr) * R[0, 1])
out("E0 rt", P[0, 1] - (2 * Vr * R[1, 1] - (Vp + Vr) * R[0, 0]))
out("E0 rz", P[0, 2] - (2 * Vr * R[1, 2] - S * R[0, 0]))
out("E0 tz", P[1, 2] + (Vp + Vr) * R[0, 2] + S * R[0, 1])

# 1. pure rotation: each mode turns about its own wave vector at 2 Om k_z/k
k = sp.Matrix([kr, kt, kz])
u = k.cross(sp.Matrix([a, b, 1]))
d, _ = rate(k, u, Om, 0, 0)
out("E1 pure rotation, du/dt + 2 Om (k_z/k^2) k x u", (d + 2 * Om * kz / k.dot(k) * k.cross(u)).norm())

# 2. modes uniform along the rotation axis do not feel it
k = sp.Matrix([kr, kt, 0])
u = k.cross(sp.Matrix([a, b, 1]))
d1, _ = rate(k, u, Om, S, A)
d0, _ = rate(k, u, 0, S, A)
out("E2 k_z = 0, effect of Omega", (d1 - d0).norm())

# 3. incompressibility ties the azimuthal stresses to the tilt (k_r = 0)
ur, uz = sp.symbols("u_r u_z", real=True)
ut = -(kz / kt) * uz
out("E3 k_r = 0, u_r u_t + (k_z/k_t) u_r u_z", ur * ut + kz / kt * ur * uz)
out("E3 k_r = 0, u_t u_z + (k_z/k_t) u_z^2", ut * uz + kz / kt * uz**2)

# 4. eddies aligned with the total mean shear (k_r stays 0): k = (0, S, -A)
g2 = S**2 + A**2
k = sp.Matrix([0, S, -A])
u = sp.Matrix([ur, A / S * uz, uz])
out("E4 k.u", k.dot(u))
d, kdot = rate(k, u, Om, S, A)
out("E4 dk/dt", kdot.norm())
M = sp.Matrix([[d[0].coeff(ur) if d[0].has(ur) else 0, sp.diff(d[0], uz)], [sp.diff(d[2], ur), sp.diff(d[2], uz)]])
out("E4 trace", M.trace())
omega2 = 2 * Om * A * (1 + 2 * Om * A / g2)
out("E4 frequency^2 minus 2 Om A (1 + 2 Om A/(S^2 + A^2))", M.det() - omega2)

# 5. the same with A = 0, k = (0, s, c): growth^2 at k_r = 0 (instantaneous) = 2 Om c (S s - 2 Om c)
k = sp.Matrix([0, s, c])
u = sp.Matrix([ur, -c / s * uz, uz])
G2 = sp.Matrix([[0, 0, 0], [0, 0, 0], [S, 0, 0]])
f = -G2 * u - 2 * Om * sp.Matrix([-u[1], u[0], 0])
p = k.dot(f) / (s**2 + c**2)
d = (f - p * k).subs(s**2, 1 - c**2)
M = sp.Matrix([[sp.diff(d[0], ur), sp.diff(d[0], uz)], [sp.diff(d[2], ur), sp.diff(d[2], uz)]])
g = sp.simplify((-M.det()).subs(s, sp.sqrt(1 - c**2)))
out("E5 A = 0, growth^2 + 2 Om c (2 Om c - S sqrt(1-c^2)) (k_r = 0, turning of k left out)",
    g + 2 * Om * c * (2 * Om * c - S * sp.sqrt(1 - c**2)))

# 5b. any mode with k_r = 0 at one instant, k = (0, s, c), A not zero: instantaneous growth^2 and turning rate of k
G3 = sp.Matrix([[0, 0, 0], [A, 0, 0], [S, 0, 0]])
f = -G3 * u - 2 * Om * sp.Matrix([-u[1], u[0], 0])
p = k.dot(f) / (s**2 + c**2)
d = f - p * k
M = sp.Matrix([[sp.diff(d[0], ur), sp.diff(d[0], uz)], [sp.diff(d[2], ur), sp.diff(d[2], uz)]])
want = 2 * Om * c * (S * s - (A + 2 * Om) * c)
out("E5b growth^2 - 2 Om c (S s - (A + 2 Om) c) (turning of k left out)",
    (-M.det() - want).subs(s, sp.sqrt(1 - c**2)))
out("E5b dk_r/dt + A s + S c", (-G3.T * k)[0] + A * s + S * c)

# 6. one plane of shear (S = 0): spanwise rotation and curvature. Rolls: k along the rotation axis, never turned
G3 = sp.Matrix([[0, 0, 0], [A, 0, 0], [0, 0, 0]])
k = sp.Matrix([0, 0, 1])
u = sp.Matrix([ur, ut2 := sp.Symbol("u_t", real=True), 0])
d, kdot = rate(k, u, Om, 0, A)
M = sp.Matrix([[sp.diff(d[0], ur), sp.diff(d[0], ut2)], [sp.diff(d[1], ur), sp.diff(d[1], ut2)]])
out("E6 S = 0, rolls: growth^2 + 2 Om (A + 2 Om)", -M.det() + 2 * Om * (A + 2 * Om))
out("E6 dk/dt", kdot.norm())

# 8. the exact mode equation, turning included: w = k^2 u_r, e = k_t u_z - k_z u_t... signs as in the screen
k = sp.Matrix([kr, kt, kz])
uz1, ut1 = sp.symbols("u_z1 u_t1", real=True)
u = sp.Matrix([-(kt * ut1 + kz * uz1) / kr, ut1, uz1])
d, kdot = rate(k, u, Om, S, A)
k2 = k.dot(k)
w = k2 * u[0]
e = kt * u[2] - kz * u[1]
dw = k2 * d[0] + 2 * k.dot(kdot) * u[0]
de = kt * d[2] - kz * d[1]
out("E8 dw/dt + 2 Om k_z e", dw + 2 * Om * kz * e)
out("E8 de/dt - ((A + 2 Om) k_z - S k_t) w/k^2", de - ((A + 2 * Om) * kz - S * kt) * w / k2)
# second derivative of u_r at k_r = 0: w'' = -2 Om k_z B w/k^2 and k^2 = 1 + (T t)^2, T = A k_t + S k_z
T = sp.Symbol("T", real=True)
q = sp.Symbol("Q", real=True)                         # Q = 2 Om k_z B
wf = sp.Function("w")
ddu = sp.diff(wf(t) / (1 + T**2 * t**2), t, 2).subs(sp.Derivative(wf(t), (t, 2)), -q * wf(t) / (1 + T**2 * t**2))
out("E9 k_r = 0: u_r''/u_r + Q + 2 T^2", ddu.subs(t, 0).doit() / wf(0) + q + 2 * T**2)

# 7. no finite linear state reproduces pure rotation: Hankel determinants of the moments of cos(4 Om n t)
# signal g(t) = int_{-1}^{1} w(n) cos(4 Om n t) dn, w = (1 - n^2)^2 ; its even derivatives at 0 are +-(4 Om)^(2j) m_j
n = sp.Symbol("n")
m = [sp.integrate(n**(2 * j) * (1 - n**2)**2, (n, -1, 1)) for j in range(16)]
dets = [sp.Matrix(q, q, lambda i, j: m[i + j]).det() for q in range(1, 9)]
print("E7 Hankel determinants of size 1..8 all positive:", all(x > 0 for x in dets))
