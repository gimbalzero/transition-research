# SU2 numerics diagnostics on the TMR 3-D bump, 28 160-cell grid (L9), 2026-12-21 (unscored, screen-grade)

Why: the frozen plan (ac19a16) numerics (Roe, unlimited 2nd-order MUSCL, weighted-least-squares gradients, implicit Euler,
retry ladder CFL 50 / 20 / 10) did not converge in 3-D. Ladder attempts seen before they were stopped (runs deleted, none
scored): L9 SA CFL 50 NaN at iteration 500, CFL 20 wandering (rms[Rho] -0.9..-1.7, C_D 4e-3..3e-2, C_L -1.8..+1.3) through 5500
iterations; L17 SST NaN at CFL 50 and CFL 20; L17 k-omega NaN at CFL 50 and C_D -2.8 at CFL 20; L17 SA CFL 50 C_D 2.2e-2 after
500 iterations (not followed further). Published L9 SA values for reading the table: C_D 5.17e-3 | 5.23e-3 (CFL3D | FUN3D),
C_L 2.35e-2 | 2.44e-2. All runs below: SA, CFL 20, lin 8, 1000-3000 iterations from uniform flow, serial, same mesh.
(Values at the last iteration; "res" = rms[Rho] at the end, the unit is log10.)

| Variant | res | C_D | C_L | verdict |
|---|---|---|---|---|
| plan numerics (WLS, unlimited MUSCL), CFL 5 | -0.5 | oscillates 1.6e-3..5.5e-2 | +-4 | does not converge, not a CFL effect |
| first order (MUSCL off), CFL 20 | -5.9 (1000 it) | 2.29e-2 | 2.29e-2 | converges; C_D 4x the published value |
| Green-Gauss, unlimited, CFL 20 | -3.5 | 2.8e-3..5.8e-3 (limit cycle) | 0.021..0.029 | no convergence, mean near published |
| Green-Gauss, unlimited, CFL 50 | blows up | | | |
| GG + UMUSCL kappa 1/3 or 1/2 (TMR codes' values), unlimited | -3.0..-4.0 | 3.5e-3 | 0.025-0.026 | limit cycle |
| WLS + kappa 1/3 | -1.8 | 6.9e-3 | -0.14 | no |
| first-order start then 2nd order GG | -3.5 | 2.4e-3..5.6e-3 | 0.01..0.029 | limit cycle |
| GG + Venkatakrishnan K = 0.05 | -6.40 | 6.97e-3 | 0.0262 | converges; C_D +34% vs published |
| GG + Venkat K = 5 | -6.32 | 5.53e-3 (still falling slowly) | 0.0265 | converges; C_D +6%, C_L +9% |
| GG + Venkat K = 50 | -5.04 | 3.97e-3 | 0.0265 | converges slower |
| GG + Venkat K = 500 | -3.9 | 3.4e-3..4.5e-3 | 0.018..0.027 | limit cycle |
| WLS + Venkat K = 0.05 | -4.8 | 7.03e-3 | 0.0259 | converges less well than GG |
Same logic on k-omega and SST at L9, unlimited GG, CFL 20: limit cycles of the same kind (C_D 1e-3..1e-2), no NaN.

Reading: the unlimited second-order scheme of the plan limit-cycles on this 3-D mesh; the Venkatakrishnan limiter
removes it. C_D at L9 depends strongly on the limiter strength (3.4e-3 to 7e-3 across K), so any limiter choice must be fixed
on a convergence rule, not on the published values. Candidate rule: GG gradients, Venkatakrishnan, the largest K of
{0.05, 5, 50, 500} for which L9 SA reaches 6 orders in 3000 iterations: K = 5. The L9 values above were seen when choosing this.
