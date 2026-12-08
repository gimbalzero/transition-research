# Paper notes: figures, captions and key numbers (living document)

Working title: *Predicting hypersonic second-mode transition onset from the tunnel noise, with receptivity computed from the stagnation point and nothing fitted to the case predicted.*

This file collects everything the paper draft will need, and is updated as results arrive.
- **Figures:** regenerate them all with `python validation/paper_figures.py`. It needs `pip install -e .[figures]`, reads only cached results, and runs in seconds. Each figure is written as PDF (vector, for the paper) and PNG (preview), plus a CSV of the plotted data.
- **Full evidence trail:** `reports/Oblique noise receptivity plan.md`.
- **Solver design:** `reports/Nose region design.md`.

## Claim, in one paragraph

**The claim.** The chain is free-stream noise → receptivity → linear growth → amplitude criterion, applied without changes to held-out conditions. On HWT-8 it predicts the measured onset at six unit Reynolds numbers to 0.30 sensor stations RMS, with a bias of +0.02 stations. The two usual approaches score 0.68 (e^N at the DNS N-factor) and 0.53 (the Pate correlation).

**What it rests on:**
- **Receptivity:** computed by a shock-fitted harmonic linearised Navier–Stokes (HLNS) solver, started at the stagnation point of the experimental 0.05 mm nose. It runs on a Navier–Stokes mean flow of the blunt cone.
- **Noise model:** the noise is treated as slow acoustic waves arriving obliquely (ψ = 70°). This is required by the data: planar waves trip the cone 3–7 stations early.

## Figures

| File (reports/figures/) | Shows | Caption draft |
|---|---|---|
| `planar_vs_dns_Rn0.5` | HLNS wall pressure from the nose vs the Rn = 0.5 mm DNS, 300 kHz | Planar slow acoustic wave, 300 kHz, on a 7° cone with Rn = 0.5 mm. HLNS from the stagnation point (solid) is compared with the DNS of Schuabb et al. (2025, Fig. 3b; circles). Dashed: the HLNS doubled, i.e. under the peak-amplitude convention. The HLNS/DNS ratio is nearly constant from the forced region to the unstable region, and the growth from 40 to 240 mm agrees to 0.2 in N. The remaining factor of about 2 is the amplitude convention. |
| `receptivity_from_nose` | Planar and oblique (azimuthal-RMS) response vs s, two nose radii | Wall-pressure response per unit incident pressure, from the stagnation point to 240 mm, for Rn = 0.05 and 0.5 mm. Solid: planar wave; dashed: oblique wave at ψ = 70°, as the RMS over azimuth of 36 azimuthal modes. The quasi-steady stagnation value is 45.4. Nose bluntness changes the planar wave 3.5× and the oblique wave by only 16%. |
| `azimuthal_modes_240mm` | Mode content of the ψ = 70° wave at 240 mm | Azimuthal-mode amplitudes of the ψ = 70° response at 240 mm, relative to the planar wave. At Rn = 0.05 mm, modes n = 2–20 carry the response. At Rn = 0.5 mm, n = 0–10 carry 96% of it. Both sums have converged (last mode/peak ≤ 2.4e-4). |
| `hwt8_onset` | Held-out HWT-8 onset vs Re | Transition onset on HWT-8 against unit Reynolds number. Measured: Schuabb et al. Fig. 15; the bars show ± half a sensor spacing. Lines: this model with receptivity from the Rn = 0.05 mm nose; e^N at the DNS N-factor; the Pate correlation; planar receptivity. Nothing is fitted to these points. |
| `frequency_dependence_Rn0.05` | Oblique/planar ratio vs frequency | Ratio of the ψ = 70° azimuthal RMS to the planar response at 240 mm, against frequency (Rn = 0.05 mm). Labels give the highest mode computed. |
| `larc20_spectrum` | LaRC measured pitot spectrum vs HWT-8 nozzle-DNS shape | Premultiplied incident spectra, each normalised to unit variance over 0.3–180 kHz. Solid: LaRC 20-inch measured pitot (Chou et al. 2018, as plotted in Duan et al. 2019, Fig. 2; digitised). Dashed: HWT-8 nozzle DNS (Schuabb et al. Fig. 28). Shaded: the LaRC second-mode band. Above about 100 kHz the measurement is likely attenuated by the sensor size, which is larger than the wavelength. |
| `onset_sensitivity` | Onset shift for changes of each input (Re = 12.6e6/m) | Sensitivity of the predicted HWT-8 onset at Re = 12.6e6/m, in sensor stations, to the model inputs. A factor of 2 in receptivity or in the onset amplitude moves onset by about 1.1–1.2 stations. p'rms of 3–5% moves it by 0.4–0.5 stations. Scaling the spectrum with Re^0.2 has no effect at this Re. |
| `method_chain` | Schematic of the prediction chain | The prediction chain. Blue: the receptivity stages, computed here from the stagnation point (shock-fitted HLNS on a Navier–Stokes mean flow). Grey: inputs and standard stages. No step is fitted to the case predicted. |
| `quasisteady_check` | 30 kHz planar response against the quasi-steady limits | Verification at low frequency: 30 kHz planar wave on the Rn = 0.5 mm cone. The HLNS for N = 60 and 100 coincides. It approaches the quasi-steady stagnation-point value (1 − 2/(γM) − (γ−1)/γ)·p02/p1 = 45.4 and, on the cone, the Taylor–Maccoll quasi-steady value 1.95. |
| `direction_dependence_Rn0.05` | Oblique/planar ratio vs incidence direction ψ | Receptivity of the 0.05 mm cone to slow waves against incidence direction (300 kHz): azimuthal RMS over the planar response at 240 mm. The response has a minimum near ψ = 70° and rises towards the propagation limit cos ψ = 1/M (dotted). Lines: the effective ratio for Gaussian direction spreads of σ = 4° and 8° about 70°, which bracket the DNS-inferred coefficient. |

Still to add:
- the LaRC onset figure;

## Key numbers (current)

| Quantity | Value | Source |
|---|---|---|
| Stagnation quasi-steady response (30 kHz) | 43.4 at s = 0.1 mm, against 45.4 analytic | `nose_hlns.py quasisteady` |
| Cone quasi-steady response | 1.83–1.98, against 1.954 (Taylor–Maccoll) | same |
| Planar HLNS/DNS, Rn = 0.5 mm, 5–240 mm | 0.38–0.59 (Fourier), 0.76–1.18 (peak) | `nose_hlns.py dns` |
| ψ = 70° RMS / planar at 240 mm | 0.069 (Rn 0.05), 0.290 (Rn 0.5) | `nose_hlns_oblique_Rn*.log` |
| C70, Fig. 4 reference | 0.18 (Rn 0.05), 0.21 (Rn 0.5); DNS-inferred 0.32 (0.28–0.37) | plan, "Receptivity from the nose" |
| HWT-8 onset RMS / bias (stations) | 0.30 / +0.02 (this model), 0.68 / −0.51 (e^N), 0.53 / +0.06 (Pate), 4.55 / −4.28 (planar) | `hwt8_onset_prediction_nose0.05.log` |
| Onset sensitivity to C | ×2 → −1.1 stations; ÷2 → +1.2 stations | same |

## Limitations to state

- **Noise model:** the noise is a single direction (ψ = 70°) of slow acoustic waves. The real field has a spread of directions and a mix of wave types.
- **Frequency:** the 300 kHz coefficient is used at all frequencies. Runs at 250 and 400 kHz are being added.
- **Onset criterion:** the onset amplitude A_max and p'rms = 4% come from the HWT-8 DNS. They are a property of the tunnel and the breakdown, not of this case's onset, but they are not independent of HWT-8.
- **Shock model:** at Rn = 0.05 mm the viscous shock is thick, and the HLNS treats it as a sharp jump at its centre (see the design note).
- **LaRC 20-inch:** the only available spectrum is a pitot measurement at one Re, and its high-frequency part is attenuated by the sensor.
- **LaRC held-out test FAILS (2026-12-08).** With the nose-computed oblique receptivity (ψ = 58°, C = 0.265), the chain predicts no onset within the cone length. Matching needs 70–1300× more noise variance. Planar receptivity lands near the measured onset there. See the plan, "LaRC 20-inch held-out onset". Until this is explained, the HWT-8 result must be presented as single-tunnel.
