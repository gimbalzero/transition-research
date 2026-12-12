"""Check the data-free temporal wake counterexample symbolically."""
import sympy as sp

x, y = sp.symbols("x y", real=True)
phase = sp.symbols("phase", real=True)
k = sp.symbols("k", positive=True)
a, amplitude, deficit_slope = sp.symbols("a A_h deficit_slope", real=True, nonzero=True)
A, phi = sp.Function("A")(y), sp.Function("phi")(y)


def average(expression):
    return sp.simplify(sp.integrate(expression, (phase, 0, 2 * sp.pi)) / (2 * sp.pi))


def check(label, actual, expected=0):
    residual = sp.simplify(actual - expected)
    print(f"{label}: {residual}")
    if residual != 0:
        raise AssertionError(label)


stresses = {}
for sign in (+1, -1):
    theta = k * x + sign * phi
    psi = A * sp.cos(theta)
    u = sp.diff(psi, y)
    v = -sp.diff(psi, x)
    check(f"sign {sign:+}: divergence residual", sp.diff(u, x) + sp.diff(v, y))
    u_mode, v_mode = u.subs(theta, phase), v.subs(theta, phase)
    check(f"sign {sign:+}: mean u residual", average(u_mode))
    check(f"sign {sign:+}: mean v residual", average(v_mode))
    check(f"sign {sign:+}: u^2 residual", average(u_mode**2),
          (sp.diff(A, y)**2 + A**2 * sp.diff(phi, y)**2) / 2)
    check(f"sign {sign:+}: v^2 residual", average(v_mode**2), k**2 * A**2 / 2)
    stresses[sign] = -average(u_mode * v_mode)
    check(f"sign {sign:+}: shear residual", stresses[sign], sign * k * A**2 * sp.diff(phi, y) / 2)

difference = stresses[1] - stresses[-1]
mean_acceleration_difference = sp.diff(difference.subs(phi, a * y**2).doit(), y)
half_width_acceleration = mean_acceleration_difference.subs({A: amplitude, sp.diff(A, y): 0})
check("mean time-derivative difference at half-width residual",
      half_width_acceleration, 2 * k * a * amplitude**2)
width_rate_difference = sp.simplify(half_width_acceleration / deficit_slope)
check("width-rate difference residual", width_rate_difference, 2 * k * a * amplitude**2 / deficit_slope)
print(f"width-rate difference: {width_rate_difference}")

shift = sp.symbols("shift", real=True)
for first in (sp.cos(phase), sp.sin(phase)):
    for second in (sp.cos(2 * phase + shift), sp.sin(2 * phase + shift)):
        check("cross-harmonic orthogonality residual", average(first * second))
for sign in (+1, -1):
    second_mode_shear = k * A**2 * sp.diff(phi, y)
    combined = stresses[sign] + second_mode_shear
    check(f"sign {sign:+}: total shear with common second mode residual", combined,
          (2 + sign) * k * A**2 * sp.diff(phi, y) / 2)
