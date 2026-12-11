"""Reduce the vector marker readings from Gaskin et al. (2004), figs. 6 and 8."""

import csv
from math import log, pi, sqrt
from pathlib import Path
from statistics import linear_regression, mean


READINGS = (
    Path(__file__).resolve().parents[1] / "data/plane_jet_coflow/gaskin2004_fig6_fig8_vector.csv"
)
VELOCITY_X_ZERO, VELOCITY_X_15 = 100.6860, 275.2310
VELOCITY_Y_ZERO, VELOCITY_Y_20 = 413.4745, 281.2607
WIDTH_X_ZERO, WIDTH_X_15 = 103.5864, 283.0020
WIDTH_Y_ZERO, WIDTH_Y_1_4 = 425.7237, 293.4438
HALF_VALUE_FACTOR = sqrt(log(2))
READING_ERROR_PT = 0.75
MAX_X_DIFFERENCE = 0.075


def read_measurements():
    velocity_scale = 20 / (VELOCITY_Y_ZERO - VELOCITY_Y_20)
    width_scale = 1.4 / (WIDTH_Y_ZERO - WIDTH_Y_1_4)
    cases = {}
    with READINGS.open(newline="") as file:
        for row in csv.DictReader(file):
            series = row["series"]
            x = float(row["x_over_l"])
            xw = 15 * (float(row["fig8_x_pt"]) - WIDTH_X_ZERO) / (WIDTH_X_15 - WIDTH_X_ZERO)
            if abs(x - xw) > MAX_X_DIFFERENCE:
                raise ValueError(f"Unmatched width station for {series} at {x:g}")
            width = (WIDTH_Y_ZERO - float(row["fig8_y_pt"])) * width_scale

            velocity = None
            if row["fig6_seq"]:
                xv = 15 * (float(row["fig6_x_pt"]) - VELOCITY_X_ZERO) / (VELOCITY_X_15 - VELOCITY_X_ZERO)
                if abs(x - xv) > MAX_X_DIFFERENCE:
                    raise ValueError(f"Unmatched velocity station for {series} at {x:g}")
                velocity = (VELOCITY_Y_ZERO - float(row["fig6_y_pt"])) * velocity_scale
                if velocity <= 0:
                    raise ValueError(f"Nonpositive squared inverse excess at {series}, {x:g}")
            cases.setdefault(series, []).append((x, velocity, width))
    return cases, READING_ERROR_PT * velocity_scale, READING_ERROR_PT * width_scale


def report_fit(rows, error_q, error_width):
    x, q, width = zip(*rows)
    slope_efold = linear_regression(x, width).slope
    slope = HALF_VALUE_FACTOR * slope_efold
    q_mean = mean(q)
    scale = sqrt(q_mean)
    x_mean = mean(x)
    offsets = [xi - x_mean for xi in x]
    slope_error = HALF_VALUE_FACTOR * error_width * sum(map(abs, offsets)) / sum(dx**2 for dx in offsets)
    multiplier_bounds = (1 + sqrt(q_mean - error_q), 1 + sqrt(q_mean + error_q))
    slope_bounds = (slope - slope_error, slope + slope_error)
    total_bounds = sorted(a * b for a in multiplier_bounds for b in slope_bounds)
    print(
        f"  {x[0]:6.3f} to {x[-1]:6.3f}, n={len(x)}: u_s/U {1 / scale:.3f}; "
        f"d b_e/dx {slope_efold:.4f}; d b/dx {slope:.4f}; "
        f"S_total {(1 + scale) * slope:.3f} [{total_bounds[0]:.3f}, {total_bounds[-1]:.3f}]; "
        f"S_coflow {scale * slope:.3f}"
    )


def main():
    cases, error_q, error_width = read_measurements()
    print("Plane co-flow velocity, Gaskin et al. (2004), left panels of figs. 6 and 8")
    print(f"Gaussian conversion from e-folding to half-excess width: {HALF_VALUE_FACTOR:.5f}")
    print(f"PDF ordinate reading bounds: q +/- {error_q:.3f}, b_e/L +/- {error_width:.4f}")
    x_b, q_b, width_b = zip(*cases["bradbury_riley"])
    print(f"Bradbury-Riley marker slope for q: {linear_regression(x_b, q_b).slope:.3f} (paper guide 0.20)")
    print(f"Bradbury-Riley marker slope for b_e/L: {linear_regression(x_b, width_b).slope:.4f} (paper guide 0.043)")
    for series, rows in cases.items():
        print(f"\n{series}: x/L    u_s/U   b_e/L    b/L     Gaussian excess momentum / M0")
        for x, q, width in rows:
            if q is None:
                print(f"  {x:6.3f}     --   {width:7.4f} {HALF_VALUE_FACTOR * width:7.4f}     --")
                continue
            ratio = 1 / sqrt(q)
            momentum = width * (sqrt(pi / 2) * ratio**2 + sqrt(pi) * ratio)
            print(f"  {x:6.3f}  {ratio:6.3f}   {width:7.4f} {HALF_VALUE_FACTOR * width:7.4f}  {momentum:7.3f}")

        print("Half-excess width growth and normalised rates (reading bounds on S_total)")
        paired = [row for row in rows if row[1] is not None]
        for window in (paired, paired[:3], paired[-3:]):
            report_fit(window, error_q, error_width)


if __name__ == "__main__":
    main()
