"""Check step size and amplitude reference for the two outlying Fig. 4 peaks."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

from schuabb_pse_nfactor import HERE, LST_KW, REF, setup

import numpy as np

from hyptran import pse
from hyptran.cone_meanflow import ConeMeanFlow
from hyptran.nfactor import follow


FREQUENCIES = (300, 500)
# Smaller steps use the existing pressure-gradient-suppressed cross-check.
CASES = (
    (0.3, 0.6e-3, True),
    (0.4, 1.2e-3, True),
    (0.4, 0.6e-3, True),
    (0.6, 0.6e-3, True),
    (0.4, 0.6e-3, False),
    (0.4, 0.3e-3, False),
    (0.4, 0.15e-3, False),
)


def audit(job):
    frequency, x_I, alpha_I, fraction, dx, dpdx = job
    edge, profile = setup()
    f = frequency * 1e3
    x_start = fraction * x_I
    alpha_guess = follow(profile, edge, f, x_I, alpha_I, x_start, **LST_KW)
    mean = ConeMeanFlow(profile, edge, lref=1e-3)
    options = pse.PSEOptions(curvature=True, dpdx=dpdx, N=100, ymax_factor=15)
    alpha, shape, grid = pse.lst_start(mean, f, x_start, alpha_guess, options)
    _, x_fig = REF[frequency]
    # Cover the strongest peak and the downstream decay without marching
    # through the whole cone at the smallest step.
    stations = np.arange(x_start, x_fig + 0.09, dx)
    march = pse.march(mean, f, stations, alpha, shape[:5 * (options.N + 1)], grid, options)
    raw = march.N("pw", from_min=False)
    peak = int(np.argmax(raw))
    minimum = int(np.argmin(raw[:peak + 1]))
    if not x_start < x_I < march.x[peak] < march.x[-1] or x_fig > march.x[-1]:
        raise RuntimeError(f"{frequency} kHz: unresolved peak or reference station")
    return {
        "frequency_kHz": frequency,
        "start_over_x_I": fraction,
        "dx_mm": 1e3 * dx,
        "dpdx": dpdx,
        "x_minimum_m": float(march.x[minimum]),
        "x_peak_m": float(march.x[peak]),
        "peak_N_from_min": float(raw[peak] - raw[minimum]),
        "peak_N_from_parallel_x_I": float(raw[peak] - np.interp(x_I, march.x, raw)),
        "N_at_figure_peak_x_from_min": float(np.interp(x_fig, march.x, raw) - raw[minimum]),
        "n_dx_violations": march.n_dx_violations,
        "warnings": march.warnings,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--output", type=Path, default=HERE / "schuabb_pse_peak_audit.json")
    args = parser.parse_args()
    baseline = json.loads((HERE / "schuabb_pse_nfactor.json").read_text())["results"]
    jobs = []
    for frequency in FREQUENCIES:
        record = baseline[str(frequency)]
        jobs.extend((frequency, record["branch_I_x"], complex(*record["branch_I_alphaL"]), *case)
                    for case in CASES)
    # Write results only if all jobs complete so the JSON always describes a full audit.
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        results = []
        for record in executor.map(audit, jobs):
            results.append(record)
            print(json.dumps(record), flush=True)
    args.output.write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    main()
