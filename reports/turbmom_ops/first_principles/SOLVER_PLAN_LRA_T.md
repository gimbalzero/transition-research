# Solver plan: LRA-T in the log layer (owner sandbox, screen-grade)

Owner decision, 2026-12-14: "You have my permission to do anything you want." Long runs are allowed again. The
project rules still apply:
- freeze before solving;
- the judge on the derivation;
- two resolutions agreeing within 2%;
- every reported number has a committed log.

## Unknowns, in log-layer similarity variables
Half-space y > 0 (log layer, h -> infinity), inviscid. Horizontal wavevector k (cos theta, sin theta).
Velocity unit u_tau/kappa, length unit 1/k, xi = k y, tau_hat = (u_tau/kappa) k tau. Then U' tau = tau_hat/xi,
and no parameter is left.
- One-time spectral density: R(k; y, y') = (u_tau/kappa)^2 k^-2 r(theta; xi, xi'), a 3x3 tensor.
- Response: G(k; y, y'; tau) = k g(theta; xi, xi'; tau_hat).
- Two-time correlation, by A2': q = g r.
- Stress: -<uv> = (u_tau/kappa)^2 I, with I = -int dtheta int dxi/xi r_12(theta; xi, xi). Then E-a gives
  **kappa = sqrt(I)**.

## Equations solved
- One-time, stationary: L r + r L^dagger + T[q, g] + T^dagger = 0.
  - L is the Eulerian inviscid Orr-Sommerfeld/Squire operator with U' = 1/xi (DERIV_CHANNEL_CLOSURE E-b).
  - T is the LRA triad transfer (fp40 form, energy-conserving).
- Response: d g/d tau_hat = L^Lag g + S1 + S2 + S3 + S4 + S5 + M, with F1-F4 inside M (DERIV_LRA_T 8.6).
- Triad coupling: a mode beta = e_theta - alpha has magnitude |beta| and angle theta_beta. Its fields are
  r(theta_beta; |beta| xi, |beta| xi'), which is self-similarity. So every triad needs only interpolation in xi on
  one table per angle.

## Grids, first pass
- xi in [1e-3, 1e3]: rational-Chebyshev map, N_xi = 24 (fine pass 32).
- theta: N_theta = 8 over [0, pi), using reflection symmetry (fine pass 12).
- tau_hat: mapped Chebyshev on [0, infinity), N_tau = 12 (fine pass 16).
- alpha: log-magnitude 24 x angle 16 (fine pass 32 x 24).

Cost estimate: about 1e11 flops per fixed-point sweep, i.e. minutes per sweep in numpy. With Anderson-accelerated
iteration (50-150 sweeps), a pass takes hours. **The cost is to be measured on the coarse pass before any
commitment.**

## Build order: each module has an exact test, and nothing is solved before all pass
1. Grid, mapped differentiation and quadrature, and the self-similar interpolation (tests: polynomial exactness;
   rescaling identity).
2. L, L^Lag and the Neumann Leray projector on the half-line (tests: fp37/fp38 identities, reused).
3. Triad transfer T (tests: energy conservation as fp40; homogeneous k^-5/3 limit at large xi gives K_o = 1.72
   with the LRA g).
4. S1 on the wall grid (tests: the large-xi limit equals the homogeneous closed form of fp44; the isotropic limit
   recovers the fpD1 response).
5. S2-S5 and M (tests: large-xi limits against fp41 forms; scale counting of 8.8 checked numerically by rescaling).
6. Fixed-point driver with realizability monitor (smallest eigenvalue of r).
7. **Freeze, written before step 6 is run on the physical problem:**
   - kappa predicted; band against committed data only (data/superpipe_mckeon2004: 0.421 +- 0.002; add a committed
     channel source);
   - numerical error from the coarse/fine pair;
   - rival runs: (a) plain YIK LRA (S2-S5 and M off); (b) the A2'-free history-source closure; (c) the outer-cut
     test (xi_max doubled).

## Rivals, and what each would mean
- The kappa of LRA-T within the band, and of plain LRA outside it: the shear terms matter, and the closure works.
- Both inside the band: the test does not separate them, and the shear terms are not shown to matter.
- LRA-T outside the band: A1 (second order at S tau ~ 1) or A2' breaks. The H rival tells which.
- No realizable fixed point: A1 fails outright. Name it, and stop.

## Progress (2026-12-14)
- Module 1, grid (fp45): PASS.
- Module 2, operators and RDT (fp46): PASS.
- Module 3, fast transfer (fp47): PASS. It equals the dense vertex to 9e-16, and energy conservation converges
  spectrally.
- Similarity layer (fp48): PASS. R to 5e-8 and G to 1e-5 at n = 48.
- Assembly with advection phases (fp49): PASS. Single-triad energy rate 3e-3 -> 1e-5 -> 8e-7 for n = 24, 32, 40.
  Design rule found by this test:
  - every interpolated mode is re-projected with its own walled projector;
  - for G this happens after the Lagrangian-to-Eulerian phase conversion.
  Without it, energy conservation fails at the size of the angle interpolation error.
- Cost (measured, 4 cores): one triad was 5.1 s at n = 32, N_tau = 10. An unoptimised three-operand einsum in the
  mode build caused it. After matmul there, and the vectorised transfer (fp50, equal to the loop reference to 6e-16),
  it is 0.058 s, so about 5 minutes per T sweep at the first-pass alpha grid. fp49 reproduces unchanged.
- Alpha-quadrature (lra_t/quad.py, fp51): the half-plane p.k < 1/2 with both orders, polar Gauss-Legendre in psi and
  ln rho, two arcs.
- S1 on the wall grid (fp52): PASS.
  - The pairing identity holds to 5e-16.
  - The homogeneous-limit error falls as sigma^-2.
- The triad homogeneous limit (fp57): PASS. Noise and damping match the 3D single-triad formulas as the window grows.
- Galilean invariance (fp56): PASS, after the table-convention fix (output-side phase only).
- Channel kappa target (fp53): 0.382 (0.380-0.392) at Re_tau = 4179.
- Rival (a) as frozen in 8.9: FAIL. The shear term in X makes the response grow (fp55; A1).
- Rival (a'), YIK-type: blocked by near-wall resolution (DERIV 8.10).
  - The near-wall rows lose their damping eddies.
  - Grid-scale growing directions at xi_1 have rates ~ 1/xi_1.
- Next (paper first):
  - the sub-grid asymptotic closure for |q| > 1/xi_1 on the near-wall rows;
  - a similarity-preserving treatment of the wall singularity;
  - the K_o limit;
  - then the freeze of (a').
- Superseded plan line: "the response terms S1-S5 and M (module 4-5); the response terms S1-S5 and M (module 4-5); then the freeze.

## Next design (paper first, not started): a logarithmic height coordinate
Why (DERIV 8.10):
- Near the wall both the shear and the local eddy damping scale like 1/y, so each mode should behave as a power law,
  r ~ xi^alpha as xi -> 0.
- The mapped Chebyshev grid resolves power laws poorly at xi = 0 and puts a node at the singular point (U = -infinity).

The proposal:
- Use s = ln xi on [s_min, s_max], where U = s is linear and the wall sits at s = -infinity.
- At both ends, impose power-law asymptotics derived from the near-wall and far-field limits of the closed equations,
  instead of a wall node.

Before any code:
- Derive the near-wall limit equations; they give alpha and the matching conditions.
- Show that the eddies with |q| y = O(1) are then resolved on every row: in s, a mode q at row y sits at
  s_q = s + ln|q|, a uniform shift.
- Re-run the judge.

Status: started 2026-12-13, 23:40 EST; the owner's window runs to about 22:53 EST on 2026-12-14.
