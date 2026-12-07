"""Run the experimental forced-PSE seed calculation for Schuabb's 300 kHz tone."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os
from pathlib import Path
import sys

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(variable, "1")

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from hyptran import acoustic_shock, data, forced_pse  # noqa: E402
from hyptran.boundary_layer import similarity_profile  # noqa: E402
from hyptran.cone_meanflow import ConeMeanFlow  # noqa: E402
from hyptran.taylor_maccoll import cone_edge  # noqa: E402

FREQUENCY = 300e3
STATION = 0.18
BASE = dict(start=0.012, dx=0.00075, order=70, carrier_scale=1.0, dpdx=True)
CASES = (
    ("baseline", {}),
    ("inlet", {"start": 0.008}),
    ("step", {"dx": 0.0011}),
    ("wall-normal order", {"order": 90}),
    ("carrier", {"carrier_scale": 0.96}),
    ("suppressed pressure gradient", {"dx": 0.000375, "dpdx": False}),
)


def run(case):
    name, changes = case
    options = {**BASE, **changes}
    nozzle = data.load("hwt8_nozzle_noise_dns")
    source = data.load("schuabb2025_hwt8_dns")
    mach, pressure, temperature = (data.get(source, f"table1/{key}")["value"]
                                   for key in ("M1", "p1", "T1"))
    incident = data.get(nozzle, "section_2_3/planar_pressure_fourier_coefficient")["value"]
    fig3, = data.select(source, "wall_pressure_amplitude_over_p_inf1",
                        f_kHz=300, nose_radius_mm=0.5, x_m=STATION)

    edge = cone_edge(mach, pressure, temperature, 7.0)
    scattered = acoustic_shock.planar_slow_wave(
        mach, pressure, temperature, edge.shock_angle_deg, FREQUENCY, incident)
    mean = ConeMeanFlow(similarity_profile(edge.M, edge.T, 298.0), edge)

    # Only the wavenumber of the independently computed homogeneous mode
    # is used in the projection. The Fig. 3 amplitude is for comparison.
    curve = json.loads((HERE / "schuabb_pse_nfactor.json").read_text())["results"]["300"]["curved"]["curve"]
    target = np.interp(STATION, curve["x"], curve["alpha_r"]) - 1j * np.interp(
        STATION, curve["x"], curve["sigma"])
    start, dx = options["start"], options["dx"]
    xs = np.linspace(start, STATION, 1 + round((STATION - start) / dx))
    response = forced_pse.march(mean, scattered, xs, target, **{
        key: options[key] for key in ("order", "carrier_scale", "dpdx")})
    return {
        "case": name,
        "start_m": start,
        "dx_m": float(xs[1] - xs[0]),
        "order": options["order"],
        "carrier_scale": options["carrier_scale"],
        "dpdx": options["dpdx"],
        "incident_coefficient_Pa": incident,
        "shock_acoustic_coefficient_Pa": float(abs(scattered.modes[0].pressure)),
        "shock_jump_relative_residual": scattered.residual,
        "projected_seed_coefficient_Pa": float(abs(response.seed_pressure)),
        "wall_pressure_coefficient_Pa": float(abs(response.wall_pressure)),
        "wall_pressure_peak_over_p_inf1": float(2 * abs(response.wall_pressure) / pressure),
        "fig3_wall_pressure_amplitude_over_p_inf1": fig3["value"],
        "local_particular_coefficient_Pa": float(abs(response.local_forced_pressure)),
        "mode_alpha_per_m": [float(response.mode_alpha.real), float(response.mode_alpha.imag)],
        "projection_condition": response.projection_condition,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        results = list(executor.map(run, CASES))
    for row in results:
        print(f"{row['case']:<30} seed {row['projected_seed_coefficient_Pa']:.4f} Pa  "
              f"wall peak/p_inf,1 {row['wall_pressure_peak_over_p_inf1']:.4g}")
    print(f"Fig. 3(b) wall modulus/p_inf,1 at x={STATION:.3f} m: "
          f"{results[0]['fig3_wall_pressure_amplitude_over_p_inf1']:.4g}")
    if args.output:
        output = {"frequency_Hz": FREQUENCY, "station_m": STATION, "results": results}
        args.output.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
