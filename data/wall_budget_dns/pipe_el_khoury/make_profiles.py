"""Extract the matching DNS mean and diagonal dissipation columns."""

import argparse
from pathlib import Path

import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="directory with the original El Khoury tables")
    args = parser.parse_args()
    for label in (180, 360, 550, 1000):
        mean = np.loadtxt(args.source / f"{label}_Re_1.dat", comments="%")[::-1]
        terms = [np.loadtxt(args.source / f"{label}_{component}_Budget.dat", comments="%")[::-1]
                 for component in ("RR", "TT", "ZZ")]
        if any(not np.array_equal(mean[:, :2], term[:, :2]) for term in terms):
            raise ValueError(f"Unmatched profile and budget coordinates for Re_tau {label}")
        result = np.column_stack((mean[:, [0, 1, 4, 5, 6, 7, 8]], *(term[:, 7] for term in terms)))
        np.savetxt(Path(__file__).with_name(f"pipe_{label}.dat"), result, fmt="%.15e",
                   header="y/R y+ ur_rms+ ut_rms+ uz_rms+ uzur+ dUzdr+ D_RR+ D_TT+ D_ZZ+")


if __name__ == "__main__":
    main()
