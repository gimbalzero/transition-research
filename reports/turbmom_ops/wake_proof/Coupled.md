# Phase generation in unforced, mutually interacting modes

## Search criterion before construction

Use periodic incompressible Navier–Stokes with positive viscosity. Seek
two ensembles with independent uniform phases, identical full single-mode
laws and identical total energy and dissipation in every realization. Vary
only the joint distribution of amplitudes. Test whether a signed triple
can acquire opposite initial slopes AND an off-diagonal Reynolds stress
opposite nonlinear curvatures. Include all generated modes, nonzero pressure,
noncoplanar support and two-way interaction. Require a positive time
interval for the sign difference in the untruncated equations.

This is a constructive search using exact evolution, no data or fitted
coefficients. Candidate selection is exploratory. Check any selected
example independently before treating it as a counterexample.

## Selected case and test before independent verification

The exploratory pair calculation in search_coupled.py returned these
vectors in order p,q,r,s (r=p+q). Columns are k and a_k.

    ( 1, 1, 0)    (2,−2,−1)
    (−1, 0, 1)    (0, 3, 0)
    ( 0, 1, 1)    (1,−2, 2)
    ( 1,−1, 0)    (2, 2,−1)

Set u_k(0)=a_k A_k exp(iθ_k) plus conjugate modes, with independent
uniform angles independent of all amplitudes. In ensemble I choose
A=(2,2,1,1) or (1,1,2,2) with equal probability. In II use (2,1,2,1)
or (1,2,1,2). No forcing. Set viscosity ν=10⁻⁶, period 2π.

Predict T = Im E[(a_p·u_p)(a_q·u_q) conjugate(a_r·u_r)] / 81
has initial slopes 135 and −54. For S = E spatial_mean(u_x u_y),
predict the t² coefficients of S−S(0)exp(−4νt) are 34 and −398.
At t=10⁻⁶ predict positive T and S−S(0) in I and both negative
in II. Include pressure and all modes. The first search attempt
had a sign error on the difference-wave return to q, exposed by a
nonzero energy trace. Selection used the corrected search only.

## Additional test after the two-ensemble calculation

Set every amplitude to one, retaining the same independent phases.
The three contributions to the initial triple slope must cancel because
30−18−12=0. Test whether the first surviving term is cubic, and whether
keeping only the original Fourier wavevectors recovers it. All angles
remain independent at the initial time. No amplitude covariance can
be supplied in this case. This test was selected after seeing the
quadratic stress and initial triple calculation, before computing the
cubic term.

## Result

Both sign predictions hold. A second result removes all amplitude
randomness. Start the first three modes at unit amplitude and the fourth
at amplitude m. With all phases independent and uniform, the triple starts
at zero. The first derivative vanishes and the leading expansion is

    T(t) = (440 − 222 m²) t³ + O(t⁴).

Keeping only the four initial wavevectors and their negatives gives
160 t³ + O(t⁴), regardless of m. In the full system the coefficient
changes sign at sqrt(220/111). At m=1.4 and 1.5 the signs persist for
0 < t ≤ 10⁻⁸, with an error below 2 in T/t³. At the zero of the cubic
coefficient this does not determine the sign. These are dimensionless
short-time results. The interval is a sufficient bound, not a physical
decorrelation time. The absolute triples at its endpoint are tiny.

The fourth wavevector lies outside the plane of the first three
(det[p,q,s]=2). Since s is linearly independent of p,q, no sum involving
±s and another occupied vector reaches any initially occupied vector.
Its effect on T therefore has to leave the starting set and come back.
The coefficient −222 quantifies the sum of those paths. All three members
of the original triad feed each other. There is no autonomous driver.

## Equations and averaging

For k≠0 write P_k=I−kkᵀ/|k|². The Fourier equation is

    ∂t u_k = −ν|k|²u_k − i Σ_{l+j=k} (j·u_l) P_k u_j.

The zero mode stays zero. The input vectors are transverse, |a|²=9,
|k|²=2. For instance at r the unprojected product of p and q has
longitudinal dot product 2(r·a_p)(r·a_q)=−18. Pressure is active.
An input leaf at ±k carries charge ±e_k in four independent phase
coordinates. A product survives expectation exactly at zero net charge.
Consequently odd numbers of leaves vanish, even though p+q=r.

Write B(k,a,b)=P_k[(k·a)b+(k·b)a]. For X,Y,Z the squared amplitudes
at p,q,r, the contractions of B with the output polarizations at r,p,q
are 30,18,12, respectively. For example the input to p is r and −q.
Differentiating the three factors of T gives

    T′(0) = 30 E[XY] − 18 E[YZ] − 12 E[XZ].

The sign at r is positive because its factor is conjugated. The linear
terms vanish. In I the three moments in this order are (17/2,4,4),
in II (4,4,17/2). Each mode has exactly the same marginal distribution
in both ensembles. Even the full two-point velocity covariance agrees,
as all unmatched phases vanish. The spatial kinetic energy is 90 and
viscous dissipation 360ν in every realization. Individual realized
mode energies need not match. Their joint law is precisely what changed.

For S the order-two nonlinear coefficient is the following weighted
sum of E[A_i² A_j²], in pair order pq,pr,ps,qr,qs,rs:

    (54, −6, 0, −8, −54, −18).

To obtain a weight for k,l with vectors a,b, sum over j=±1. Put
w=B(k+jl,a,b) and D(a,b)=a_x b_y + a_y b_x. The contribution is

    D(w,w) − D(B(k,w,b),a) − j D(B(l,w,a),b).

The first term pairs the two new modes in the spatial average. The
last two return to each original mode, with the Taylor factor 1/2
cancelled by the conjugate copy. For j=−1 the return to l uses the
opposite generated wave, explaining the final j. Independent phase
averaging kills other pairings. Self-interactions vanish. The trace of
the nonlinear stress coefficient cancels, as required by energy balance.
The weighted sums give 34 and −398. This is a spatially homogeneous
stress test, so the stress has no mean spatial gradient. No prediction
of drag or wake width follows from this example alone.

## Computing the cubic coefficient from initial conditions

For the leading term of each degree in the input, ignore viscosity
temporarily. Remove (−i)^n from the time coefficient and write V_n(h)
for the resulting vector at charge h, wavevector K(h)=Σ h_i k_i.
V_0(±e_i)=A_i a_i. Direct coefficient comparison gives

    n V_n(h) = Σ_{j=0}^{n−1} Σ_{g+l=h}
               (K(l)·V_j(g)) P_{K(h)} V_{n−1−j}(l).

Drop K(h)=0. No truncation in space is needed. Form the scalar product
of the three projected coefficients with orders i,j,k summing to 3,
wavevectors p,q,r, and charges h+g=l. Multiply by (−1)^k/81 because
the last factor is conjugated. The exact sums are

| m | Full | Original modes only |
|---|---:|---:|
| 0 | 440 | 160 |
| 1 | 218 | 160 |
| 7/5 | 4.88 | 160 |
| 3/2 | −59.5 | 160 |
| 2 | −448 | 160 |

There are six leaves. A tree outputting p, q or r cannot consist only
of ±s. Thus at least three leaves are outside ±s, and phase balance
requires an even number of s leaves. Only 0 and 2 are possible. This
proves affine dependence on m², so evaluating at 0 and 1 determines
the identity exactly. The other amplitudes check it. No regression
or measured statistic is used. The four-leaf contribution vanishes
at all times in this equal-triad case because each of its three paths
has the same heat factor (inputs and output all have |k|²=2) and their
weights add to zero. Hence the six-leaf leading term just computed
really is the viscous cubic coefficient.

## Controlling all generated modes

Use the sum of the Euclidean Fourier lengths. Let L=6 Σ A_i bound the
initial norm. The n-leaf Duhamel term has frequencies at most n√2.
Each convolution integrates a factor s^(n−2) and costs at most n√2
from the divergence. Thus its norm is at most

    L Catalan(n−1) (b t)^(n−1),    b ≥ 2√2 L,

since n/(n−1) ≤ 2. This proves absolute convergence for 4bt<1.
Linear frequency growth gives convergence after spatial derivatives
on compact subintervals, yielding a smooth solution, unique by the
usual energy estimate for the difference with bounded gradient.
The same bound applies after orthogonal Fourier restriction.

For a product of d outputs with n total leaves, graft its ordered
trees under d−1 fixed vertices. This injects the forests into the
Catalan(n−1) trees. The majorant becomes L^d Catalan(n−1)(bt)^(n−d),
with an extra factor 1/3 for T from the projection norms. At any time
slice a forest with n leaves has sum of squared frequencies ≤2n²,
since the active branches partition the leaves. Replacing all heat
factors by 1 therefore costs at most 2n²νt times this majorant.
Terms two leaves apart have majorant ratio at most 16 b² t².

For I and II take L=36, b=102, t≤10⁻⁶ and ν=10⁻⁶. After subtracting
the linear stress, the errors in the normalized coefficients (divide
by t² for S and t for T) are bounded by

    L^d c_d [5 b^(4−d) 32νt + 42 b^(6−d) t²/(1−16 b² t²)],
    c₂=1, c₃=1/3.

Here 2n²=32 for n=4. The implementation uses the sharper 16 for these
forests: for S the root frequencies are opposite. For splits (1,3)
the three-leaf branch has the frequency of a single leaf at the root,
and below it at most a pair plus a singleton. For (2,2) each pair
costs at most 8. For T the split is (1,1,2). Thus 16 suffices throughout.
The errors are below 6 and 1 respectively. At t=10⁻⁶ the positive
linear change −10(exp(−4νt)−1) divided by t² is at most 40. This proves
the stated signs even for total S at that time.

For the deterministic sweep 0≤m≤2 take L=30, b=85. The error in T/t³
for either dynamics is at most

    9000 [42 b³ 72νt + 429 b⁵ t²/(1−16 b² t²)].

For the six-leaf term 36 in place of 72 suffices: every output has
at least one leaf and the three branch counts sum to six. The largest
sum of their squares is 4²+1+1=18. Refining a partition only decreases
that sum. Using 36 gives <2 for t≤10⁻⁸. At m=1 the analogous L=24,
b=68 estimate is <8 up to t=5·10⁻⁸.

## Verification and scope

Run bash check_coupled.sh in this directory with Lean 4.19 and the pinned
Python environment. The search is separate from verification.
Coupled.lean checks projected pair weights, bounds and the scaled cubic
enumeration (native_decide for the last, trusting the compiler). In that
enumeration the first distinct leaves give squared lengths 2,4,6 or 0.
Self pairs vanish. An order-two child of the third-order target can
also have squared length 8, hence scale 24. Phase counts cannot alias
in base 16 because there are at most six leaves. The analytic estimates
and passage from the PDE to the finite sums are written arguments,
not machine-verified theorems.

coupled_check.py implements the exact rational recursion. coupled_grid.py
independently uses velocity cross vorticity on 11³ and 15³ grids with
8 and 12 relative phases. Translation fixes the p,q,s phases because
the three vectors are independent. The remaining phase has degree at
most six. Spatial products through time order three have component
frequencies at most four. Both quadratures therefore resolve the
coefficient without aliasing. This checks derivatives, not a simulation
of fully developed turbulence.

No claim of priority. The constructive calculation requires specified
initial statistics and independent phases. It does not derive that
initial law from boundaries, close a long-time hierarchy, or establish
a cost advantage over DNS.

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
