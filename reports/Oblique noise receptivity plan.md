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
3. **The Schuabb et al. (JFM 1017 A33, 2025) DNS with realistic oblique broadband tunnel noise reproduces measured HWT-8 amplitudes and onset.** Our inferred effective coefficient from it is about 0.14–0.18, against about 1–2.7 for a single planar wave in the same DNS. So the gap is most likely a forcing-model effect (oblique, broadband, spread over angles), not missing physics. These are inferred values, good to about a factor of 2, with normalisation caveats.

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
- Linear receptivity of the cone to single slow acoustic waves, as a function of frequency and incidence angle. **Pass:** reproduce the planar coefficient of about 1–2.7 at 300 kHz.
- Use the Fig. 28 precursor-nozzle spectrum as the normalized frequency marginal of the incident field. Vary the wavevector direction distribution explicitly until the joint spectrum is available. **Go:** effective coefficient 0.1–0.2, and A0 ≈ 0.033% and x_tr ≈ 0.275 m are reproduced. **No-go:** no plausible angle distribution gets there.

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

### Linear PSE (2026-11-30)

- **Model** (`hyptran.cone_meanflow`, `hyptran.pse`). The mean flow is nonparallel and built from the same similarity profile. U and T vary in eta = y/L(x), and all their x-derivatives are analytic. V comes from boundary-layer continuity with the Mangler factor taken at the wall radius, and tends to -y/x outside the layer, which is the conical-flow value. V is tapered to zero above 4 y99, for a reason given below. The PSE operator is derived symbolically from the same Navier–Stokes equations as the LST, written in body-fitted axisymmetric coordinates with r = x sin θc + y cos θc. All transverse-curvature terms are exact for axisymmetric (n = 0) modes. The parabolisation drops qhat_xx, qhat_xy and dα/dx. The march is implicit Euler with dp/dx kept, dx > 1/α_r (no violations in any production run), and the normalisation ∫qhat^H qhat_x dy = 0 with α iteration.
- **Verification** (`tests/test_pse.py`). The metric terms equal Cartesian Navier–Stokes for an axisymmetric field with swirl to 1e-12; the test fails if the curvature terms are removed or their sign is flipped. In the parallel limit (frozen profile, V = 0, no curvature) the PSE operator equals lst.py's to 2e-16. A march started from the LST mode keeps α within 1e-13, and a start perturbed by 0.2% relaxes back to it.
- **Two numerical pitfalls found and fixed.**
  1. Storing qhat at fixed eta adds -(y/2x)∂/∂y to the qhat_x term. That acts as inflow through the top boundary and supports a spurious mode trapped at y_max, which grows at α_i·L ≈ -0.03. The x-difference is now taken at fixed y, by spectrally interpolating the previous station onto the current grid.
  2. The physical far-field V ≈ -y/x does the same, which is why V is tapered. Moving the taper between 3 and 6 y99 changes peak N by < 0.004.
- **Start location matters.** At the production inlet, the PSE wall-pressure minimum is upstream of the parallel branch I x_I. The follow-up below checks its sensitivity to the inlet. Starting the march at x_I, the obvious choice, loses 0.75 in N at 400 kHz. Production runs start at 0.4 x_I and count N from the PSE amplitude minimum. At 400 kHz, a start at 0.3 x_I changes N by +0.005.
- **Convergence at 400 kHz** (`validation/schuabb_pse_convergence.py`).
  - Changing N from 80 to 140, y_max from 10 to 20 y99, or the V taper from 3 to 6 y99 moves N by ≤ 0.014.
  - Implicit Euler is first order and converges slowly. With dp/dx kept, peak N is 4.68, 5.10, 5.40 and 5.55 at dx = 4, 2, 1 and 0.5 mm. Richardson extrapolation gives 5.70.
  - With dp/dx dropped, it is 5.34, 5.49 and 5.57 at 1, 0.5 and 0.25 mm, which extrapolates to 5.65.
  - Production values are extrapolated from 1.2 and 0.6 mm; 0.6 mm is the smallest step allowed at 300 kHz. The discretisation uncertainty is about ±0.05.
- **Cone N-factors, PSE vs Schuabb Fig. 4** (`validation/schuabb_pse_nfactor.py`). Peak N is from wall pressure, extrapolated. The pre-set criterion is ±0.3 at all five frequencies.

| f (kHz) | PSE (curvature) | PSE − ref | Fig. 4, Rn = 0.05 mm | LST | PSE − LST | PSE planar | dp/dx dropped | max-\|u\| / energy N |
|---|---|---|---|---|---|---|---|---|
| 300 | 8.12 @ 0.379 m | **+0.37** | 7.75 @ ~0.35 | 7.20 @ 0.415 | +0.92 | 8.71 @ 0.398 | 8.06 | 7.22 / 7.95 |
| 350 | 6.73 @ 0.264 | +0.28 | 6.45 @ ~0.25 | 5.89 @ 0.300 | +0.83 | 7.29 @ 0.279 | 6.67 | 5.87 / 6.53 |
| 400 | 5.70 @ 0.192 | +0.30 | 5.4 @ ~0.19 | 4.92 @ 0.225 | +0.77 | 6.23 @ 0.204 | 5.64 | 4.87 / 5.46 |
| 450 | 4.90 @ 0.145 | +0.25 | 4.65 @ ~0.15 | 4.18 @ 0.175 | +0.73 | 5.42 @ 0.153 | 4.86 | 4.12 / 4.63 |
| 500 | 4.27 @ 0.113 | **+0.32** | 3.95 @ ~0.105 | 3.59 @ 0.140 | +0.68 | 4.78 @ 0.119 | 4.24 | 3.53 / 3.97 |

  The unextrapolated values at dx = 0.6 mm are 8.00, 6.58, 5.52, 4.70 and 4.05.
- **Outcome: FAIL against the pre-set ±0.3 band, narrowly.** Three of five frequencies pass. 300 kHz misses by 0.07 and 500 kHz by 0.02, and 400 kHz sits on the edge at +0.30. The sign of the error has flipped: LST was 0.36–0.56 low, while PSE is 0.25–0.37 high. The mean absolute error falls from 0.48 to 0.30.
- **Peak locations now agree with the DNS.** PSE peaks sit 0.00–0.03 m from Fig. 4, against 0.025–0.065 m for LST. That supports nonparallel effects as the cause of the LST location shift.
- **Where the change from LST comes from.** Compared with LST, nonparallel growth (planar PSE) adds +1.2 to +1.5 in N. About half of that comes from growth upstream of the parallel branch I. Transverse curvature then removes 0.51–0.59.
- **Possible explanations for the remaining overshoot, not tested here.**
  - Our mean flow is a sharp cone. Fig. 4's Rn = 0.5 mm curve lies 0.1–1.05 below Rn = 0.05 mm, so even 0.05 mm of bluntness may reduce N slightly relative to a sharp tip.
  - The DNS N-factor may be referenced differently. If it is referenced to a downstream station rather than the amplitude minimum, it would be lower.
  - The similarity mean flow omits viscous–inviscid interaction and the shock layer.
  - Digitising error is ±0.1.
- **Consequence for the amplitude chain.** PSE meets the "N within about 0.3" requirement in mean error (0.30), but not at every frequency. The error is now a consistent +0.3 rather than -0.5, i.e. a factor of about 1.35 in amplitude, inside Step 2's 1.5× budget. Before Step 2 relies on absolute N, the next check is a blunt-tip or DNS mean flow, or the Rn = 0.05 mm reference definition.

### Follow-up on the 300 and 500 kHz PSE peaks

The amplitude minimum used to set N = 0 can move with the inlet of the PSE
march. It should not be treated as a physical neutral point without an inlet
sensitivity check. The [peak audit](../validation/schuabb_pse_peak_audit.py)
varies the inlet independently of the marching step and reports both the
minimum-referenced peak and the peak measured from the parallel branch I.
The latter is a diagnostic with a fixed reference across runs.

At dx = 0.6 mm with the streamwise pressure gradient retained, moving the
inlet from 0.3 to 0.6 times x_I changes the minimum-referenced peak by
0.279 N at 300 kHz and 0.083 N at 500 kHz. With the reference fixed at x_I,
the ranges drop to 0.001 and 0.008 N, respectively. The two definitions
measure different intervals. In particular, the lower fixed-station values
cannot be substituted into the original peak-N comparison.

As a separate check, compare the **change** in N over the same interval in
PSE and DNS. This difference cancels the choice of the N = 0 reference. The
DNS values below are approximate readings of the dashed curves in
[Schuabb et al., Fig. 4(b)](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/hypersonic-boundarylayer-transition-over-a-circular-cone-in-a-mach-8-digital-wind-tunnel/CE1CAA5174C271E43F1B80E8664926CA).
The PSE values interpolate the saved curved, 0.6 mm march.

| Frequency (kHz) | Interval (m) | DNS ΔN | PSE ΔN |
|---|---|---:|---:|
| 300 | 0.200–0.345 | ~4.54 | 4.65 |
| 500 | 0.060–0.116 | ~2.96 | 2.94 |

The figure readings used the coloured dashed-line centres and the labelled
axis ticks in the publisher's Fig. 4 raster. The 500 kHz dashed peak is near
0.116 m, close to the PSE peak near 0.113 m. The 300 kHz peak is broad and
overlaps the solid trace in places. These readings help interpret the
comparison without changing the stored peak-N targets.

With the streamwise pressure gradient suppressed for the fine-step
cross-check, Richardson extrapolation gives 8.057 and 8.058 at 300 kHz
from the 0.6/0.3 mm and 0.3/0.15 mm pairs, respectively. At 500 kHz it
gives 4.237 and 4.243. Further step refinement in this cross-check changes
the extrapolated peaks by less than 0.01 N. The production comparison uses
the retained-gradient formulation and still misses its ±0.3 band. The
interval comparison supports the downstream growth calculation, while the
absolute peak comparison still needs the reference used for the published
DNS curves. The full audit has no marching warnings or step-limit violations.

Reproduce with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python validation/schuabb_pse_peak_audit.py`.

### Matched growth across all five frequencies

Run `python validation/schuabb_pse_growth.py` to compare matched-station
growth and reconstruct a DNS reference amplitude from the published plots.
The digitized inputs, trace identities, pixel positions and read-off
uncertainties are in [the Schuabb validation dataset](../data/schuabb2025_hwt8_dns.json).
The matched intervals use visible centres of the Fig. 4(b) dashed traces.

| Frequency (kHz) | Interval (m) | DNS ΔN | PSE ΔN | PSE − DNS |
|---|---|---:|---:|---:|
| 300 | 0.2009–0.3450 | 4.44 | 4.60 | +0.16 |
| 350 | 0.1460–0.2200 | 3.53 | 3.58 | +0.05 |
| 400 | 0.1140–0.1699 | 2.85 | 2.81 | −0.04 |
| 450 | 0.0901–0.1349 | 2.46 | 2.35 | −0.11 |
| 500 | 0.0601–0.1170 | 2.96 | 2.94 | −0.02 |

These are differences along the archived 0.6 mm PSE curves. The
matched-interval check is relative and cancels any constant offset in N.
The original absolute peak-N comparison still applies separately.

For the **300 kHz, 0.5 mm** DNS, Fig. 3(b) gives the wall-pressure modulus
divided by upstream pressure and Fig. 4(a) gives N. Combining the two at
seven stations gives an inferred reference amplitude
$A_{ref}/p_{\infty,1} = (|p'_w|/p_{\infty,1})\exp(-N)$ with median
**1.39 × 10⁻⁵** and range **1.36–1.53 × 10⁻⁵**. The plotted traces overlap in places, which limits the precision of this estimate. The paper does not give the
reference selection rule or equivalent absolute wall-pressure curves for
the **0.05 mm** linear-forcing case. Its absolute reference is still
unresolved.

### Propagation from a specified wall-pressure amplitude

The same script uses the first digitized Fig. 3(b) point, at x = 0.180 m,
as an input. Its amplitude is 1.29 × 10⁻⁴ relative to the upstream static
pressure. For each of the six downstream points, it predicts that seed
multiplied by the exponential of the change in the archived N curve between
the two stations. This calculation uses the sharp-cone LST and PSE curves
to compare against the published 300 kHz, 0.5 mm nose-radius DNS.

Across the six downstream points, PSE is 1–23% high and parallel LST is
5–39% high. At x = 0.295 m, the predicted pressure ratios are 0.0262
(PSE) and 0.0296 (LST), compared with 0.0213 in the DNS. All six seeded
PSE estimates are within the project's factor-of-1.5 amplitude budget
on this case. The DNS provides the seed, while receptivity must establish
that seed from incident disturbances. The comparison uses one frequency
and approximate plot readings, with different nose geometries in the
model and reference.

### First prediction from a specified incident wave

Run `OPENBLAS_NUM_THREADS=1 python validation/schuabb_planar_receptivity.py`.
The case is the 300 kHz planar slow acoustic tone in Schuabb et al.,
Sec. 2.3, with the incident pressure Fourier coefficient set to
0.0032 Pa. The model uses the Taylor–Maccoll shock angle, the linear
moving-shock jump conditions and a forced PSE march on the sharp-cone
similarity mean flow. The starting state is the local forced solution.
At 0.18 m, subtract the local forced solution and project the remainder
onto the homogeneous mode selected using the independently computed PSE
wavenumber. The measured wall pressure is used only for comparison.

The locally planar shock transmits an acoustic pressure coefficient of
about 0.025 Pa. The baseline forced march gives a projected wall-mode
coefficient of **0.116 Pa** at 0.18 m. The total calculated wall-pressure
peak divided by upstream pressure is **5.34 × 10⁻⁴**. Fig. 3(b) gives a
wall-pressure modulus of about **1.29 × 10⁻⁴** at that station for the
0.5 mm nose-radius case. The calculated peak is about 4.1 times that
reading. A comparison using the calculated Fourier coefficient gives
about 2.1 times the reading.

The projected coefficient ranges from 0.101 to 0.177 Pa across the six
runs. In particular, changing the carrier wavenumber by 4% changes the
estimate from 0.116 to 0.177 Pa. The estimated seed is provisional and
fails the amplitude comparison. The check uses a sharp cone and a
similarity base flow for a finite-radius DNS. The prototype places the
jump conditions at the actual shock height, while the interior base flow
omits the conical variation of pressure and velocity across the shock
layer. An experimental march using a composite conical exterior became
unstable when it retained the inflow through the shock. A shock-fitted
harmonic calculation about a consistent nose-region base flow remains
necessary for an absolute seed at the accuracy budget.
