"""Extract measured k dissipation at the six committed APG profile stations."""

import argparse
from pathlib import Path

import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="directory with the two original KE budget tables")
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent
    stations = np.loadtxt(folder / "stations.dat", dtype=str)
    for tag, source in (("beta1", "mildAPG_Beta1"), ("beta39", "strongAPG_Beta39")):
        budget = np.loadtxt(args.source / f"{source}_KEbudgets.dat", skiprows=3, usecols=(0, 1, 6))
        for row in stations[stations[:, 0] == tag]:
            x = float(row[1])
            profile = folder / f"kitsios2017_{tag}_x{x:.1f}.dat"
            y = np.loadtxt(profile, usecols=0)
            station = budget[np.abs(budget[:, 0] - x) <= 5.1e-5]
            if len(station) != len(y) or not np.allclose(station[:, 1], y, rtol=1e-10, atol=1e-12):
                raise ValueError(f"Unmatched APG profile and budget coordinates at x={x}")
            np.savetxt(profile.with_suffix(".eps"), station[:, 1:], fmt="%.15e",
                       header="y signed pseudo-dissipation of k (source units)")


if __name__ == "__main__":
    main()
