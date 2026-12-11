"""Evaluate D42's published step-recovery expectation on the archived profiles."""

import csv
from collections import defaultdict
from math import inf, isclose, sqrt
from pathlib import Path


DATA = Path(__file__).resolve().parents[1] / "data/backstep_driver1985_profiles"
KAPPA = 0.41
N_SAMPLES = 10000
HEIGHTS = (0.20, 0.30)


def read_profiles(angle):
    stations = defaultdict(list)
    with (DATA / f"profiles_alpha{angle}.csv").open() as file:
        rows = csv.DictReader(line for line in file if not line.startswith("#"))
        for row in rows:
            x = float(row["x_H"])
            stations[x].append(tuple(float(row[key]) for key in ("y_H", "U", "uu", "vv", "uv")))
    return {x: sorted(profile) for x, profile in stations.items()}


def outcome(slopes, limits):
    low, high = limits
    if min(slopes) <= 0 or high > 6:
        return "ill-conditioned"
    if low >= 1.2:
        return "consistent"
    if high < 1.0:
        return "contrary"
    return "inconclusive"


def check_point(profile, height, stride):
    locations = [i for i, row in enumerate(profile) if isclose(row[0], height, rel_tol=0, abs_tol=1e-6)]
    if len(locations) != 1:
        raise ValueError(f"Expected one native point at y/H={height:g}")
    i = locations[0]
    if not stride <= i < len(profile) - stride:
        raise ValueError(f"Missing a stride-{stride} neighbour at y/H={height:g}")

    y, U, uu, vv, uv = profile[i]
    y_lower, U_lower = profile[i - stride][:2]
    y_upper, U_upper = profile[i + stride][:2]
    slopes = ((U - U_lower) / (y - y_lower), (U_upper - U) / (y_upper - y))
    small, large = sorted(KAPPA * y * abs(slope) for slope in slopes)
    measured = sqrt(abs(uv))
    lengths = (measured / large if large else inf, measured / small if small else inf)
    sigma_uv = sqrt((uu * vv + uv**2) / N_SAMPLES)
    lower_stress = sqrt(max(abs(uv) - 2 * sigma_uv, 0))
    upper_stress = sqrt(abs(uv) + 2 * sigma_uv)
    stress_bounds = (lower_stress / large if large else inf, upper_stress / small if small else inf)
    detail = (y_lower, y_upper, *slopes, -uv, *lengths, *stress_bounds)
    return detail, outcome(slopes, lengths)


def report_case(angle, stations):
    profiles = read_profiles(angle)
    choices = []
    for x in stations:
        for y in HEIGHTS:
            for stride in (1, 2):
                values, verdict = check_point(profiles[x], y, stride)
                low, high, slope_below, slope_above, minus_uv, r_low, r_high, r_min, r_max = values
                print(f"{angle:>2}  {x:4.1f}  {y:4.2f}   {stride}   {low:4.2f}/{high:4.2f}   "
                      f"{slope_below:+7.3f}/{slope_above:+7.3f}   {minus_uv:+.5f}   "
                      f"{r_low:.3f}/{r_high:.3f}   {r_min:.3f}/{r_max:.3f}   {verdict}")
                if stride == 1:
                    choices.append(verdict)
    return choices


def main():
    print("D42 recovery audit: Driver-Seegmiller 6-degree LDV, with 0-degree reference")
    print("Slopes in U_ref/H; stress and its sampling error use U_ref^2.")
    print("a   x/H   y/H  stride  neighbours     one-sided slopes    -uv       l/(kappa y)   with +/-2 sigma_uv   outcome")
    choices = report_case(6, (9.1, 10.0))
    report_case(0, (10.0,))
    valid = [choice for choice in choices if choice != "ill-conditioned"]
    decisive = {"consistent", "contrary"}
    overall = valid[0] if len(valid) >= 2 and len(set(valid)) == 1 and valid[0] in decisive else "mixed"
    print(f"6-degree native outcome: {overall}; valid points {len(valid)}/{len(choices)}")


if __name__ == "__main__":
    main()
