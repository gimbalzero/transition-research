# A phase prediction with nonlinear feedback in three dimensions

Calculation on the periodic cube. The target is the x component of the
mean momentum equation at K = (0,2,0). Test whether the complete initial
two-point velocity covariance and mean determine its evolution. Use projected
Navier–Stokes with viscosity one in diffusion units and zero forcing.

## Prediction fixed before the numerical check

Choose real positive-frequency Fourier coefficients ε times the polarization
below, include the conjugate negatives, and take signs s = +1 and −1.

| mode | wavevector | polarization |
| --- | --- | --- |
| mean | (0,2,0) | (1,0,0) |
| p | (1,1,0) | (1,−1,0) |
| q | (0,1,1) | (0,1,−1) |
| r | (−1,0,−1) | (0,s,0) |

Each coefficient is transverse. The three disturbance vectors span space.
Define the force F_s as the K Fourier coefficient of −∂y average_xz(u v),
where u and v are the x and y velocities. Write Δ for the plus value minus the minus value.
At x = exp(−2t), predict

    exp(4t) ΔF / ε³ = −2 − (2/3)x + (8/3)x² + remainder.

The corresponding coefficient of the mean velocity difference is

    exp(4t) ΔU / ε³ = −2t − (1−x)/3 + 2(1−x²)/3 + integrated remainder.

For ε min(t,1) ≤ 10⁻⁶ the remainder in the force should be bounded in
magnitude by 0.007 min(t,1). Check at t = 1/4, ε = 3·10⁻⁶ on two Fourier
grids. Also probe ε = 0.02 outside that bound as a diagnostic. No fitting.

## Additional prediction fixed after the first check

The first check used mean coefficient ε. It revealed that the leading
late-time difference in normalized force tends to −2. To resolve the sign
of each force separately, use mean coefficient με with μ = 1/2, keeping
all disturbance modes unchanged. The choice avoids a leading cancellation
for the minus run at μ = 1. This is an analytic follow-up on the same
example. The normalized individual force at late time should tend to
−μ−s up to higher orders in ε. At t = 8 and ε = 10⁻⁶, predict −1.5 and
+0.5 within 0.01 when normalized by exp(4t)/ε³. Use both grids and read
the slowly decaying Fourier modes separately.

## Stationary extension fixed before the forced solve

Take the same four Fourier modes with μ = 1/4. Prescribe the constant
body force whose Stokes response is precisely that field, including ε.
This keeps the mean driving and two-point force covariance fixed while
changing the sign of the r mode. The nonzero common mean breaks the
translation equivalence that would occur with μ = 0. Predict the stationary
K force divided by ε³ to be −(13/9)s − 194/225, up to less than 0.02 at
ε = 0.0001. The common term was calculated from the six mean–wave paths.
Check both signs at that amplitude and test ε = 0.02 separately outside
this error target. These are forced small-data flows.

## 1. Inputs invisible to a second-order description

Take the average over x,z translations, or equivalently give all modes the
phases of a common uniformly random translation in that plane. The three
horizontal wavevectors are distinct up to sign. Every surviving quadratic
fluctuation term therefore pairs a mode with its own conjugate. This proves
equality of the entire initial two-point covariance, including arbitrary
separations and all differentiated covariances, for the two signs. The mean
is identical. On the other hand p+q+r=K, so the signed triple product survives
translation averaging. Each disturbance can advect the others. Pressure is
computed from the evolving velocity through the solenoidal projection.

The same averaging argument applies to the stationary body forces. Specifying
the full deterministic forcing would reveal the sign immediately. The
ambiguity concerns an observer given the mean and all second-order forcing
statistics, even including temporal correlations of this frozen forcing.

## 2. Direct reduction of the projected equations

Write P_k = I − kkᵀ/|k|² and omit the zero mode. In diffusion units,

    du_k/dt + |k|² u_k = f_k + B_k(u,u)
    B_k(u,v) = −i P_k Σ_{j+l=k} (k·u_j) v_l.

The pressure projection is exact. At K it leaves the x component unchanged.
In the freely decaying calculation f = 0. The linear fields at p,q,r all
decay as exp(−2t). For a pair i,j with polarizations a,b the second-order
velocity at l=i+j is

    −i P_l [(l·a)b + (l·b)a] ∫₀ᵗ exp(−|l|²(t−v)−4v) dv

times its two initial amplitudes. If the third carrier has polarization c,
combine both orderings of the next interaction at K. With d equal to the
projected vector inside this expression, the x multiplier is

    −[(K·d)c + (K·c)d]_x.

For a contribution to K let M,i,j,l be the signed counts of input modes
K,p,q,r. Then i=j=l and M+i=1, so the total degree is odd. A difference between
the two signs needs l odd. At degree three the only possibility is one of
each p,q,r with positive frequency. Direct projection gives

| Pair entering intermediate mode | Squared radius | x multiplier for s=+1 |
| --- | ---: | ---: |
| q,r | 2 | 0 |
| p,r | 2 | −2 |
| p,q | 6 | −8/3 |

Multiplying by the remaining linear carrier and by exp(4t) gives the two
time factors (1−x)/2 and (x−x²)/2, where x=exp(−2t). Subtracting the signs
doubles these contributions and gives the force prediction above. Integrating
it gives the mean prediction because the two initial mean modes agree.

## 3. Controlling all omitted interactions

The input lattice has even coordinate sum. It contains no nonzero frequency
with |k|² below 2. For a finite horizon T define

    ||u||_T = Σ_{k≠0} sup_{0≤t≤T} exp(2t) |u_k(t)|,

with Euclidean vector lengths. Put E equal to the sum of initial coefficient
lengths, at most 10ε in the two decaying cases. Let U_n be the degree n term
of the mild solution, amplitudes included. Each term is supported in |k|≤2n.
A convolution along a binary tree at an output of degree n has magnitude
bounded by the product of its child norms times

    |k| ∫₀ᵗ exp(−(|k|²−2)(t−v)−2v) dv.

For |k|² = 2 or 4 this factor is at most |k|/2 ≤ 1, and for |k|² ≥ 6 it
is at most |k|/(|k|²−2) ≤ 1. For short times, child bounds proportional to
v^(i−1) and v^(n−i−1) yield a parent factor 2n t^(n−1)/(n−1) ≤ 4t^(n−1).
These bounds also hold in the sum of coefficientwise suprema by taking the
supremum of each child up to v and summing the convolution. Thus with
L=min(T,1), each tree has norm ≤ Eⁿ(4L)^(n−1). There are Catalan(n−1) trees.
Absolute convergence holds if 16EL<1, providing a mild solution by substitution.
The strict geometric bound also controls all spatial derivatives because
the support grows only linearly in degree. Local smooth uniqueness identifies
this with the periodic solution.

At the force root omit the time integral. Its multiplier is bounded by 2,
and the sign difference costs another factor of two. For n≥5 the normalized
force before division by ε³ is bounded at degree n by

    4 Catalan(n−1) Eⁿ (4L)^(n−2) ≤ 16^(n−1) Eⁿ L^(n−2).

Summing even the unused degrees gives a remainder after division by ε³ of
at most 16⁴ 10⁵ (εL)² L / (1−160εL). For εL ≤ 10⁻⁶ this is below 0.007 L.
The leading magnitude is (1−x)(2+8x/3) ≥ 4L/3 since exp(2t) ≥ 1+2t.
Hence ΔF and ΔU are strictly negative at every positive time in the stated
regime. This proves an ordering for the **mean harmonic**. It gives no
ordering for half-widths of general wake profiles.

## 4. Which information survives at late times?

For ε ≤ 10⁻⁶ the preceding bound is global. Write w=exp(2t)u and let
B=2E bound its Fourier 1-norm. On the shell |k|²=2, w tends to A with

    A_k = u_k(0) + ∫₀^∞ exp(−2v) B_k(w(v),w(v)) dv.

The uncomputed tail in shell norm is ≤ B² exp(−2t)/sqrt(2). The initial
mean contributes at most E exp(−2t) off shell. Generated modes with |k|²=4
contribute at most 2t B² exp(−2t), and the rest at most
sqrt(6) B² exp(−2t)/2 using |k|/(|k|²−4) for |k|²≥6. Extend A by zero
off shell. Combining these estimates gives

    ||w(t)−A||₁ ≤ [E+(2t+2)B²] exp(−2t),
    |exp(4t) F_s(t) − B_K(A,A)_x| ≤ 4B [E+(2t+2)B²] exp(−2t).

The initial mean term in this bound is essential. Only the two unordered
shell pairs (±1,1,0) and (0,1,±1) can sum to K. For the first pair the
two x contributions cancel by transversality. The second pair suffices.
The leading A at (0,1,1) is ε(0,1,−1). The generated x component at
(0,1,−1) is −iε²(s+μ)/2 to second order. The two contributions are p+r
with decay denominator 2 and K−q with denominator 4. Thus

    lim exp(4t) F_s(t) / ε³ = −s−μ + R_s,     |R_s| < 0.0035

in the global regime, by the single-state version of the degree bound.
At μ=1/2 the individual limiting signs are opposite. This is a sign of an
exponentially decaying force. The amplitude A retains an integral over the
earlier nonlinear evolution.

## 5. A sustained sign difference from prescribed driving

In the steady case put f_k = |k|² u_k(0) using the four specified inputs
with μ=1/4. At equilibrium u = u(0) + Q(u,u), where Q_k = B_k/|k|² and
u(0) here denotes the prescribed Stokes field. The cubic contribution to
the K force from the signed triple is now −s(2/2+(8/3)/6) = −13s/9.
The other cubic paths have one mean and a conjugate pair of disturbances.
For outside carrier p,q,r,−p,−q,−r respectively their contributions are
0, −1/2, −1/9, −1/25, −1/10, −1/9. The pure mean interactions vanish.
This proves the common term −194/225. The mean velocity coefficient itself
is με + F_s/4. Thus the two signs drive opposing corrections to the same
Stokes mean, with different physical forcing phases.

The stationary script computes approximate fields with rounded fixed-point
iterations. It then encloses the **untruncated** equation. In the Fourier
1-norm the bilinear norm of Q is at most one by |k|≥1. Given an approximation
v with norm at most S and residual at most e, on the ball of radius R=2e
around v the map has Lipschitz constant at most 2S+2R. The script checks
2S+2R < 1/2, so the map preserves the ball and contracts there. The error
in F_s/ε³ is at most 4R/ε³ by the steady momentum balance. The residual
sums all generated frequencies including modes discarded in iteration.
All bounds use rational arithmetic with the component 1-norm as an upper
bound on Euclidean length. Using k in the conservative product keeps this
valid even for small divergence errors in the rounded field. The exact
fixed point is solenoidal. Each input has odd half-sum of coordinates.
Convolution and the factor −i ensure real coefficients at odd half-sum
and imaginary coefficients at even half-sum, as used in the integer code.

There is also an energy stability argument. The exact steady velocity has
supremum norm ≤ S+R < 1. For a smooth zero-mean perturbation v, integration
by parts and periodic Poincaré give

    (1/2) d||v||₂²/dt ≤ −(1−||u||∞) ||∇v||₂².

The steady flow is smooth by elliptic regularity (bounded velocity gives
an H¹ solution through the divergence form, then bootstrap). The perturbation
estimate ensures attraction for smooth solutions in the zero-mean class.
These weakly driven stationary flows supply a control case for testing
transport predictions. Their stability limits their relevance to sustained
turbulent motion.

## 6. Checks and boundaries

Run from the repo root with Lean 4.19 and the pinned Python environment

    bash reports/turbmom_ops/wake_proof/check_feedback.sh

The Lean file checks wavevector balance, parity, cubic path selection,
pressure-projected coefficients, the slow shell list, numerical constants
and a scaled ball inequality. The continuum estimates are written arguments.
The two-grid time integration is a numerical cross-check. The stationary
enclosures use a separate rational Python implementation.

| ε | s | Cubic steady F/ε³ | Enclosed F/ε³, rounded outwards |
| --- | ---: | ---: | ---: |
| 0.0001 | + | −2.306667 | [−2.30668, −2.30665] |
| 0.0001 | − | +0.582222 | [0.58221, 0.58224] |
| 0.02 | + | −2.306667 | [−2.30458, −2.30449] |
| 0.02 | − | +0.582222 | [0.58152, 0.58162] |

The initial 10⁻¹⁵ rounding unit gave too loose a residual to decide the
small-amplitude test. Tightening it to 10⁻²⁰ resolved the enclosure.
The second mean amplitude and stationary follow-up were chosen after the
first test. The four-mode analytic reduction uses no fitted parameter.
Its range, numerical verification, and phase-sensitive input dependence
do not establish a general turbulent closure or publication priority.

## Phase sweep fixed before higher-order evaluation

Replace s at r by exp(iφ), conjugating at −r. Keep μ=1/4. The in-phase
force divided by ε³ is −194/225 − (13/9) cos φ through cubic order.
Predict a unique zero in −0.61 < cos φ < −0.58 for ε = 10⁻⁴, with strictly
negative derivative in cos φ. Test whether a fifth-order correction and
a residual bound suffice for ε = 0.02 too. No phase data are used.

## 7. One continuous phase controls a sustained reversal

**Result.** Throughout 0 < ε ≤ 1/50, the real part of the stationary force
at K divided by ε³ is a strictly decreasing function of c = cos φ. Its
derivative is below −1. It has exactly one zero as a function of c, lying
in (−0.602, −0.592). This addresses the component in phase with the mean
driving. A quadrature component may also be present. The phase combination
is the phase of the product of the three signed input amplitudes relative
to that of the mean. It is unchanged by translating the origin.

A direct reduced predictor, with a uniform absolute error below 0.0065
in this normalization, is

    P(c,ε) = −194/225 − (13/9)c
           + ε² [154723248919/83587140000 + (6390357331/1837080000)c].

The variable c can be obtained from the forcing alone. No stresses enter.
The error bound concerns P for this family. It can be conservative near
zero, where absolute error is a more meaningful measure than relative error.

### Calculation and certificate

Expand the stationary fixed point in powers of ε. Let V_n(k,j) multiply
εⁿ (−i)^(n−1) exp(ijφ) at wavevector k. Set V_1 to the Stokes inputs
without ε, using phase labels +1 and −1 for r and −r and zero elsewhere.
For n≥2, sum over d from 1 to n−1 and over p+q=k, l+m=j,

    V_n(k,j) = |k|⁻² P_k Σ (q·V_d(p,l)) V_(n−d)(q,m).

Every coefficient is rational. The phase index satisfies |j|≤n.
At K only odd degrees occur. The real force is 4 times the real nonlinear
part of the velocity coefficient. At degree n its phase dependence is a
sum of cos(jφ), with sign (−1)^((n−1)/2). For degree at most five only
j=0,±1 can reach K, by the signed-count constraints. This gives the two
coefficients of P by direct convolution.

For the tail use the sum of Euclidean Fourier coefficient norms over k,
phase labels and degrees, weighted by (3ε/2)ⁿ. Convolution is bounded by
the product of norms because the degree weights multiply. The stationary
bilinear map Q has norm at most one. Let V consist of degrees 1 to 6.
Bound its weighted norm S using the component 1-norm. Bound its residual
e by summing products of the degree norms for every ordered pair whose
degrees sum to at least seven. All lower orders cancel by construction.
In this space the fixed point lies within R = 2e/(1−2S) because the code
checks e + (2S+R)R ≤ R and 2(S+R)<1. The missing coefficients start at
degree seven by the recurrence. Convergence in this space supplies smooth
fields by finite linear growth of the frequency support in n and geometric
decay on returning to the physical amplitude.

For the physical in-phase force the omitted terms therefore total at most

    E = 4R / [(3/2)⁷ ε³].

The derivative of cos(jφ) with respect to c has magnitude at most j² by
the Chebyshev identity and |sin(jφ)| ≤ |j sin φ|, including the endpoint
limits. Since n²/(3/2)ⁿ decreases for n≥7, the derivative error is at most
49E. Both error bounds attain their largest estimates at ε=1/50 because
e/ε³ and S are sums of nonnegative powers with nonnegative coefficients.
At that endpoint E < 0.0065 and 49E < 0.32. The retained slope and the
values at both proposed bracket endpoints are affine in ε². Testing them
at ε=0 and ε=1/50 with the worst tail bounds proves the uniform statement.
All arithmetic in [the check](../../../validation/turbmom_force_phase.py)
up to display formatting uses rational numbers.

This gives a sufficient phase input and an error-controlled prediction in
a restricted periodic problem. It leaves open how to infer the relevant
phase statistics when turbulence generates them internally. The steady
states here are energetically stable, the forcing phases are specified,
and the calculation uses a smallness bound. No benchmark credit is claimed.

### Irreducible ambiguity with second-order inputs

An observer with only the mean and two-point statistics of the forcing
must return a common answer for φ=0 and φ=π. By the triangle inequality its
largest error on that pair is at least half the true separation. The
uniform approximation gives a lower bound

    13/9 − (6390357331/1837080000)/2500 − 0.0065 > 1.436

in normalized force units. With the signed triple phase supplied, P has
error below 0.0065. Both bounds refer to precisely the same observable
and amplitude range. This does not bound a solver given the complete
deterministic forcing. Lean checks the endpoint arithmetic and derivative
weight inequality. The coefficient recurrence and residual check are in
Python, and the functional analysis is written out above.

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
- The paired stationary flows have different deterministic forcing; they are laminar and energy-stable. What survives:
  with only the mean and two-point forcing statistics as inputs, the worst-case error on this family is at least 1.436
  (normalized). This does not apply to a rule given the full forcing.
