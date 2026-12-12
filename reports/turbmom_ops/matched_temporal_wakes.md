# Forced and unforced temporal plane wakes

Diagnostic reserved from main `c255513`. This is a comparison of solutions already described in Moser, Rogers & Ewing (1998), TAM Report 829, and the repository's R79 and D46. The growth rates and qualitative collapse were already seen. This analysis is neither a held-out test nor a new closure.

## Comparison fixed before reducing the curves

- Compare the unforced and weakly forced cases in the same study. Use the half-deficit width and centreline deficit for the mean and stress profiles. Inspect figure 4 for separate curves and the text for the momentum integral, fluid viscosity, forcing procedure, and similarity interval. Distinguish a supported collapse at plot resolution from equality of local shear or dimensional inputs.
- Quantify the half-width growth and peak stress ratios, and the normalized energy and stress anisotropy from the committed figure 5 profiles. Take the same locations in the two cases and propagate the documented digitization envelope in each stress component. Evaluate both square-root energy scaling and directly comparable spanwise/streamwise energy markers to see whether these are plausible discriminators. They remain diagnostics on the known pair.
- Derive the stress identity from temporal momentum conservation. Separate any match guaranteed by that identity from independent evidence. If a quantity looks informative, name what independent measurement would be needed for a third-case prediction. Leave any unmeasured gradient or candidate mechanism unresolved.

## What was matched

In Moser, Rogers & Ewing, *Self-similarity of time-evolving plane wakes*, JFM 367 (1998), 255–289, TAM 829 pp. 3–4 and 11–13, the wakes start from turbulent boundary layers with momentum-thickness Reynolds number 670. Their conserved integrated velocity deficit $m=\int w\,dy$, divided by kinematic viscosity, gives $Re_m=2000$ in all three runs. The weak case multiplies the initial streamwise and cross-stream Fourier velocities of two-dimensional modes by five. There is no continuing forcing. The paper averages similarity profiles over separate windows, 42.8–91.5 (unforced) and 64.5–120.9 (weak). The stronger case is approximately similar only from 39.9–58.3.

Figure 4 of TAM 829 shows the solid and dashed mean-deficit curves nearly on top of each other after scaling on peak deficit $U_0$ and full half-deficit width $b$. The traces overlap and are obscured in places. Separate local gradients cannot be recovered reliably from the scan. No simultaneous raw fields or statistically matched snapshots were obtained. The match is on integrated-deficit Reynolds number and normalized profile shape at the resolution of the figure. The turbulent Reynolds numbers differ (centreline estimates 460 versus 1500, §4), as do the flow histories. The cases do not prove failure of every closure that can distinguish fine changes in the mean profile.

## What differed

| Quantity | Unforced | Weakly forced |
|---|---:|---:|
| Half-width spreading rate $S=\beta/2$ | 0.060 | 0.105 |
| Peak Reynolds shear magnitude divided by $U_0^2$, Fig. 5d | 0.029 | 0.054 |
| $k/U_0^2$ at $y/b=0.45$, Fig. 5a–c | 0.080 | 0.176 |
| $v'^2/(2k)$ at $y/b=0.45$, same source | 0.249 | 0.426 |
| Cross-stream integrated coherent energy fraction at $\tau=70$, Fig. 8 | 0.163 | 0.539 |
| Same at $\tau=90$ | 0.190 | 0.575 |

The weak wake grows 1.75× as fast. The peak stress ratio is 1.86, or 1.68–2.07 under the figure-reading envelope alone. At the two common times the coherent-energy gap is 0.38, around 0.34–0.43 with ±0.02 per read. These reading envelopes exclude finite-domain, sampling and grid uncertainty. At $y/b=0.45$, the measured `sqrt(k)` ratio is 1.48 (1.42–1.54 from Fig. 5 reading uncertainty). With the same normalized mixing length and local shear it would understate the measured near-peak stress separation. That comparison is conditional on matching the local shear. The data do not isolate a unique change in mixing length or stress–energy alignment.

## Momentum balance and the candidate observable

Use positive deficit $w=U_0(t)f(\eta)$, $\eta=y/b$, and physical Reynolds shear $R=-\langle u'v'\rangle$ for the velocity $U_\infty-w$. If $U_0b$ is constant and the mean deficit is self-similar, the plane-averaged momentum equation gives

$$
\frac{R}{U_0^2}=\beta\,\eta f(\eta)+\frac{\nu}{U_0 b} f'(\eta),\qquad \beta=\frac{db/dt}{U_0}.
$$

The integration constant vanishes by symmetry at the centreline. Thus the normalization by $U_0^2\beta$ is largely prescribed by the mean balance when both shapes are close and the viscous term is small. The observed peaks after that normalization (0.242 and 0.257) are a consistency check, with overlapping reading envelopes, not a predictor of $\beta$.

Spanwise coherence is measurable from the fluctuating velocity spectrum without using the growth rate as an input. Orthogonal Fourier masks give $R=R_c+R_{other}$ under plane averaging, so its stress contribution enters the exact momentum balance additively. Fig. 8, however, measures coherent **energy**, not the coherent Reynolds co-spectrum. Its fraction grows from about 0.14 to 0.19 within the unforced window even though that window is summarized with a single $\beta$. The approximately similar strongly forced wake already has a coherent fraction near 0.64–0.66, close to the late weak wake near 0.59, yet its reported spreading rate is much larger ($S\approx0.29$). The strong wake also has a visibly different mean profile. These observations flag a risk in treating one integrated energy fraction as a universal predictor. They do not identify a causal coefficient.

The missing check is contemporaneous raw velocity fields or published cross-spectra from a further wake. Match mean defect, derivative and $Re_m$ within the source uncertainty. Track the spectral energy split as an independent input, and the coherent Reynolds co-spectrum and width growth as outcomes. The co-spectrum enters the balance directly, so using it to infer growth and calling that a prediction would be circular. No third-case prediction is frozen from this pair.

## Reproduction

Run `validation/turbmom_matched_temporal_wakes.py`; it uses the published rates from the source text, the existing Fig. 5 digitization and the new Fig. 8 spot readings. The source and reading conventions are in [the data README](../../data/plane_wake_moser1998/README.md).


## Judge audit qualifiers (added at import, 2026-12-12)

Judge AUDIT report 1 on the imported notes ([report](judge/phase_import_notes_audit.md)): UPHELD WITH LIMITS. The
headline numbers reproduce from an independent implementation. Common scope: this is a statement about maps from
instantaneous reduced statistics to stress or its time derivatives, over all admissible initial states. It says nothing
about whether the states a statistically stationary flow visits are restricted enough to make such a map exact, nothing
about late-time or finite-amplitude turbulence, and it does not show that a rule taking geometry, fluid properties and
forcing as inputs fails on the benchmark flows. No priority is claimed.
- Moser, Rogers & Ewing conclude (TAM 829 p. 18) that the unforced wake "is not exactly self-similar after all", because
  its coherent fraction keeps rising. That weakens β = 0.12 as a similarity constant.
- The reservation (981ebbb) asked for spanwise/streamwise energy markers. The note reports v'²/(2k) and the Fig. 8
  coherent fraction instead; this change was not declared at the time.
- The pre-squash commits (9029332..a49f046) are not in this repository, so the order "reservation, then Fig. 8 reading"
  cannot be checked from the repository. This note is a diagnostic only and freezes no prediction.
- What survives: two DNS temporal wakes share Re_m and have similar mean shapes at plot resolution, yet their β differs
  by 1.75×. A rule whose only inputs are m, ν and the far-field mean profile cannot match both.
