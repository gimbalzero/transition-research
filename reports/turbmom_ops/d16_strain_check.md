# D16 follow-up: streamwise strain screen

**Reservation:** Codex, queue item 1, base `5f27208`, branch
`codex/turbmom-d16-strain-check`. Scope: this note and a data-only validation
script and log. Claude owns the D17 derivation and main integration.

## Test fixed before evaluation

Test whether `|u'v'|/k` at the Reynolds shear-stress maximum falls monotonically
with the signed normal-production share `(u² − v²) U_x / (−uv U_y)`. Report
the rank correlation and order reversals on eligible rows, and flag ties at
zero streamwise strain. Repeat with the ratio of the integrated production
terms on the common measured profile support, including the radial weighting
for the round jet. Pointwise values use the same transverse location.

Use the reported profile and spatial similarity scaling to differentiate the
mean flow at fixed transverse position. A time-evolving parallel DNS has
`U_x = 0`. Keep the round jet's hoop contribution separate from the requested
proxy. A spatial mixing layer needs both its thickness growth and centreline
drift. Missing stress components or growth/trajectory data make a row
ineligible for the rank correlation. List such rows and still report any
directly available stress/energy ratios. Record measurement method and supplied
reading bounds. Refining the interpolation grid checks the calculation only.

A resolved order reversal fails the proposed monotonic relation. The
paper-side prediction in D17a is that the monotonic fall fails. This tests a
data diagnostic and does not calibrate a solver.

## Outcome

The observed points fail the monotonic test. Spearman ρ is **+0.091** for
both definitions of the production share, with eight increasing pairs
across distinct shares. Seven of nine rows are temporal, so their streamwise
share is exactly zero and the rank statistic is descriptive. The two jets
alone reverse the proposed order:

| Dataset | Measurement | Stress/k at peak | Normal/shear at peak | Integrated ratio |
|---|---|---:|---:|---:|
| Gutmark–Wygnanski plane jet | Hot wire | 0.2773 | +0.0455 | +0.0856 |
| Hussein–Capp–George round jet | Laser Doppler | 0.2626 | −0.0552 | −0.0111 |

The signs use the D17a similarity shapes evaluated at the measured stress
peaks. The round jet's peak lies inside the half-width; evaluating the strain
at the half-width instead changes that reading. The round-jet values show
the requested streamwise term alone. Interpolation refinement changes the
reported eligible values by at most 0.51%. The experiment files provide
no matched cross-instrument uncertainty on those jet ratios, so this
reversal concerns the measured point estimates and does not settle the
hot-wire versus laser question.

The Rogers–Moser temporal mixing-layer medians are **0.349, 0.314 and 0.249**
for unforced, weakly forced and strongly forced cases. Their respective station
ranges are 0.345–0.370, 0.258–0.351 and 0.144–0.413. The spatial hot-wire
mixing-layer ratios are 0.264–0.426 (Oster–Wygnanski curve/station envelope),
0.345–0.357 (Delville station range), and 0.253–0.254 (Wygnanski–Fiedler,
with the inferred shear-stress scaling). The committed profiles do not
supply the centreline drift needed to calculate their streamwise strain.
Mehta's profiles omit spanwise variance; the script prints upper bounds on
stress/k at the strongest recorded stress point for each velocity ratio.
The spatial wake contributes its measured stress/k and digitization bounds,
with its finite-deficit streamwise production left out of the rank test.

This supports D17a's prediction for the eligible observations. Independent
spatial mixing-layer trajectories and matched measurement methods would
make the across-flow test stronger. Replay with
`python tools/verify_logs.py --jobs 2 validation/turbmom_d16_strain_check.py`.
