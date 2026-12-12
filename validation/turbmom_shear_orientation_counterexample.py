"""Verify a data-free orientation counterexample in exact uniform shear."""
import sympy as sp

r, S, K, nu, wave_number = sp.symbols("r S K nu q", real=True)
z = 1 / (1 + r**2)
covariance = -2 * K * r * z
energy_rate = 2 * S * r * z * K - 2 * nu * wave_number**2 * K


def check(label, value, expected=0):
    residual = sp.simplify(value - expected)
    print(f"{label}: {residual}")
    if residual != 0:
        raise AssertionError(label)


def derivative(expression):
    return -S * sp.diff(expression, r) + energy_rate * sp.diff(expression, K)


pressure = 4 * S * K * z * (2 * z - 1)
production = -2 * S * K * z
dissipation = -2 * nu * wave_number**2 * covariance
check("wave covariance budget residual", derivative(covariance), pressure + production + dissipation)

phase, kx, V = sp.symbols("phase kx V", real=True, nonzero=True)
ky = r * kx
v = V * sp.cos(phase)
u = -r * v
p = -2 * S * kx * V * sp.sin(phase) / (kx**2 + ky**2)
dp = sp.diff(p, phase)
pressure_from_poisson = -sp.integrate((v * kx + u * ky) * dp, (phase, 0, 2 * sp.pi)) / (2 * sp.pi)
check("pressure Poisson residual", (kx**2 + ky**2) * sp.diff(p, phase, 2) + 2 * S * kx * sp.diff(v, phase))
check("pressure-strain independent check residual", sp.factor(pressure_from_poisson).subs(V**2, 4 * K * z), pressure)

for label, slopes, expected in (
    ("A", (-1, 1), -1),
    ("B", (-3, -sp.Rational(1, 3), sp.Rational(1, 3), 3), sp.Rational(7, 25)),
):
    def ensemble(expression):
        return sum(expression.subs(r, slope) for slope in slopes) / len(slopes)

    check(f"{label}: initial variance difference residual", ensemble(2 * K * z), K)
    check(f"{label}: initial covariance residual", ensemble(covariance))
    check(f"{label}: initial covariance dissipation residual", ensemble(dissipation))
    check(f"{label}: initial covariance rate residual", ensemble(derivative(covariance)), S * K * expected)
    print(f"{label}: covariance rate divided by SK = {expected}")

j = sp.symbols("j", integer=True, nonnegative=True)
check("M_j recurrence residual", derivative(K * z**j).subs(nu, 0), 2 * S * (j + 1) * K * r * z**(j + 1))
check("N_j recurrence residual", derivative(K * r * z**j).subs(nu, 0),
      S * K * ((2 * j + 1) * z**j - 2 * (j + 1) * z**(j + 1)))

# Test the explicit pair of orientation densities for its first unmatched moment.
q = sp.symbols("q", real=True)
for order in (2, 4, 6):
    polynomial = sp.legendre(order, 2 * q - 1)
    for retained in range(order):
        assert sp.integrate(q**retained * polynomial, (q, 0, 1)) == 0
    first_difference = sp.integrate(q**order * polynomial, (q, 0, 1))
    assert first_difference > 0
    print(f"degree {order}: lower-order moments match; degree-{order} projection = {first_difference}")

# Verify the screened pressure kernel and the carrier expansion.
distance, horizontal = sp.symbols("distance horizontal", positive=True)
vertical = sp.symbols("vertical", real=True)
green = -sp.exp(-horizontal * distance) / (2 * horizontal)
check("pressure Green function away from source residual",
      sp.diff(green, distance, 2) - horizontal**2 * green)
check("pressure Green function derivative jump residual", 2 * sp.diff(green, distance).subs(distance, 0), 1)
kernel_zero = 1 / (horizontal - sp.I * vertical) + 1 / (horizontal + sp.I * vertical)
kernel_first = 1 / (horizontal - sp.I * vertical)**2 - 1 / (horizontal + sp.I * vertical)**2
denominator = horizontal**2 + vertical**2
check("carrier zeroth kernel moment residual", sp.I * kernel_zero, 2 * sp.I * horizontal / denominator)
check("carrier first kernel moment residual", sp.I * kernel_first, -4 * horizontal * vertical / denominator**2)
check("absolute second kernel moment residual",
      2 * sp.integrate(distance**2 * sp.exp(-horizontal * distance), (distance, 0, sp.oo)), 4 / horizontal**3)
remote_integral, local_v = sp.symbols("remote_integral local_v", real=True)
remote_pressure = sp.I * remote_integral
check("remote covariance tendency residual",
      -sp.re(local_v * sp.I * horizontal * remote_pressure) / 2,
      horizontal * local_v * remote_integral / 2)

# Check the linear covariance readout on different analytic mode shapes.
y, eta = sp.symbols("y eta", real=True)
b0, b1, b2 = sp.symbols("b0 b1 b2", real=True)
V_y = (b0 + b1*y + b2*y**2) * sp.exp(sp.I * vertical * y)
V_eta = V_y.subs(y, eta)
two_height = V_y * sp.conjugate(V_eta)
u_amplitude = sp.I * sp.diff(V_y, y) / horizontal
stress_from_velocity = -sp.re(u_amplitude * sp.conjugate(V_y)) / 2
stress_from_covariance = sp.im(sp.diff(two_height, y).subs(eta, y)) / (2 * horizontal)
check("two-height covariance flux readout residual", stress_from_covariance, stress_from_velocity)
