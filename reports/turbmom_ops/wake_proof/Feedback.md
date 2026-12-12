# A phase prediction with nonlinear feedback in three dimensions

Private calculation on the periodic cube. The target is the x component of the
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
where u and v are the x and y velocities. Write Δ for plus minus minus.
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
