"""Extract figure 13(b)'s six vector curves from arXiv:2103.13383."""

import argparse
import csv
from pathlib import Path

import fitz


X_ZERO = 296.32928
X_ONE = 451.72467
Y_ZERO = 104.50479
Y_MINUS_ONE = 188.04900
CURVES = {180: (74,), 500: (75,), 1140: (76, 77), 2000: (78, 79),
          3000: (80, 81, 82), 6000: (83, 84, 85, 86)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    with fitz.open(args.pdf) as pdf:
        page = pdf[15]
        if "Excess of turbulence kinetic energy production over dissipation" not in page.get_text():
            raise ValueError("Expected figure 13 on PDF page 16")
        drawings = {drawing["seqno"]: drawing for drawing in page.get_drawings()}
        for case, sections in CURVES.items():
            segments = [item for number in sections for item in drawings[number]["items"]]
            if any(item[0] != "l" for item in segments):
                raise ValueError(f"Unexpected figure path for nominal Re_tau {case}")
            points = [segments[0][1], *(item[2] for item in segments)]
            rows = []
            for x, y in reversed(points):
                eta = (x - X_ZERO) / (X_ONE - X_ZERO)
                if 0.02 <= eta <= 0.96:
                    rows.append((eta, (Y_ZERO - y) / (Y_MINUS_ONE - Y_ZERO)))
            if any(a[0] >= b[0] for a, b in zip(rows, rows[1:])):
                raise ValueError(f"Nonmonotone figure path within the sampled interval for {case}")
            filename = Path(__file__).with_name(f"ratio_{case}.csv")
            with filename.open("w", newline="") as file:
                writer = csv.writer(file, lineterminator="\n")
                writer.writerow(("y_over_R", "production_over_loss_minus_one"))
                writer.writerows((f"{eta:.8f}", f"{ratio:.8f}") for eta, ratio in rows)


if __name__ == "__main__":
    main()
