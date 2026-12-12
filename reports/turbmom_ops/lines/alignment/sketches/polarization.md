# Stationary alignment transport audition (screen-grade, no slot claimed)

Requested by coordinator on 2026-12-12, base b0c43c6. Target L9, Couette
drag. R9 requires the final rule to supply every turbulence input. This is
a necessary-condition test with DNS supplied to the equation, never a
scored rule or a held-out test. No solver run. Keep the lines benched.

## Foundation and prior work

The phase results motivate keeping a signed cross-correlation independently
of energy. The Reynolds correlation is an integrated, amplitude-weighted
alignment, not the three-wave phase itself. Use a transported normalized
off-diagonal entry of the covariance tensor. Unlike prescribing a constant
correlation (parent screen in RESTART), a stress lag, or D52's local
stress/k link, its production depends on both polarizations and saturates
at perfect alignment. Related baselines are the stress transport of
Launder1975 (papers.md), R67's stress/normal-variance screen, and I17's
pressure redistribution. No priority claimed.

## Exact reduction

Take statistically stationary plane Couette flow, mean gradient S=dU/dy,
streamwise and normal variances X,Y and positive shear τ=−<uv>.
Write D for the mean material derivative. Multiplying the fluctuating
momentum equations by the velocity and averaging gives
DX=2Sτ+H_x, DY=H_y, Dτ=SY+H_t, where H includes every nonproduction term
with the sign of its respective variable. For X,Y positive let
ρ=τ/√(XY). Differentiation gives

    Dρ = S√(Y/X)(1−ρ²) + H_t/√(XY) − ρ(H_x/X + H_y/Y)/2.

Componentwise linear damping cancels exactly. Perfect alignment switches
off this production. No such cancellation is assumed for pressure or
turbulent transport.

## Hypothesis under test

A1. Replace the combined residual by −C(ε/k)ρ, C positive and common.
Independent phase resets would decorrelate the components while
preserving their variances. Taking the reset frequency proportional to
the inverse energy lifetime is a hypothesis. Pressure coupling and
cross-stream import can break it. Even with exact variances this predicts
a strict constraint since Dρ=0 in these flows. With P=Sτ the necessary
constant is

    C_req = (P/ε) k (Y/τ² − 1/X).

The RST projection is exact. A1 is the only approximation tested.
No coefficient is fitted. The retained state is realizable under the
postulated source at |ρ|=1. Off this geometry the tensor formulation,
variance and scale dynamics, wall and inlet conditions remain open.

## Test declared before calculating C_req

Use Lee & Moser 2018 (Lee2018), Reτ near 500, both box lengths.
Compare native stations nearest y/h=0.5 and 0.95, then alternate samples
of each parity. Reject the constant-rate closure if the two inferred
intervals are disjoint in both boxes on all samplings. Use independent
adverse three-standard-deviation excursions on X,Y,τ,k,P,ε. This is a
sensitivity envelope only. Require the normalized interval gap to be
stable in sign, report raw results and separately check linear
interpolation on full and half grids to 2% for central estimates.
Seen before declaration: D52 and its audit, including P/ε, earlier
τ/k comparisons, R67 summary and I17 negative. No fresh targets.

## Decision — dropped at audition

[Check](../../../../../validation/turbmom_alignment_transport.py) and
[output](../../../../../validation/turbmom_alignment_transport.log).
On the native grid the 20π box needs C=5.360 at y/h=0.500 and 2.723 at
0.956. Its adverse envelopes are [4.404,6.472] and [2.229,3.308].
The 100π box needs 5.364 and 2.878 with envelopes [4.740,6.058] and
[2.480,3.333]. The larger lower endpoint exceeds the smaller upper
endpoint by at least 33% on all six samplings. The sign is stable.
Interpolated estimates change by less than 0.05% on alternating grids.
These are station checks, not a DNS grid refinement. Both boxes share
one code and Reynolds number.

A1 fails the declared test with the true variances and energy supplied.
The missing combined term cannot be represented by a single constant
times the inverse energy lifetime times ρ in both locations. A different
mean-streamline relaxation time multiplier common to all points cannot
help since Dρ vanishes. This test cannot distinguish redistribution from
spatial transport. It does not rule out transported phase information.
No score, no derivation admission, no change to a benched line.
