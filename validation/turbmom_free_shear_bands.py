"""Check spreading-rate conversions against the archived measurements."""

import re
from pathlib import Path

import numpy as np
from scipy.special import erfinv


DATA = Path(__file__).resolve().parents[1] / "data"


def linear_slope(x, width):
    x_centered = x - x.mean()
    return np.dot(x_centered, width - width.mean()) / np.dot(x_centered, x_centered)


def published_fit_slopes(path):
    """Extract the two-point dashed fits from an AGARD growth plot."""
    fits = []
    # SHL02 C06 repeats the same data in its second frame.
    first_frame = path.read_text().split("END FRAME", 1)[0]
    for block in first_frame.split("END CURVE"):
        if "LINE = 'DASH'" not in block:
            continue
        rows = re.findall(r"^\s*([\d.]+)\s+([\d.]+)\s*$", block, re.MULTILINE)
        points = np.array(rows, dtype=float)
        if points.shape != (2, 2):
            raise ValueError(f"Expected a two-point fit in {path.name}")
        fits.append(linear_slope(*points.T))
    return fits


def wake_checks():
    plane = np.genfromtxt(DATA / "plane_wake_wygnanski1986/table2.csv", names=True, delimiter=",")
    spreading = plane["Delta0"] / (2 * plane["W0"])
    np.testing.assert_allclose(spreading, plane["S_half_width"], rtol=0, atol=0.00005)
    print("Wygnanski et al. plane wake, half-deficit width")
    for forced, label in ((0, "unforced"), (1, "forced")):
        rates = spreading[plane["forced"] == forced]
        print(f"  {label}: n={len(rates)}, S {rates.min():.4f} to {rates.max():.4f}")

    x, inverse_deficit_sq, full_width_sq = np.loadtxt(
        DATA / "plane_wake_weygandt_mehta1989/stations_mean.dat", unpack=True
    )[:, 2:]
    half_width = 0.5 * np.sqrt(full_width_sq)
    half_width_slope = np.diff(half_width) / np.diff(x)
    mean_inv_deficit_sq = (inverse_deficit_sq[1:] + inverse_deficit_sq[:-1]) / 2
    spreading = np.sqrt(mean_inv_deficit_sq) * half_width_slope
    print("Weygandt and Mehta far-wake station pairs: " + ", ".join(f"{s:.4f}" for s in spreading))

    print("Moser et al. temporal plane wake beta/2: " + ", ".join(f"{b / 2:.3f}" for b in (0.12, 0.21, 0.58)))
    print("Johansson et al. high-local-Re round wake, converted from a and b")
    for case, a, b in (("disk", 1.14, 0.77), ("Gourlay temporal DNS", 0.84, 1.44)):
        print(f"  {case}: S {1.375 * a / (3 * b):.4f}; momentum check a^2 b {a*a*b:.4f}")


def mixing_layer_checks():
    print("Bell and Mehta archive, native thickness slopes from dashed fits")
    path = DATA / "free_shear_agard/SHL01_C05.dat"
    for label, slope in zip(("untripped", "tripped"), published_fit_slopes(path), strict=True):
        print(f"  {label}: {slope:.5f}")

    erf_width = 2 * erfinv(0.8)
    print(f"Erf profile: D_10-90/delta {erf_width:.5f}; delta_omega/delta {np.sqrt(np.pi):.5f}")
    print("Mehta archive, native thickness slopes and erf-profile 10-90 estimates")
    path = DATA / "mixing_layer_mehta1991/SHL02_C06.dat"
    for ratio, slope in zip((0.5, 0.6, 0.7, 0.8, 0.9), published_fit_slopes(path), strict=True):
        mean_over_jump = (1 + ratio) / (2 * (1 - ratio))
        print(f"  U2/U1={ratio:.1f}: ddelta/dx {slope:.5f}; S_10-90 {mean_over_jump * erf_width * slope:.4f}")

    print("Oster and Wygnanski unforced spatial mixing layer, U2/U1=0.6")
    x, theta = np.loadtxt(DATA / "free_shear_r85/oster1982_shl03/c16.dat", unpack=True)
    for start in (x[0], x[3]):
        stations = x >= start
        slope = linear_slope(x[stations], theta[stations])
        print(f"  From x={start:.1f}: dtheta/dx {slope:.5f}; r_m with U_c/dU=2: {2 * slope:.5f}")

    print("Rogers and Moser archive, shared comparison windows (slopes, not original fit windows)")
    for case, label in enumerate(("unforced", "weak forcing", "strong forcing"), start=1):
        path = DATA / f"free_shear_r85/rogers_moser1994_shl05/case{case}/tevol"
        lines = path.read_text().split("---End of Header---", 1)[1].splitlines()
        t, theta, vort = np.loadtxt(lines, unpack=True)
        for start in (110, 120):
            window = (start <= t) & (t <= 145)
            rm = linear_slope(t[window], theta[window])
            rw = linear_slope(t[window], vort[window])
            print(f"  {label}, t={start} to 145: r_m {rm:.4f}; r_omega {rw:.4f}")


if __name__ == "__main__":
    wake_checks()
    mixing_layer_checks()
