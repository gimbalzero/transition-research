# Solver audit (2026-12-17, owner request: "make sure we have the best, latest, extremely capable, fast, and accurate solver")

Sources:
- [inventory_2026-12-17.md](inventory_2026-12-17.md): a read-only audit of every solver in `src/turbmom/`, verbatim.
- [survey_2026-12-17.md](survey_2026-12-17.md): a web survey of the state of the art, verbatim; unverified items are
  marked there.
- Install tests run by the coordinator in this container: a scratch environment through micromamba, outside the
  pinned project `.venv`.

## Install tests (this container, 4 CPUs, no GPU)
| package | result |
|---|---|
| SU2 8.5.0, conda-forge (Python 3.11) | installs. `SU2_CFD` runs, and the `pysu2` wrapper imports (with `PYTHONPATH=<env>/bin`). Not on PyPI. LGPL-2.1. |
| Dedalus 3.0.5, conda-forge | installs and imports. GPL-3.0. |
| CFL3D (NASA, Apache-2.0) | not tried. It is Fortran, built from source. |

## What we have, judged by error size against the 1–2% drag differences we rank
| job | our solver | numerical state | verdict |
|---|---|---|---|
| 1D wall rows (26-row ladder) | `rans1d`, `sigma.parallel`, `komega`, `sa` | grid-converged to ≤ 0.02% | Numerically safe. No external reference at our rows: the only one is TMR at Re_τ 10⁶, offset 1.2–1.6% in U⁺, cause not shown. `komega.solve` is labelled 2006 but has no stress limiter. |
| 2D marched boundary layers, APG (R113–R116) | `bl.march` (S-A), `sigma.march` (Principle, k-ω) | first order in x; S-A carries about +3.4% step error at the default dx; the two marchers differ by 2–4 points for the same law; cap hits not reported | **The weakest link.** Errors here are as large as the differences between models on the bar. |
| 2D elliptic RANS (step, hump, hill, airfoil) | `rans2d*` | turbulence convection first order; step order 0.44 (not asymptotic); k-ω wall-condition sensitivity −4.7…−1.2% in C_f; NACA 225×65 diverges | Usable where checked against CFL3D (hump separation and reattachment within 0.1%, step x_r +0.7%), but not a reference code. |
| free shear (similarity and marched) | `sigma.similarity`, `unify`, `freeshear`, `walljet` | first order; S-A similarity does not converge; k-ω round jet −2.5% untraced; wall jet 13% cap-sensitive | Weak. |
| 3D time-accurate channel and Couette | `flow3d` (new) | spectral; known answers to 10⁻⁷–10⁻¹⁶ | The state of the art for this geometry (the survey agrees). Stage 2 (model host) is in progress. |
| 2D-3C rolls | `rolls`, `rolls_steady` | second-order FD; a Jacobian costs 157 s at R2 | Superseded by `flow3d` (nx = 1). |

**Owner decision, 2026-12-17:** implement this plan. Prefer community-verified tools, so that others can trust
the numbers (recorded in RESTART.md). C++ is allowed where needed: custom models compiled into SU2 from source, or our own
hot paths (owner, 2026-12-17).

## Plan (ranked by how much numerical error could move a verdict). New ingredients go behind options; nothing scored changes without the claim lane.
1. **A reference code in the container: SU2 on the TMR verification cases.**
   - Done 2026-12-17 for the flat plate, in [su2_tmr_flatplate.md](su2_tmr_flatplate.md). The criteria fixed by the
     coordinator: V1 and V2 PASS for S-A and SST; V3 FAIL for both. Every finest-grid value is within 0.5 % of CFL3D.
     The extrapolated test (0.1 %) passes only for S-A C_f. The bump-in-channel case is still to do.
   - **Coordinator decision (2026-12-17, merged bfb766d).** As frozen, SU2 is not verified to 0.1 % extrapolated, and
     that stays on record as a FAIL.
     - It is adopted as a referee at the 0.5 % level only: the level at which every finest-grid C_f and C_D agrees with
       CFL3D and FUN3D. That suffices to referee our marchers, whose known errors are 2–4 points (step 2).
     - SU2 numbers carry a ±0.5 % reference band in any comparison. A claim that needs better than 0.5 % may not rest on
       SU2 until the open items (SA-noft2, the C_D order at the leading edge, the bump) are done.
   - Run the TMR flat plate (S-A and SST) on the 5-grid family; then the bump-in-channel.
   - Pass: C_f(0.97) and C_D reproduce the CFL3D/FUN3D references within their own spread (about 0.03%) on the finest grids, extrapolated.
   - This gives us a referee that the community already trusts.
2. **Refereeing our boundary-layer marchers with SU2.**
   - ZPG and the APG cells of R113–R116, with S-A and SST.
   - One marcher for all models; second order in x; cap hits reported; the y grid refined too.
   - Re-scoring R115/R116 only through the claim lane, frozen beforehand.
3. **A spectral Newton core for 1D and similarity problems.**
   - Chebyshev or mapped Chebyshev, with an exact Jacobian; this replaces Picard as a check, not as a default.
   - It verifies every 1D wall row to about 10⁻⁸ and every similarity row.
   - A `limiter` option for k-ω 2006 (Wilcox's C_lim = 7/8), with the effect on each scored row reported.
   - Dedalus (community-verified, Chebyshev NLBVP with Newton) as the independent code for every 1D wall row, per
     the owner's preference.
   - **Done for the 1D wall rows (d5c6449).** `validation/turbmom_dedalus_wall1d.log`: Dedalus 3.0.5 converged to
     about 10⁻⁹. Our S-A and k-ω 2006 agree with it within 0.1% on all 24 rows; the largest difference is about
     0.035% in Cf. The k-ω limiter is inactive in every parallel row. Similarity rows are still owed.
4. **Our `rans2d` against SU2** on the step, hump and hill, on the same grids. Our 2D code stays for custom stress
   models (plugging into SU2 needs C++), but only once it reproduces SU2's S-A/SST on the same grid.
5. **A Dedalus cross-check of `flow3d`** for one turbulent-model state, after stage 2.
6. **Scorer gaps:** report cap hits on marched rows, refine y in the † check, and keep the K-series `conv` flag.

Not adopted:
- FUN3D: restricted licence.
- PyFR and NekRS: GPU-oriented, LES/DNS.
- JAX-CFD: no RANS.
- OpenFOAM: only kept as the route for a full Reynolds-stress model if one is ever needed.
