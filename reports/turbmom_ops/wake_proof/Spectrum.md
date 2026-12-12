# What an external spectrum contributes to a three-wave correlation

## Test fixed before the calculation

Use the triad, triple T, phases and viscosity of Coupled.md. Keep the
triad amplitudes equal to one. Replace the fourth mode by any finite
collection n(1,−1,0) with the same polarization (2,2,−1), n distinct
positive integers. Predict that the initial cubic coefficient is 440 plus
a sum of single-mode contributions proportional to each squared amplitude.
Test a joint case n=1,2,3 against the uncompressed convolution. Check the
rational dependence on n, including whether the large-n limit is finite.
The n=1 contribution −222 is already known. No measured input.

Generalization to test: single-mode additivity survives for arbitrary
external vectors outside the triad plane if no two signed external vectors
sum to any signed target. Seek a failure when this restriction is removed.

## Second prediction after the ray calculation

The symbol calculation gave a positive suppression weight, 222 at n=1,
increasing to 418, and the joint coefficient −17325652/41405 for n=1,2,3.
For the extra vectors S and (0,2,0) with polarizations D and (1,0,1)
the joint coefficient was 16771/75 versus additive 5882/25.
This suggests an exact alternative for unrestricted finite spectra.

Pair the six leaves of a surviving cubic term by opposite wavevectors.
Each pair is an edge between two of the three measured factors (allow
loops). No proper subset of p,q,−r sums to zero, so the graph must be
connected. Two tree edges then have forced momenta once the last edge
is chosen. Predict that for N initial wavevector pairs the exact cubic
coefficient needs only O(N) fixed-size calculations, even when many
external pairs resonate. Test against direct convolution, including
a dense set of all nonzero vectors in the unit lattice cube modulo sign.

## Finite-time test before evaluating the heat integrals

The graph sum matched the cubic term in all four initial checks, including
the dense unit cube. For a fourth mode of amplitude m at n=1, the next
coefficient divided by ν is −4320 + (6913/3)m², from the time recursion.
It is positive at m²=220/111 where the cubic term vanishes. This suggests
a sign change as time passes for m just above threshold.

Set ν=1 in diffusion units and multiply every input by the same ε. Test
m=1.41 and 1.5 at t=0.001, 0.1, 0.5, 1 and 2 using the full six-leaf
heat integrals. Seek strict sign reversal with a remainder bound and
compare the same inputs with the original-modes-only calculation.

## Results and definitions

Two conclusions hold in these calculations.

* For a fixed measured triad and independent initial phases, the first
  nontrivial six-leaf contribution can be evaluated in a number of
  operations linear in the number of initially occupied mode pairs.
  There is a precise condition below under which it is additive in the
  external modal energies. A resonant example violates additivity.
* With the fourth amplitude fixed at 3/2, the full unforced phase triple
  reverses sign exactly once for sufficiently weak initial data. The
  four-mode-pair Galerkin system stays positive for every positive time.

On the periodic cube of side 2π use the unforced equation
u'_k = −ν|k|²u_k − i Σ_{l+j=k} (k·u_l) P_k u_j, where P_k projects
orthogonally to k. The zero mode stays zero. Positive representatives
have velocities ε A_k a_k exp(iθ_k) at time zero. Negative modes are
conjugates. Angles are independent uniform and amplitudes deterministic.
The vectors in order p,q,r,s are

    ( 1, 1, 0)    (2,−2,−1)
    (−1, 0, 1)    (0, 3, 0)
    ( 0, 1, 1)    (1,−2, 2)
    ( 1,−1, 0)    (2, 2,−1).

The first column gives wavevectors, the second polarizations.
Use unit A on p,q,r. The statistic is

    T = Im E[(a_p·u_p)(a_q·u_q)(a_r·u_{−r})] / 81.

It measures phase alignment weighted by amplitudes. It is neither a
phase angle nor the total energy flux. See Coupled.md for the initial
calculation. The finite-time test uses ν=1 in diffusion units with
0<ε≤10⁻⁹. For general ν>0 scale velocity by ν and time by 1/ν, i.e.
use νt for dimensionless time and divide physical initial amplitudes
by ν before checking the bound. This is a weak-flow theorem.

## 1. Why linear cost is possible

Expand each of the three velocity factors in the mild integral equation.
A leaf is one freely diffusing initial wave. Each binary vertex adds the
two wavevectors and applies the projected quadratic term with its heat
propagator. Angles cancel only when each signed wave occurs as often as
its negative. Thus n=2b leaves can be paired. Let the three output trees
be vertices of a graph. Join the two owners of each opposite pair by an
edge, including loops. Each connected component has zero total momentum.
No proper nonempty subset of p,q,−r sums to zero. The graph is connected.

Choose any spanning tree. Its two edges are determined by the output
momenta and the b−2 remaining signed waves. Indeed, subtract all free
edge contributions at the two ends of the spanning path. The two
residual vectors are the required waves, and the middle equation holds
by conservation. Reject absent input modes. Enumerating all spanning
paths and chord endpoints covers every survivor. Distinct pairings of
repeated leaves must not be counted more than once. graph_phase.py
deduplicates the three sorted lists of signed leaves, then sums ordered
splits of each multiset once. For identical child multisets a single
split is correct because the two factors already include all internal
orders. This uses exact phase averaging, without a Gaussian factorization.

For six leaves there are three spanning paths, and the free edge has
three loop placements with N choices or three distinct endpoint pairs
with 2N choices. At most 27N candidates remain before deduplication.
Each has constant size. With hash tables the expected operation count
is O(N) for this one coefficient and triad, ignoring integer bit sizes.
For 2b leaves it is O(N^(b−2)) at fixed b. Higher orders have growing
combinatorial factors. No speedup over DNS for a complete flow follows.

The four-leaf term uses two singleton roots at target vectors. Those
fix the two leaves in the remaining root. Since all targets have
squared length 2 the heat weights coincide, and 30−18−12=0 makes this
term vanish identically. For six leaves the leading time power is t³.
The exact graph sum matches the independent forward convolution in
spectrum.py for the bare triad, the three extra harmonics, the resonant
pair below, and all 13 mode pairs in the unit lattice cube. The latter
gave −7166972/2025 from 146 unique forests. The larger cubes at radii
2,3,4 gave 847,2496,5501 forests for 62,171,364 pairs respectively.
These are counts, not measured runtime scaling.

## 2. The spectrum weight and its exception

Suppose all external modes lie off the triad plane and no two signed
external modes sum to a signed target. Any tree containing an external
leaf contains at least two, since a single one cannot return to the
plane. With four external leaves and two core leaves some tree contains
only external leaves, requiring at least three. Its remaining external
leaf cannot occur in another tree. If all four occur in that tree,
they sum to zero by phase balance. With six external leaves every
tree would need at least three. Hence only zero or two external leaves
are possible. Two must be conjugates. The cubic contribution is
therefore a sum of independent quadratic forms in the external
polarizations, with the core held fixed.

For the ray ns with polarization a_s and amplitudes m_n, put x=n².
The result is

    [ε⁶ t³]T = 440 − Σ_n m_n² W(n²)
    W(x) = 2x(209x⁴+206x³+720x²+475x+388) / [(1+x)(x²+x+1)²].

To derive W, take one external pair, keep n symbolic and apply the
ordered projected product at each binary split, dividing by the time
order of the output. This follows by integrating the leading time
monomial. The charge sum uniquely separates the ray coordinate from
the plane for every n>0. No exceptional integer resonance enters.
spectrum.py performs the rational simplification. check_spectrum.py
checks the identity, including strict increase for x≥1 by positive
numerator coefficients of W′(1+z) in z. W(1)=222 and W tends to 418.
Thus at equal total external energy the scale distribution matters.
The large-n statement concerns the derivative at zero. No interchange
of the small-time and large-wavenumber limits is used.

For s with a_s and (0,2,0) with (1,0,1), their sum is p.
The additive estimate 5882/25 exceeds the actual 16771/75.
The exact difference is (17646−16771)/75 = 35/3. The graph calculation
retains these mixed terms. This example limits the simple weighted sum.

## 3. A sign change at positive time

Keep only s as external input and set A_s=3/2. Use unit viscosity.
The full six-leaf contribution divided by ε⁶ is

    C(t) = (727/48)e^(−6t) − (667/8)e^(−8t)
         + (1881/32 + 981t/8)e^(−10t)
         + (−119/6 + 61t − 27t²)e^(−12t) + (937/32)e^(−14t).

The corresponding restricted contribution is
C_R(t)=20 e^(−6t)(1−e^(−2t))³. Both include all heat factors.

Derivation: for each surviving leaf multiset store a vector polynomial
in t and exp(−t), stripping one −i per vertex. Convolution of children
adds the powers and rates. After pressure projection a product term
t^j exp(−at) must be filtered at b=|k|². Solve y′+by=t^j exp(−at),
y(0)=0. If a=b this gives t^(j+1) exp(−at)/(j+1). Otherwise the top
coefficient is 1/(b−a), each next lower coefficient is −i/(b−a)
times the previous one for integer power i descending from j to 1,
and a homogeneous term cancels the initial value. phase_heat.py adds
the three-tree products, using Im(−i)³=1. crossing.py checks the entire
coefficient dictionary and compares the first four nonzero Taylor
orders against a separate time recurrence. The two methods share only
the forest selection and elementary vector utilities.

### Leading term

Put H=e^(14t) C(t), g=e^(6t) C(t). H has no powers below three.
Its first coefficients are −119/2 and 127/4 at orders three and four.
For n≥5 its coefficient is at least 8^n/n!. Direct calculation covers
5 and 6. For n≥7 discard positive terms in n![t^n]H/8^n to get

    727/48 − (667/8)(3/4)^n − (119/6 + 27n(n−1)/4)/4^n > 1.

The lower bound increases from n=7. Thus (H/t³)′ ≥ 127/4.
At t=1/5 rational exponential bounds give g < −1/50, hence H/t³
is below −2.5 through 1/5. For t≥1/2,

    g ≥ 1 − exp(−8t)[Σ_{n=0}^4 (8t)^n/n! + (119/2)t³] > 1/5.

Each subtracted monomial times the exponential is non-increasing there
and exp(4)>54. This proves the leading sign margins.

### Full infinite series

Let U_n be the n-leaf velocity term without ε^n. The sum of the input
Fourier lengths is L=27. Every nonzero output has even coordinate sum,
so |k|²≥2. Use the sum over k of sup_t exp(2t)|U_{n,k}|.
Each vertex in this norm costs at most one. Its integral multiplier is

    |k| ∫₀ᵗ exp(−(|k|²−2)(t−s)) exp(−2s) ds.

At |k|²=2 use |k|/2. For |k|²≥4 use |k|/(|k|²−2).
The n-leaf norm is therefore at most Catalan(n−1)L^n. Since frequencies
grow at most linearly with n, the convergent series gives a global
smooth solution for the stated amplitudes. The same bounds hold for
the restricted system by discarding summands. For the derivative of
a weighted velocity at one of the target modes the linear term cancels.
Its remaining quadratic product costs at most √2 times the same
Catalan bound, since the output frequency is fixed. This justifies
termwise differentiation at the targets.

Write E=e^(6t)(T/ε⁶−C). Grafting three ordered trees into one bounds
their count by Catalan(n−1). The three probe norms contribute 1/3.
All remaining terms have even n≥8. Thus

    |E| ≤ B = 429·27⁸ ε² / [3(1−16·27² ε²)] < 1/20000,
    |E′| ≤ 3√2 B < 5B.

Near zero instead use the time bound of Coupled.md with b=77>2√2 L.
For 0<t≤1/5 the unweighted error |T/ε⁶−C| is at most
429·27³·77⁵ ε² t⁵/[3(1−16·77² ε²)] < t⁵/100.
Consequently the error in H/t³ is below 55t²/100 there. On [1/5,1/2]
the derivative error in that variable is bounded by
55·125·(5+8+15)B < 127/4. Here exp(4)<55. Therefore the full
normalized observable is negative initially, strictly increasing on
the middle interval, and positive from 1/2 onward. There is exactly
one positive zero. Rational bounds on exp(−t) from consecutive Taylor
sums through orders 40 and 41, with the tail allowance B, locate it:

    t=0.223     e^(6t) T/ε⁶ in (−0.000510, −0.000428)
    t=0.224     e^(6t) T/ε⁶ in ( 0.000739,  0.000821).

For the restricted dynamics e^(14t)C_R/t³ ≥ 160 using exp(2t)−1 ≥ 2t.
For t≥1/5, e^(6t) C_R ≥ 20(1−1/1.4)³. Both exceed the corresponding
errors, proving positive sign for every t>0.

The other specified amplitude 1.41 also switches sign in the six-leaf
term between t=0.001 and 0.1. The table in the replay records the
specified times for both amplitudes. The uniqueness proof above applies
only at 1.5. The threshold and interval are dimensionless. This example
does not demonstrate a detectable experimental signal at the proven
amplitude, a general turbulent closure or publication priority.

## Checks

Run bash check_spectrum.sh with Lean 4.19 and the repository Python
environment. Spectrum.lean checks the integer margins and the induction
inequality for the exponential coefficients. The symbolic projection,
graph enumeration and rational interval checks run in Python. The
combinatorial and analytic arguments above remain written proofs.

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
- Non-generic amplitude set. The ε⁴ term vanishes only because the three triad amplitudes are equal (30 − 18 − 12 = 0),
  which is a codimension-2 condition. If one triad amplitude is off by a fraction δ, an ε⁴δ term returns. It is the
  same in the full and Galerkin-restricted systems, and for δ ≫ ε² it sets the sign in both. With A_p = 1.01 it is
  0.018ε⁴ at t = 0.1, against 0.007ε⁶ for the six-leaf term. Both the single sign reversal and the full-versus-restricted
  contrast are therefore results for the equal-triad set only.
