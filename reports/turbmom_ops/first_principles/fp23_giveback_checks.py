"""fp23: symbolic checks for PRESSURE_giveback.md. No model. (1) The shear-induced pressure force on a Fourier mode
in uniform shear is +2 S (kx^2/k^2) v, from the Poisson equation. (2) For isotropic turbulence the give-back
fractions of the -uv production are 4/5 (x-force), -1/5 (y-force), total 3/5 (Crow's value). (3) The shear-induced
pressure-strain has zero trace for any spectrum that satisfies continuity."""
import sympy as sp

S, kx, ky, kz = sp.symbols("S k_x k_y k_z", real=True)
v = sp.symbols("v")
k2 = kx**2 + ky**2 + kz**2
# (1) laplacian p = -2 S dv/dx  ->  -k2 p = -2 S (i kx) v
p = sp.solve(sp.Eq(-k2 * sp.Symbol("p"), -2 * S * sp.I * kx * v), sp.Symbol("p"))[0]
force_x = sp.simplify(-sp.I * kx * p)
print("shear-induced pressure force on u:", force_x, "| equals 2 S kx^2 v / k^2:", sp.simplify(force_x - 2 * S * kx**2 * v / k2) == 0)

th, ph = sp.symbols("theta phi", real=True)
n = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.cos(th), sp.sin(th) * sp.sin(ph)])      # y is the polar axis
avg = lambda f: sp.integrate(sp.integrate(f * sp.sin(th), (th, 0, sp.pi)), (ph, 0, 2 * sp.pi)) / (4 * sp.pi)
Phi = sp.eye(3) - n * n.T                                                            # isotropic shape, any spectrum
vv = avg(Phi[1, 1])
gx = sp.nsimplify(2 * avg(n[0]**2 * Phi[1, 1]) / vv)
gy = sp.nsimplify(2 * avg(n[0] * n[1] * Phi[0, 1]) / vv)
print("isotropic give-back fractions of the -uv production: x-force", gx, ", y-force", gy, ", total", gx + gy)
tr = sp.simplify(n[0] * (n.T * Phi[:, 1])[0])
print("trace of the shear-induced pressure-strain integrand (continuity):", tr)
ok = gx == sp.Rational(4, 5) and gy == sp.Rational(-1, 5) and tr == 0
print("ALL PASS" if ok else "FAIL")
raise SystemExit(0 if ok else 1)
