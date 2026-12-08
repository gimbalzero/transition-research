# Oblique noise receptivity plan

*Written 2026-11-30. This replaces the direction in "Hypersonic transition secondary receptivity.md", which is kept as background. That report's 31.6% vs 23.6% quiet/noisy contrast is withdrawn: the two numbers aren't comparable.*

## Goal

Build an open-source, design-cost tool that predicts where second-mode transition starts on hypersonic cones from a specified freestream disturbance environment, **with no onset threshold or receptivity coefficient fitted to the case being predicted**. The first target is conventional (noisy) tunnels, where the disturbance field is best characterised.

Secondary-instability receptivity, which was the original flagship, comes back only after the primary amplitudes have been predicted correctly. Its effect on onset (about ±13% per three decades of secondary seed; Li et al. 2012, Fig. 11) is smaller than the current error in primary amplitude (about 1.76× in onset per decade of initial amplitude).

## Why the plan changed (audit summary)

1. **No public dataset tests a calibration-free prediction directly.**
   - **Purdue BAM6QT:** no quiet-flow freestream spectrum above about 50 kHz. The Mamrol thesis (2021) Fig. 3.11 is dominated by Kulite resonance at 240–300 kHz.
   - **Tunnel 9:** Balakumar & Chou's spectrum is pitot (Fig. 1), and their 0.1–0.2 onset threshold came from the same sharp-cone runs it was used to predict.
   - **LaRC 20-inch:** the freestream measurements (Chou 2018) and the cone onset data (Leidy 2021, Rufer 2011) come from different tunnel entries.
2. **Primary receptivity computed with planar waves is 10–100× too high** against measured cone amplitudes. At LaRC 20-inch the empirical coefficient is about 0.08 (range 0.03–0.3), against about 3 for a planar slow acoustic wave.
3. **The Schuabb et al. (JFM 1017 A33, 2025) DNS with realistic oblique broadband tunnel noise reproduces measured HWT-8 amplitudes and onset.** Our inferred effective coefficient from it is about 0.32 (0.28–0.37), against about 2.0 for a single planar wave in the same DNS. Both are on the Fig. 4 N-factor reference. The earlier values of 0.14–0.18 and 1–2.7 had no recorded derivation and were rechecked on 2026-12-07; see "Effective-coefficient recheck" below. So the gap is most likely a forcing-model effect (oblique, broadband, spread over angles), not missing physics. These are inferred values, good to about a factor of 2, with normalisation caveats.

## Evidence used

| Item | Value | Source |
|---|---|---|
| HWT-8 conditions | M1 = 8.08, p1 = 448.8 Pa, T1 = 43.9 K, Re = 12.2e6/m, M2 = 7.07, p2 = 1010.02 Pa, T2 = 56.14 K, Tw = 298 K, shock angle 10.27° | Schuabb Table 1 and text |
| Planar slow-wave N | Peak N about 7.65 (300 kHz), 6.05 (350), 4.8 (400), 3.75 (450), 2.9 (500), Rn = 0.5 mm | Schuabb Fig. 4a (digitized, ±0.1) |
| DNS amplitudes | Amax 39% raw, 32–33% sensor-averaged; A0 0.039% / 0.033% | Schuabb Fig. 14 (digitized) |
| DNS onset | x_tr = 0.275 m (peak p'w), N = 7.00–7.14 | Schuabb Sec. 3.3 |
| HWT-8 measured onset | 6.9: 0.489 m; 9.5: 0.360; 10.6: 0.322; 12.6: 0.284; 14.2: 0.284; 16.0: 0.246 (±0.038 m), units 1e6/m | Schuabb Fig. 15 (digitized) |
| Shock / boundary-layer response | p'w/p'inf ≈ 2; wall PSD rolls off above about 100 kHz | Schuabb Figs. 10–11 |
| Tunnel noise model | Slow acoustic plane waves. The schlieren wavefronts show a preferred orientation of about 20° to the nozzle centreline in the streamwise–radial plane. | Schuabb Appendix A |
| LaRC 20-inch noise DNS | Re 10.5 and 14e6/m; p'rms/p_inf 1.7–1.8% (about 2.4% with end-wall factor); slow acoustic; angle about 32°; Ub 0.65–0.70 U; resolved only to about 180 kHz | Hildebrand et al. AIAA 2020-0587; AIAA 2022-3776 slides (NTRS 20220006845) |
| LaRC onset | Leidy 0° ray: 9.8: 406–457 mm; 11.5: 343–356; 13.1: about 305. Rufer: 10.7, 11.9, 13.0 (25 mm stations) | Leidy AIAA 2021-0149 Fig. 5; Rufer AIAA 2011-3877 Fig. 9 |

## Work plan

### Step 1: solver verification (now)
- **Mean flow:** Taylor–Maccoll edge state, then a compressible similarity boundary layer with the Mangler transform. **Pass:** match Schuabb Table 1 post-shock state within 1%.
- **Linear stability:** compressible LST plus N-factor envelope. **Pass:** reproduce Schuabb Fig. 4 peak N within ±0.5 at 300–500 kHz. LST against PSE and nose-radius effects are known differences, so the band is generous.

### Step 2: mechanism test (go/no-go)
- Linear receptivity of the cone to single slow acoustic waves, as a function of frequency and incidence angle. **Pass (reference-free):** reproduce the Sec. 2.3 DNS wall amplitude at 300 kHz, |p_w|/p∞,1 = 3.26e-3 at x = 0.24 m, for a tone coefficient of 3.2e-3 Pa (within the 1.5× budget). On the Fig. 4 reference this is C_planar ≈ 2.0 (1.0 if Fig. 3b plots peak rather than Fourier amplitude).
- Use the Fig. 28 precursor-nozzle spectrum as the normalized frequency marginal of the incident field. Vary the wavevector direction distribution explicitly until the joint spectrum is available. **Go:** reproduce the linear amplitude A0·e^{N} downstream of branch I (equivalently C_eff ≈ 0.28–0.37 on the Fig. 4 reference, about 5–7× below planar, or 3–3.5× under the peak convention), and x_tr ≈ 0.275 m. **No-go:** no plausible angle distribution gets there.

#### HWT-8 forcing inputs

[Schuabb et al., Appendix A](https://doi.org/10.1017/jfm.2025.369) describes a
three-dimensional spatial pressure spectrum extracted from an empty-nozzle
DNS. Figure 28 shows the normalized frequency marginal at nozzle x ≈ 2.1 m.
Figure 11 shows a different comparison in the cone DNS. Its wall trace is
a response quantity, and its upstream trace is sampled in the cone case.
Keep both distinct from the Fig. 28 precursor input.

The [forcing dataset](../data/hwt8_nozzle_noise_dns.json) records the Fig. 28
DNS trace and its digitization coordinates. Run
`python validation/schuabb_nozzle_spectrum.py` to calculate the variance
fractions. The sampled range, about 1.16–548 kHz, integrates to 0.993 without
renormalization. The 300–500 kHz band contains about **0.79%** of the nozzle
pressure variance, with a **0.55–1.05%** envelope from moving the digitized
ordinates within their estimated read-off errors. The envelope describes plot-reading sensitivity.
Converting this fraction to pressure
requires the RMS level for the same spectrum. Appendix A.4 reports that
the cone DNS applied an eight-points-per-wavelength cutoff and retained
about 95% of the total precursor pressure power. That total leaves the
retained power in the 300–500 kHz band undetermined.

The preferred 20° seen in the schlieren images describes the wavefront
trace in the streamwise–radial plane. In that plane the normal to the trace
is about 70° to the axis. That geometric complement does not specify a
three-dimensional distribution of wavevectors. The authors describe
obtaining power and phase from nozzle snapshots. The paper provides the
frequency and component-wavenumber plots without a joint frequency-direction
spectrum or a table of retained mode weights and phases.

The separate planar forcing test in Sec. 2.3 specifies 3.2 × 10⁻³ Pa per
tone as the complex coefficient before adding the conjugate. For an
individual sinusoid that means 6.4 × 10⁻³ Pa peak and 4.53 × 10⁻³ Pa RMS.
Use a consistent amplitude convention for inlet and wall signals. A
wall-pressure datum that still contains the directly forced acoustic
signal cannot by itself isolate the initial instability-mode amplitude.

### Step 3: held-out predictions (no refitting)
- **HWT-8**, all six onset points.
- **LaRC 20-inch**, forced with the Hildebrand parameters and extended at f^-3.5 above 180 kHz. Predict the Leidy/Rufer amplitudes and onset.
- **Baseline:** fixed critical amplitude, plus the Marineau Amax(Me) correlation. Scoring is per-point error in thermocouple stations, with input-uncertainty bands.

#### Step 3 results: HWT-8 (2026-12-07)

> **Correction (2026-12-07).** The receptivity coefficient used here, C = 0.65 (ψ = 70°), comes from the unconverged tip start-up (see the Step 2 correction). The HWT-8 numbers below therefore show what the pipeline does with that value; they are not a calibration-free prediction. Read them as a conditional statement: with a tunnel-noise coefficient near the DNS-inferred one, onset is predicted to about one station (early bias). The planar-receptivity column, which is robust, misses by 5.6 stations. **Update (2026-12-08):** superseded by the receptivity computed from the nose; see "Receptivity from the nose (2026-12-08)" below, where the converged coefficient gives 0.30 stations RMS on HWT-8 with the experimental nose (0.50 with Rn = 0.5 mm).


Script: `validation/hwt8_onset_prediction.py`; log and JSON are alongside. None of the inputs is fitted to the six measured points.

**Inputs.**
- **Receptivity:** HLNS 3-D at ψ = 70°, C = 0.65 on the branch-I reference. The planar value is 15.8.
- **Growth:** linear PSE N from branch I.
- **Incident noise:** the Fig. 28 spectrum shape fixed in Hz, at p'rms = 4% p∞.
- **Onset criterion:** the linear amplitude reaches the DNS A_max, 0.878 p∞,1.
- **Reynolds scaling:** exact similarity, N(f, x; Re) = N0(f Re0/Re, x Re/Re0).

**Self-check at the DNS condition:** onset 0.268 m, against 0.275 m in the DNS.

Measured and predicted onset (m); errors in 0.038 m stations in brackets:

| Re (1e6/m) | measured | model (70°) | planar receptivity | e^N, N = 6.33 | Pate |
|---|---|---|---|---|---|
| 6.9 | 0.489 | 0.407 (−2.2) | 0.154 (−8.8) | 0.486 (−0.1) | 0.450 (−1.0) |
| 9.5 | 0.360 | 0.316 (−1.1) | 0.129 (−6.1) | 0.353 (−0.2) | 0.371 (+0.3) |
| 10.6 | 0.322 | 0.293 (−0.8) | 0.124 (−5.2) | 0.317 (−0.1) | 0.339 (+0.4) |
| 12.6 | 0.284 | 0.262 (−0.6) | 0.120 (−4.3) | 0.266 (−0.5) | 0.300 (+0.4) |
| 14.2 | 0.284 | 0.244 (−1.1) | 0.120 (−4.3) | 0.236 (−1.3) | 0.279 (−0.1) |
| 16.0 | 0.246 | 0.229 (−0.4) | 0.121 (−3.3) | 0.210 (−1.0) | 0.260 (+0.4) |
| **RMS error / bias (stations)** | | **1.17 / −1.0** | 5.6 / −5.3 | 0.68 / −0.5 | 0.53 / +0.1 |

- **Against planar receptivity:** the oblique-noise model removes almost all of the planar model's error (5.6 → 1.2 stations). It predicts onset about one station early, and up to 2 stations early at the lowest Re.
- **Against the baselines:** the fixed-N baseline (N taken at the DNS onset) and the Pate correlation (fitted to tunnel data) do better on these six points. In this similarity model the fixed-N baseline is exactly the amplitude model with a spectrum that scales with Re. The measured near-constant Re_x at onset therefore says the effective forcing changes little with Re in scaled frequency.
- **Spectrum scaling:** scaling the spectrum frequencies as Re^0.2 (nozzle boundary-layer thickness) does not remove the bias: RMS 1.10, bias −1.0.
- **Sensitivity at Re = 12.6:** onset moves to 0.223 m with C×2 and 0.306 m with C/2; to 0.279 m at 3% and 0.249 m at 5% p'rms. So the one-station bias corresponds to a factor of about 1.5 in amplitude, inside the Step 2 uncertainty.

#### Step 3 results: LaRC 20-inch, provisional (2026-12-07)

> **Correction (2026-12-07).** C(ψ = 58°) here comes from the same unconverged tip start-up, so it is not a prediction either. **Update (2026-12-08):** the converged coefficient now comes from the nose computation (see "Receptivity from the nose (2026-12-08)").


Script: `validation/larc20_onset_prediction.py`; log and JSON are alongside.

**Same model, unchanged.**
- **Free stream:** M = 5.94, T0 = 484 K, sharp cone.
- **Receptivity:** HLNS 3-D at ψ = 58° (32° wavefronts, Hildebrand), at 325 kHz: C = 0.26 against planar 2.6, a ratio of 0.10. The highest mode sampled (n = 40) is 4e-4 of the peak.
- **Noise level:** Hildebrand p'rms/p∞.
- **Onset criterion:** the HWT-8 DNS amplitude scaled by edge pressure, 0.334 p_e.
- **Spectrum: the missing input.** No LaRC frequency spectrum is available, so the HWT-8 Fig. 28 shape is borrowed, fixed in Hz.

**Result: the prediction is set by the borrowed spectrum, so it is inconclusive.**
- **Model:** it predicts onset beyond the measured locations. At Re = 9.8 it gives 0.567 m, against 0.406–0.457 m (Leidy). At Re ≥ 10.7 there is no onset within the computed range.
- **Spectrum level needed:** to match the measured onsets, the incident variance in the growth-selected band must be 13–53× larger than the borrowed shape gives for Leidy's entry (Rn = 152 µm). For Rufer's sharp-cone entry it must be about 160–370× larger. Rufer's laminar case at Re = 6.8 bounds it above 32×.
- **Variants:** shifting the borrowed spectrum to 1.4× higher frequencies, or using Rufer's measured 11% peak amplitude as the criterion, brings the predictions within about 1–3 Leidy stations.
- **Planar receptivity with the same spectrum:** it lands near the data (0.29–0.33 m).
- **Reading:** the borrowed shape falls steeply above about 100 kHz and carries little power at LaRC's 250–350 kHz second-mode band. Until the 20-inch spectra arrive (data requests above), this case tests the spectrum assumption, not the receptivity model. The two LaRC entries also differ from each other by about 5–10× in required forcing.

#### Direction and frequency sweeps (Rn = 0.05 mm, 2026-12-08)

The sweeps ran in parallel cloud sessions and were merged here (`nose_hlns_oblique_Rn0.05_psi*.json`, `_f250`, `_f400`). Figures: `reports/figures/direction_dependence_Rn0.05`, `frequency_dependence_Rn0.05`.

**Direction.** R(ψ) is the azimuthal RMS over planar at 240 mm (300 kHz):

| ψ | 55° | 62° | 70° | 78° |
|---|---|---|---|---|
| R | 0.263 | 0.145 | 0.069 | 0.190 |
| last mode / peak | 1e-4 | 4e-5 | 2e-4 | 2e-3 |

- **Shape.** The response has a minimum near 70°. The mode spectra are smooth at every angle, so this is not noise. Towards the propagation limit, cos ψ = 1/M (82.9° here; beyond it the slow wave cannot travel downstream), U cos ψ − c shrinks. The incident wavelength at fixed frequency therefore shortens: it is 2.6× shorter at 78° than at 70°. The energy moves to higher azimuthal modes (peak n ≈ 4–10 at 70°, 8–12 at 78°).
- **Spread.** With a Gaussian direction spread about 70° (R² interpolated linearly between the four angles):

  | σ | R_eff | C70 (Fig. 4 ref.) |
  |---|---|---|
  | 0 | 0.069 | 0.18 |
  | 4° | 0.117 | 0.31 |
  | 8° | 0.140 | 0.36 |

  The DNS-inferred coefficient, 0.28–0.37, corresponds to σ ≈ 3–9°. **A modest direction spread closes the gap to the DNS without fitting.** The size of the spread is not known independently (Schuabb Appendix A, 3-D spectrum: data request).
- **HWT-8 onset with the spread** (`--receptivity=nose0.05_spread4|8`):

  | Receptivity | DNS self-check (DNS 0.275 m) | RMS (stations) | Bias (stations) |
  |---|---|---|---|
  | ψ = 70° only | 0.302 m | 0.30 | +0.02 |
  | σ = 4° | 0.268 m | 1.15 | −1.00 (−2.1 at Re = 6.9) |
  | σ = 8° | 0.258 m | 1.48 | −1.32 |

- **Reading.**
  - The coefficient that reproduces the DNS also reproduces the DNS onset (to 0.2 stations). Run against the experiment, it puts onset about one station early, worst at the lowest Re.
  - The 0.30-station agreement with the single direction therefore includes compensating errors. Candidates are A_crit, which comes from the DNS; a p'rms that is fixed in Re, whereas pitot measurements in other tunnels fall with Re; and the low-Re trend.
  - Honest statement for now: **onset is predicted within 0.3–1.2 stations RMS, depending on the unknown direction spread**. The spread itself is the leading uncertainty. Both bounds beat planar receptivity (4.55). Only the narrow-direction bound beats e^N (0.68) and Pate (0.53).

**Frequency (ψ = 70°).** R = 0.091 (250 kHz, n ≤ 40, last/peak 5e-2), 0.069 (300), 0.062 (350 kHz, n ≤ 40, 8e-4; unchanged from n ≤ 30), 0.060 (400 kHz, n ≤ 34, 8e-4). R falls by about 1.5× from 250 to 400 kHz, monotonically and flattening above 300 kHz. The prediction still uses the 300 kHz coefficient at all frequencies. Over the growth-selected band (250–400 kHz) this is a ±25% effect, i.e. ±0.3 stations.

#### LaRC 20-inch spectrum input (2026-12-08)

- **Measured spectrum found.** Pitot PSD of p'02/p02 at Re = 8.27e6/m, 2.25 m from the throat, from Chou et al. (AIAA 2018-3073, NTRS 20190000987), as plotted in Duan et al. (JSR 56(2), 2019) Fig. 2. Digitised to `validation/larc20_spectrum_digitized.json`.
  - Integrating 0.3–100 kHz gives 1.42%, against the 1.35–1.5% Chou reports for the Kulites.
  - Accuracy is about ±10–15% below 150 kHz and about 1.5× from 150 to 300 kHz. Above 300 kHz it is order-of-magnitude only.
- **Its high-frequency part is a lower bound.**
  - No probe correction was applied, and the PCB factory calibration may be off by 30–50% (Chou et al.).
  - The only published pitot transfer function for slow acoustic waves is for a smaller BAM6QT probe (transducer radius 0.83 mm; Chaudhry & Candler 2017, reproduced in Duan et al. 2019 Fig. 14). In that case the face-averaged response is ≈0.36 at low frequency and falls to ≤0.04 by 200 kHz.
  - The LaRC head (6.35 mm body) is larger, so the same suppression should start lower in frequency.
  - Inverting this is ill-conditioned, so no deterministic correction is applied.
- **Bracket used.**
  - Lower bound: the measured shape. The PSD falls as f^-3.4 from 80 to 160 kHz and as f^-2.8 from 160 to 320 kHz.
  - Upper bound: the HWT-8 nozzle-DNS shape (Schuabb Fig. 28), which carries 5–8× more premultiplied power at 200–400 kHz.
  - Both are normalised to the Hildebrand p'rms over 0.3–180 kHz.
  - An f^-3.5 extension above 150 kHz (the Duan Fig. 2 fit) lies below the measured curve, so it is not an upper bound.
- No measured static-pressure spectrum above 100 kHz exists for this tunnel. The 2-D nozzle DNS spectra (Deegan et al. 2018; Hildebrand et al. 2020) are resolved only to about 100 kHz.
- **Gas model.** The LaRC script used nitrogen properties (the HWT-8 gas). It now uses air with Sutherland viscosity. Branch I moves about 15% upstream (325 kHz: 0.163 against 0.191 m).

#### LaRC 20-inch held-out onset: the transferred model fails (2026-12-08)

**Inputs.**
- **Receptivity** from the nose of the 0.152 mm Leidy cone (Navier–Stokes mean flow plus shock-fitted HLNS, ψ = 58°, 325 kHz, n ≤ 40, last mode/peak 6e-5). This gives C(ψ = 58°) = 0.265 and C(planar) = 2.29 at 300 mm, a ratio of 0.116. The sharp-tip values are 0.409 and 3.62.
- The onset criterion is unchanged from HWT-8 (A = 0.334 p_e).

Run: `validation/larc20_onset_prediction.py`; log `larc20_onset_prediction_nose.log`; results `larc20_onset_prediction.json`.

| Source | Re (1e6/m) | Measured onset (m) | Model, measured spectrum | Model, HWT-8 spectrum shape | Planar | Variance factor needed |
|---|---|---|---|---|---|---|
| Leidy | 9.8 | 0.41–0.46 | >0.60 | 0.575 | 0.427 | 71 |
| Leidy | 11.5 | 0.34 | >0.60 | >0.60 | 0.379 | 142 |
| Leidy | 13.1 | 0.25–0.36 | >0.53 | >0.53 | 0.341 | 156 |
| Rufer | 10.7–13.0 | 0.22–0.32 | >0.53–0.60 | 0.535 to >0.53 | 0.34–0.40 | 620–1320 |

**Result.** With the oblique receptivity computed from the nose, the model predicts **no transition on the LaRC cones** within the measured length at any Re. It holds even with the upper-bound (HWT-8-shape) spectrum, apart from a late onset at the lowest Re. Matching the measured onset needs 70–1300× more noise variance, i.e. 8–36× more amplitude. That is far outside the spectrum bracket (5–8× in power at 200–400 kHz) and the onset-criterion sensitivity (A = 0.11 p_e moves onset by only about 0.05 m).

**Planar receptivity.** The same chain gives onset at 0.43, 0.38 and 0.34 m for Leidy, within or near the measured ranges. For Rufer it is 0.05–0.10 m late. So in LaRC, planar receptivity is close, and in HWT-8 it was 3–7 stations early.

**What this means for the claim.** The HWT-8 result (onset to 0.3–1.2 stations) rests on a noise direction inferred for HWT-8. The LaRC noise direction (ψ = 58°, from the Hildebrand nozzle DNS) together with the computed receptivity does not transfer. The candidate explanations, none yet tested, are:
1. **Noise field.** The LaRC noise reaching the cone is closer to planar, or contains fast or entropy components that couple 10× more strongly than oblique slow waves. A direction spread around 58° would also raise C, because receptivity rises steeply toward the propagation limit (see the direction sweep).
2. **Spectrum.** The pitot spectrum at 250–400 kHz is under-read by far more than the 5–8× bracket. This is possible for a 6.35 mm probe, but 70× is a lot.
3. **Breakdown.** The LaRC onset is not second-mode-amplitude-limited in the same way, i.e. the onset criterion does not transfer.

**Status.** LaRC is a **failed held-out test** of the oblique-wave model as transferred. It is not evidence for the planar model either, since planar fails badly on HWT-8. Resolving it needs the LaRC freestream noise composition and direction, plus a better high-frequency spectrum.

#### Bluntness and tip follow-up (2026-12-07)

**Partial bluntness model** (`validation/hwt8_hlns_bluntness.py`): the transmission is evaluated at the local Billig (1967) shock angle of a blunted cone, on the unchanged conical HLNS boundary.
- **Planar wave:** the ratio to the DNS falls from 3.6–3.9 (sharp) to 2.0–2.3 at Rn = 0.5 mm, and the near-tip wall level agrees with the DNS Fig. 3(b), about 1.4 A_p.
- **Not monotonic in Rn:** the ratio is 2.6–2.9 at 0.25 mm and 2.8–3.2 at 1.0 mm. Transmission rises again at shock angles above about 15°, which the Billig shock reaches within about 10 mm of a 0.5 mm nose.
- **ψ = 70°:** the response rises 5× with bluntness.

Both behaviours come from the near-nose region, where a locally plane shock is not a valid model.

**Conclusion:** the remaining uncertainty is concentrated in the first few millimetres: the nose or leading-edge region, where the mean flow, the shock shape and the receptivity have to be computed together.

**In progress (2026-12-07):** see `reports/Nose region design.md`. Two modules are being built in parallel: (A) a steady Navier–Stokes mean flow of the blunted cone, and (B) a curvilinear, shock-fitted HLNS that starts at the nose.

**Next technical step (original note):** a steady Navier–Stokes mean flow of the nose region, sharp (Rn = 0.05 mm) and Rn = 0.5 mm, with the HLNS domain starting at the nose. HYMOR or a purpose-built shock-fitted solver are the options. This would make both the planar check against the Rn = 0.5 mm DNS and the oblique coefficient meaningful.

#### Receptivity from the nose (2026-12-08)

The nose-region build of `reports/Nose region design.md` is complete and validated. It has two parts:
- a Navier–Stokes mean flow of the blunted cone to 250 mm;
- the curvilinear, shock-fitted HLNS started at the stagnation point.

Driver: `validation/nose_hlns.py`. Logs and JSON files are alongside. All runs are at 300 kHz unless stated.

**Solver checks.**
- **Quasi-steady limit (30 kHz, Rn = 0.5 mm).**
  - At the stagnation point, |p_w|/|p_inc| = 43.4 at s = 0.1 mm. The quasi-steady value at s = 0 is (1 − 2/(γM) − (γ−1)/γ)·p02/p1 = 45.4.
  - On the cone at 20–60 mm it is 1.85–1.93, against the Taylor–Maccoll quasi-steady value of 1.95.
  - Both are identical for N = 60 and 100.
- **Numerical sensitivity at 300 kHz.** N = 100 against 140 changes nothing (within 0.2%). The forcing cut, the start position and ds change results by 2–5% or less. The top-boundary placement in the captured shock changes the planar result by 5–10% and the dominant oblique modes by 5–30%.
- **Integration bugs.** Integration exposed three solver defects: the s-scheme instability, the viscous top characteristic, and the shock-edge placement. All three are fixed and tested; see the design note.

**Planar wave against the Rn = 0.5 mm DNS (Fig. 3b).** Fig. 3b was digitised over the whole cone; the calibration reproduces the verified records within 1–2%.

| x (mm) | 5 | 10 | 20 | 40 | 60 | 80 | 100 | 120 | 140 | 160 | 180 | 200 | 220 | 240 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HLNS / DNS | 0.54 | 0.54 | 0.59 | 0.46 | 0.46 | 0.48 | 0.47 | 0.46 | 0.45 | 0.44 | 0.43 | 0.42 | 0.42 | 0.38 |

- The sharp-tip HLNS was 3.6–3.9× high. The nose physics lowers the planar receptivity by about 10×.
- The ratio is nearly uniform, from the directly forced acoustic region near the nose to the instability region. That points to an amplitude normalisation rather than a receptivity difference.
  - Under the Fourier convention on both sides, which is recorded here as the likelier one, the HLNS is 2.1–2.6× low. That is outside the 1.5× budget.
  - If Fig. 3b plots peak amplitude, the HLNS is 0.76–0.94 of the DNS.
  - The stagnation-point spike in Fig. 3b reads at least 3.5e-4 p∞, about 49 A_p, which is consistent with the Fourier convention and the quasi-steady 45. It is partly hidden by the frame, so it does not settle the question.
- **Verdict:** the planar check is a narrow fail (Fourier convention) or a pass (peak convention). The growth from 40 to 240 mm agrees to about 0.2 in N.

**Oblique wave, ψ = 70°, Rn = 0.5 mm.** The run uses 36 azimuthal modes, each started where its forcing J_n(K sinψ r) reaches 1e-5. The forcing is cut at 140–150 mm.
- The azimuthal RMS is **0.29 of planar** at 200–240 mm. The unconverged sharp-tip value was 0.041.
- The mode sum has converged (last mode/peak 2e-4 at 240 mm). Modes 0–10 carry 96% of the variance.
- On the Fig. 4 reference this gives C70 = 0.29 × 0.73 = **0.21**, against the DNS-inferred 0.32 (0.28–0.37), with no fitting. It is a single direction; a spread around 70° raises it, since lower angles respond more strongly.
- On the branch-I reference: C70 = 0.45 and C_planar = 1.56 (sharp tip: 0.65 and 15.8).

**HWT-8 onset with the nose receptivity** (`hwt8_onset_prediction.py --receptivity=nose0.5`, nothing fitted):

| Model | RMS error (stations) | Bias (stations) |
|---|---|---|
| This model (ψ = 70°) | 0.50 | −0.33 |
| e^N at the DNS N | 0.68 | −0.51 |
| Pate correlation | 0.53 | +0.06 |
| Planar receptivity | 2.72 | −2.53 |

- The self-check at the DNS condition gives onset at 0.290 m, against 0.275 m in the DNS.
- The variant with the spectrum scaled as Re^0.2 gives an RMS error of 0.43.
- Remaining assumptions:
  - noise as monochromatic-direction slow waves at 70°;
  - the 300 kHz coefficient applied at all frequencies;
  - p'rms = 4% and A_max taken from the DNS;
  - Rn = 0.5 mm, whereas the experiment used 0.05 mm (see below).

**Rn = 0.05 mm (the experimental nose).** Mean flow `nose_flow_Rn0.05_long.npz` (508 × 160); 300 kHz, 36 azimuthal modes (n ≤ 40), same settings as for 0.5 mm (`nose_hlns_oblique_Rn0.05.log`).

| | Rn = 0.05 mm | Rn = 0.5 mm |
|---|---|---|
| Planar \|p_w\| at 240 mm (per unit incident) | 615 | 175 |
| ψ = 70° azimuthal RMS at 240 mm | 42.5 | 50.8 |
| Ratio, 200 / 220 / 240 mm | 0.073 / 0.071 / 0.069 | 0.294 / 0.291 / 0.290 |
| Mode-sum convergence (last mode / peak at 240 mm) | 1.8e-4 | 2.4e-4 |
| C70, Fig. 4 reference | 0.18 | 0.21 |
| C70 / C_planar, branch-I reference | 0.378 / 5.47 | 0.452 / 1.56 |

- **The planar wave is very sensitive to the nose radius; the oblique wave is not.** The planar response is 3.5× larger on the sharper nose, approaching the sharp-tip value (15.8 on the branch-I reference), as expected because the entropy layer is thinner and the boundary layer starts closer to the stagnation point. The ψ = 70° RMS changes by only 16%.
- At Rn = 0.05 mm the ψ = 70° response is carried by modes n = 2–20, which are all of similar size at 240 mm. The axisymmetric part (n = 0, 1) is small. At 0.5 mm, modes 0–5 dominate.
- Against the DNS-inferred effective coefficient (0.32, 0.28–0.37 on the Fig. 4 reference), the computed C70 = 0.18 is about 0.55 of it, with no fitting. A direction spread around 70° would raise it.

**HWT-8 onset with the Rn = 0.05 mm receptivity** (`hwt8_onset_prediction.py --receptivity=nose0.05`, now the default; `hwt8_onset_prediction_nose0.05.log`, nothing fitted to HWT-8):

| Model | RMS error (stations) | Bias (stations) |
|---|---|---|
| **This model (ψ = 70°, Rn = 0.05 mm)** | **0.30** | **+0.02** |
| This model, spectrum scaled as Re^0.2 | 0.27 | +0.05 |
| This model with Rn = 0.5 mm receptivity | 0.50 | −0.33 |
| e^N at the DNS N | 0.68 | −0.51 |
| Pate correlation | 0.53 | +0.06 |
| Planar receptivity (Rn = 0.05 mm) | 4.55 | −4.28 |

- Self-check at the DNS condition: onset at 0.302 m, against 0.275 m in the DNS (+0.7 stations).
- **Sensitivity at Re = 12.6e6/m:** doubling C moves onset by −0.043 m (−1.1 stations); halving it moves it by +0.047 m. Using the DNS-inferred coefficient instead of the computed one would therefore shift onset early by about one station. So the 0.30-station result does not prove the coefficient to better than a factor of about 2. It does show that the receptivity computed from first principles, with the measured nose, puts onset within the measurement spacing at every one of the six held-out conditions.
- The planar-wave column is now robustly excluded: with the experimental nose, slow waves at normal incidence would trip the cone 3–7 stations early. The data need the obliquely incident noise.
- **Frequency dependence:** runs at 250 and 400 kHz (Rn = 0.05 mm) are in progress. Until they finish, the 300 kHz coefficient is used at all frequencies.

### Later
Oxford HDT angle effects (Ceruzzi et al., AIAA 2024-2187; needs calibrated FLDI), Purdue quiet flow (needs a freestream spectrum), secondary-receptivity closure, flight.

## Data requests (not yet sent)
- **Duan (OSU) / Choudhari (NASA LaRC):** Schuabb Appendix A retained mode table after the wavenumber cutoff (wavevectors, pressure weights and phases), its pressure normalization, and the RMS level corresponding to Fig. 28.
- **Hildebrand / Choudhari:** 20-inch nozzle DNS centreline spectra and plane-wave fit for the Re 10.5 and 14e6/m cases.
- **Chou / Leidy / King (NASA LaRC):** 20-inch PCB pitot spectra at 8.25 and 13.9e6/m, tabulated with noise floor.

## Key risks
- **Unknown angle distribution:** may dominate the answer; Step 2 brackets it.
- **LST instead of PSE:** a systematic N offset, which Step 1 measures.
- **Digitising error:** about ±10–30% in amplitudes.
- **Receptivity solver cost:** a harmonic linearised Navier–Stokes solver for the nose region may be needed. HYMOR (MIT licence) is the fallback.

## Step 1 results (2026-11-30)

- **Mean flow:** pass. Schuabb Table 1 "post-shock" values are the state just behind the oblique shock, **not the cone surface** (oblique-shock relations at beta = 10.27 deg reproduce them). The cone-surface edge state is M = 6.89, T = 58.8 K, p = 1181 Pa. Their amplitudes are normalised by p = 1010 Pa (behind the shock), and we must use the same normalisation when comparing.
- **LST core:** pass against NASA TP-2858 Tables I and II (temporal, displacement-thickness scaling).
- **Cone N-factors**, parallel LST against Schuabb Fig. 4 (DNS ~ PSE):

| f (kHz) | Ours | Fig. 4, Rn = 0.05 mm | Fig. 4, Rn = 0.5 mm | Ours − Rn 0.05 |
|---|---|---|---|---|
| 300 | 7.20 @ 0.415 m | 7.75 @ ~0.35 | 7.65 @ ~0.36 | −0.55 |
| 350 | 5.89 @ 0.300 | 6.45 @ ~0.25 | 6.05 @ ~0.25 | −0.56 |
| 400 | 4.92 @ 0.225 | 5.4 @ ~0.19 | 4.8 @ ~0.18 | −0.48 |
| 450 | 4.18 @ 0.175 | 4.65 @ ~0.15 | 3.75 @ ~0.135 | −0.47 |
| 500 | 3.59 @ 0.140 | 3.95 @ ~0.105 | 2.9 @ ~0.10 | −0.36 |

  Against the pre-set ±0.5 band this is a **narrow miss**: 3 of 5 frequencies pass, and 300 and 350 kHz miss by 0.05–0.06. The offset has a consistent sign, and the peaks sit about 15% further downstream, i.e. the most-amplified frequency at a given x is about 10–15% higher than in the DNS. That pattern points to nonparallel effects (PSE vs parallel LST) and possibly transverse curvature, both absent from this model. Peak locations were read off flat curve maxima and are uncertain by a few centimetres.
- **Consequence:** a 0.5 error in N is a 1.65× error in amplitude, which is beyond the 1.5× budget for Step 2. **Next: linear PSE on the same mean flow.** It is needed for the absolute-amplitude chain anyway. Then rerun this comparison.

## Step 1b: linear PSE (2026-12-07)

`hyptran.pse`: linear PSE in cone-fitted coordinates. The operator is derived symbolically from the cylindrical Navier–Stokes equations and includes mean V, streamwise mean-flow gradients and transverse-curvature terms. It is truncated consistently at O(δ), with δ ~ 1/R ~ ∂/∂x ~ V. It uses the same mean flow as Step 1. Verification (`tests/test_pse.py`):
- With the nonparallel terms off, the operator reproduces local LST to 1e-10.
- On an x-independent mean flow, the march returns the LST eigenvalue to 1e-8.

Two numerical fixes were needed:
- **Far-field inflow condition.** Above a cone boundary layer the inviscid flow has V ≈ −y/x (inflow through the far-field boundary). Continuity then needs an inflow condition, so p′ = 0 is imposed there. Without it, the discrete operator has a spurious boundary mode whose growth rate rises with resolution (0.25, 0.48, 0.69 at N = 100, 150, 200).
- **Branch-I referencing.** Upstream of the LST branch I, PSE wall pressure already grows. N is therefore measured from the LST branch-I point, so that it does not depend on where the march starts. Starting at 0.6 instead of 0.75 x_I changes the result by ≤0.03.

Peak N(p_w) against Schuabb Fig. 4 (`validation/schuabb_pse.py`, `.log`):

| f (kHz) | LST | PSE (full) | Fig. 4 Rn 0.05 | PSE − ref | x_peak LST | x_peak PSE | x_peak Fig. 4 |
|---|---|---|---|---|---|---|---|
| 300 | 7.20 | 7.11 | 7.75 | −0.64 | 0.414 | 0.380 | ~0.35 |
| 350 | 5.89 | 5.83 | 6.45 | −0.62 | 0.296 | 0.264 | ~0.25 |
| 400 | 4.92 | 4.89 | 5.40 | −0.51 | 0.223 | 0.193 | ~0.19 |
| 450 | 4.18 | 4.17 | 4.65 | −0.48 | 0.173 | 0.145 | ~0.15 |
| 500 | 3.59 | 3.62 | 3.95 | −0.33 | 0.136 | 0.114 | ~0.105 |

- **Peak locations: fixed.** PSE moves the peaks 8–20% upstream, to within about 0.01–0.03 m of the DNS. That error was a nonparallel effect.
- **Peak magnitudes: not fixed.** Nonparallel and curvature effects roughly cancel (within ±0.1 of LST), so the N offset of −0.3 to −0.6 remains. **Step 1 still misses its ±0.5 band** at 300–400 kHz. The hypothesis that PSE would close the gap is falsified for this mean flow.
- **Partial models.** The variants with V from planar continuity behave at 300 kHz but diverge at 350 kHz and above (N > 15). Treat them as diagnostic only; they are not physical models.
- **Remaining candidate causes**, in order:
  1. The N definition used for Fig. 4. Is A0 taken at branch I, and is it wall pressure or another quantity? Using our amplitude-minimum definition instead adds +0.3–0.45, which would bring 4 of 5 frequencies inside the band. This must be resolved from the paper text before anything else.
  2. The mean flow. Similarity theory against Navier–Stokes, the induced pressure gradient (χ ≈ 0.1–0.2 near branch I), and the 0.05 mm nose.
- **Next:** read how Schuabb et al. define N in Fig. 4. If that does not explain the offset, solve a Navier–Stokes or boundary-layer mean flow with the viscous–inviscid interaction included.

### Step 1b resolved: the peak-N gap is a reference convention (2026-12-07)

The full text of Schuabb et al. was read for the N definition. Fig. 4 shows "N-factors based on wall-pressure fluctuations as computed via the DNS and the linear PSE" (Sec. 2.3). The text never states the reference amplitude, but the figure shows it:
- The curves sit near N = 0 at x ≈ 0.03–0.07 m, with excursions below zero, so N is referenced **near the leading edge**.
- By our LST branch I, the curves already read about 0.4–1.0.

Our Step 1 and 1b numbers were referenced at branch I, so peak N could not match.

**Convention-free check** (`validation/schuabb_growth_compare.py`, `.log`). This compares the growth ΔN between the two verified `fig4b/growth` points of each Fig. 4(b) curve (Rn = 0.05 mm):

| f (kHz) | ΔN Fig. 4(b) | LST | PSE |
|---|---|---|---|
| 300 | 4.44 ± 0.14 | 4.98 (+0.54) | 4.61 (+0.17) |
| 350 | 3.53 | 3.70 (+0.17) | 3.59 (+0.06) |
| 400 | 2.85 | 2.94 (+0.09) | 2.83 (−0.02) |
| 450 | 2.46 | 2.49 (+0.03) | 2.37 (−0.09) |
| 500 | 2.96 | 3.17 (+0.21) | 2.99 (+0.03) |

- **Result:** PSE matches the DNS growth to within 0.17, mean +0.5%, mostly inside the read-off error. **Step 1 passes on growth and peak location.** The similarity mean flow is adequate for the second mode at 300–500 kHz. No Navier–Stokes mean flow is needed yet.
- **Peak N with a common reference.** When our PSE curve is shifted by the Fig. 4 value at our branch I, peak N agrees to within +0.1–0.2 at 300–350 kHz. At 450–500 kHz the difference is +0.3–0.7, because branch I there falls in the noisy region near the leading edge.

**Consequences for Step 2:**
1. **Schuabb's A0 is at the leading edge, not at branch I.** Fig. 14's A0 (0.033%/0.039%) is Amax/e^N with this leading-edge-referenced N (Sec. 3.3, Marineau et al. 2019 procedure). The equivalent amplitude at our branch I is larger by e^{N_Fig4(x_I)} ≈ 1.5–2.7 (0.4–1.0 in N). The inferred effective coefficient of 0.14–0.18 in this plan must be rechecked on the same reference before it is used as the Step 2 go criterion.
2. **The receptivity calculation must reach downstream of branch I.** The 0.4–1.0 of N accumulated between the leading edge and branch I lies in the receptivity region, where a PSE started from an LST mode is not valid. The Step 2 receptivity solver must therefore cover the nose through branch I. Equivalently, the receptivity coefficient must be defined at a downstream station, with PSE carrying it onward.

### Effective-coefficient recheck (2026-12-07)

The repo held no derivation of the earlier 0.14–0.18 (noise) and 1–2.7 (planar) values, and 0.14–0.18 could not be reproduced from the stored records. This section recomputes both from the paper's definitions (full text read: Sec. 2.3, 3.2, 3.3; Figs. 3, 4, 14). All amplitudes are RMS or Fourier coefficients on both sides of each ratio, normalised by p∞,1.

**Same reference for both.** Both coefficients use the Fig. 4(a) N-factors (Rn = 0.5 mm, wall pressure, N = 0 near the leading edge):
- A0 = Amax/e^N is "estimated from Amax and the N-factor value from the linear PSE (figure 4a)" (Sec. 3.3).
- The planar coefficient pairs the Fig. 3(b) wall modulus with the Fig. 4(a) N at the same x.

The leading-edge reference therefore does not change their ratio. Moving both to branch I multiplies each by e^{0.83} ≈ 2.3 at 300 kHz.

**Planar tone** (300 kHz, records `fig3b/wall_pressure/f300/*`, `fig4a/n_factor/f300/*`). Dividing |p_w|/p∞,1 by e^N gives the amplitude at the Fig. 4 reference:

| x (m) | 0.18 | 0.20 | 0.24 | 0.28 |
|---|---|---|---|---|
| amplitude at N = 0 | 1.39e-5 | 1.53e-5 | 1.36e-5 | 1.39e-5 |

The incident tone is A_p/p∞,1 = 3.2e-3/448.8 = 7.13e-6, so **C_planar ≈ 2.0**. If Fig. 3(b) plots peak rather than Fourier modulus, it is 1.0. The paper shows both Re(p) and |p| of the same complex amplitude, so 2.0 is the likelier convention.

**Tunnel noise.**
- **A0.** A0 = 39%/e^{7.00} = 0.036% of p∞,2. Fig. 14 reads 0.039%. In p∞,1 units that is 8.0–8.8e-4.
- **Incident band.** A0 is the dominant-frequency amplitude extrapolated back, so the matching incident amplitude is the noise in the band the instability selects: Δf_eff = ∫e^{2(N(f)−N_max)}df at x_tr.
  - A linear-PSE sweep (full model, 225–375 kHz) gives N(x_tr) − N(x_I) = 0.5, 2.2, 4.6, 6.3, 6.3, 5.8, 5.2.
  - So **f\* ≈ 325 kHz and Δf_eff = 51 kHz.**
  - Caveat: N is taken from each frequency's own branch I. The Fig. 4 offsets (0.7–0.8 at 300–350 kHz) are nearly flat in f, so this changes Δf_eff little.
- **Noise level in that band.** The Fig. 28 ordinate at 325 kHz is 0.027 (0.022–0.032), so the band holds 0.43% of the variance (0.35–0.51%). With (p′rms)∞,1 = 0.04 p∞,1 (Sec. 3.2), the incident RMS is 2.6e-3 p∞,1 (2.4–2.9e-3).
- **Result: C_eff = 0.32 (0.28–0.37). The ratio to planar is 0.16 (0.14–0.19), or 0.32 if Fig. 3(b) plots peaks.**
- **Band choice.** The 300–500 kHz band used before gives 0.24. The band matters less than expected, because the spectrum falls steeply above 300 kHz.

Source: `validation/hwt8_effective_coefficient.py` and `.log`. The PSE sweep is cached in `hwt8_effective_coefficient.json`. A hand estimate made before the sweep gave 0.28 (0.22–0.37).

**Conclusion.** The forcing-model gap survives the recheck, but at about 5–7× (3–3.5× under the peak convention) rather than 10×. Step 2 is still a meaningful go/no-go: a plausible spread of incidence angles has to reduce the planar response by this factor. The go criterion is restated above in reference-free form, as linear wall amplitudes at downstream stations. That way it no longer depends on the Fig. 4 reference or on the coefficient convention.

## Step 2 design (2026-12-07)

The receptivity solver has to carry a freestream wave through the shock, into the boundary layer near the tip, and past branch I, where PSE can take over. It is built in blocks, each verified before the next.

1. **Shock transmission** (`hyptran.shock_transmission`, in progress). This is the linearised Rankine–Hugoniot interaction of a plane acoustic wave with a plane oblique shock: the McKenzie–Westphal problem, solved numerically.
   - **Outputs:** the transmitted acoustic, entropy and vorticity amplitudes, their wavevectors, and the shock displacement, as functions of incidence angle ψ. All are frequency independent.
   - **Checks:** exact jump residuals are O(ε²); the weak-shock limit transmits the wave unchanged; the post-shock state matches Table 1.
   - **Use:** it gives the post-shock forcing and its trace phase speed along the cone surface. Mode S receptivity is strongest when that trace speed matches the mode's own phase speed near the tip, so this alone can show whether oblique incidence plausibly removes a factor of 5–7.
   - **Comparison data:** the DNS broadband amplification, (p′rms)∞,2/(p′rms)∞,1 ≈ 2 (Sec. 3.2).
   - **Results** (`validation/hwt8_shock_transmission.py`, `.log`; tests pass). Here ψ is the wavevector angle to the cone axis, and ψ > 0 tilts it away from the body.
     - **ψ = 50–80°** (around the tunnel noise's preferred orientation; the plan notes the wavefront normal at about 70°): the transmitted pressure is amplified 1.9–2.0×. That is consistent with the DNS value of about 2. The paper does not fix the sign of the angle, and waves at ψ ≈ −70° transmit only 0.02×.
     - **ψ = 0 (the planar DNS forcing) sits at a critical angle.** Between −2° and +1° the transmitted acoustic wave is evanescent. It is amplified ×6–9 at the shock and decays over 1–7 mm. It turns propagating at ψ ≈ 2°, where the amplification is ×5.
     - **Phase matching.** At ψ = 0 the transmitted wave travels along the surface at 0.854 U_e, matching mode S near the tip (1 − 1/M_e = 0.855). The planar forcing is therefore both amplified and phase-matched. At 50–80° the trace speed is 0.73–0.18 U_e, far from mode S.
     - **Reading.** This qualitatively supports the Step 2 hypothesis: obliquely incident noise should excite mode S much less efficiently than the planar wave. Quantifying it needs block 2.
     - **Caveats.** The shock is treated as plane, not conical. The evanescent field matters only where the shock-layer height is comparable to its 1–7 mm decay length, which is near the tip (the shock is about 1.1 mm above the wall at x = 20 mm, assuming the 10.25° shock and 7° cone).
2. **Harmonic linearised Navier–Stokes (HLNS)** on the shock layer, from x ≈ 5 mm to x ≈ 0.16 m (past the 300 kHz branch I).
   - **Operator:** the existing symbolic operator, without the PSE truncation (keeps ∂²/∂x² and ∂²/∂x∂y). A fixed streamwise phase exp(iα_ref x) is factored out, so the grid only has to resolve beat lengths of 15–40 mm rather than the 3 mm wavelength.
   - **Grid:** η = y/L(x) lines, Chebyshev in y and high-order finite differences in x. Azimuthal wavenumber n is a parameter, so oblique incidence is handled as a sum over n.
   - **Top boundary:** shock-fitted, with the linearised jump conditions from block 1 and an unknown shock displacement.
   - **Mean flow:** the similarity boundary layer matched to the Taylor–Maccoll inviscid field. This needs a mean pressure that varies across the shock layer: p rises from 1010 Pa behind the shock to 1181 Pa at the wall.
   - **Built (2026-12-07):** `hyptran.hlns`, test `tests/test_hlns.py`. It differs from the design above as follows:
     - **Operator:** the PSE's O(δ) truncation of mean-flow terms is kept. All streamwise derivatives of the disturbance are kept.
     - **Grid:** conical (y = x·Y, Chebyshev in Y from the wall to the shock), with a non-uniform x grid.
     - **x differences:** first x-derivatives are second-order upwind. Central first differences carried outflow reflections upstream through an odd-even mode: the solution at x = 20 mm changed 3× when the domain was extended from 200 to 300 mm.
     - **Top boundary:** a characteristic condition rather than full shock fitting. The four incoming characteristics take the transmitted disturbance; the outgoing one obeys the interior equations, so waves reaching the shock from below leave without reflection.
     - **Mean flow:** the existing constant-pressure similarity flow, not Taylor–Maccoll.
   - **Verification:** unforced (LST mode at the inflow), the HLNS N-factor matches the PSE to 0.01 at 300 kHz, 150–200 mm. The forced planar result changes by less than 2% with N_y = 100 → 140, dx 1 → 0.25–0.5 mm, inflow 5 → 10 mm, and domain end 200 → 300 mm.
3. **Hand-off to PSE** downstream of branch I. Not needed: the HLNS runs to 0.3 m directly. Check against the planar target: |p_w|/p∞,1 = 3.26e-3 at x = 0.24 m, for a 3.2e-3 Pa tone at 300 kHz.
4. **Angle distributions** weighted by the Fig. 28 spectrum: the go/no-go itself.

### Step 2 results (2026-12-07)

> **Correction (2026-12-07, later the same day).** The oblique-wave coefficients below are **not converged**. **Update (2026-12-08):** the start-up problem is removed by computing receptivity from the stagnation point of the blunt nose; see "Receptivity from the nose (2026-12-08)".
> - **What the sensitivity test shows** (`validation/hwt8_hlns_tip_sensitivity.py`): the ψ = 70° response comes from the start-up of the shock forcing at the tip of the HLNS domain (x0 = 5 mm, 5 mm ramp). For the dominant mode at 240 mm:
>   - a 30 mm ramp lowers it 15×;
>   - starting at 15 mm with a 20 mm ramp lowers it about 170×, which makes it about 6000× below planar.
> - **The planar result is robust:** its receptivity is spread over the first 30–50 mm, because the wave is phase-matched.
> - **What still stands:** away from the tip, receptivity to oblique noise is negligible (≲1e-3 of planar). So the reduction mechanism is stronger than the go criterion needs.
> - **What no longer stands:** the absolute oblique coefficient. It is set by receptivity in the first few millimetres, where the sharp-cone similarity flow does not apply. The boundary layer fills over half the shock layer at 5 mm, and viscous–inviscid interaction is strong. The agreement 0.31 vs 0.32 is therefore a coincidence of the chosen start-up.
> - **Verdict:** go on the mechanism. Predicting the absolute oblique coefficient needs a leading-edge (nose-region) mean flow and receptivity computation.


All at 300 kHz on the HWT-8 sharp cone. Amplitudes are |p_w|/|p_inc| with the same Fourier convention on both sides. Scripts: `validation/hwt8_hlns_receptivity.py` (axisymmetric sweep, checks) and `validation/hwt8_hlns_oblique_modes.py` (3-D, azimuthal modes). Logs and JSON are alongside.

**Planar wave (ψ = 0) against the Sec. 2.3 DNS (Rn = 0.5 mm): fails the 1.5× budget.** The HLNS is 3.6–3.9× high at every station; the growth from 180 to 240 mm agrees to within 0.2 in N.

| x (mm) | HLNS | DNS Fig. 3b / A_p | ratio |
|---|---|---|---|
| 180 | 65.0 | 18.1 | 3.59 |
| 200 | 177 | 49.1 | 3.61 |
| 220 | 564 | 154 | 3.67 |
| 240 | 1774 | 457 | 3.88 |

- **Where the receptivity happens:** switching the forcing off beyond 50 mm changes the downstream amplitude by 3%, so the planar receptivity happens near the tip.
- **Candidate causes**, in order of suspicion:
  1. **Nose radius.** The DNS has Rn = 0.5 mm and we model a sharp tip. The paper says receptivity decreases with nose Reynolds number, but gives no size for the effect.
  2. **Critical incidence.** The planar wave sits at the critical angle of the shock (block 1), where the response is very sensitive to the post-shock state. Our mean flow has constant pressure rather than the Taylor–Maccoll field.
  3. **Shock boundary.** The top boundary is characteristic rather than shock-fitted.

**Oblique waves (3-D).** Each plane wave is transmitted at every azimuth (`transmit3d`) and decomposed into azimuthal modes n = 0–40 on the shock. Each mode is solved by the HLNS, and the azimuthal RMS is compared with planar. Values are at 240 mm; 200 and 220 mm agree to 3%.

| ψ | R = RMS / planar | meridional n = 0 only | peak modes |
|---|---|---|---|
| 30° | 0.49 | 0.11 | n ≈ 2 |
| 50° | 0.26 | 0.013 | n ≈ 3–5 |
| 70° | 0.041 | 0.0014 | n ≈ 6–10 |

- **Treating only the meridional plane underestimates oblique receptivity by 4–30×.** Most of the response comes from the cone's flanks, where the wave arrives nearly axially in the meridional plane. Even there, its trace speed along the surface is set by the noise's convection speed (about 0.64 U_e), not by mode S.
- **Oblique incidence reduces the response strongly:** 25× at the observed orientation, ψ ≈ 70°.

**Go/no-go: go.**
- **Absolute comparison.** The HLNS planar coefficient on the Fig. 4 reference is 7.5 (HLNS amplitude / exp(N_4a): 7.0, 7.7, 7.8, 7.4 at 180–240 mm). So ψ = 70° gives C_eff = 0.041 × 7.5 = **0.31**, against the DNS-inferred 0.32 (0.28–0.37). This is the go criterion as stated: the linear amplitude downstream.
- **Relative comparison.** If instead the 3.6× planar offset is common to all angles (for example, a nose-radius effect), the DNS ratio C_eff/C_planar = 0.16 (0.14–0.19) needs an RMS-weighted angle content near ψ ≈ 55–60°. That is a spread around the 70° preferred orientation; a monochromatic 70° wave alone would be 4× too weak.
- **Either way, a plausible angle distribution reaches the target,** so the no-go condition ("no plausible angle distribution gets there") is not met.
- **The mechanism is confirmed quantitatively:** oblique incidence removes far more than the needed factor of 5–7. What remains open is the absolute planar calibration, which is the 3.6× offset above.

**Caveats.**
- One frequency: 300 kHz, against 325 kHz for the growth-selected noise band.
- Monochromatic angles; the joint spectrum is unavailable.
- Sharp tip; constant-pressure mean flow.
- The Fourier-versus-peak convention of Fig. 3b. If Fig. 3b plots peaks, the planar miss is 7× and the targets halve.

**Known gap.** The planar target comes from the Rn = 0.5 mm DNS, and the model is a sharp cone. Fig. 4(b) shows the 300 kHz N curves overlapping for x > 0.1 m. The receptivity amplitude near the tip may still differ, and this would be the first suspect if block 3 misses.
