"""Paper checks for ideas/v2_ten_ideas.md. Algebra only: no flow solved, no data file read.
R > 0 is the stabilised side, R = -1 zero absolute vorticity; frame rotation 2*Omega = -R*S for U = S*y.
Measured numbers are the ones printed in b1d/what_a_rule_needs.md, section 2."""
import numpy as np
import sympy as sp
from scipy.optimize import brentq
from scipy.special import j0, i0

y, z, x, R, S = sp.symbols("y z x R S", real=True)


def curl(F):
    return sp.Matrix([sp.diff(F[2], y) - sp.diff(F[1], z), sp.diff(F[0], z) - sp.diff(F[2], x),
                      sp.diff(F[1], x) - sp.diff(F[0], y)])


print("1. circulation: mean force <xi x curl(xi x W)> along x, W = (0, 0, W(y))")
W, f = sp.Function("W")(y), sp.Function("f")(y)
for name, s, xi in (("uniform along the stream", 1, sp.Matrix([0, f * sp.cos(z), -sp.diff(f, y) * sp.sin(z)])),
                    ("uniform across the span", 0, sp.Matrix([-sp.diff(f, y) * sp.sin(x), f * sp.cos(x), 0]))):
    e = xi.cross(curl(xi.cross(sp.Matrix([0, 0, W]))))[0]
    av = sp.integrate(sp.integrate(sp.expand(e), (z, 0, 2 * sp.pi)), (x, 0, 2 * sp.pi)) / (4 * sp.pi**2)
    v2 = f**2 / 2
    print(f"   eddies {name}: force + v2 W' + s (v2)' W with s = {s}:",
          sp.simplify(av + v2 * sp.diff(W, y) + s * sp.diff(v2, y) * W))
s, c = sp.symbols("s c", positive=True)
w = c * y**(-s)
print("   constant-stress layer, v2 ~ y, W ~ y^-s: residual", sp.simplify(y * sp.diff(w, y) + s * w),
      "-> log law only for s = 1; then stress ~ U' - 2 Omega = S (1 + R), zero at R = -1")

print("2. impulse of a compact eddy: dp/dt = -G^T p + a p x W")
th, ph = sp.symbols("theta phi")
n = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
p = sp.Matrix(sp.symbols("p1:4"))
w3 = sp.Matrix([0, 0, sp.Symbol("w")])
F = (3 * n * n.dot(p) - p).cross(w3) / (4 * sp.pi)
surf = (n * n.dot(F) - F).applyfunc(
    lambda q: sp.integrate(sp.integrate(sp.expand(q * sp.sin(th)), (ph, 0, 2 * sp.pi)), (th, 0, sp.pi))) / 2
ratio = sp.simplify(surf[0] / p.cross(w3)[0])
a = sp.Rational(2, 3) + ratio
print("   volume part 2/3 (momentum in a sphere), surface part", ratio, "-> a =", a)
G = sp.Matrix([[0, S, 0], [0, 0, 0], [0, 0, 0]])
wz = -S * (1 + R)
A = -G.T + a * sp.Matrix([[0, wz, 0], [-wz, 0, 0], [0, 0, 0]])
g2 = sp.factor(-A[:2, :2].det())
print("   growth rate squared:", g2, "; rate/S at R = -1, -1/2, 0, +1/2:",
      [round(float(sp.sqrt(g2.subs({S: 1, R: r}))), 3) for r in (-1, sp.Rational(-1, 2), 0, sp.Rational(1, 2))])

print("5. available energy of a layer U = S y, share of its own energy that can be released")
yy = (np.arange(4000) + .5) / 4000 - .5
for r in (-1, -.5, 0, .5):
    M = (1 + r) * yy
    e0 = np.mean(yy**2)
    order = np.sort(M) if r > 0 else np.sort(M)[::-1]           # best order of parcels that keep u - 2 Omega y
    e1 = min(np.mean((M - r * yy)**2), np.mean((order - r * yy)**2))
    cm = np.clip(r / (1 + r), -1, 1) if r > -1 else 0.           # mixing: slope of M times cm in [-1, 1]
    e2 = np.mean((cm * M - r * yy)**2)
    print(f"   R {r:+.1f}: reordering only {1 - e1 / e0:.3f} (formula {max(-4 * r * (1 + r), 0):.3f}), mixing allowed {1 - e2 / e0:.3f}")

print("6. vortex tubes without axial flow: R_ij = q2 (delta_ij - T_ij)/2, T = <t t>")
print("   largest b_11 =", sp.Rational(1, 6), "at T_11 = 0; sources 0.212 +- 0.049")
T11 = 2 * (1 / 6 - .163)
T22 = 2 * (1 / 3 / 2 + .157 + .035)
print(f"   at b_11 = 0.163: T_11 = {T11:.4f}, T_22 at most {T22:.3f}, so -b_12 at most {np.sqrt(T11 * T22) / 2:.3f}; sources 0.146 to 0.166")

print("7. gain: life T ends when mean energy of streamwise-long eddies has grown by g; X = S T, B = R (1 + R)")


def gain(X, B):
    return 1 + (X * X / 4 if abs(B) < 1e-12 else (1 - (j0(2 * np.sqrt(B) * X) if B > 0 else i0(2 * np.sqrt(-B) * X))) / (4 * B))


def direct(X, r, m=400):                                          # same number from the equations, no formula
    cc = np.cos((np.arange(m) + .5) * np.pi / m)
    B = complex(r * (1 + r))
    out = 0.
    for ci in cc:
        q = ci * np.sqrt(B) * X
        co, si = np.cos(q), (ci * X * np.sinc(q / np.pi) if q == 0 else ci * X * np.sin(q) / q)
        E = np.array([[co, -(1 + r) * si], [r * si, co]])
        out += np.sum(np.abs(E)**2) / 2 / m
    return out


for r in (-1.2, -.5, 0., .3):
    print(f"   check at X 1.6, R {r:+.1f}: formula {gain(1.6, r * (1 + r)):.6f}, equations {direct(1.6, r):.6f}")
aa = np.linspace(.2, 12, 118001)
q2 = 2 + aa**2 / 6
b11, b22, b12 = (1 + aa**2 / 6) / q2 - 1 / 3, .5 / q2 - 1 / 3, aa / 4 / q2
ok = (abs(b11 - .212) <= .049) & (abs(b22 + .157) <= .035) & (abs(b12 - .156) <= .010)
print(f"   plain shear (b_11, b_22, b_12 inside the sources) allows X0 from {aa[ok].min():.3f} to {aa[ok].max():.3f}; one interval: {np.all(np.diff(np.flatnonzero(ok)) == 1)}")
print(f"   there b_33 = b_22 = {b22[ok].min():.3f} to {b22[ok].max():.3f}; sources -0.094 to -0.039")
xm = np.linspace(.01, 10, 100001)
top = np.max(1 - j0(2 * xm))
for X0 in (aa[ok].min(), aa[ok].max()):
    Bc = top / X0**2
    Rc = (-1 + np.sqrt(1 + 4 * Bc)) / 2
    h = 1e-4
    X = brentq(lambda q: gain(q, h) - gain(X0, 0), .5 * X0, 1.5 * X0)
    beta = (1 - (X0 / X)**1.5) / h
    print(f"   X0 {X0:.3f}: g {gain(X0, 0):.3f}, lives for R from {-1 - Rc:.2f} to {Rc:+.2f}; "
          f"length factor 1 - beta B with beta {beta:.3f} (formula 3 X0^2/16 = {3 * X0**2 / 16:.3f}); strongest mode instead of the mean: X0^2/4 = {X0**2 / 4:.3f}")
X0 = np.sqrt(3.5 * 16 / 3)
print(f"   beta 3.5 needs X0 = {X0:.2f}: then b_11 = {(1 + X0**2 / 6) / (2 + X0**2 / 6) - 1 / 3:.3f} and R up to {(-1 + np.sqrt(1 + 4 * top / X0**2)) / 2:+.3f}")
