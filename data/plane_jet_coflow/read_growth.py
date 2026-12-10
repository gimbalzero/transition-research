"""Reduce manually read marker coordinates from Gaskin & Wood (2001), figs 6–7."""

import csv
import math
import statistics
from pathlib import Path


HERE = Path(__file__).resolve().parent
VELOCITY_ZERO_PX, VELOCITY_30_PX = 1221.0, 953.5
WIDTH_ZERO_PX, WIDTH_2_5_PX = 503.0, 228.0
READING_PX = 3.0
WINDOWS = ((20, 40), (40, 60), (60, 80), (80, 100), (20, 50), (40, 70), (60, 90))


def read_rows():
    with (HERE / "bradbury_riley_fig6_fig7_pixels.csv").open() as file:
        for row in csv.DictReader(file):
            velocity_px = float(row["fig6_excess_velocity_marker_y_px"])
            width_px = float(row["fig7_velocity_width_marker_y_px"])
            yield (
                int(row["x_over_l"]),
                (VELOCITY_ZERO_PX - velocity_px) * 30 / (VELOCITY_ZERO_PX - VELOCITY_30_PX),
                (WIDTH_ZERO_PX - width_px) * 2.5 / (WIDTH_ZERO_PX - WIDTH_2_5_PX),
            )


def growth(rows):
    velocity_err = READING_PX * 30 / (VELOCITY_ZERO_PX - VELOCITY_30_PX)
    width_err = READING_PX * 2.5 / (WIDTH_ZERO_PX - WIDTH_2_5_PX)
    for low, high in WINDOWS:
        window = [(x, inverse_r2, width) for x, inverse_r2, width in rows if low <= x <= high]
        x, inverse_r2, width = zip(*window)
        slope, _ = statistics.linear_regression(x, width)
        center = statistics.mean(x)
        y = statistics.mean(inverse_r2)
        weight = [xi - center for xi in x]
        slope_err = width_err * sum(map(abs, weight)) / sum(w * w for w in weight)
        factor = math.sqrt(y)
        yield (
            f"{low}–{high}", 1 / factor, slope, (1 + factor) * slope, factor * slope,
            (1 + math.sqrt(y - velocity_err)) * (slope - slope_err),
            (1 + math.sqrt(y + velocity_err)) * (slope + slope_err),
        )


def main():
    rows = list(read_rows())
    print("Bradbury–Riley data reproduced in Gaskin & Wood (2001), figs 6–7")
    print("x/L   u_s/U_coflow   b/L   Gaussian momentum check (Eq. 33)")
    for x, inv_r2, b in rows:
        r = 1 / math.sqrt(inv_r2)
        momentum = (1.25 * r**2 + 1.77 * r) * (b / 0.832)
        print(f"{x:3d}    {r:.3f}         {b:.3f}   {momentum:.3f}")
    print("\nwindow  u_s/U_coflow  db/dx   S_total  S_coflow  S_total reading bounds")
    for window, r, slope, total, ambient, low, high in growth(rows):
        print(f"{window:7s}     {r:.3f}      {slope:.4f}  {total:.3f}    {ambient:.3f}    [{low:.3f}, {high:.3f}]")


if __name__ == "__main__":
    main()
