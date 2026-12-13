# LOOPB5: what a newly born eddy looks like, from the nonlinear term (derivation and freeze)

Owner sandbox, line B (wall), 2026-12-13. Screen-grade. Committed and pushed before `fpB5_triad_births.py` exists.
NOT BLIND: every target below has been seen (straight-shear ratios; the slope ratio 0.465).

## Why
LOOPB2 and LOOPB4 both gave `ww = uu` under a large eddy, against a measured slope ratio 0.465. The element they
share is that a new eddy is born isotropic (random direction, random polarisation). That was assumed in LOOP2 and
never derived. Here the birth is derived.

## Derivation

Exact. For a Fourier mode `k` the nonlinear term of the Navier-Stokes equations is
`N_i(k) = -i P_ia(k) k_m sum_{p+q=k} u_m(p) u_a(q)`, `P(k) = 1 - k k^T/k^2`. A "birth" at `k` is what this term
creates there, so the covariance of the births is the covariance of `N`.

Closure Q1 (quasi-normal: fourth moments of the eddies factor into second moments; the standard step of the
direct-interaction and EDQNM families, not new). With `Phi_ij(p)` the covariance spectrum of the eddies,

    F_ij(k) = P_ia(k) P_jb(k) sum_{p+q=k} [ k_m k_n Phi_mn(p) Phi_ab(q) + k_m Phi_mb(p) k_n Phi_an(q) ] .

Consequences without further assumption:
- The first term summed over `p` with `q` ignored is `(k.R.k)`: the coupling rate of LOOP4. LOOP4 kept that factor
  for the removal and threw away the tensor it multiplies. Keeping it, a birth is the **parents' own covariance
  projected perpendicular to the new wave vector**; LOOP8's `P R P` is this with the triangle geometry ignored.
- Births are not isotropic in direction: a direction `k` receives in proportion to how strongly the existing
  eddies move along `k` and how much energy sits on the partner leg `q = k - p`.
- Isotropic eddies give isotropic births (self-check).

Closure Q2 (one size, as in every model since LOOP2): all three legs have the same length, so `p` lies on the
circle of directions at 60 degrees from `k` and `q = k - p`. `Phi` becomes the direction-resolved covariance of the
population, and the sum an integral round that circle.
Closure Q3: only the shape of `F` is used. The total energy born per unit time equals the energy removed (as before);
removal stays at the rate `3 s (n.R.n)/q^2`. So the new model has the same single number `s` as LOOP4.
Closure Q4 (wall): the birth has the vorticity given by `F` computed from the free (unblocked) amplitudes, and the
wall adds the irrotational correction at once (LOOPB1 E5). Blocking does not feed back on the population.
Selection of `s`: maximum growth in straight shear, on the grid 0.2 to 2.0 in steps of 0.1 (the LOOP4 rule, which
LOOP11 reads as the long-time outcome of straight shear).

## What is computed
Wall-free renewal problem with births `F`: iterate the stresses, `F` and the growth rate to a fixed point at each
`s`; direction grid 24 x 48 (refined 36 x 72), 1600 steps (2400) to total shear 80. Then, with that population and
the exact blocked fields of LOOPB1, the foot of the eddies as in LOOPB2: `rho(c)` at `c = 1e-3` and over the window
`c = 1.648 * (0.042 to 0.15)`.

## Self-checks (frozen)
- T1. An isotropic population gives `F` proportional to `P(k)/2` uniformly: largest deviation of any component, in
  units of the mean trace, below 2%.
- T2. With `F` replaced by the isotropic birth the code returns the LOOP4 state at `s = 0.45`
  (0.511, 0.182, 0.306, 0.127; growth rate 0.2531) within 2%.
- T3. `F` is positive semi-definite at every direction (smallest eigenvalue above -1e-6 of the mean trace).
- T4. Refinement changes each scored number by less than 2%; `s*` is interior and the same on both grids.

## Scored
- **B5-a (straight shear):** at `s*`, `uu, vv, ww, -uv` over `q^2` each within 15% of Tavoularis & Corrsin
  (0.526, 0.188, 0.287, 0.139), the LOOP10 criterion that the isotropic births passed (errors -3, -3, +7, -9%).
- **B5-b (wall):** window mean of `rho_ww / rho_uu` within 30% of 0.465.
- Each PASS only with T1-T4. Reported: the value at `c = 1e-3`; the same foot with LOOP4's isotropic births (1.03);
  the ratios at `s = 0.45`; the LOOPB4 operator with these births (uniform damping from the population's mean rate).

## Seen, rivals, weak points stated in advance
- Seen: all targets. LOOP8 (`P R P` births, no triangle geometry) gave `vv` 39% high at its `s* = 1.25` and did not
  raise the shear stress. If the triangle geometry does not change that, B5-a fails the same way.
- A streak-dominated population has its energy at `kx` near zero, where the image field is all `w`: births that
  inherit that shape could make the foot ratio **larger** than 1, the wrong way. I do not know which way it goes.
- Q2 is crude where it matters: sheared modes have grown in wavenumber and no longer form equal-sided triangles.
- A pass of B5-b could come from the streak content of straight shear seen through any anisotropic birth, not from
  this particular derivation; the LOOP8 form is the obvious rival and is not run here.
