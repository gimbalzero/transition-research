# D51 audit: is the strict ratio bound sharp?

Pinned source: `f1c0921`. Standing queue item 7.

Replay the committed D51 check. Independently examine the gap above one using
the same scaled eddy viscosity in both jets,
`N_e(xi) = e + max(1 - xi, 0)^2`. The paper prediction to check is that
both spreading rates divided by `sqrt(e)` approach `4 log(2) / pi` and thus
the ratio approaches one. Verify the family's class hypotheses, then check the
limit by half-width shooting at two numerical tolerances. No measured profiles,
held-out cases, or calibration are used.

Also verify the analytic rescaling consequence: with the common multiplier
`0.101 / (sqrt(e) * (4 log(2) / pi))`, both rates must approach 0.101, an
interior point in the overlap of their individual scorecard bands. The
multiplier is prescribed by the asymptote and used identically for both
geometries, with no numerical root or flow data used to choose it.

## Finding

D51's strict lower bound is sharp. The infimum of the round-to-plane ratio
over its class is 1, including when both individual spreading rates are
required to lie strictly inside their committed bands. Every member still
fails the ratio row. The construction uses only the similarity equations and
an outward nonincreasing viscosity shape.

## Class membership and half-width solutions

Use D51 §§2, 4 and 5 for the similarity equations, class and ordering proof.
For e > 0 set T(xi, f, p) = N_e(xi) p. This is continuous and strictly
increasing and unbounded in p, is nonincreasing in xi at fixed p, and has
the regular axis form with m = 1 and N_0 = 1 + e.

Write W_p = F/2 and W_r = G/xi, where F(xi) is the integral of f from 0 to xi
and G(xi) is the integral of s f(s) on that interval. For either geometry,

    (log f)' = -S W / N_e,    f(0) = 1.

Define W_r(0) = 0. For fixed e the integral formulation for log f has a
locally Lipschitz right-hand side as a Volterra equation. In the round case
the difference in G/xi between two profiles is bounded by xi/2 times their
sup-norm difference on [0, xi]. This also controls the axis. Picard iteration
and continuation give uniqueness and continuous dependence on S over finite
intervals, since 0 < f <= 1 and 0 <= W <= xi/2. For S > 0 the profile decreases
strictly away from the axis. Past xi = 1, N_e = e and each integral is
bounded below by its positive value at 1. Even in the round case the resulting
logarithmic divergence of the accumulated decay forces a finite half-width.
The inverse X(q) for 0 <= q <= 1/2 depends uniformly continuously on S locally
about any positive S. Indeed, take a finite interval that extends past the
half-width for S and nearby values, and use uniform profile convergence and
continuity of the strictly monotone inverse on the compact defect range.
R(q) = S W(X(q)) inherits uniform continuity there. These facts verify (W)
for this family.

At S = 0, f(1) = 1. If f(1) >= 1/2, both weights are at least xi/4 on [0, 1].
The integrated equation then gives -log f(1) >= (S/4) times the integral of
xi/N_e on [0, 1], which exceeds log 2 for sufficiently large S. Continuity
therefore supplies a positive shooting rate with f(1) = 1/2 in each geometry.
The estimates below apply to any such rates.

## The limit

On [0, 1] for a half-width solution,

    xi/4 <= W <= xi/2,
    log 2 = S integral_0^1 W(xi)/N_e(xi) dxi.

The integral of xi/N_e equals
`atan(1/sqrt(e))/sqrt(e) - log((1+e)/e)/2`, which is asymptotic to
pi/(2 sqrt(e)). It follows that S is of order sqrt(e). At every fixed xi < 1
the integral of W/N_e up to xi stays bounded, so f(xi) tends to 1. Dominated
convergence gives L1 convergence of f to 1. Both weights converge uniformly on
[0, 1] to xi/2. For the round weight this follows from s/xi <= 1 inside G/xi.

The measure sqrt(e) dxi/N_e(xi) on [0, 1] has total mass
atan(1/sqrt(e)), and its mass on every interval [0, 1 - delta] tends to zero.
It therefore converges weakly to mass pi/2 at xi = 1. Combining this with the
uniform weight limit gives

    sqrt(e) integral_0^1 W / N_e dxi -> pi/4,
    S_p / sqrt(e), S_r / sqrt(e) -> 4 log(2) / pi,
    S_r / S_p -> 1.

D51's strict inequality for every e > 0 then gives infimum 1, unattained.
D51 §3 gives the exact homogeneity under a common multiplier on T. With the
prescribed common multiplier above, both rates converge to 0.101 and the ratio
is unchanged. Since 0.101 lies inside both committed individual bands
(plane 0.100–0.110, round 0.086–0.102), sufficiently small e satisfies both
individual bands with arbitrarily small positive ratio excess. This uses
only the band overlap and the analytical homogeneity. The selected interior
point is for this existence argument and carries no predictive calibration.

## Replay and scope

The original `validation/turbmom_d51_cmono.py` replay passed. The companion
`validation/turbmom_d51_sharp_ratio.py` solves for the half-width at two
tolerances after the change of variables
`xi = 1 + sqrt(e) tan(t)`, which regularizes the concentrated reciprocal
viscosity in the log-profile equation. At e = 1e-10, the rescaled rates are
0.1010120 and 0.1010158, and the ratio excess is 3.726e-5. The two tolerances
agree within 1e-8 on the normalized rates and ratio excess.

The limit relies on a family with an increasingly sharp concentration of
reciprocal viscosity at the half-width. It establishes sharpness of the stated
class bound. A uniform bound on viscosity contrast or a further profile
constraint would define a different class open to a separate audit. This adds
no evidence for a predictive turbulence law and does not change the scorecard.
