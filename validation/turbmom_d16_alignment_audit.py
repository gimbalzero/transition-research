"""Compare jet and wake stress/k at their respective Reynolds shear-stress peaks."""

from pathlib import Path

import numpy as np

import turbmom_r66_vprime as r66
import turbmom_r79_temporal_jet as r79


DATA = Path(__file__).resolve().parents[1] / "data"
WAKE_CASES = (
    ("MRE unforced (temporal)", "unf", 0.029, 0.060),
    ("MRE weakly forced (temporal)", "wf", 0.054, 0.105),
    ("W&M plane wake (spatial)", "wm", 0.043, 0.090),
)


def round_jet(n):
    data = np.genfromtxt(DATA / "round_jet_hcg1994/profiles_lda.csv", delimiter=",", names=True)
    radius = np.linspace(0.0, data["eta"][-1], n)
    stress = np.interp(radius, data["eta"], data["uv_Uc2"])
    k = np.interp(radius, data["eta"], data["k_Uc2"])
    return stress, k


def jet_ratios(stress, k):
    peak = np.argmax(np.abs(stress))
    return abs(stress[peak]) / k.max(), abs(stress[peak]) / k[peak]


def evaluate(n):
    _, _, _, plane_stress, plane_k, _ = r66.plane_jet(n)
    _, _, _, vrh_stress, vrh_k, _, _ = r79.vrh(n)
    _, _, _, cim_stress, cim_k, _, _ = r79.cim(n)
    jets = {
        "G&W plane jet (spatial)": jet_ratios(plane_stress, plane_k),
        "HCG round jet (spatial)": jet_ratios(*round_jet(n)),
        "vRH plane jet (temporal)": jet_ratios(vrh_stress, vrh_k),
        "Cimarelli plane jet (temporal)": jet_ratios(cim_stress, cim_k),
    }

    wakes = {}
    for label, case, peak_stress, growth in WAKE_CASES:
        eta, _, _, _, k, _ = r79.mre(n, case, growth)
        # The observed stress peaks near y/b_full = 0.45. R79 uses half-width units.
        local_k = np.interp(0.90, eta, k)
        # Worst-case reading bounds from the data README; location error is not included.
        k_error = 0.5 * 3 * 0.003
        stress_error = 0.002
        wakes[label] = (
            peak_stress / local_k,
            (peak_stress - stress_error) / (local_k + k_error),
            (peak_stress + stress_error) / (local_k - k_error),
        )
    return jets, wakes


def main():
    coarse_jets, coarse_wakes = evaluate(1601)
    fine_jets, fine_wakes = evaluate(3201)
    lines = [
        "D16 audit: use the same transverse coordinate for stress and energy",
        "Jet rows: peak stress / peak k; peak stress / k at the stress peak",
    ]
    for label, ratios in fine_jets.items():
        lines.append(f"  {label:32s} {ratios[0]:.3f}  {ratios[1]:.3f}")
    lines.append("Wake rows: pointwise stress/k at the reported peak; reading-only bounds")
    for label, (center, lower, upper) in fine_wakes.items():
        lines.append(f"  {label:32s} {center:.3f}  [{lower:.3f}, {upper:.3f}]")
    shift = max(
        abs(a - b) / abs(b)
        for coarse_rows, fine_rows in ((coarse_jets, fine_jets), (coarse_wakes, fine_wakes))
        for label in fine_rows
        for a, b in zip(coarse_rows[label], fine_rows[label])
    )
    plane_jet = fine_jets["G&W plane jet (spatial)"][1]
    plane_wake = fine_wakes["W&M plane wake (spatial)"][0]
    lines.extend([
        f"Max relative change, 1601 vs 3201 interpolation points: {shift:.2%}",
        f"Matched spatial plane jet/wake pointwise stress/k ratio: {plane_jet / plane_wake:.3f}",
        f"Squared pointwise ratio (holding other factors fixed): {(plane_jet / plane_wake)**2:.3f}",
    ])
    output = "\n".join(lines) + "\n"
    print(output, end="")
    Path(__file__).with_suffix(".log").write_text(output)


if __name__ == "__main__":
    main()
