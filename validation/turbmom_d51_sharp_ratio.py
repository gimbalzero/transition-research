"""Check the D51 sharpness construction with two shooting tolerances."""

from math import atan, cos, exp, log, pi, sqrt, tan

from scipy.integrate import solve_ivp
from scipy.optimize import brentq

LIMIT = 4.0 * log(2.0) / pi
COMMON_TARGET = 0.101


def scaled_rate(epsilon, round_jet, tolerance):
    """Return S/sqrt(epsilon) for f(1) = 1/2 in the chosen geometry."""
    width = sqrt(epsilon)
    start = -atan(1.0 / width)

    def residual(rate):
        def rhs(angle, state):
            log_profile, integral = state
            xi = max(0.0, 1.0 + width * tan(angle))
            jacobian = width / cos(angle)**2
            if round_jet:
                weight = integral / xi if xi > 1e-13 else 0.0
                integral_derivative = xi * exp(log_profile) * jacobian
            else:
                weight = integral / 2.0
                integral_derivative = exp(log_profile) * jacobian
            return -rate * weight, integral_derivative

        solution = solve_ivp(
            rhs, (start, 0.0), (0.0, 0.0), method="DOP853",
            rtol=tolerance, atol=tolerance / 100.0,
        )
        if not solution.success:
            raise RuntimeError(solution.message)
        return solution.y[0, -1] + log(2.0)

    return brentq(residual, 0.1, 6.0, xtol=tolerance / 10.0)


def main():
    print(f"Analytic limit of both S/sqrt(e): {LIMIT:.7f}")
    print("e          plane      round      ratio - 1   scaled plane   scaled round")
    previous_gap = float("inf")
    for epsilon in (1e-2, 1e-4, 1e-6, 1e-8, 1e-10):
        coarse = [scaled_rate(epsilon, round_jet, 1e-10) for round_jet in (False, True)]
        plane, round_rate = [
            scaled_rate(epsilon, round_jet, 1e-12) for round_jet in (False, True)
        ]
        gap = round_rate / plane - 1.0
        coarse_gap = coarse[1] / coarse[0] - 1.0
        assert max(abs(coarse[0] - plane), abs(coarse[1] - round_rate)) < 1e-8
        assert abs(coarse_gap - gap) < 1e-8
        assert 0.0 < gap < previous_gap
        scaled_plane = COMMON_TARGET * plane / LIMIT
        scaled_round = COMMON_TARGET * round_rate / LIMIT
        print(f"{epsilon:.0e}   {plane:.7f}  {round_rate:.7f}  {gap:.3e}     "
              f"{scaled_plane:.7f}      {scaled_round:.7f}")
        previous_gap = gap
    assert max(abs(plane - LIMIT), abs(round_rate - LIMIT)) < 0.002
    assert gap < 1e-4
    assert 0.100 <= scaled_plane <= 0.110 and 0.086 <= scaled_round <= 0.102
    print("Tolerance check passed at every e (absolute differences below 1e-8).")


if __name__ == "__main__":
    main()
