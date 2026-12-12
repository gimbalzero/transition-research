# A phase-sensitive memory in a viscous wake (a laminar shear family)

**Question.** How much of the time history of a spreading velocity deficit can
a model retain and still miss transport? For any finite K, there are smooth
Navier–Stokes flows with identical initial modal energies and identical
histories of the first K transverse moments of the mean deficit, yet unequal
higher moments and momentum fluxes. This is an existence statement for a
restricted shear family. A particularly simple pair has the same variance at
all times and different half-widths. All coefficients below come from the
equations.

## 1. From the velocity equations to a distribution

Use constant density, no forcing and constant pressure. Take y on the line,
z periodic with period 2π/k, k positive, and velocity independent of x.

    velocity = (U∞ − D(y,z,t), V(z,t), 0)
    V(z,0) = a cos(kz) + s b cos(mkz),   s = ±1, a,b > 0
    D(y,z,0) = exp(−y²/(2σ²)) / (σ sqrt(2π)),   σ > 0

The flow is divergence-free. The nonlinear acceleration has only an x
component, with zero divergence, so constant pressure is consistent. The
three momentum equations reduce exactly to

    V_t = ν V_zz
    D_t + V D_y = ν (D_yy + D_zz)
    0 = 0.

Set λ = νk² > 0. The two coefficients of V decay as exp(−λt) and
exp(−m²λt). The initial spanwise-averaged Reynolds stresses and dissipation
tensors match, as do the scalar energies at every wavevector. In fact the
spanwise means of the squares of all spatial derivatives of V agree forever.
The transverse flow extends to infinity in y. This idealization has finite
deficit mass and infinite total transverse kinetic energy on the line.
There is no cross-stream feedback from D in this family.

Start a uniform angle Θ₀ on the circle, with Θ_r = Θ₀ + sqrt(2λ) W_r mod 2π
for standard Brownian motion W. Put

    X = ∫₀ᵗ exp(−λr) cos Θ_r dr
    Y = ∫₀ᵗ exp(−m²λr) cos(mΘ_r) dr
    B_s = a X + s b Y,     L² = σ² + 2νt.

The joint forward density of the angle and the transverse position
L G + B_s, with G an independent standard normal at the observation time,
is D/(2π) in angle coordinates. To see this, start with an independent
Gaussian position of variance σ², add independent Brownian displacement
of diffusivity ν, and advect at V. The forward equation is exactly the D
equation above. Thus the normalized mean deficit and its advective flux are

    d_s(y,t) = E[g((y−B_s)/L)] / (sqrt(2π) L),     g(x) = exp(−x²/2)
    J_s = average_z(V D),    ∂_t d_s = ν ∂_yy d_s − ∂_y J_s.

J is the negative of the streamwise–transverse Reynolds covariance.
Expectations here are a representation of molecular diffusion and the spatial
average. They introduce no random forcing or fit.

## 2. An exact obstruction for moment histories

Expand B_s^n into signed harmonics, writing a word w of length n in
{1,−1,m,−m}. Sort the interaction times as 0 < t₁ < … < tₙ < t.
Averaging the uniform initial angle kills every word with nonzero sum.
Independent Gaussian angle increments give every remaining word the weight

    I_w(t) = ∫ exp(−λ Σⱼ rⱼ (tⱼ − tⱼ₋₁)) dt₁ … dtₙ,
    rⱼ = Σᵢ≥ⱼ wᵢ² + (Σᵢ≥ⱼ wᵢ)²,    t₀ = 0,

where the integral is over the ordered times. The first part of each rate is
the decay of V, the second is angular diffusion. Each weight is positive at
every positive time. For a word with l upper-mode letters the multiplier is
n! a^(n−l) (s b)^l / 2^n, from ordering and the cosine expansion.

Subtracting the minus case retains exactly words with odd l and doubles
their coefficients. Such a word has nonzero upper-mode imbalance of magnitude
at least one, requiring at least m lower letters to balance it. The shortest
possible length is m+1, attained by m copies of 1 and one −m or their
negatives, in any order. Every surviving contribution has positive sign.
The independent Gaussian convolution preserves the first differing moment
and its difference. Therefore, writing M_n = ∫ y^n d_s dy and Δ denoting the plus case minus
the minus case,

    ΔM_n(t) = 0 for 0 ≤ n ≤ m,       ΔM_(m+1)(t) > 0 for every t > 0.

Take any odd m ≥ max(3,K). The profiles are symmetric by translation of Θ₀
by π and have equal moments through K over their entire histories. All time
derivatives of those shared moments agree as well. Since each I_w strictly
increases with t, integration by parts in the mean equation gives

    Δ ∫ y^m J_s dy = (d/dt ΔM_(m+1)) / (m+1) > 0.

The diffusion contribution cancels because ΔM_(m−1) = 0. This identifies a
signed momentum-flux difference even if the observer has the entire past of
the specified moments. A representation that also reads the signed initial
phases distinguishes the pair. The statement is about this particular
measurement set and allows other reduced representations.

## 3. Closed coefficient for m = 3

In dimensionless time τ = λt the eight surviving fourth-order words give the
rate lists (12,12,6,2), (12,12,14,2), (12,12,14,18) with multiplicities
4, 2, 2. Thus ΔM₄ = a³ b F(τ)/λ⁴. Each ordered integral has Laplace transform
1/[p Πⱼ(p+rⱼ)] in τ, and each word has multiplier 2·4!/16 = 3. Summing and
inverting gives

    F(τ) = 13/1512 − 7 exp(−2τ)/400 + exp(−6τ)/72
           + (19/1800 − τ/30) exp(−12τ) − exp(−14τ)/56 + exp(−18τ)/432.

F starts as τ⁴ and increases to 13/1512. This recovers the inviscid
short-time coefficient. At long times the absolute fourth-moment difference
saturates while the standardized difference vanishes as diffusion increases
the common variance. Direct evaluation of this expression loses precision
near zero. The positive series below avoids that cancellation.

## 4. A sign theorem for half-width

Let m = 3, A = (1−exp(−λt))/λ, C = (1−exp(−9λt))/(9λ),
ρ = (a A + b C)/L. For every positive time with ρ ≤ 1/200 the plus wake has
strictly **smaller** half-width than the minus wake. A sufficient condition
for all times is (a + b/9)/(λσ) ≤ 1/200. At any fixed positive viscosity and
finite amplitudes the condition eventually holds. The bound is conservative.

Here are details of the estimate. Put x = y/L and
H_x(d) = [g(x−d)+g(x+d)]/2 − g(d)/2. By symmetry the half-width equation
is E H_x(B_s/L) = 0. For |d| ≤ ρ, the paired profile relative to its centre
is exp(−x²/2) cosh(xd). Its logarithmic derivative is −x+d tanh(xd) < 0
for x > 0, by |tanh u| ≤ |u|. The normalized mixture is a positive weighted
average of these ratios. It is above half at x = 1 and below half at 1.4
using cosh u ≤ exp(u²/2). Hence the crossing is unique in [1,1.4].

For these x, H_x''''(0) = (x⁴−6x²+3)g(x) − 3/2 ≤ −3/2.
The Gaussian Fourier representation gives sup |g^(6)| ≤ E G⁶ = 15,
so sup |H_x^(6)| ≤ 45/2. Write u = aX/L and v = bY/L. The difference
H_x(u+v) − H_x(u−v) is odd in u. Its linear term averages to zero since
rotating Θ₀ by 2π/3 leaves Y fixed and averages X to zero. Its third
derivative in u is the oriented integral of H_x'''' from u−v to u+v.
Evenness gives |H_x''''(d)−H_x''''(0)| ≤ (45/4)ρ². Taylor integration in u
therefore gives

    Δ E H_x = H_x''''(0) E[u³v]/3 + error,
    |error| ≤ (45/4) ρ² E|u³v|/3.

For the two balanced sign choices in X³Y, every suffix has net frequency
squared at most three times its sum of squares. Replacing each total rate
by four times the sum of squares gives the product lower bound

    E[X³Y] ≥ (1/8) (∫₀ᵗ exp(−4λr) dr)³ ∫₀ᵗ exp(−36λr) dr
            ≥ A³ C / (8·4⁴),        E|X³Y| ≤ A³ C.

Here 1/8 counts 2 balanced signs out of 16 in the unsorted integral.
Consequently the negative term dominates since
(45/4)·(8·4⁴)/200² < 3/2. The plus profile is below its own half level
at the minus crossing. This proves the ordering without extrapolating from
the short-time expansion.

As t tends to infinity B_s stays bounded. Expanding the Gaussian uniformly
and applying the simple-root formula at c = sqrt(2 log 2) gives

    h₊ − h₋ = −c (6−c²) ΔM₄ / (24 L³) + O(L⁻⁵).

Indeed the order L⁻² terms agree, the two dimensionless roots are c+O(L⁻²),
and the slope at c is −c/2. Thus the dimensional half-width difference
ultimately decays as t⁻³ᐟ². This family cannot by itself explain permanently
different turbulent spreading rates.

## 5. Verification and a finite-time prediction

From the repository root, with Lean 4.19.0 on PATH and the repository's
pinned Python packages installed, run

    bash reports/turbmom_ops/wake_proof/check.sh

The Lean file uses only Std. It verifies the general integer balance
implication, finite signed-word selection, suffix bounds and counts,
the long-time rational coefficient, and arithmetic for a finite-time
certificate. For each rate list r let J_r be its dimensionless ordered
integral. Then J_empty = 1 and J_r' = J_tail − r₁ J_r by convolution.
The exponential series coefficients of exp(18τ) J_r, in the convention
Σ c_n τⁿ/n!, obey the nonnegative recurrence in Wake.lean. Lean verifies
the first unit coefficient, the majorant 19ⁿ, and the four-rate update.
At τ = 1/4 truncate the series and exp(18τ) at 32. The discarded tails
are bounded by the last majorant terms because each subsequent ratio is
below 1/2. Clearing denominators gives Lean's finite_certificate for
σ = k = b = t = 1, a = 3/5 and ν = 1/4,

    0.037586972 < ΔM₄ < 0.037586974.

The analytic links from the PDE, Brownian representation, calculus estimates
and series tails are written proofs. Lean checks the discrete and arithmetic
steps. Full formal verification of the analytic chain remains open.

The Python check reconstructs the transform symbolically, then solves the
conditional moment equations ∂_t m_j = λ ∂_θθ m_j + j V m_(j−1), m₀=1,
with zero higher initial displacement moments. Degree j needs frequencies
only through 3j. It reconstructs the Gaussian convolution from those moments
using the Hermite generating function and cross-checks the half-width against
a direct Fourier solution of the velocity PDE at two resolutions. This test
point lies outside the conservative sign theorem. The two numerical paths share the cosine multiplication
routine. See [the log](../../../validation/turbmom_wake_memory.log).

### Rational width enclosures outside the small-amplitude regime

A third calculation, [bracket.py](bracket.py), uses only Python's integer and
rational arithmetic. The displayed endpoints were chosen after seeing the
numerical roots. The test establishes opposite signs of the half-level
residual at them independently of those floating-point calculations.

At the stated test point each conditional moment is a finite sum of
t^p exp(−rt/4) times spanwise Fourier modes. The recursion starts at m₀=1.
Multiplication by V shifts the angular frequency by ±1 or ±3 and increases
r by 1 or 9. For each resulting forcing c t^p exp(−rt/4) at frequency j,
solve P' + (j²−r)P/4 = c t^p by descending powers and subtract the homogeneous
solution P(0) exp(−j²t/4) from P(t) exp(−rt/4) to enforce the zero initial
value. For j²=r integrate the polynomial directly. The zero Fourier mode at
t=1 gives the displacement moment. Exponentials are bounded by adjacent
alternating partial sums after halving their argument into [0,1], then
repeated outward-rounded squaring.

At any finite time the same Gaussian calculation gives a controlled
reduction. To approximate the profile through displacement moment 2n, expand
g(x−B/L) through order 2n+1. Odd moments vanish by symmetry. The Fourier
representation bounds the absolute derivative of order 2n+2 by the
corresponding Gaussian moment, giving a uniform error at most

    ρ^(2n+2) / (2^(n+1) (n+1)!)

in the profile multiplied by sqrt(2π)L. Here ρ can be bounded by
(3/5 + 4/9)/sqrt(3/2) < 1, so the monotonicity argument still holds.
The degree-16 enclosures give

    1.5251024 < h₊ < 1.5251025
    1.5299088 < h₋ < 1.5299089
    0.0048063 < h₋ − h₊ < 0.0048065.

The enclosure script is independently executable and uses no ODE solver.
Its correctness relies on the written moment and remainder arguments.
It has no Lean formalization.

## Relation to published work

Moment methods for shear dispersion have a long history, including
[Aris (1956)](https://doi.org/10.1098/rspa.1956.0065) and
[time-dependent Taylor diffusion](https://doi.org/10.1016/j.ijheatmasstransfer.2005.02.007).
The narrow priority question concerns the all-time matched-history family,
its flux distinction, and the viscous half-width ordering together. A limited
bibliographic search cannot establish priority. The example gives a precise
test of candidate closures, with no evidence yet for a universal turbulent
transport law.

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
- "Wake" here means a laminar, spanwise-periodic shear family with no feedback from the deficit and infinite
  transverse kinetic energy. The result rules out an exact flux closure that reads only finitely many mean-profile
  moments plus modal energies, in transients of this family.
