# Can correlations drive momentum back into a mean without forcing?

## Prediction before evaluation

Use unforced incompressible flow on the periodic cube, viscosity 1/10000,
with velocity (0,V(x),W(x,y)) at time zero. Set V=cos(x+θ) and
W=2 Re[e^{iy}(1+e^{i(x+φ)})] with independent uniform θ and φ.
The two initially fluctuating waves have no prescribed alignment.
Let w_n be the W coefficient at (n,1,0). Predict at t=3

* Im E[e^{iθ} w_1 conjugate(w_2)] > 0.06, starting from zero.
* E w_0 < −0.24 and the nonlinear part of its derivative is < −0.32.
  Mean-mode energy is gaining from fluctuations even after viscosity.

Test by bounding the viscous solution against exact inviscid transport,
then by a separate finite Fourier calculation. This is a special invariant
family with no feedback from W to V. It tests phase generation and reversals
of energy exchange without a stochastic driving law.

## Exact propagation without any input phase history

Here the mean is the joint x and ensemble average, retaining y. All
coordinates have period 2π. Incompressibility is automatic. The advective
term is (0,0,V W_y) and has zero divergence. Thus pressure is constant,
V=e^(−νt)cos(x+θ), and W_t + V W_y = ν ΔW. Write a=e^(−νt).
The exact Fourier equation is

    w_n' = −ν(n²+1)w_n − ia/2 (e^{iθ}w_{n−1} + e^{−iθ}w_{n+1}).

Set b_n=e^{−inθ}w_n and Q_nm=E[b_n conjugate(b_m)]. The unobserved
phases disappear. For L with diagonal −ν(n²+1) and adjacent entries
−ia/2,

    Q' = LQ + QL*,    Q(0)=diag(..., 1 at 0 and 1, zero elsewhere).
    T_n = Im Q_{n,n+1},       T_n'(0) = [Q_nn(0)−Q_{n+1,n+1}(0)]/2.
    Q_nn' = −2ν(n²+1)Q_nn + a(T_{n−1}−T_n).

The source for an initially absent phase correlation is exactly the
difference of neighbouring modal energies for any diagonal initial Q.
In particular T_1 starts at zero with derivative 1/2. The actual triad
using the velocity Fourier coefficient V_1 has imaginary part a T_1/2.
Only a diagonal initial covariance is needed for this calculation.
At later times additional off-diagonals enter. T_1 describes transfer
between 1 and 2, not the whole force on the mean.

Let h^j be the column of the propagator starting at index j. Then
b=h^0+e^{i(φ−θ)}h^1, Q=h^0(h^0)*+h^1(h^1)*. The mean amplitude
M=E w_0=h^0_0 obeys M'=−νM+F with F=−ia(h^0_{−1}+h^0_1)/2.
Both are real by the alternating real/imaginary parity of the column.
F(0)=0, F'(0)=−1/2, hence MF is initially negative. The energy of
the ensemble mean W is M². The energy of a single realization's x
average need not follow this law.

## Finite-time proof at t=3

At zero viscosity, h^j is the Fourier series of
exp(ijx−it cos x), so h^j_n=(−i)^(n−j) J_{n−j}(t) by expanding the
two exponentials of −it exp(±ix)/2. Consequently

    M=J₀(t),   F=−J₁(t),   T_1=J₁(t)(J₂(t)+J₀(t))=2J₁(t)²/t.

The last equality follows by differentiating the exponential in x and
matching mode 1. The alternating series for J_n(3) has terms
(−1)^k (3/2)^(2k+n)/(k!(k+n)!). After k=1 magnitudes decrease.
Through k=10 for n=0 and k=9 for n=1 this gives J₀<−0.260 and J₁>0.339.

For viscosity ν>0 use normalized spatial L². The propagator contracts
since advection is skew and diffusion negative. Substitution of the
inviscid column into the viscous equation bounds the column error by

    ν ∫₀ᵗ [1+(j+s)²+s+s] ds,   j=0,1.

Indeed two x derivatives give the squared phase gradient and an s cos x
term. The change in advecting velocity costs at most νs. At t=3 the errors
are at most 21ν and 33ν. Each Fourier coefficient costs at most its column
error. Both columns have norm at most one, so the T_1 error is at most
2(21+33)ν. The F error is at most (21+3)ν including the change in a.
This proves all three inequalities stated in the prediction section (recorded in the
separate workstream's commit d4bdcc5, which is not in this repository). Since |M|≤1,
M'=F−νM remains negative and both MF and MM' are positive.

## Checks and limits

Run Lean 4.19 on Return.lean for the integer series bounds and sign margins.
The differential-equation arguments above are not formalized. Run
OPENBLAS_NUM_THREADS=1 python return_check.py with the project environment.
It checks the series independently with fractions and evolves the original
viscous complex coefficients. A 4 by 4 angular grid integrates the surviving
phase combinations exactly (after rotation only 0 and ±1 occur). Cutoffs
12 and 20 agree to 1e−10 at t=3. T_1=0.0767168358, M=−0.2597705306,
F=−0.3390453192. At t=0.1 MF is negative at both cutoffs.

No fit or external forcing enters. The Bessel solution is elementary shear
advection. No priority is asserted. The reduction works because the shear
has a single phase and decays autonomously. In general three-dimensional
flow the advecting modes also respond to the advected field, and the
covariance equation no longer closes this way.

## Judge audit qualifiers (added at import, 2026-12-12)

Judge AUDIT report 1 on wake_proof ([report](../judge/phase_import_wake_proof_audit.md)): UPHELD WITH LIMITS.
Every recomputed headline number matches. The Lean files prove integer and arithmetic lemmas only; the analytic links
(Duhamel/Catalan majorants, heat-factor bounds, remainder bounds, the Brownian representation) are written proofs,
re-derived by the judge without finding an error. Python checks now have committed logs (verify_logs).
- The import (3e49350) squashes 27 commits of the separate workstream, which are not in this repository. Statements
  that a prediction was "fixed before" or "frozen" therefore cannot be checked here; read them as the author's
  account. Several choices were declared as made after seeing results, as the text says. For exact statements this
  affects only how the predictions may be described, not whether the statements are true.
- What this may not claim: genericity, effects of practical size, blind or frozen predictions, relevance to
  statistically stationary turbulence, or that it refutes a rule whose inputs are geometry, fluid properties and a mean
  drive. No priority is claimed.
- The mean reversal M = J₀(t) depends only on the first propagator column. The generated correlation T₁ does not
  enter the mean equation, so the mean reversal does not depend on T₁; it is the classical inviscid shear-wave (Bessel)
  recurrence in a passive family.
