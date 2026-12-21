# HANDOVER (stage three, F1/F2/F6 reference models in SU2; session rotated 2026-12-21; read this first)
Branch claude/b1d-su2-f1f2f6. Owner decision 2026-12-21: 1-D is separated from 2-D/3-D; these SU2 results are the cross-check set. No new SU2 runs.
- **Build:** `CPU_ARCH=haswell tools/su2_build_source.sh /opt/su2 patched` (vanilla 8.5.0 + patches 0001, 0002, 0003; ~5 min). Env `B1D_SU2` overrides the binary.
  Python: `pip install -r requirements-turbmom.txt`. Laminar checks: `python -I validation/turbmom_b1d_su2_laminar.py` (all <= 0.07%).
- **Resume (not needed, all units exist):** `tools/run_resumable.sh b1d_f1f2f6 /tmp/b1d_runs/batch.log "/tmp/b1d_runs/*/*/restart.csv" -- python3 tools/b1d_su2.py batch --workers 3`
  (skips units whose `runs/<run>/<model>.json` exists). Grids: `python tools/b1d_su2.py grids`. Score: `python validation/turbmom_b1d_scores_f1f2f6.py`.
- **Units:** 55 runs x 3 models = 165, ALL done, no error files (F1 channel 5, open channel 6, pipe 6, superpipe 6, annulus 6 runs; F2 Couette 6, KKH 3, CPQS 5, Corenflos 3, Cheng 2; F6 channel 4, pipe 3).
  Redone: annulus 0.0244 S-A and k-omega and superpipe 18f k-omega (3-D check had missed 0.5% through a drifting flow rate, D11); Corenflos couette/intermediate S-A (D12).
- **Scores (frozen rules, rows passed/66):** S-A 11, k-omega 2006 0, SST-Vm 3. Outcomes: S-A pass 11, marginal 9, fail 39, 3-D mismatch 7; k-omega fail 8, unconverged 58;
  SST pass 3, marginal 5, unconverged 58. k-omega and SST are "unconverged" because G1-G2-G3 keep moving 0.7-1.2% per halving (omega wall value depends on y1);
  finest-grid value inside w for 13 (k-omega) and 5 (SST) of those, information only. G4/G5 (coordinator's request) NOT run: no new SU2 runs.
- **F6 3-D mismatch:** every compressible 3-D check differs from 2-D by -5 to -18% in Cf at the same force. The 3-D runs are not at steady state (their wall shear is up to 6% off the
  force balance; CFL >= 2 diverges or collapses, CFL 0.5 creeps), so these read as unconverged 3-D runs, not a proven solver finding. Laminar 3-D compressible reproduces the exact solution (-0.01%);
  incompressible 3-D = 2-D to 1e-7; independent of gradient method and spanwise width. The 7 S-A "3-D mismatch" are the F6 rows.
- **Pending amendment 3 (coordinator):** pipe and annulus rows (D1, D2) must be flagged pending. NOT yet done: the four patch-0003 checks (a) option-off bit-identity (patch 0003 is NOT behind an option;
  default paths change only when body force and axisymmetric are both on, or KW2006 axisymmetric), (b) pipe vs in-house 1-D per model within 0.5%, (c) wedge vs 2-D (laminar done; turbulent pipe wedge is checked by every pipe unit's 3-D G1, see runs/*/<model>.json threeD),
  (d) the "pending" flag in scores.
- **Not done:** T2 profiles are stored (`runs/<run>/<model>.profile.json`, scored grid) but not scored; the scoring log may predate the last commit, rerun the script.
- **Open problems:** slow geometric pseudo-time convergence (D10 Aitken); k-omega/SST grid sensitivity; compressible 3-D; in-house 1-D cross-check (0.5%) not run.
- **Deviations:** D1-D13 below (D1 patch 0003; D2 pipe wedge; D3 slab length; D4 grid junction; D5 compressible settings; D6 half channels; D7 iteration control; D8 path check; D9 early tolerances; D10 Aitken; D11 3-D at fixed force; D12 additive controller; D13 Cheng angle search).

# B1D stage two: state (branch claude/b1d-rows)

## HANDOVER (read this first)
- **Task.** Rows for the B1D 1-D benchmark from committed data, per `benchmark_1d_design.md` (93ff30f, frozen with
  limits, amendment 1 sections 16-17). No turbulence model is run on any row; our own rules are never run.
- **Done (deliverables 1-4; counts below are from the first version, see the revision section).**
  - `tools/b1d_rows.py` writes `reports/turbmom_ops/b1d/rows.json` (110 rows, 14 flows; F1 35, F2 26, F3 27, F4 2,
    F5 7, F6 7, F8 6). `--check` rebuilds and compares.
  - `tools/b1d_seen.py` writes `reports/turbmom_ops/b1d/seen.json` (section 5.2 scope; 13 of 14 flows seen,
    only `injection_suction` not seen).
  - `validation/turbmom_b1d_rows.py` and `.log`; `tools/verify_logs.py` reproduces it. It reproduces every list of
    design section 16: rotating channel, curved channel, rotating pipe, Superpipe, Cheng and the annulus alpha reading.
  - F7 and F5 transitional roughness: not read, no rows. The F5 fully rough rows (Nikuradse, Yang 2022) are in.
- **Feasibility smokes (a)-(c) done** (`smokes/smokes.md`, script and three logs; SU2 8.5.0 vanilla, 2-D slabs, no
  number used): (a) spanwise rotation + streamwise periodic **does not work** (absolute-velocity rotating frame gives the walls
  the rigid-rotation velocity); (b) compressible body force + periodic markers **works** (wall shear balances force to 0.2%;
  needs an outer loop for constant mass flow); (c) transpiration via velocity-inlet markers **does not work as designed**
  (normal velocity exact, but no no-slip / wall shear: +7.7% on U_b in the laminar exact check). F3 rotating channel and F4
  are blocked R11 items for SU2 until a source patch or an owner decision.
- **Not done / not claimed.** Rows are not gated. rows.json is not blind. Floors were written knowing the S-A and
  k-omega 2006 v7 outcomes. No SU2 path is claimed except as `smokes.md` states.

## Revision after the row GATE (judge/b1d_rows_gate.md NOT FROZEN; design section 18, amendment 2)
Done in this revision (no model run; rows.json 108 rows, F2 24 after the Corenflos change):
1. Non-discriminating flag fixed (w is a fraction): 0 of 108 rows flagged (was 53 by error).
2. Calibration labels per A2.6: "cal (named in source read)" / "not named in source read (source cited)" / "source not read".
   S-A all rows "source not read". k-omega 2006: Nikuradse lambda rows cal; every other row "not named in source read".
   SST: Nikuradse rows cal (WILCOX1998 roughness, Wilcox's S_R, matched to Nikuradse); every other row "source not read".
3. `wi_source` per row. w_i = 0 on every row, because no read paper states an uncertainty for the band quantity:
   16 rows "none stated (paper read)" - Superpipe (McKeon 2004, open author copy: U +-0.3%, U+ +-0.57%, none for lambda),
   Nikuradse (NACA TM 1292, text-layer search only), CPQS (Coleman 2017, Drive copy). 92 rows "not read" (the primary paper
   was not obtained or not read): all other DNS rows and Corenflos (the ERCOFTAC page states none). That count is the v1 limit.
4. Couette Re 509: centre = Lee & Moser 2018 main run (R0500_100PI, the paper's main case, C_f 0.0050274); cited in the row.
5. Corenflos: Uw = 0 case dropped (step 1); the Couette-type case keeps typcou4 (step 2, first in file order).
6. Sink-flow digitisation error is a flag (`digitisation_flag`), not w_i; sink w is now the floor (3% Re_theta, 1% H).
7. Per-row `seen` (the row's data directory against seen.json).
8. smokes.md records the A2.7 deviations. The validation script and log are regenerated (ALL CHECKS PASS, verify_logs OK).
Not done: reading the DNS primary papers (92 rows keep "not read"); G1-G3 / headline / extraction rules are design text (A2.1-A2.4), not rows.json.

## Readings that remain mine (the others are closed by amendment 2)
- Annulus near miss: Wang 2026 (alpha 0.5, Re_f 2450) vs Orlandi alpha 0.5 (Re_f 2505): 2.2% apart in Re, outside the 2% match; C_f differs 2.4%.
- Compressible pipe M_b = 3 has no committed numeric C_f, so no row (pipe 3 rows, channel 4).
- Nikuradse r/k = 507 never reaches k_s+ >= 70 (5 rows); Yang 2022 keeps k_s+ 78.75 and 105 only.
- CP w_ii: no cross-data-set matching (different parameter definitions). KKH/Corenflos zero-stress point from the linear stress law.
- `b1d_seen.py` also excludes `reports/turbmom_ops/judge/b1d_*`.
- Integral-only data (rotating channel, annulus, Cheng, Nikuradse, Yang, sink flow): T2 unavailable.

## Calibration flows read from the defining papers (section 5.1)
- **S-A (Spalart & Allmaras 1992/1994): NOT READ.** No lawful copy (papers.md SpalartAllmaras1992). All rows 'source not read'.
- **k-omega 2006 (Wilcox 2008, AIAA J. 46): read in full** (owner's Drive copy). Named basis: S_R (sand-grain roughness
  omega condition) 'chosen to provide a close match to measured rough-surface data of Nikuradse' -> the Nikuradse
  rows are 'cal'. Free-shear spreading rates (far wake, mixing layer, plane jet, round jet, radial jet) set the
  cross-diffusion and sigma values (F7: not in this list). The blowing condition S_B is matched to Andersen-Kays-Moffat
  boundary layers, not to the F4 DNS. The wall flows behind beta*, beta_0, kappa, alpha are not named in the paper
  (earlier papers/book, not read): those rows are 'not named in source read (source cited)'.
- **SST (Menter 1994, AIAA J. 32): NOT OBTAINED.** NASA TM-103975 (Menter 1992, NTRS 19930013620) read as the
  nearest open source: validation flows are a flat plate, Fage-Falkner far wake, a Wygnanski-Fiedler flow, the
  Liepmann-Laufer mixing layer, Samuel-Joubert and Driver adverse-pressure-gradient layers, a backward-facing step
  and an airfoil; none is a B1D row in this list. Labelled 'source not read' (the TM is not the 1994 paper) except the Nikuradse rows (cal via WILCOX1998 S_R).

## Papers to register / upload (parent, at merge)
Opened this revision: McKeon et al. 2004 (author page https://smits.princeton.edu/wp-content/uploads/sites/356/2016/03/MCKEjfm04b.pdf), Nikuradse NACA TM 1292 (https://ntrs.nasa.gov/citations/19930093938), Coleman et al. 2017 (Drive, already). Wilcox 2008 is in Drive already (id 1w-zouy5w0u9ynjGMNd-ncitxWwrp-Qxf). Menter TM-103975 is open at
https://ntrs.nasa.gov/citations/19930013620 (already in papers.md as Menter1992TM). Not obtained: Spalart & Allmaras
1992/1994, Menter 1994 (AIAA J.), McKeon et al. 2004 (JFM, second-hand through the data README).

# B1D stage three (branch claude/b1d-su2-f1f2f6): reference models S-A, KW2006(klim), SST-Vm on F1, F2, F6 in SU2

Owner order: the three reference models only; no rule of ours is run on any B1D row. Driver: `tools/b1d_su2.py`
(grids, configs, drivers, extraction, batch). Grids and their y+ check per run: `reports/turbmom_ops/b1d/grids/<run>/`
(committed before the first model run). Run results: `reports/turbmom_ops/b1d/runs/<run>/<model>.json`.

## Disclosed deviations from the frozen design (none silent)
- **D1. SU2 patch 0003 (build = vanilla 8.5.0 + 0001 + 0002 + 0003).** Vanilla 8.5.0 cannot run the design's 2-D
  AXISYMMETRIC periodic pipe or annulus: (i) it refuses `KIND_STREAMWISE_PERIODIC` with `AXISYMMETRIC`; (ii) with
  `BODY_FORCE= YES` and `AXISYMMETRIC= YES` the single first-term source object is the body force, so the axisymmetric
  source is dropped and the body force is added twice (found by the laminar check: Hagen-Poiseuille U_b 4x too large,
  the annulus profile a planar parabola with twice the force; incompressible and compressible solvers alike);
  (iii) patch 0002 refused `AXISYMMETRIC` with KW2006 because its source has no 1/r convection-diffusion terms.
  Patch 0003 (`tools/su2_patches/0003-axisymmetric-bodyforce-kw2006.patch`, 5 hunks, no default changes): the
  axisymmetric source goes in the second source slot when a body force is on; the KW2006 source gets the same 1/r
  terms as the SST source (diffusivities mu + sigma rho k/omega); the config check is removed. Pipe and annulus 2-D runs
  use a body force (the periodic pressure-drop path stays blocked in axisymmetric). Verified by laminar exact checks
  (`validation/turbmom_b1d_su2_laminar.py`, all <= 0.07% against 0.1%).
- **D2. Pipe 3-D wedge.** The design's 5 degree wedge with 4 azimuthal cells and rotational periodic sides is
  inaccurate in SU2 for the pipe: the slender axis prisms (apex 1.25 degrees) give U_b -10 to -19% in the laminar
  check (apex 5 degrees: -0.12%), and rotational periodic sides at the axis fail even with one cell (-12%). The pipe
  3-D check therefore uses one 5 degree azimuthal cell with symmetry side planes (exact for a flow without swirl;
  laminar -0.04%). The annulus wedge is as designed (4 cells, rotational periodic; laminar -0.04%).
- **D3. Streamwise cell width.** A2.1 fixes 4 cells but not their width. Thin slabs (cell width 2% of the half height)
  converged too slowly in the laminar check; the width is the half height (slab length 4 half heights), the same on
  every grid. Spanwise cells (3-D planar) have the same width.
- **D4. Grid detail.** The junction between the two stretched regions is filled with uniform cells of about the
  mean of the neighbouring spacings (no rule in A2.1/N1). Where the wall-unit first cell exceeds 2% of the half
  height (KKH moving wall, Re_tau 17.7) the first cell is capped at 2% (y+ <= 1 holds).
- **D5. Compressible F6 settings not fixed by the design** (declared choices): Sutherland viscosity (air constants),
  T_w = 300 K, h or R = 1 m, Pr = 0.72 (channel) / 0.71 (pipe), Pr_t = 0.9; Roe with MUSCL, first-order turbulence; body
  force per unit mass (SU2's convention) with an outer loop on the force; bulk quantities with the mass-averaged
  velocity and volume-averaged density (Modesti & Pirozzoli definitions).
- **D6. Mirror-symmetric channels run as half channels.** F1 channel and F6 compressible channel are run on the half
  height (wall at y = 0, symmetry plane at the centreline, same cells and y+ rule). In the full channel the pseudo-time
  iteration of SST broke the mirror symmetry and reached a second steady state 0.7% away in U_b+ (Re_tau 547: 18.669 at
  a constant CFL 30, 18.547 at CFL 10 and for the half channel, 18.543 with the ramp), i.e. the full-channel number
  depended on the CFL path. Couette (antisymmetric) was tested at CFL 30, 100, 300: tau agrees to 1e-6, so it keeps both
  walls. The open channel is a half channel by the design.
- **D7. Iteration control.** Dimensionless runs (rho = 1). Chunks of 1500 pseudo-time iterations with the implicit
  scheme and a start-up CFL ramp (10 x 1.5^k up to 100; a diverged chunk is repeated at a third of the CFL). Stop when
  the estimated remaining error (geometric extrapolation of the chunk-to-chunk change of U_b and the wall shears) is
  below 5e-4 (of U_b or the wall shear), U_b is within 1e-3 of its target (A2.3), and the momentum balance is reported. Fixed-flow rows (pipe, annulus,
  open channel, Corenflos, Cheng) adjust the driving force every chunk. 3-D runs start from the converged 2-D G1
  profiles at CFL 2 (3-D slabs with cells of half-height width diverge above CFL ~10).
- **D8. Path check.** Every incompressible G1 on a two-wall domain (Couette, annulus, Couette-Poiseuille; the half-domain
  channel, open channel and pipe have no mirror mode) is run twice (the second from the initial condition at a CFL cap of 30);
  a row whose two numbers differ by more than its A2.2 tolerance is scored "unconverged" (a second steady state).
- **D9. Units run before the tolerance change** (channel Re_tau 186 and 2004, three models) used the stricter stop
  (estimated remaining error 1e-4 for G1 to G3, 3e-6 drift before it) and the path check; later units use 5e-4 and no path
  check for half-domain flows. Re-running them changes no row outcome beyond the stated tolerance.
- **D10. Geometric extrapolation of the pseudo-time decay.** The segregated flow-turbulence iteration converges
  geometrically but slowly on the finer grids (ratio 0.7-0.95 per 1000 iterations). With the force frozen for four chunks,
  successive changes of U_b and the wall shears with a stable ratio r (0.1 < r < 0.985) and a correction below 5e-3, the
  limit x + d r/(1-r) is reported (flag `aitken`, raw values kept). Check: channel Re_tau 934 SST G2 gives 19.68258 with
  7 chunks against 19.68360 (0.005%) from 20 chunks run to a 1e-4 stop. Units finished before D10 were run to the plain stop.
- **D11. 3-D check at the 2-D force.** From unit annulus alpha 0.0244 on, the 3-D G1 run is driven with the converged
  2-D G1 force (no flow-rate controller in 3-D) and its T1 value is compared with the 2-D G1 value (Cf, lambda, U_b+ use the
  3-D run's own U_b). The earlier 3-D runs (channel, open channel, Couette, pipe, superpipe up to 18f) held U_b to the
  target with a controller; two of them missed 0.5% by a drifting flow rate (annulus 0.0244 S-A, superpipe 18f
  k-omega) and were re-run with the fixed force.
- **D12. Additive flow-rate controller for Corenflos and Cheng.** In the Couette-type Corenflos case the mean velocity
  of the pure Couette flow (U_w/2 = 1.03 U_q) exceeds the prescribed flow rate, so the force needed is slightly
  negative; the multiplicative controller cannot cross zero (U_b stuck at 1.04 U_q, 200 chunks). These two flows step the
  force additively, dG = 0.5 (U_t - U_b) 0.3 u_tau / L_ref; the Corenflos Couette-type and intermediate-type S-A units run
  with the multiplicative controller were discarded and re-run.
- **D13. Cheng zero-friction angle search.** theta (the row's outcome, never an input) is found by a secant on the
  ratio tau_bottom/tau_top, accepted at |ratio| < 5e-3 (an error of that size changes Re_tau,top by < 0.3%); G2 and G3 start
  at the previous level's angle and slope.
