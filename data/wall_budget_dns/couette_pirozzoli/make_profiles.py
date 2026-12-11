"""Extract figure 9's four vector curves from the linked author manuscript."""

import argparse
import csv
from pathlib import Path

import fitz


# Centers of the plotted ticks, in PDF points with y measured down the page.
X_ONE = 247.99699
X_THOUSAND = 374.74200
Y_ZERO = 541.25195
Y_RANGE = 603.90399 - 478.61697


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    with fitz.open(args.pdf) as pdf:
        page = pdf[9]
        if "Distribution of pre-multiplied turbulence kinetic energy production excess" not in page.get_text():
            raise ValueError("Expected figure 9 on PDF page 10")
        output = Path(__file__).resolve().parent
        for retau, seqno, count in ((171, 10, 64), (260, 11, 64), (507, 12, 128), (986, 13, 256)):
            curve = next(d for d in page.get_drawings() if d["seqno"] == seqno)
            segments = curve["items"]
            if len(segments) != count - 1 or any(item[0] != "l" for item in segments):
                raise ValueError(f"Unexpected figure path for Re_tau = {retau}")
            points = [segments[0][1], *(item[2] for item in segments)]
            with (output / f"excess_{retau}.csv").open("w", newline="") as file:
                writer = csv.writer(file, lineterminator="\n")
                writer.writerow(("y_plus", "y_plus_times_production_minus_dissipation"))
                for x, y in points:
                    yplus = 10 ** (3 * (x - X_ONE) / (X_THOUSAND - X_ONE))
                    excess = (Y_ZERO - y) * 3 / Y_RANGE
                    writer.writerow((f"{yplus:.8f}", f"{excess:.8f}"))


if __name__ == "__main__":
    main()
