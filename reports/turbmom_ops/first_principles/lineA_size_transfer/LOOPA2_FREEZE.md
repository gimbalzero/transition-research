# LOOPA2: homogeneous shear with the triad pair-exchange hand-over (derivation and freeze)

Sandbox line A, 2026-12-13. Screen-grade. Written and pushed before `fpA2_shear_triad.py` exists. **Not blind:** the
targets below were all seen in earlier loops, and LOOP13's failure (growth 0.038, `P/eps` 1.25, shear-stress share
0.095) was seen before this model was written.

## What LOOPA1 established (isotropic theory only, log `fpA1_isotropic_checks.log`, commit of that log)

The LRA energy equation is a sum of two-body exchanges between two legs of a triangle with the third as catalyst.
With the LRA response function (kernel factor `c = 2`, now fixed independently by reproducing `K_o = 1.7223`) and a
Kolmogorov catalyst spectrum: gross upward flux `2.24 eps`, gross downward `1.24 eps`; with catalysts larger than a
quarter of the parent's wavenumber, 30% of the events land at larger size, 90% change the size by less than a factor
`e^0.5` and 83% land within 45 degrees of the parent direction; the event rate grows without bound (as `chi^(-2/3)`)
as smaller catalysts are admitted while the flux they carry vanishes (as `chi^(4/3)`). So LOOP13's assumption A2
(every event forward by a fixed factor 2, direction forgotten) is **not** what the closure implies.

## Derivation of the event with polarisation

Exact (kinematics of one triangle `k = p + q`): all three wave vectors lie in one plane, so the three modes form a
two-dimensional, three-component flow. Write each mode's velocity as an in-plane part (amplitude `alpha`, along
`n x khat`, `n` the unit normal `phat x qhat / |phat x qhat|`) and an out-of-plane part (`beta`, along `n`). From
`du(k)/dt = -i [(k.u(q)) P(k) u(p) + (k.u(p)) P(k) u(q)]`, with `D = q / sin(angle between k and p)`:

    d beta_k / dt  = -i [ (k.e_q) alpha_q beta_p + (k.e_p) alpha_p beta_q ],      (k.e_q)^2 = (k p / D)^2
    d alpha_k / dt = -i A_k alpha_p alpha_q,                                       A_k = (q^2 - p^2) sin(gamma) / k

(the out-of-plane part is advected as a passive scalar by the in-plane part; the in-plane part is a two-dimensional
triad). Borrowed (the quasi-normal step with relaxation time `theta`, as in LOOPA1): for a three-mode system
`dx_k/dt = A_k x_p x_q` the closure gives `d<|x_k|^2>/dt = 2 theta A_k (A_k X_p X_q + A_p X_q X_k + A_q X_p X_k)`.
Consequences, with the catalyst's in-plane energy density `U(q)` and the parent's covariance in the triangle basis
(`C_aa` in-plane, `C_bb` out-of-plane, `C_ab` cross):

- S (out-of-plane): `C_bb` passes from `p` to `k` at rate `2 theta U(q) (k p / D)^2`, always positive; the daughter is
  polarised along `n`.
- V (in-plane): `C_aa` passes from `p` to `k` at rate `-2 theta U(q) A_k A_p = 2 theta U(q) (p^2 - q^2)(k^2 - q^2)/D^2`,
  negative when the catalyst is the middle leg; the daughter is polarised in the plane, normal to `k`.
- X (cross-correlation; not an energy, so not conserved): the parent's `C_ab` is lost at the mean of the S and V rates
  and reappears at `k` multiplied by `2 theta U(q) A_k (k.e_q) = 2 theta U(q) k p (p^2 - q^2)/D^2`.

Self-consistency: `(k p)^2 + (p^2 - q^2)(k^2 - q^2) = 2 k p D^2 (x y + z^3)`, so for an unpolarised parent S + V is the
LOOPA1 kernel; and the loss summed over catalyst directions is the same scalar rate for every polarisation. For
catalysts much larger in size than the parent (`q << p`) the three coefficients become equal: the daughter is the
parent, carried a small step in wave vector with its polarisation rigidly transported.

In the units of LOOPA1 (`p = 1`, `k = rho`, `q = s`, catalyst polar angle `gamma`, azimuth `alpha`), per
`d(ln s) d(cos gamma) d(alpha)/(2 pi)` the daughter covariance is created at the rate

    K_o Theta rho s^(-2/3) [ a_S C_bb n n + a_V C_aa e_k e_k + a_X C_ab (e_k n + n e_k) ],
    a_S = sin^2(gamma)/rho,   a_V = (1 - s^2)(rho^2 - s^2) sin^2(gamma)/rho^3,   a_X = (1 - s^2) sin^2(gamma)/rho^2,

and the parent covariance is lost at the scalar rate `eta0 = integral of K_o Theta (a_S + a_V)/2 rho s^(-2/3)`.

## The model (no number fitted; nothing taken from shear data)

Exact: each mode's wave vector and velocity follow the rapid-distortion equations for unit shear (as in LOOP13, operator
imported from `fp9_curved_predict.py`), now started from a definite direction and polarisation.
Borrowed, parameter-free: `K_o = 1.72`, the LRA response function (`c = 2`), the triangle coefficients above.
Closure assumptions (each could be wrong):
- C1. Markov step: single-time spectra vary slowly over a response time (LOOPA1).
- C2. The catalyst is an isotropic Kolmogorov spectrum `K_o eps^(2/3) q^(-5/3)` at every size, with `eps` the flux
  leaving through the smallest sizes. The energy-containing, anisotropic eddies therefore catalyse nothing in this
  model, and the hand-over is linear in the tracked energy. (Replaces LOOP13's A2 to A4.)
- C3. The mean shear does not alter `theta` (no rapid term in the triple-correlation relaxation).
- C4. Because rates may be negative (V), the model is a signed linear transfer, not a probabilistic replacement.
  Negative energy in some cell is possible and is reported.
Self-similar state as in LOOP13: scaled wavenumber `kappa = k eps^(1/2) S^(-3/2)`, loss rate `eta0 kappa^(2/3)`, growth
rate `lam` fixed by the stationarity of the birth distribution (dominant eigenvalue one), now a distribution over size,
direction and polarisation; flux out of the top normalised to `eps`.

## Frozen numerics

- Catalyst sizes `s` from `chi` to 32 (the net rate beyond is 0.006 of 3.4 and is dropped). Catalysts below `chi` are
  lumped onto the shell `s = chi` with the weight that preserves the second moment of the step (`0.75 chi^(-2/3)` per
  unit of the shell's own density). Scored: `chi = 0.25`. Quadrature: three points per size bin in `ln s`, 24 Gauss
  points in `cos gamma`, 24 in azimuth.
- Directions 16 x 32 (as LOOP13), deposits to the nearest direction with the tensor rotated by the minimal rotation
  (trace-preserving); size bins `0.1725` wide (as LOOP13) from `kappa = 1e-3` to `1e3` with linear weights;
  time step 0.02 to `t = 200`; analytic inertial tail above the top bin added as isotropic energy.
- Growth-rate grid 0.02 to 0.30 then root-finding, as LOOP13.

## Criterion (all must hold for PASS; targets and limits identical to LOOP13)

- Self-checks: (T1) the S, V, X coefficients against the full tensor contraction of the closure for random triangles
  and random parent polarisation, relative error < 1e-10; (T2) the discrete kernel conserves the trace for each parent
  to 1e-6; the identity `lam = 2(-uv/q^2) - 2 eps/(S q^2)` within 2%; compensated spectrum over `50 < kappa < 300`
  equal to `K_o` within 5%; energy arriving below the bottom bin under 0.1%; the dominant eigenvalue real.
- Convergence, each changing `P/eps` by less than 2%: (a) half bin width; (b) 24 x 48 directions with half the time
  step; (c) `chi = 0.125` on the grid of (b) with half bin width. A check that cannot be run counts as failed.
- `P/eps` in [1.3, 1.9]; each of `uu, vv, ww, -uv` over `q^2` within 20% of 0.552, 0.160, 0.280, 0.156.

Reported, not scored: the EDQNM relaxation time with `mu` fixed by `K_o = 1.72` (LOOPA1 S2) in place of the LRA one;
the most negative cell energy relative to the largest; the spectrum and the size of the energy peak; `chi = 0.5`.
If no growth rate satisfies stationarity, FAIL. The outcome goes in `NOTES_A.md` with the assumption that broke.
