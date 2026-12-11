# State of line `stability`

Kept by the line lead; the coordinator reads it at each strategy review. Newest entry first. Sketch-lane numbers in
this file are screen-grade and are never quoted as results.

## Now

- Lane: sketch (entry exam not attempted).
- Lead session: launched 2026-12-11.
- Prior art read: `prior_art.md`, `prior_art_reports/stability.md` (leads only; no source relied on yet).
- Next: sketch S1 below.

## Log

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
