# State of line `stability`

Kept by the line lead; the coordinator reads it at each strategy review. Newest entry first. Sketch-lane numbers in
this file are screen-grade and are never quoted as results.

## Now

- Lane: sketch (entry exam not attempted).
- Lead session: launched 2026-12-11.
- Prior art read: `prior_art.md`, `prior_art_reports/stability.md` (leads only; no source relied on yet).
- Next: sketches S1 and S2 below.

## Log

### S2 (2026-12-11, declared before running; time box 2 h)

**Idea (marginality for a spreading flow).** A parallel eigenvalue is the wrong measure in a flow that spreads: a
wave of fixed frequency meets a thicker layer downstream and its growth stops. The statement tried here: the mean
flow spreads at the rate that limits the net linear amplification of every wave to a fixed amount, ln G = N.
Simplest version: no eddy viscosity on the wave (Rayleigh), leading-order slowly-varying gain, most amplified mode.
For a self-similar flow with width b and local frequency Omega = omega b / U_s growing as x^p,
ln G = J / (p S_b), with J = integral over the unstable band of (-alpha_i b) dOmega/Omega (spatial; jets, p = 3/2
plane, 2 round) or of (omega_i b / U_s) dk/k (temporal reading; small-deficit wake and mixing layer, p = 1).
So S_b = J / (p N): one constant N, and the ratios between flows carry no constant at all.

**Read before relying.** Markeviciute & Kerswell 2024 (arXiv 2206.09681v3, read in full): their transient-growth
threshold is a diagnostic that takes the DNS mean profile, the DNS eddy-turnover time and the DNS streak amplitude
as inputs, in a channel only. As published it is not a rule that predicts anything (fails R9), so it is not used.

**Requirements on paper.** R1 (wave growth is frame-independent in the temporal reading; jets are in still fluid),
R3 (scales from the profile), R4 (one N; p follows from the momentum integral of each flow, not from a label, but
this must be restated without the similarity exponent before any derivation), R8 (profiles are the similarity
profiles), R9 hold. R5, R7 not addressed. R10: not defined for a parallel wall flow as it stands. That is the open
problem for the entry exam and is not hidden.

**Decisive test.** Rayleigh shooting (validated against the collocation solver of S1). Profiles: sech^2 plane jet
(sinuous, varicose), Schlichting round jet (n=1, n=0), Gaussian wake (sinuous, varicose), tanh layer. Compute J,
then the N each flow needs to sit in its public band (plane jet 0.100-0.110, round jet 0.086-0.102, plane wake
0.060-0.105, mixing layer 0.06-0.11).
- **Alive** if one N puts all four in band, i.e. the four N intervals overlap (equivalently the constant-free
  ratios round/plane and wake/jet fall in 0.78-1.02 and 0.55-1.05).
- **Dead** if they do not overlap; then say which flow is out and by how much.
- Expectation written beforehand: uncertain. The tanh layer alone suggests N near 4-7.

### S1 (2026-12-11, declared before running; time box 2 h)

**Idea (Lessen-type, the simplest version on free shear).** A uniform scalar eddy viscosity acts on the disturbance
as it does on the mean. The self-similar mean flow is then the laminar similarity profile with nu replaced by nu_T,
and marginality says the turbulent Reynolds number R_T = U_s delta / nu_T equals the critical Reynolds number Re_c of
that profile under the Orr-Sommerfeld operator (temporal, parallel). Since S = k / R_T exactly for each similarity
solution (plane jet: S = 3.5255/R_b; round jet: S = 5.149/R_r0), the spreading rate follows with no constant.

**Requirements on paper.** R1-R3, R5, R9 hold (velocity differences only, scales from the profile, no turbulence
when Re < Re_c). R4: one statement, no switch. R6: nu_T >= 0. R7 not addressed (free shear only). R8: similarity
solutions satisfy the momentum integrals. R10: defined in principle as an eigenproblem in any geometry. Avoids the
ledger's "local algebraic eddy-viscosity shape law" only in that the level is set by a global eigenvalue.

**Decisive test.** Own solver (Chebyshev collocation; validated against published laminar Re_c: Bickley jet about 4,
round jet n=1 about 37.6 for U=(1+r^2)^-2, tanh layer 0). Compute Re_c for: sech^2 plane jet (sinuous, varicose),
Schlichting round jet (n=0,1,2), Gaussian plane wake, tanh mixing layer. Convert to S and compare with the public
bands (plane jet 0.100-0.110, round jet 0.086-0.102, ratio round/plane).
- **Alive** if the margin m = R_T(band)/Re_c is the same within a factor 1.5 across plane jet, round jet and wake,
  and the mixing layer has a finite Re_c.
- **Dead** otherwise; then record which ingredient is left (non-uniform nu_T, anisotropy, non-parallel terms,
  transient-growth threshold).
- Expectation written beforehand: dead. Laminar literature values suggest margins near 9 (plane) and 1.5 (round),
  and Re_c = 0 for the mixing layer.
