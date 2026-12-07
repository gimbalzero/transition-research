"""Compare matched-station growth and estimate a published DNS reference amplitude."""

import argparse
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from hyptran import data  # noqa: E402


def growth_comparison(dataset, curves):
    print("Frequency (kHz)   Interval (m)     DNS ΔN   PSE ΔN   PSE − DNS")
    for frequency, case in curves.items():
        conditions = {"f_kHz": int(frequency), "nose_radius_mm": 0.05}
        endpoints = sorted(data.select(dataset, "wall_pressure_n_factor", **conditions),
                           key=lambda point: point["conditions"]["x_m"])
        first, last = endpoints
        x0, x1 = [point["conditions"]["x_m"] for point in endpoints]
        curve = case["curved"]["curve"]
        if not curve["x"][0] <= x0 < x1 <= curve["x"][-1]:
            raise ValueError(f"archived PSE curve does not cover the {frequency} kHz interval")
        pse_n0, pse_n1 = np.interp([x0, x1], curve["x"], curve["N_pw"])
        dns_growth = last["value"] - first["value"]
        pse_growth = pse_n1 - pse_n0
        print(f"{frequency:>9}        {x0:.4f}–{x1:.4f}   {dns_growth:6.2f}   {pse_growth:6.2f}   "
              f"{pse_growth - dns_growth:+6.2f}")


def pressure_reference(dataset):
    conditions = {"f_kHz": 300, "nose_radius_mm": 0.5}
    n_by_x = {point["conditions"]["x_m"]: point["value"]
              for point in data.select(dataset, "wall_pressure_n_factor", **conditions)}
    references = []
    for point in data.select(dataset, "wall_pressure_amplitude_over_p_inf1", **conditions):
        x = point["conditions"]["x_m"]
        references.append(point["value"] * np.exp(-n_by_x[x]))
    print("\n300 kHz, 0.5 mm DNS: inferred A_ref/p_inf,1")
    print(f"Median {np.median(references):.2e}; range {min(references):.2e} to {max(references):.2e}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=data.DATA_DIR / "schuabb2025_hwt8_dns.json")
    args = parser.parse_args()
    dataset = json.loads(args.dataset.read_text())
    problems = data.validate(dataset)
    if problems:
        parser.error("; ".join(problems))
    curves = json.loads((HERE / "schuabb_pse_nfactor.json").read_text())["results"]
    growth_comparison(dataset, curves)
    pressure_reference(dataset)


if __name__ == "__main__":
    main()
