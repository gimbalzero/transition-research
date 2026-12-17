<!-- Verbatim report of a read-only repository audit subagent, 2026-12-17. -->

## Solver audit, turbmom (read only, nothing changed; flow3d_rans.py skipped)

### Table
| Solver | Equations / flows / models | Discretisation, grid | Method, linear solve, stop test | Verification (logs) | Feeds |
|---|---|---|---|---|---|
| `rans1d.solve` (+principle, unify closures) | 1-D (1+ν_t)S=τ; channel, pipe, open channel, Couette | trapezoid U; geometric grid, y1+ 0.05, n 600 (ratio about 1.02) | Picard with relax ½, cap 200, abs tol 1e-10 (`rans1d.py:33-64`) | R106: wall cells within 0.01% (`turbmom_r106_verdict.log:9-31`) | Result 61 wall rows, ladder |
| `sigma.parallel` / `parallel_komega` | same flows plus KKH two-wall; Principle, k-ω06 with limiter | FV, harmonic faces; grid as above, kkh cosine 1201 | local pseudo-time, tridiagonal banded solve; caps 2e5 / 6e4 | R106 CONVERGED; ladder 2-grid checks | Principle wall rows, KKH |
| `komega.solve`, `sa.solve` | 1-D k-ω 1988/2006 (**no stress limiter**), SA-noft2 | rans1d.grid n 400; ω=6ν/(βy1²) at node 1 | implicit pseudo-time, banded; tol 1e-10 / 1e-12 | Rw (y1+ 0.025, n 799): k-ω channel186 6.5757 vs 6.576; TMR channel at Re_τ 1e6: U_c/U_b exact, U+ +1.2 to +1.6% (`baseline_verification.md:165-166`) | k-ω and S-A wall rows |
| `bl.march` | 2-D thin layer; ZPG/APG BL; SA, stress-length, Result 61 | backward Euler in x (1st order), 2nd order in y; `make_grid` 320 pts, y1 0.3ν/U (`bl.py:31`); C_f from one-sided u[1]-u[0] | Picard cap 40, abs 1e-9, silent; v lagged one station | V9 S-A ZPG: +4.1% at dx 0.02 vs +0.7% at 0.005 against TMR | S-A and Result 61 BL rows |
| `sigma.march` | BL, wake, mixing layer, wall jet, jets; Principle, k-ω06, SA | 1st-order upwind v·∂y (`sigma.py:96`), BE in x; fixed y grid or ×1.5 remesh | Picard cap 50, 1e-8, silent | V10 k-ω ZPG +0.1 to +0.7% vs TMR | Principle/k-ω BL, all marched free-shear rows |
| `sigma.similarity`, `mixing_layer_sim/kl`, `unify.symmetric/mixing_layer`, `freeshear` | self-similar jets, wakes, mixing layers | uniform ξ/η, 1st-order upwind; mixing layers extrapolated at order 1 | outer Picard/pseudo-time; brentq; node reads `unify.py:161,172,249` | V1 S-A jet +0.3%; V5/V7 k-ω −0.4/−0.1%; **V6 k-ω round jet −2.5%, untraced**; S-A similarity cycles 37-76% (V2/V3) | free-shear rows |
| `walljet.march` | wall jet, Result 61 | as bl; ym read at a node (`walljet.py:21`) | cap 40, hit on 5546/6222 steps | value moves 13% with the cap; S converges to 0.0586, not 0.0671 (`r61_gridcheck.md`) | wall-jet rows (counted failed) |
| `klbl`, `klwidth`, `cpflow` | k-L rule (K-series): BL, channel, pipe, annulus, Couette-Poiseuille | tanh / geometric; cpflow ownership frozen at iteration 300 | Picard; `converged` flag thrown away by the scorer (`scorecard.py:916,919`) | R106 converged in 55-68 iterations | K columns |
| `duct`, `compressible*`, `rotcurv`, `nonlocal_stress` | square duct, variable-property channel and pipe, rotation | FD; duct |∇U| from one-sided differences | relaxed Picard | R93: the patch and to-the-wall solvers differ by up to 2.4 points in U_b | off the bar |
| `rans2d` (+`_fast`, `_ckpt`) | 2-D steady RANS, Cartesian MAC; SA, k-ω06 | FV; momentum 1st-order upwind plus deferred van Leer (1st order next to walls); **turbulence 1st order** | Picard coupled u-v-p, SuperLU or LU-preconditioned GMRES, Anderson, guard | Poiseuille order 1.96; TMR plate C_f −0.2%; step x_r 6.11 (+0.7% vs CFL3D), **order 0.44, not asymptotic** | separated step (R114) |
| `rans2d_curv`, `rans2d_airfoil` | curvilinear, Rhie-Chow; hump, hill, NACA 4412 | as above | same; LU is 90-95% of the cost | Kovasznay u order 2.04, p order 1.4; hump separation +0.09%, reattachment +0.10% vs CFL3D; NACA: 225x65 diverges | hump, hill |
| `rolls`, `rolls_steady` | 2D-3C roll stability, steady states | FD in y, spectral in z | PTC with a coloured FD Jacobian, splu | manufactured error ratio 3-5.5; operator 4.02 | D81 only |
| `flow3d` | 3-D DNS, channel and Couette | Fourier-Chebyshev, 3/2 dealiasing, KMM v-η form, RK3/CN | influence matrix | TS growth rate rel 4.5e-7; Ra_c rel −6.3e-8; resume bit-identical | stage-2 host |

Every hot path is vectorised over the grid. The Python loops are over iterations, steps and modes, plus the FD Jacobian loops in `rolls_steady.py:54-60`. Timings:
- rans2d at TMR level 2: 5.1 s per iteration by default, about 1.0 s with the fast path.
- rans2d_curv: 0.3 s per iteration at 205x55 and 1.0 s at 409x109.
- S-A ZPG at dx 0.005 with caps ×10: 14,892 s (R116).
- Full scorecard: 21 min (lessons item 7).
- The row cache is opt-in and is bypassed in verification (`infra_speed.md`).

### Ranked weaknesses that could make a verdict wrong
1. **Wall rows (26-row ladder; the 1-2% drag differences between models).** These are numerically safe: refining the grid moves them by at most 0.02%. Two things are untested:
   - There is no published S-A or k-ω value at any benchmark wall row. The only external check is the TMR channel at Re_τ 1e6, which shows a 1.2-1.6% offset in U+. That offset is put down to compressibility and spatial development, but this is not shown; if it were real it would be about 2.6% in C_f.
   - `komega.solve` labels itself 2006 but has no limiter.
2. **The 2% convergence line is as large as the differences being ranked.**
   - R115: 10 of the Principle's 17 APG passes lie within 2% of a band edge.
   - R116: the order is decided by GCI, but the S-A runs with caps ×10 still end at the cap, so the iteration uncertainty is not a bound. 8 cells are undecided, and the margin over k-ω is 1.59 points (about two cells). R114-R116 are PROVISIONAL.
3. **APG setup and solver mismatch on the bar.**
   - The bar uses R113 with F8 off. In that reading the inflow over-speed biases the Principle's C_f by 1.2-7.2 points and makes `sigma.march` steps 16-25× too large. The two marchers run at resolutions about 300× apart (R115).
   - S-A runs on `bl.march` while the Principle and k-ω run on `sigma.march`. For one law the two marchers differ by 2-4 points (lessons #25).
   - The ladder's own reading says the textbook baseline's boundary-layer count is 18 at the bar's grid against 22 at the ladder's grid (`turbmom_ladder.log:197-202`; the grids differ).
4. **Step error.** With the default dx 0.02, S-A ZPG C_f carries about +3.4% of step error (V9). F1 fixes it only as an option; backward Euler in x is first order.
5. **k-ω wall condition in 2-D.** C_f moves −4.7%, −2.2% and −1.2% at y1+ 0.25, 0.125 and 0.05 (`rans2d.md:68-74`). The step x_r moves +6.58% between grids at median y1+ 0.12-0.26, and the hump diverges.
6. **Free shear.**
   - S-A similarity does not converge.
   - The k-ω round jet is −2.5% against Wilcox, untraced.
   - Mixing layers are first order with an observed order of about 0.6; Result 61's moves −14% at n 2401.
   - Node reads remain in `unify.py`.
7. **Wall jet.** The march is unconverged (13% sensitivity to the cap), and the ym node read costs 3.4% per node.
8. **Separated flows.**
   - The S-A step stops at its cap (dvel 1.6e-4).
   - The hill grid is our own, with no code reference.
   - There is no URANS for the cylinder.
   - Turbulence convection is first order.
9. **Scorer gaps** (`numerics_inventory.md`).
   - Marched rows never report a cap hit.
   - The † check refines only dx, never the y grid.
   - The K-series `conv` flag is discarded.
