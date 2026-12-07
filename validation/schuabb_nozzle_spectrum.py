"""Audit the variance fractions represented by Schuabb et al. Fig. 28."""

from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from hyptran import data  # noqa: E402


def variance_fraction(frequency, ordinate, lo, hi):
    """Integrate f*Phi_pp/p_rms**2 over log frequency within the digitized support."""
    if not frequency[0] <= lo < hi <= frequency[-1]:
        raise ValueError("band lies outside the digitized frequency support")
    log_frequency = np.log(frequency)
    grid = np.r_[np.log(lo), log_frequency[(frequency > lo) & (frequency < hi)], np.log(hi)]
    return np.trapezoid(np.interp(grid, log_frequency, ordinate), grid)


def main():
    dataset = data.load("hwt8_nozzle_noise_dns")
    points = sorted(data.select(dataset, "premultiplied_pressure_spectrum_over_variance"),
                    key=lambda point: point["conditions"]["f_Hz"])
    frequency = np.array([point["conditions"]["f_Hz"] for point in points])
    ordinate = np.array([point["value"] for point in points])
    error = np.array([point["readoff_uncertainty"] for point in points])
    print("Band (kHz)      Fraction (%)  Read-off envelope (%)")
    bands = [(frequency[0], frequency[-1]), (50e3, 500e3), (100e3, 300e3), (300e3, 500e3)]
    for lo, hi in bands:
        fraction = variance_fraction(frequency, ordinate, lo, hi)
        lower = variance_fraction(frequency, np.maximum(ordinate - error, 0), lo, hi)
        upper = variance_fraction(frequency, ordinate + error, lo, hi)
        print(f"{lo/1e3:7.2f}–{hi/1e3:<7.2f} {fraction:10.2%}     {lower:.2%}–{upper:.2%}")


if __name__ == "__main__":
    main()
