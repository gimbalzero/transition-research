"""Reweight the committed D49 operator maps on common height intervals."""

from pathlib import Path
import re

import numpy as np

SOURCE = Path(__file__).with_name("turbmom_d49_operator_scale.log")
HEADER = re.compile(r"Re_tau (\d+), N (\d+), 48 beta values, keep 200, first-reach filter")
VALUE_ROUNDING = 0.0005


def read_tables():
    tables = {}
    rows = None
    for line in SOURCE.read_text().splitlines():
        header = HEADER.search(line)
        if header:
            rows = []
            tables[tuple(map(int, header.groups()))] = rows
        elif rows is not None:
            if line.lstrip().startswith("T+"):
                continue
            fields = line.split()
            if len(fields) == 9 and fields[0][0].isdigit():
                rows.append((float(fields[2]), float(fields[7])))
            else:
                rows = None
    assert set(tables) == {(547, 120), (547, 160), (2004, 200), (2004, 260)}
    arrays = {key: np.array(value) for key, value in tables.items()}
    assert all(np.all(np.diff(rows[:, 0]) >= 0) for rows in arrays.values())
    return arrays


def supported_interval(tables, lower, upper):
    return max(lower, *(rows[0, 0] for rows in tables)), min(upper, *(rows[-1, 0] for rows in tables))


def weighted_mean(rows, interval, transform):
    lower, upper = interval
    # At the printed precision, a few near-axis heights are repeated.
    # Both requested windows fall beyond them.
    assert np.all(np.diff(rows[rows[:, 0] >= lower - 0.001, 0]) > 0)
    height, ratio = rows.T
    knots = np.r_[lower, height[(height > lower) & (height < upper)], upper]
    grid = transform(knots)
    values = np.interp(grid, transform(height), ratio)
    return np.trapezoid(values, grid) / (grid[-1] - grid[0])


def main():
    tables = read_tables()
    print("D49 map reweighting: log/core l_m/w on common intervals without extrapolation")
    for reynolds in (547, 2004):
        grids = [rows for (re, _), rows in tables.items() if re == reynolds]
        core_interval = supported_interval(grids, 0.35, 0.55)
        print(f"Re_tau {reynolds}: core interval {core_interval[0]:.4f}-{core_interval[1]:.4f}")
        # The lower-Re header and the derivation round Re differently.
        # Use the log's label consistently to convert the declared y+ edges.
        for y_plus in (30, 40, 50, 60, 80, 100):
            log_interval = supported_interval(grids, y_plus / reynolds, 0.15)
            if log_interval[0] >= log_interval[1]:
                print(f"  y+ {y_plus:3d}: empty log interval")
                continue
            for name, transform in (("y", np.asarray), ("ln(y)", np.log)):
                log_values = [weighted_mean(rows, log_interval, transform) for rows in grids]
                core_values = [weighted_mean(rows, core_interval, transform) for rows in grids]
                coarse, fine = [a / b for a, b in zip(log_values, core_values)]
                a, b = log_values[-1], core_values[-1]
                grid_change = abs(coarse / fine - 1.0)
                lower_ratio = (min(log_values) - VALUE_ROUNDING) / (max(core_values) + VALUE_ROUNDING)
                error_floor = max(0.0, (lower_ratio - 1.0) / (lower_ratio + 1.0))
                print(f"  y+ {y_plus:3d} {name:5s}: log {a:.4f} core {b:.4f} ratio {fine:.4f}"
                      f" grid change {grid_change:.2%}, error floor {error_floor:.2%}")
                if reynolds == 2004:
                    assert grid_change < 0.02
                    assert lower_ratio > 1.0


if __name__ == "__main__":
    main()
