"""Compare relative growth, inferred reference and seeded pressure with Schuabb DNS."""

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


def seeded_pressure(dataset, pse_curve, lst_curve):
    """Use the first Fig. 3(b) reading as the only amplitude input."""
    points = sorted(data.select(dataset, "wall_pressure_amplitude_over_p_inf1",
                                f_kHz=300, nose_radius_mm=0.5),
                    key=lambda point: point["conditions"]["x_m"])
    x = np.array([point["conditions"]["x_m"] for point in points])
    dns = np.array([point["value"] for point in points])
    predictions = []
    for method, curve, key in (("PSE", pse_curve, "N_pw"), ("LST", lst_curve, "N")):
        stations = np.asarray(curve["x"])
        values = np.asarray(curve[key], dtype=float)
        finite = np.isfinite(values)
        if not stations[finite][0] <= x[0] < x[-1] <= stations[finite][-1]:
            raise ValueError(f"{method} curve does not cover the seeded pressure comparison")
        n = np.interp(x, stations[finite], values[finite])
        predictions.append(dns[0] * np.exp(n - n[0]))

    print(f"\n300 kHz pressure propagation from x={x[0]:.3f} m; seed A/p_inf,1={dns[0]:.4g}")
    print("x (m)      DNS       PSE       LST       PSE/DNS   LST/DNS")
    for station, measured, pse, lst in zip(x[1:], dns[1:], predictions[0][1:], predictions[1][1:]):
        print(f"{station:.3f}   {measured:8.3e} {pse:8.3e} {lst:8.3e}  "
              f"{pse / measured:7.3f}   {lst / measured:7.3f}")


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
    lst = json.loads((HERE / "schuabb_nfactor.json").read_text())["results"]
    seeded_pressure(dataset, curves["300"]["curved"]["curve"], lst["300"])


if __name__ == "__main__":
    main()
