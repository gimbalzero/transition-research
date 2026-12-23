# Register: versions of our rule on B1D

Governed by [SPEC.md](SPEC.md) section 9. The scoring script is frozen and does not record how many versions were
tried, their constants or a new calibration set, so this page does. It accompanies every quoted score of our rule.

## The loop (owner, 2026-12-22)

The aim is every row of 1-D, however many versions it takes, and a result fit for a leading fluid-mechanics journal. SPEC section 9 governs; in short:

1. **Score** the frozen version once on every row but the two of the final check. The judge audits it. All of it is published.
2. **Diagnose.** Group the misses by mechanism and name the assumption that broke. The failing rows' errors say *which physics* is missing; they
   never set a number.
3. **Derive** the missing physics from the equations. One change must explain a whole class of flows, not one row.
4. **Constants.** A new one is allowed only if the derivation shows it is needed and cannot give its value. It is fitted once, on
   declared calibration flows that are not the rows it repairs. Preferred order: no constant, a constant fixed by an exact limit, a fitted one.
5. **Predict** a flow that could fail, off the benchmark, before solving. The judge rules on derivation and freeze.
6. **Score again**, once. Rows lost are reported with rows gained; a version that gains by losing elsewhere is not an improvement by itself.

**What the loop cannot prove.** Each round has seen the scores of the one before, so passing the rows in the end shows that the rule is
consistent with them, not that it predicts. Prediction is shown only by data the loop never touched: the two final-check rows, the sealed set, new
experiments, and 2-D and 3-D flows. They are kept for that. The number of versions and screens is printed with every score.

## Versions scored

One, scored after the three reference models.

| # | Name, commit | Broken assumption it repairs | Constants | Calibration rows | Judge reports (DERIVATION, GATE) | Rows passed; outside the calibration list; that a reference fails | Rows lost; rows worse by more than w/5 |
|---|---|---|---|---|---|---|---|
| 1 (final check not run; 13 rough-wall rows cannot run) | principle-c1, solved at 19a3702 ([run 3](run3/README.md); free shear with the same files, [joined score](run_v1_free/README.md)) | none: the first version | as frozen in [version1_statement.md](version1_statement.md) | 50 (45 of them wall rows) | [statement](version1_statement.md), [launch and repeat](../judge/b1d_launch3_gate.md), [held rows](../judge/b1d_v1_held_rows.md), [audit](../judge/b1d_run3_audit.md) and [audit of free shear and the whole score](../judge/b1d_v1_free_audit.md): both upheld with limits | 30 of 115 (29 of 110 wall, 1 of 5 free shear); 11 of 65 outside the calibration list, where S-A passes 20, k-ω 12, SST 14; 24 of 108 that at least one standard model misses, 19 of them its own calibration rows | none: no earlier version |

## Screens on section 3 flows

Counted as SPEC section 9 says (formulas or values times flows, paper work included), from 2026-12-22 on. Work
before that date is not counted here: 106 of the 108 wall-bounded rows and all free-shear and transitional rows had
already been touched by some version of our code (SPEC section 9).

**M so far: 500.**

| Count | Date | Candidate | Flow and data | What was compared | Result (screen-grade) |
|---|---|---|---|---|---|
| 12 | 12-23 | SSG/LRR-omega and five constant swaps of it, to find what makes it respond too strongly to rotation (diagnosis, no candidate; screen S-ROT, [report](screen_rotation_response.md)) | rotating channel Re_b 5000 to 20000, rotating pipe Re_b 44001 (not rows). **Correction (audit):** the unrotated channel at Re_b 20000 is the row open_channel Re_b 19999.5, so the five swaps were solved on a scored row | friction by wall, λ | SSG constants remove most of the channel deficit; pipe undecided |
| 3 | 12-22 | C3 swirl ingredient: eddy viscosity and two pressure-strain forms, <v_r v_theta> = 0 | rotating pipe, 15 simulation cases | exponent of the swirl profile | killed: holds only at weak rotation; [report](../ideas/inventor/2026-12-22_rotation_curvature_wall_motion.md) |
| 2 | 12-22 | C3, shear-stress suppression with a frozen time scale, two forms | rotating pipe | stress factor | killed for N ≥ 0.5 to 1 |
| 1 | 12-22 | C3, same with production = dissipation (after the fact) | rotating pipe | stress factor | killed: zero at N ≥ 1 |
| 4 | 12-22 | C1, local stress balance, LRR-IP: s(W) and v2/k | curved channel at Re_b 40000, plane channel at Re_τ 2000 | structure ratio | convex side within 6% for r_c/H ≥ 10; concave side killed for r_c/H ≤ 20 |
| 2 | 12-22 | C1 with SSG (after the fact; constants from memory, unverified) | the same two | structure ratio | 3-15% at r_c/H 40.5 and 20; killed for r_c/H ≤ 10 |
| 6 | 12-22 | v2 as the carrier: uv/v2, ν_t/(v′y), v′+ | plane Couette at Re_τ 507 and 986, plane channel | constancy between the flows | not supported: the difference is in the structure ratio and the length |
| 2 | 12-22 | C2, transported ratio r = k/k_principle, two diffusion forms ([script](../ideas/inventor/2026-12-22_scripts/screen_c2.py), [output](../ideas/inventor/2026-12-22_scripts/screen_c2_output.txt)); fail line written first | curved channel at Re_b 40000, r_c/H 6, 10, 20 | eddy viscosity against the simulation's, normalised by the plane channel | killed: concave side 0.08-0.13 (allowed 0.75-1.25); convex side 1.10-1.27 at r_c/H 10 and 20, 0.15-0.17 at 6 |
| 2 | 12-22 | EB-RSM as published (Manceau 2015), solver reproduction ([page](rsm_equations.md)) | plane channel at Re_τ 178, 392, 587; pipe at Re_τ 180, 360, 1000 | C_f and U_c+ against a published solution of the same model | reproduced within 1% (channel); no pipe comparison |
| 4 | 12-22 | EB-RSM as published, screen S-RSM ([plan](screen_rsm_plan.md), [report](screen_rsm.md)) | rotating channel Re_b 20000; curved channel Re_b 40000; rotating pipe Re_b 44001; plane Couette Re_τ 700 | wall friction by wall | in between: 1 of 4 flows inside 5% at mild points (pipe), 1 above 15% (rotating channel) |
| 4 | 12-22 | published pressure-strain and dissipation closure on simulated stresses, S-PHI ([plan](screen_phi_plan.md), [result](screen_phi.md)); the fourth is post hoc | plane channel, curved channel Re_b 40000, plane Couette Re_τ 986 and 1976 | shear and wall-normal stress balance | formally undecided (control line ambiguous); holds on the mild convex wall, misses on the concave wall and in Couette |
| 11 | 12-22 | roll equation on the straight-channel eddy viscosity, test of neutrality, S-A ([report](../ideas/inventor/2026-12-22_roll_carried_stress.md)); 3 of the 11 are a defective first script, discarded | curved channel Re_b 20000 and 40000, r_c/H 6, 10, 20, 40.5 | how far the simulated mean is from neutral | killed by its line: 0.24-0.31 at r_c/H 6 and 10 (allowed 1/3 to 3) |
| 8 | 12-22 | the same, onset test S-B | the same cases | predicted onset against extra eddy viscosity | not killed; no case is below onset, so weak |
| 12 | 12-22 | forced roll with finite gain, S-C (8 of the 12 post hoc) | Couette and channel formulas, Re_τ 500 and 2000 | roll flux per unit energy | about 2 when compared fairly: only the roll height ratio |
| 3 | 12-22 | roll equation on the published stress model's own viscosity, S-ROLL ([plan](screen_roll_plan.md), [result](screen_roll.md)) | curved channel Re_b 40000, r_c/H 40.5, 20, 10 | growth; convex error once the concave wall is repaired | killed, narrowly: rolls grow but leave the convex error unchanged |
| 1 | 12-22 | EB-RSM as published, control added after the screen's plan ([report](screen_rsm.md)) | plane channel Re_b 20000 (half gap) | u_τ² against the simulation | +0.2% |
| 1 | 12-22 | EB-RSM's homogeneous equilibrium against linear limits (no flow data read; counted because SPEC section 3 lists the flow as reported) | homogeneous rotating and curved shear | range of existence | -0.076 < Ω/S < 0.521 |
| 1 | 12-22 | EB-RSM as published against a published solution of itself ([page](rsm_published_rotating.md)); second code and branch solves add nothing (same set, same flows) | rotating channel Re_b 2500, 7000 | wall friction against Manceau 2015 figure 8 | 12 of 12 within 0.001 |
| 2 | 12-22 | published closure's terms on simulated stresses, S-TERM ([plan](screen_term_plan.md), [result](screen_term.md)) | plane channel Re_τ 950, 2000; curved channel Re_b 40000 | balance of the four stresses against the plane channel | the plan's line is met on the strongly curved convex wall but does not separate redistribution from transport: nothing claimed |
| 4 | 12-22 | published closure's terms on simulated budgets, S-TERM2 ([plan](screen_term2_plan.md)) | rotating channel Re_b 4750, 10756 (not rows); plane channel Re_τ 150, 300 | term by term, stable wall against the plane channel | no term named: the data can't say (pressure 0.15, transport 0.06, dissipation 0.04; line 0.25) |
| 4 | 12-22 | published model's turning in the rotating pipe against simulated <u_θu_z>, S-PIPE-TZ; the inventor's line ([page](screen_pipe_turning.md)) | rotating pipe Re_b 5300, 19000 (not rows) | u_θu_z over u_ru_z | 0.04 to 0.08 of the model's: lead supported; after the fact, the chi remedy misses tz too |
| 12 | 12-22 | which term fails in the rotating pipe, D-PIPE: dissipation from its exact identity, shear-stress coefficient, the published model's shear pair, ε equation ([report](../ideas/inventor/2026-12-22_stabilised_walls.md), [scripts](../ideas/inventor/2026-12-22_stabilised_scripts)); lines written first | rotating pipe simulations, Re_τ 500, 1140, 2000 (not row Reynolds numbers), N 0 to 4 | each against its value without rotation | the model's pressure-strain in the shear pair is named: 0.15 to 0.17 at N = 1 (allowed 0.67 to 1.5); ε equation marginal; u_θu_z is not in the data and is taken from the model |
| 9 | 12-22 | the same, how much turning the data need (post hoc) | the same | factor on the turning terms | 0.47 to 0.66 at N 0.25, 0.34 to 0.39 at N 1, 0.02 to 0.06 at N 2 and 4: no constant factor |
| 2 | 12-22 | linear rapid distortion as the cause, S-RDT; line first | the same | shear-stress coefficient | failed for axial shear plus rotation, without the azimuthal shear, from an isotropic start with one rotation-blind lifetime: 0.97 to 1.7 against 0.86 to 0.21 (values not converged in the horizon; [ruling](../judge/v2_foundation_derivation.md)). The full linear operator is untested |
| 2 | 12-22 | eddy elongation (structure dimensionality) as that factor, S-DIM; line first | linear sheared turbulence, against the pipe's factor | streamwise and spanwise factor | inside: 0.54 and 1.17. Covers the pipe only |
| 1 | 12-22 | laminar limit (arithmetic; the whole rotating-channel table, row values included, was printed) | rotating channel Re_b 30000 | Re_τ | laminar only at Ro 2.4 and 2.7 |
| 16 | 12-22 | rotating pipe with the simulated u_θu_z: what the pressure terms must do, and an extra loss rate equal to the Rayleigh frequency (post hoc) ([report](../ideas/inventor/2026-12-22_stabilised_walls_followup.md)) | rotating pipe, four Reynolds series | four quantities | the elongation factor is dead: it leaves u_θu_z 2 to 18 times too large; the rate fits u_zu_r up to N = 2 but not u_θu_z |
| 4 | 12-22 | the same rate, unchanged; line first | curved channel Re_b 40000, convex side, r_c/H 40.5, 20, 10, 6 | required rate over predicted | killed: 0.82, 0.54, 0.32, 0.19 (allowed 0.5 to 1.5 at three of four) |
| 6 | 12-22 | D90 rough-wall form, screen S1: does the outer part leave the input ΔU+ alone; line first ([page](../ideas/rough_wall.md)) | rough channel, six off-row (Re_τ, k_s+) cases; no flow data | ΔU+ over 0.2-0.3 against the input | failed by its line at (330, 22): -0.175 (allowed 0.10) |
| 15 | 12-22 | full local linear operator with the azimuthal shear, isotropic start, one rotation-blind lifetime, S-V2-1; lines judged first ([result](screen_v2_1.md), [audit](../judge/v2_screen_result_audit.md)) | rotating pipe, Re_τ0 1140 series, N 0.25 to 4 (not row Reynolds numbers) | swirl exponent, stress ratio, u_θu_z | killed for this package: exponent 2.5 to 3.4 against 2.0 to 1.9, no root at N 2 and 4; stress ratio over data 0.84, 0.67, 0.36 |
| 5 | 12-22 | the same without the azimuthal shear, converged (control) | the same | stress ratio | 0.99 to 4.43 against 0.86 to 0.21 |
| 3 | 12-22 | second derivation, paper comparisons after seeing the numbers: dephasing over isotropic directions, swirl shear as the ordering number, aligned eddies ([page](https://github.com/gimbalzero/transition-research/blob/claude/b1d-v2-rival/reports/turbmom_ops/ideas/v2_rival.md)) | the same | extra loss rate, stress ratio | post hoc; none used to set anything |
| 3 | 12-22 | two-point linear operator across the pipe, plain-pipe control of S-V2-3 only; the screen itself stays closed ([judge](../judge/v2_pipe_operator_audit.md)) | rotating pipe without rotation | stress coefficient | control only; no result for rotation |
| 6 | 12-22 | renewed eddies, S-RENEW, frozen before the run ([judge](../judge/v2_renew_audit.md)) | rotating pipe, Re_τ0 500, 1140, 2000, simulated shears (not rows) | stress ratios L1 to L3, convex side L4 | failed by its frozen text at Re_τ0 500, N 1; no verdict at N 2; equal lives fail at N 1 |
| 9 | 12-22 | exactly symmetric rapid term with a size-dependent pair, route A screen, lines first ([page](screen_route_a.md), [judge](../judge/v2_renew_audit.md)) | homogeneous shear, plain and rotating | plain shear, rotation range, pipe share, two laboratory sets | failed: range too narrow at both ends |
| 1 | 12-22 | "the same rolls in both flows", paper estimate ([page](../ideas/v2_couette_bound.md)) | plane Couette against plane channel, Re_τ about 500, 950, 2000 | ww at equal y/h | can't be the whole explanation: Couette +0.8 u_τ² at y/h 0.1. |
| 3 | 12-22 | gap with zero stress at one smooth wall: S-A, k-ω 2006, and a plain `1/l` equation (option, not a version); no line, a replay of the judge's solves ([script](../ideas/v2_rival_scripts/stressfree_gap.py), [page, sections 10 and 12](../ideas/v2_supply.md)) | no row; H = 10³ and 10⁶ in ν/u_p, `1/l` without viscosity; two grids | local velocity exponent | below a tenth of the gap: S-A 0.55 to 0.60 and `1/l` 0.51 to 0.66, near a square root; k-ω 0.75 to 0.99, not one |
| 2 | 12-22 | version 1 unchanged, below its fitted range (diagnosis, no candidate); line first ([page](run3/diagnosis.md), [script](screens/low_re_channel.py)) | plane channel Re_τ 109, 150 (not rows) | friction at equal Re_b | +8.3%, +2.9%: the damping form is wrong at low Reynolds number |
| 6 | 12-22 | damping by the local eddy size, l₀√τ/ν, no new constant, S-DAMP-1; line first ([page](https://github.com/gimbalzero/transition-research/blob/99e69ce602811436c0c712b6c78014c35068dc54/reports/turbmom_ops/ideas/v2_low_re_damping.md)); 1 of the 6 is version 1 as control | plane channel Re_τ 109, 150; pipe Re_b 5300 (not rows); two flows without data | friction, near-wall length | failed: friction -4.5% (channel 150), -3.5% (pipe), core too peaked |
| 11 | 12-22 | damping and length below the viscous layer's edge follow the stress at that edge, S-DAMP-3; line first, the edge value 1 chosen after seeing the data; 3 of the 11 are version 1 as control (same page) | the same with pipes Re_τ 361, 550, 1000 and others (not rows) | friction, near-wall length | failed 2 of 5 lines: friction -2.8% (channel 150), -3.2% (pipe 361); spread over six flows 9.6 to 2.1 points |
| 1 | 12-22 | a third form, stopped on paper (same page) | none | none | not run |
| 4 | 12-22 | Kays's damping constant against the pressure gradient, on paper, no line ([page, section 13](https://github.com/gimbalzero/transition-research/blob/5022e976ff04cbb90115a23c7950589e541d24b8/reports/turbmom_ops/ideas/v2_low_re_damping.md)) | the same low-Re_τ channels and pipe | near-wall length | reading only: too strong, about twice the measured fall in the pipe at Re_b 5300 |
| 44 | 12-22 | the driving-eddy form with A refitted once (25.2 to 24.9), S-DAMP-4, limits, constant and predictions committed step by step; 22 of the 44 are the edge value at 0.8 and 1.25; version 1 as control included ([page, sections 15 to 17](https://github.com/gimbalzero/transition-research/blob/c7bb923a5c95c3ebf8945a3e463b1c0d8a276b45/reports/turbmom_ops/ideas/v2_low_re_damping.md)) | plane channels, pipes, two annuli, boundary layer (not rows) | friction, length by height | failed and closed: pipe 361 and 550 worse than version 1, thin inner cylinder -33% and -19% |
| 20 | 12-22 | five ways to put roughness in (shift, slip, added length, changed damping, k-ω with Wilcox's condition) at the same ΔU⁺ ([page](https://github.com/gimbalzero/transition-research/blob/dd3d028/reports/turbmom_ops/b1d/screen_rough.md)) | models only, no flow data | friction, outer velocity | can't be told apart: largest gap 0.25, below the 0.3 floor; they differ near the wall only |
| 55 | 12-22 | five transitional roughness laws, predictions for screen S-ROUGH-B, made and committed before its data ([plan](https://github.com/gimbalzero/transition-research/blob/123cde5/reports/turbmom_ops/b1d/screen_rough_plan.md)); 45 laws times cases, 10 variations of the inputs | rough channel, nine off-row cases; no flow data | ΔU⁺ | predictions only |
| 30 | 12-22 | the same five laws, one free factor on k_s each, S-ROUGH-B; line first ([result](https://github.com/gimbalzero/transition-research/blob/025eccd/reports/turbmom_ops/b1d/screen_rough.md)) | channel with cube posts, Re_τ about 180, six cases (not rows) | ΔU⁺ | all five failed: largest residual 0.71 to 1.44, limit 0.3; "every surface follows sand" is broken |
| 2 | 12-22 | energy carried outward from the production peak as the cause of a length above κy, S-SHAPE reading; line first ([page](https://github.com/gimbalzero/transition-research/blob/2a4bc468c092d56f077327c6a4014eace0d09e1e/reports/turbmom_ops/ideas/v2_wall_layer_shape.md)) | plane channel Re_τ 1000, 5200 (not rows) | (ε/P)^¼ against the excess length | undecided: share 0.38, and the outcome flips with κ |
| 12 | 12-22 | fully rough wall as a shift, D90 revision 1, off-row prediction and its sensitivity ([page](https://github.com/gimbalzero/transition-research/blob/7ea3dd99/reports/turbmom_ops/ideas/rough_wall_v2.md)) | channel with one rough wall, k_s/h 0.02 and 0.04; no flow data | ratio of the wall stresses | prediction only: 1.745 and 2.015 |
| 4 | 12-22 | drag balance of the roughness elements, pressure drag at a reference height z, three values of z/k_s, and one with all viscous drag kept ([page](https://github.com/gimbalzero/transition-research/blob/47a48178/reports/turbmom_ops/ideas/rough_drag_balance.md)); after the fact | sand's printed relation, no flow data | ΔU⁺ | z/k_s = 0.7 comes within 0.05 at three k_s⁺; nothing fixes that value yet |
| 15 | 12-22 | reference height of the elements from geometry, seven surfaces and variations of k_s; argument and line first ([page](https://github.com/gimbalzero/transition-research/blob/3beaeeb9/reports/turbmom_ops/ideas/rough_reference_height.md)) | none, no flow data | end of the transition | closed by its line: 2.4 wall units at k_s⁺ 90, 30 needed |
| 12 | 12-22 | rough wall as a shift in the length, against U = 0 up to the shift with the length unchanged; two forms, six cases ([D90 revision 1, section 11](https://github.com/gimbalzero/transition-research/blob/3beaeeb9/reports/turbmom_derivations.md)); found after the cubes' values | rough channel, off-row, no flow data | ΔU⁺ put in against ΔU⁺ got | the shift contradicts the definition of k_s: it loses 0.475 at Re_τ 187, the other form 0.087 |
| 14 | 12-22 | rough wall with U = 0 up to the shift: finite-channel losses (two forms, four cases, repeats of the line above included) and the off-row prediction at two k_s/h, each with B_s at three values ([D90 revision 2](https://github.com/gimbalzero/transition-research/blob/87bbeda0/reports/turbmom_derivations.md)) | rough channel, off-row, no flow data | ΔU⁺ and friction | two codes within 6e-7; the prediction can't tell it from revision 1 |
| 30 | 12-22 | momentum balance inside the element layer: three variants of drag law and length, two k_s/k, five k_s⁺; line first ([page](https://github.com/gimbalzero/transition-research/blob/2da180bb/reports/turbmom_ops/ideas/rough_element_layer.md)) | generic layer, no flow data | ΔU⁺ between the two ends | stopped by its line (0.3): 0.57 to 0.84 between drag laws, 1.40 to 1.93 between lengths; the length among the elements has no source |
| 4 | 12-22 | near-wall length set by the stress slope alone, or by the pressure gradient alone; pipe against channel ([page](https://github.com/gimbalzero/transition-research/blob/2009fd11/reports/turbmom_ops/ideas/buffer_layer_uniform_fall.md)); ranges first, falls already seen | pipe and channel, Re_τ 109 to 550 | f: the pipe at Re_τ matches the channel at Re_τ/f | between: 1.25 to 1.33 at Re_τ 181 (slope alone 1, pressure gradient alone 2). Pressure gradient alone is out; slope alone only narrowly |
| 10 | 12-23 | IPRM of Kassinos & Reynolds, package P1 ([page](p1_carrier.md)), two constant sets (fitted on plain shear; published); **logged before the run**; judge's gate first | plain shear (calibration, 2); rotating homogeneous shear; rotating pipe Re_τ 1140, 2000, N 0.25 to 4 (no verdict); HOM14; HOM12 | lines L1, L2, L3, L7, L8 | **stopped** ([result](p1_result.md); [audit](../judge/v2_p1_audit.md): UPHELD WITH LIMITS, the attribution not upheld): plain shear and the two decaying rates pass; k at zero absolute vorticity peaks and falls; HOM14 fails with one of two starts; the effect of rotation in HOM12 is 6 to 7 times the measured one. Counted in M above |
| 16 | 12-23 | P2, non-rotating frame ([page](../ideas/v2_p2_frame.md)): ring law for ε, ε² and length-type scales, and Luchini's term, against the known 4 to 8% (4); published elliptic-blending model, exact-limit check (8) and trial of the runner (4) | pipe and channel at Re_τ 20000 to 4·10⁶ and 7000, Couette 400 and 3000; no data | slope of the length ratio in y/R | ring law reached at Re_τ 10⁶ and above only |
| 22 | 12-23 | P2, the same frame, provisional set (σ_ε, C_L, A1 fitted) and published set; lines judged first ([judge](../judge/v2_p2_frame.md)); entered before the run | channel Re_τ 109, 150, 181, 1000, 5200; pipe 181, 361, 550, 1000; Couette 132, 250. **Second correction (F-ω audit):** its friction searches also met the open-channel rows Re_b 2850 and 148000 within 2%. **Correction:** not "no row": the channel at Re_τ 1000.5 (a calibration flow) is, for a law without a surface term, the open-channel row at Re_b 19999.5 within 0.3% | friction; mixing length against simulations | failed, form closed: pipe-channel difference 2.7% (allowed 3 to 9) and gone at y⁺ 40; length −6.4% at Re_τ 1000 (allowed +4 to +8); Couette held |

## Owed before version 1

- Done 2026-12-22: the [statement of the form](version1_statement.md) used on each flow, judged FROZEN WITH LIMITS. It has a form on
  106 rows and none on the 13 rough-wall rows, so version 1 cannot pass all 117. Its solver is upheld with limits
  ([audit](../judge/b1d_version1_solver_audit.md), [difference check](../judge/b1d_version1_solver_diffcheck.md)): 104 rows can be solved, 13 cannot run, 2 are held back. The later changes are upheld with limits too
  ([difference check 2](../judge/b1d_version1_solver_diffcheck2.md)). The three reference models are scored on the wall rows and judged. Done before the launch, by [launch3.md](launch3.md):
  the judge's confirmation of the hashes of `b1d_v1.py` and `sigma.py` and of the log's replay, because the adapter reads
  version 1's log without checking which solver file made it (the adapter stays as frozen until the reference models are scored).
- Calibration labels: the judged statement counts 50 rows as calibration and 54 not. In `rows.json`, 108 of 119 rows have none, and the frozen script accepts only the label sets it was frozen with. For a
  later version the calibration rows are listed here.

## For the owner

- `goal.md` says the sealed set is read for each refitted version; the vault says it is opened once. The stricter one is
  followed here: once. `goal.md` was not edited.

## Exposures

- 2026-12-22: the session that derives version 2 printed a listing of row parameters that also held target values: the wall-stress ratios of
  the injection/suction rows, Re_τ of rotating-channel and rotating-pipe rows, Couette-Poiseuille wall values. It used none and reported it
  at once. That session therefore writes, chooses and checks nothing specific to the injection/suction flow; a session that has not seen the
  values states that flow's form in any later version.
- 2026-12-22: the session on moving walls saw the friction Reynolds numbers of the KKH and CPQS Couette-Poiseuille rows in data READMEs. It
  used none and reported it. No constant, form or test line of its may be argued from those values.

## Final check

Not run. The two injection/suction rows are kept for the first version that passes the other 117 rows (owner,
2026-12-22; SPEC section 9).
