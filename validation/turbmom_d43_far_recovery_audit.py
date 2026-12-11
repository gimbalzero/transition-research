"""Apply D43's far-recovery decision rule to the archived LDV profiles."""

from math import inf, log, sqrt
from pathlib import Path

from turbmom_d43_recovery_layer import KAPPA, rows_csv


DATA = Path(__file__).resolve().parents[1] / "data/backstep_driver1985_profiles"
STATIONS = (20, 32)
HEIGHTS = (0.15, 0.2, 0.3, 0.4)
N_SAMPLES = 10000
VELOCITY_ROUNDING = 0.001
D42_KAPPA = 0.410


def classify(scores):
    if sum(score >= 1.15 for score in scores) >= 3:
        return "consistent"
    if sum(score <= 1.05 for score in scores) >= 3:
        return "contrary"
    return "mixed"


def profiles(angle):
    stations = {x: [] for x in STATIONS}
    for row in rows_csv(DATA / f"profiles_alpha{angle}.csv"):
        x = float(row["x_H"])
        if x in stations:
            stations[x].append(tuple(float(row[key]) for key in ("y_H", "U", "uu", "vv", "uv")))
    return {x: sorted(points) for x, points in stations.items()}


def compare_point(profile, target, stride):
    i = min(range(len(profile)), key=lambda j: abs(profile[j][0] - target))
    if not stride <= i < len(profile) - stride:
        return None
    y, U, uu, vv, uv = profile[i]
    ym, Um = profile[i - stride][:2]
    yp, Up = profile[i + stride][:2]
    if not 0 < ym < y < yp:
        raise ValueError(f"Invalid stencil at y/H={y:g}")

    db, da = y - ym, yp - y
    sb, sa = (U - Um) / db, (Up - U) / da
    steep = max(sb, sa)
    if min(sb, sa) <= 0:
        return y, ym, yp, sb, sa, None

    r_lo = sqrt(abs(uv)) / (KAPPA * y * steep)
    log_slope = max(log(y / ym) / db, log(yp / y) / da)
    half_power_slope = max((sqrt(y) - sqrt(ym)) / db, (sqrt(yp) - sqrt(y)) / da)
    r_log = 1 / (y * log_slope)
    r_half_power = 0.5 / (sqrt(y) * half_power_slope)

    sigma_uv = sqrt((uu * vv + uv**2) / N_SAMPLES)
    steep_lower = max(sb - VELOCITY_ROUNDING / db, sa - VELOCITY_ROUNDING / da)
    steep_upper = max(sb + VELOCITY_ROUNDING / db, sa + VELOCITY_ROUNDING / da)
    envelope_low = sqrt(max(0, abs(uv) - 2 * sigma_uv)) / (KAPPA * y * steep_upper)
    envelope_high = sqrt(abs(uv) + 2 * sigma_uv) / (KAPPA * y * steep_lower) if steep_lower > 0 else inf
    metrics = (r_lo, r_log, r_lo / r_log, r_lo / r_half_power, envelope_low, envelope_high)
    return y, ym, yp, sb, sa, metrics


def report(angle, stations, stride):
    outcomes = []
    for x, profile in stations.items():
        scores_log, scores_half_power, lower_bounds = [], [], []
        for target in HEIGHTS:
            prefix = f"{angle:>2} {x:>4}  {target:5.2f}   {stride}"
            point = compare_point(profile, target, stride)
            if point is None:
                print(f"{prefix}   unavailable wider stencil")
                continue
            y, ym, yp, sb, sa, metrics = point
            prefix += f"   {y:5.2f}  {ym:.2f}/{yp:.2f}  {sb:+.3f}/{sa:+.3f}"
            if metrics is None:
                print(f"{prefix}   excluded, nonpositive slope")
                continue
            r_lo, r_log, score_log, score_half_power, low, high = metrics
            scores_log.append(score_log)
            scores_half_power.append(score_half_power)
            lower_bounds.append(low)
            print(f"{prefix}   {r_lo:5.3f}  {r_log:5.3f}   {score_log:5.3f}   "
                  f"{score_half_power:5.3f}   [{low:.3f}, {high:.3f}]")

        log_verdict = classify(scores_log)
        half_power_verdict = classify(scores_half_power)
        print(f"   {angle} deg, x/H {x}, stride {stride}: log {log_verdict}; "
              f"half-power sensitivity {half_power_verdict}; valid {len(scores_log)}/4")
        if angle == 6:
            factor = KAPPA / D42_KAPPA
            d42_verdict = classify([factor * score for score in scores_log])
            print(f"   at kappa {D42_KAPPA:.3f}: log {d42_verdict}; smallest raw envelope floor "
                  f"{factor * min(lower_bounds):.3f}")
        outcomes.append(log_verdict)
    return outcomes


def main():
    print("D43 far-recovery audit: Driver-Seegmiller LDV, same four heights at x/H 20 and 32")
    print(f"D43 kappa {KAPPA:.3f}; raw envelope perturbs reported U by half a rounding increment and uv by +/-2 sigma.")
    print(" a    x  target  stride   y    neighbours    one-sided slopes   R_lo   R_log  log score  half score  raw envelope")
    report(0, profiles(0), stride=1)
    six_degrees = profiles(6)
    native = report(6, six_degrees, stride=1)
    report(6, six_degrees, stride=2)
    overall = native[0] if native[0] == native[1] and native[0] != "mixed" else "no conclusion"
    print(f"6-degree overall outcome by D43 section 6: {overall}")


if __name__ == "__main__":
    main()
