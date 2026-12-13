# LOOPA3: blind predictions of length scales and growth in homogeneous shear (freeze)

Sandbox line A, 2026-12-13. Screen-grade. Written and pushed while the scored LOOPA2 run is still computing; the
prediction table (`fpA3_prediction.json`, from `fpA3_predict.py`) is committed before any of the data files named
below is opened. The model is exactly the LOOPA2 base state (no rerun with other settings, no change after seeing
LOOPA2's verdict); whatever LOOPA2's verdict, the same state is tested here.

## What is predicted (all dimensionless; S = shear, eps = dissipation, primes = rms)

The self-similar state fixes the whole spectrum tensor `Phi_ij(k)` in units of `S` and `eps`. Exact kinematics:
the integral scale of component `a` for separation along `l` is `L_aa,l = pi * integral Phi_aa delta(k_l) d3k / <u_a^2>`
(the full integral of the correlation, negative lobes included); in a self-similar state all lengths grow as
`exp(lam S t / 2)` and `q^2` as `exp(lam S t)`.

Scored set A (Tavoularis & Corrsin 1981 wind tunnel, AGARD AR-345 case HOM21, mean of the last three stations where a
file gives stations): tolerance 25% each.
- A1. `L11,1 eps / u1'^3` (files HOM21D, HOM21F, HOM21A; `Uc` from the data sheet).
- A2, A3. `L11,2 / L11,1` and `L11,3 / L11,1` (HOM21BA/BB, correlations of `u1` for separations in the three directions).
- A4, A5. `L22,1 / L11,1` and `L33,1 / L11,1` (HOM21CA/CB/CC).
Scored set B (Tavoularis & Karnik 1989, AGARD HOM22, files HOM22KTA to KTC): tolerance 25% each.
- B1. Growth rate of the energy, slope of `ln q^2` against `St` over the second half of the tabulated range, mean of
  the files; model value `lam`.
- B2. Growth rate of the length scale, slope of `ln L11,1` against `St` over the same range; model value `lam / 2`.
Reported, not scored: the same ratios from the Rogers & Moin DNS files (HOM23, low Reynolds number, last three times
of each run); `S L11,1 / u1'`.

Frozen data procedure. From a tabulated correlation the integral scale is the trapezoid integral from zero separation
to the first zero crossing, or to the last point; if the last value is above 0.1 an exponential tail through the last
point (decay length fitted on the last three points) is added. Model side: the delta function is evaluated from a
histogram of `k_l/|k|` in 100 equal bins accumulated along the exact paths, extrapolated to zero from the two
innermost bins (the first bin alone is reported as a numerical-uncertainty measure; if the two differ by more than
15% for a quantity, that quantity is declared not predicted and counts as a miss).

Verdict: PASS if all seven scored quantities are within tolerance. The count is reported either way.

## Known mismatches stated in advance
- The model is at infinite Reynolds number, HOM21 at moderate and HOM23 at low Reynolds number.
- Measured integral scales stop at the first zero or at the end of the record; the model's are full integrals.
- The experiments may not have reached the self-similar state (total strain of order 10).
- If LOOPA2 fails on `P/eps`, A1 and B1 are expected to fail with it (they share the energy balance); A2 to A5 test the
  shape of the large eddies separately.

## What I have seen
From memory, declared: for grid turbulence `L eps/u'^3` is about 0.4 to 0.5 at high Reynolds number; a vague memory
that in sheared turbulence the streamwise scale of `u` is several times its transverse scales and that `S k/eps` is
near 5 to 6 (and, from the prior-art report received today, Tavoularis & Karnik `S k/eps = 4.60`, `P/eps = 1.47`, and a
quoted scatter of published growth rates 0.07 to 0.33). I have not opened any HOM21, HOM22 or HOM23 data file, nor the
AGARD report; the reconnaissance agent was instructed to report file names and column labels only
(`data_recon_report.md`). The stress rows of HOM21A were scored by the owner's LOOP10 (values in NOTES.md, seen).

## Amendment 1 (2026-12-13, before any data file was opened; first attempt kept as `fpA3_predict_first_attempt.log`)

The first run of `fpA3_predict.py` produced no usable length scales: the histogram of `k_l/|k|` in 100 bins is far
finer than the birth grid (512 directions, cells about 0.2 wide; no cohort is born with `k_x = 0`), so the innermost
bins were empty or noise and every length-scale quantity came out "not predicted". This is a fault of the frozen
numerical procedure, not information about the data (no data file has been opened, and the numbers printed were
garbage of both signs). Changed, and nothing else: the histogram has **5 bins of width 0.2** (the width of a direction
cell). The extrapolation rule, the 15% rule for "not predicted", the scored quantities, tolerances and data procedure
stay as frozen. B1 and B2 do not depend on the histogram and are unchanged (0.1487 and 0.0743).
