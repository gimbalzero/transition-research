"""Reduce existing Fig. 5 and newly digitized Fig. 8 data for the paired temporal wakes."""
import csv
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[1] / "data" / "plane_wake_moser1998"
NORMAL_ERROR = 0.003
SHEAR_ERROR = 0.002
COHERENCE_ERROR = 0.02
UNFORCED, WEAK = "unf", "wf"
BETA = {UNFORCED: 0.12, WEAK: 0.21}
PEAK = {UNFORCED: 0.029, WEAK: 0.054}
COMPONENTS = ("u2", "v2", "w2")


def bounds(numerator, denominator, num_error, den_error):
    return (
        (numerator - num_error) / (denominator + den_error),
        (numerator + num_error) / (denominator - den_error),
    )


def describe(pair):
    return f"{pair[0]:.3f}..{pair[1]:.3f}"


def normal_stress_at(rows, case, y):
    samples = []
    for component in COMPONENTS:
        points = sorted(
            (float(row["y_over_b"]), float(row["value"]))
            for row in rows
            if row["case"] == case and row["component"] == component
        )
        locations, values = zip(*points)
        if not locations[0] <= y <= locations[-1]:
            raise ValueError(f"{case} {component} at {y} would require extrapolation")
        samples.append(float(np.interp(y, locations, values)))
    return samples


def main():
    with (DATA / "fig5_normal_stresses.csv").open() as stream:
        rows = list(csv.DictReader(line for line in stream if not line.startswith("#")))
    with (DATA / "fig8_coherent_energy.csv").open() as stream:
        coherence = {
            (row["case"], int(row["tau"])): float(row["coherent_energy_fraction"])
            for row in csv.DictReader(stream)
        }

    print("TAM 829 paired wake data, unforced then weakly forced. Digitization envelopes only.")
    print(f"S = beta/2: {BETA[UNFORCED]/2:.3f}, {BETA[WEAK]/2:.3f}, ratio {BETA[WEAK]/BETA[UNFORCED]:.3f}")
    peak_bounds = bounds(PEAK[WEAK], PEAK[UNFORCED], SHEAR_ERROR, SHEAR_ERROR)
    print(f"peak |uv|/U0^2: {PEAK[UNFORCED]:.3f}, {PEAK[WEAK]:.3f}, "
          f"ratio {PEAK[WEAK]/PEAK[UNFORCED]:.3f} ({describe(peak_bounds)})")
    print("peak |uv|/(U0^2 beta): " + ", ".join(f"{PEAK[case]/BETA[case]:.3f}" for case in BETA))

    print("y/b  k_unf/U0^2  k_wf/U0^2  sqrt(k_wf/k_unf) [envelope]  v2 share unf [envelope]  wf [envelope]")
    for y in (0.2, 0.4, 0.45, 0.6, 0.8):
        normal_u, normal_w = (normal_stress_at(rows, case, y) for case in BETA)
        k_u, k_w = (sum(normal) / 2 for normal in (normal_u, normal_w))
        k_error = len(COMPONENTS) * NORMAL_ERROR / 2
        amp_bounds = np.sqrt(bounds(k_w, k_u, k_error, k_error))
        shares = []
        for normal in (normal_u, normal_w):
            other = normal[0] + normal[2]
            cross = normal[1]
            share_bounds = (
                (cross - NORMAL_ERROR) / (sum(normal) + NORMAL_ERROR),
                (cross + NORMAL_ERROR) / (sum(normal) - NORMAL_ERROR),
            )
            shares.append(f"{cross/(cross+other):.3f} [{describe(share_bounds)}]")
        print(f"{y:4.2f} {k_u:11.4f} {k_w:10.4f} {np.sqrt(k_w/k_u):10.3f} "
              f"[{describe(amp_bounds)}]  " + "  ".join(shares))

    print("Fig. 8 integrated coherent-energy fraction:")
    for case in (UNFORCED, WEAK, "sf"):
        pairs = sorted((t, v) for (label, t), v in coherence.items() if label == case)
        print(case + " " + " ".join(f"{t}:{value:.3f}" for t, value in pairs))
    for t in (70, 90):
        gap = coherence[WEAK, t] - coherence[UNFORCED, t]
        print(f"tau={t}: forced minus unforced {gap:.3f} "
              f"[{describe((gap-2*COHERENCE_ERROR, gap+2*COHERENCE_ERROR))}]")


if __name__ == "__main__":
    main()
