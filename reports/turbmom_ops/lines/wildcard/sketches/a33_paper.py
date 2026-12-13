"""Audition 33 part 1 (paper; no data): F3's steady state in parallel shear. D_J a/Dt = -(a - a_eq)/tau_r with the Jaumann
derivative D_J a/Dt = Da/Dt - W a + a W (W_ij = (du_i/dx_j - du_j/dx_i)/2), a_eq = -alpha S (Boussinesq direction),
tau_r = c_r/|S|. Steady parallel shear U(y): Da/Dt = 0. Solve for a and its misalignment Delta from the -S axes."""
import sympy as sp
import numpy as np, sys
print(f"python {sys.version.split()[0]}, sympy {sp.__version__}")
G, cr, al = sp.symbols("G c_r alpha", positive=True)          # G = dU/dy > 0
p, q = sp.symbols("p q", real=True)
grad = sp.Matrix([[0, G], [0, 0]])                             # du_i/dx_j: U_y = G
S = (grad + grad.T) / 2; W = (grad - grad.T) / 2
Smag = sp.sqrt(2 * sum(S.multiply_elementwise(S)))
a = sp.Matrix([[p, q], [q, -p]]); aeq = -al * S; tau = cr / Smag
eq = (-W * a + a * W) + (a - aeq) / tau
sol = sp.solve([sp.simplify(eq[0, 0]), sp.simplify(eq[0, 1])], [p, q], dict=True)[0]
print("steady a11 =", sp.simplify(sol[p]), "; a12 =", sp.simplify(sol[q]))
N = 2 * sol[p]; R12 = sol[q]
ratio = sp.simplify(N / (-R12)); print("N/(-R12) =", ratio)
# misalignment: -S vector in the deviator plane is (0, -G/2) (angle -90 deg); stress vector (N/2, R12)
t2 = sp.simplify(sp.tan(sp.atan2(R12, N / 2) + sp.pi / 2)); print("tan(2 Delta) =", sp.simplify(sp.atan2(R12, N / 2) + sp.pi / 2), "->", sp.simplify(sp.Rational(1, 2) * ratio))
print("sign: Delta > 0 for G > 0 (stress axes rotated toward the observed channel sense) if N > 0:", sp.simplify(N).subs({G: 1, cr: 1, al: 1}) > 0)
print("general r: in 2-D the Jaumann term rotates the deviator by 90 deg with rate 2w, so the steady state is a = a_eq / (1 + i 2 w tau_r) in the deviator plane:")
print("   tan(2 Delta_extra) = 2 w tau_r = c_r |Omega|/|S| (sign of w); magnitude reduced by 1/sqrt(1 + (c_r r)^2) -- the level is set separately")
cr_ch = np.median([1.291, 1.382])
print(f"channel reference (a31 log, Lee-Moser 1000/5200 outer layer, r = 1): tan2Delta_DNS 1.291, 1.382 -> c_r = {cr_ch:.4f} (one constant, fixed here before any separated data)")
