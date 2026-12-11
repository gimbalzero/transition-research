"""Tabulate the published NACA 1247 figure 18 intermittency fit."""

from math import erfc
from pathlib import Path


def main():
    rows = ["y_over_delta,gamma"]
    for sample in range(121):
        y_over_delta = sample / 100
        gamma = 0.5 * erfc(5 * (y_over_delta - 0.78))
        rows.append(f"{y_over_delta:.2f},{gamma:.9f}")
    Path(__file__).with_name("gamma.csv").write_text("\n".join(rows) + "\n")


if __name__ == "__main__":
    main()
