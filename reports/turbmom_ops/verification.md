# Verification record: which results are reproduced, how, and with what environment

A result merged under the merge-first policy is **PROVISIONAL** until its row here says PASS. The parent adds a
row after every background verification. Nothing is reported to the owner as established, or used as a basis for
the next rule, while it is PROVISIONAL or FAIL.

Environment, unless noted: python 3.13, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0 (pinned in requirements-turbmom.txt).
verify_logs re-runs each script fresh (UNIFY_FRESH=1 bypasses caches, single-threaded BLAS) and compares every
number against the committed log to 1% relative or 0.1 absolute.

| Result | Scripts re-run | Status | When (UTC) | By | Notes |
|---|---|---|---|---|---|
| 54 | turbmom_unify_engulf | PASS | 2026-12-09 | parent | pytest 67 |
| 56 | turbmom_unify_region, _region_diag, turbmom_region_apriori | PASS | 2026-12-09 | parent | pytest 67 |
| 57 | turbmom_finite_eddy | PASS | 2026-12-09 | parent | |
| 58 | turbmom_shape_apriori | PASS | 2026-12-09 | parent | |
| 59 | turbmom_unify_front, _front_diag | PASS | 2026-12-09 | parent | re-run after merge-conflict resolution |
| scorecard harness | turbmom_scorecard_unified | PASS | 2026-12-09 | parent | pytest 73. R53's published wall jet is machine-dependent (S 0.135 here vs 0.105 published): flagged, not counted |
| 60 | turbmom_unify_entrain, turbmom_entrain_apriori, turbmom_unify_entrain_mlgrid | PASS | 2026-12-10 ~03:08 | parent | pytest 73; separate machine from the child |
| 61 | turbmom_unify_r61, turbmom_unify_r61_scorecard | PASS | 2026-12-10 ~06:30 | parent (worktree) | pytest 74 |
| 64 | turbmom_round_wake_budget | PASS | 2026-12-10 ~07:00 | parent | ENV numpy 2.5.3 / scipy 1.18.1; 4 s compute |
| 53 (wall jet row only) | turbmom_unify_length | DIFF | 2026-12-09 | parent | edge/y1/2 1.33 vs 1.75 and alpha sweep shifted: not step-converged, so that row is excluded from claims |
| 62 | turbmom_r62_heldout, turbmom_r62_wakes | PASS | 2026-12-10 | parent | fresh worktree at c3705e0, pinned env; pytest 76 passed |
| 63 | turbmom_unify_r63, turbmom_unify_r63_screen | PASS | 2026-12-10 | parent | same run as R62 |
| 65 | turbmom_r65_cmu_state | PASS | 2026-12-10 | parent | fresh worktree at e6f3899, pinned env |
| 66 | turbmom_r66_vprime, turbmom_r66_amend1 | PASS | 2026-12-10 | parent | same run |
| regression | turbmom_scorecard_unified | PASS | 2026-12-10 | parent | periodic re-run after R62-R64 merges; no drift |
| 67-71 | turbmom_r67_bwall, r68_phi, r69_rayleigh, r70_withinclass, r71_length | PASS | 2026-12-10 | parent | fresh worktree at b9ab89b, pinned env |

Periodic regression: after every three merges, the parent re-runs `tools/verify_logs.py validation/turbmom_scorecard_unified.py`
plus the newest result's scripts, and adds a row here, so that drift from code changes or environment changes is
caught even for older results.
| 72-76, 78 | turbmom_r72_integral, apg_damping_r73, wall_residuals_r73, r74_kwidth, r75_intermittency, r76_walljet_bridge, r78_sigmaI_screen | PASS | 2026-12-10 | parent | fresh worktree at 76fd56c, pinned env |
| 77, 79-81 | turbmom_r77_predict, r77_compare, r79_temporal_jet, r80_factor_screen, apg_damping_apriori_r81, apg_lagdamp_r81 | PASS | 2026-12-10 | parent | fresh worktree at e6d9293, pinned env |
| 82, 83 | turbmom_apg_outer_r82, outer_length_apriori_r82, r83_shapefree, r83_excursion_screen | PASS | 2026-12-10 | parent | fresh worktree at af01407, pinned env |
| infra | pytest (98 passed, 1 skipped), turbmom_scorecard_mlconv, scorecard_unified, heldout_r61 | PASS | 2026-12-10 | parent | fresh worktree at b0f8b99, pinned env |
| 77-85 | (see rows above; R84: checked by the child, parent re-run pending with R86) | - | 2026-12-10 | parent | - |
| 1-53 (audit re-run) | every older `validation/turbmom_*.py` with a committed log (60 logs) | PASS for 54; notes for 6 | 2026-12-10 | parent | pinned env. Notes: `diag_stress_gradient` log predated two Couette datasets (regenerated, numbers unchanged); `supersonic_duct` log carries 3 hand-written note lines (numbers identical); `apg_bl_x0900` and `apg_bl_localdamp` are variants of `turbmom_apg_bl.py` (APG_X0=900, APG_LOCALDAMP=1) and reproduce exactly; `unify_length` (Result 53 candidate) DIFF on 3 lines that depend on solves stopped at the Picard cap (alpha 0.03 row -16.4% vs -15.0%, wall-jet edge 1.33 vs 1.75): not converged quantities, flagged; see below for the rest |
| 1-53 (audit re-run, rest) | wall_jet, unify_boundary, history_bl_diag | notes | 2026-12-10 | parent | `wall_jet`: 8 vs 6 lines, no number differs (two extra printed lines); `unify_boundary`: not finished within 50 min, not judged; `history_bl_diag.log`: post-hoc diagnostic log of Result 48 with no generating script in the repository, cannot be reproduced |
| 84, 87 | turbmom_apg_outer_r84, turbmom_r87_width, tests/test_klwidth.py | PASS | 2026-12-10 | parent | fresh worktree at 075b4d4, pinned env, `--jobs 3` |
| D4-D9 (derivation checks) | turbmom_d4_stage1_wall, d5_width_length, d6_dissipation_length, d7_same_width, d8_bl_apriori | PASS | 2026-12-10 | parent | reproduced in the working tree at commit time (not a fresh worktree) |
| 87 (corrected final) | turbmom_r87_width, tests/test_klwidth.py | PASS | 2026-12-10 | parent | fresh worktree at a6147c6, pinned env; replaces the R87 entry above (numbers changed after the child's damping correction) |
| 88 | turbmom_r88_bl_march, tests/test_r88_klbl.py | PASS | 2026-12-10 | parent | fresh worktree at b5a89e7, pinned env, `--jobs 3` |
| 89 | turbmom_r89_step1, kkh, zsf, corenflos, zhang, exponents, diag_lk | PASS | 2026-12-10 | parent | fresh worktree at 8b28f21, pinned env, `--jobs 2` |
| D16 + D16 audit | `turbmom_d16_stress_ratios.py`, `turbmom_d16_alignment_audit.py` (data only; working tree at merge of d646cba) | PASS | 2026-12-10 | parent | python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0 |
| D16 strain check, D17b | `turbmom_d16_strain_check.py` (Codex, 5cb37c6), `turbmom_d17_temporal_symmetry.py` (working tree at merge) | PASS | 2026-12-10 | parent | python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0 |
| 86 | turbmom_selfsimilar_r86 | PASS (results) | 2026-12-10 | parent | fresh worktree at 12c3d56, pinned env: every result line identical; the only 4 differing lines were job-completion progress lines in a different order. Progress lines then removed from the log (script prints them only); not re-run after that edit. |
| 90 | turbmom_r90_jets, r90_selfG, r90_wall, d18_round_plane_length; pytest 109 passed, 1 skipped | PASS | 2026-12-10 | parent | fresh worktree at e44a33e, pinned env (python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0), `--jobs 3` |
| 91 | turbmom_r91_check, r91_normal_stress, r90_jets, d20_rms_layers; pytest 113 passed, 1 skipped | PASS | 2026-12-10 | parent | fresh worktree at c8ad6af, pinned env (python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0), `--jobs 3` |
| 92 | turbmom_r92_couette, r92_cp_corenflos, r92_cp_kkh, r92_cp_zsf, r92_cp_zhang, r92_annulus, d21_round_wake_marginal; pytest 117 passed, 1 skipped | PASS (the result itself is a FAIL of the rule) | 2026-12-10 | parent | fresh worktree at c21a408, pinned env (python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0), `--jobs 3` |
| 93 | turbmom_r93_couette, cp_corenflos, cp_kkh, cp_zsf, cp_zhang, annulus, anchor, verdict; d22_core_coefficient, d23_wake_pair_in_ducts, d24_bl_as_mixing_layer; pytest 122 passed, 1 skipped | PASS (the result itself is PARTIAL) | 2026-12-10 | parent | fresh worktree at 3a0a6a5, pinned env (python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0), `--jobs 3` |
| 94 | turbmom_r94_check, r94_ducts, r94_bl, r94_bl_factor; pytest 126 passed, 1 skipped | PASS (the result itself is NOT CONFIRMED) | 2026-12-10 | parent | fresh worktree at c2445ae, pinned env (python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0), `--jobs 3` |
| 95 | turbmom_r95_bl_d7, r95_bl_d23, r95_bl_d24, r95_bl_factor; pytest 126 passed, 1 skipped | PASS | 2026-12-10 | parent | fresh worktree at d465e3b, pinned env (python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0), `--jobs 1` Judge audit: UPHELD WITH LIMITS (judge/R95_audit.md): factor 0.67–0.74 not distinguished, pass at Re_θ 15000 depends on the target relation, no baseline, no duct row. |
| 96 | turbmom_r96_bl, r96_cp, r96_ducts, r96_freeshear, r96_mixing; d25_bl_pair_degeneracy, d26_eps_length_from_production; pytest as printed in the replay | PASS | 2026-12-10 | parent | fresh worktree at 2be6544, pinned env, `--jobs 1`. d27_blocking_ratio_true_dissipation: DIFF in that replay (its log held a stderr warning line); script fixed, log regenerated and verified OK in the working tree, not re-run in a fresh worktree |
| 97 | turbmom_r97_apriori, bl, bl_b, ducts, freeshear, mixing (+ d27, d28, d30 x2); pytest 135 passed, 1 skipped | PASS | 2026-12-10 | parent | fresh worktree at 7164c05, pinned env (python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0); all 10 logs OK (r97_common has no log). Judge audit: UPHELD WITH LIMITS (judge/R97_audit.md): not blind in outcome, k-ω 2006 passes the same jet rows, pass inside the Φ_∞ uncertainty, wake and mixing layer regress. |
| 98 | turbmom_r98_couette_oracle; tests/test_r98_oracle.py 4 passed | PASS | 2026-12-11 | parent | fresh worktree at 4124a2a, pinned env; log OK. Full pytest in the fresh worktree exited 0 (count not captured); child reported 139 passed, 1 skipped. Judge audit: UPHELD WITH LIMITS (judge/R98_audit.md): causal attributions withdrawn; gain is vs cpflow's weak default; Re_τ 170 goes against. |
| 99 | turbmom_r99_couette_decomposition, turbmom_r98_couette_oracle; tests/test_r99_nut_scale.py, test_r98_oracle.py, test_agent_setup.py 7 passed | PASS | 2026-12-11 | parent | fresh worktree at 49226b5, pinned env (numpy 2.5.5); both logs OK. Child reported pytest 142 passed, 1 skipped. Judge audit: UPHELD WITH LIMITS (judge/R99_audit.md): partly seen; no additivity shown (one order only); R3 estimate misses. |
| 100 | turbmom_r100_couette_tabulated; post-audit turbmom_r100_eps_convention; pytest 144 passed, 1 skipped | PASS | 2026-12-11 | parent | fresh worktree at 6304d22, pinned env (numpy 2.5.5); log OK; eps-convention log OK at a337f47. Judge audit: UPHELD WITH LIMITS (judge/R100_audit.md): NOT CONFIRMED in all three eps conventions, by 0.03 point at the raw one; source vs Re not separated. |
| 101 | turbmom_r101_couette_lm501; HUNT #1 follow-up 2 turbmom_hunt1_couette_lm501 | PASS | 2026-12-11 | parent | fresh worktree at 330c65b, pinned env (numpy 2.5.5); both logs OK. Judge audit: UPHELD WITH LIMITS (judge/R101_audit.md): box spread > sampling spread; tests eps only to the 1/4 power (follow-up 2 then tested the transport directly). |
| infra (scorecard K) | turbmom_scorecard_k; tests/test_scorecard.py 20 passed | PASS | 2026-12-11 | parent | fresh worktree at 0ab9d2d, pinned env (numpy 2.5.5); log OK (about 60 min on 1 job). Principle and k-w 2006 bit-identical to scorecard_unified on 74 rows. |

## Independent derivation replay (Codex, 2026-12-10)

Fresh worktree at `bc29a06` (research files from `5f27208`).
Verifier ENV: Python 3.12.14, NumPy 2.5.3, SciPy 1.18.1, SymPy 1.14.0.
Replayed with `tools/verify_logs.py --jobs 3`.

| Derivation | Validation script | Replay |
|---|---|---|
| D10 | `validation/turbmom_d10_half_extent.py` | PASS |
| D11 | `validation/turbmom_d11_free_edge_scales.py` | PASS |
| D11 | `validation/turbmom_d11_gradient_cap_forward.py` | PASS |
| D12 | `validation/turbmom_d12_sink_width_apriori.py` | PASS |
| D12 | `validation/turbmom_d12_sink_width_forward.py` | PASS |
| D15 | `validation/turbmom_d15_production_fraction_closure.py` | PASS |
| Suite | `python -m pytest -q` | PASS (106 passed, 1 skipped) |
| infra (planner + vault) | tests/test_planner.py, tests/test_vault.py; full pytest 196 passed, 1 skipped | PASS | 2026-12-11 | parent | fresh worktree at 4538f93, pinned env; no log, solver or default changed; planner.md --check current |
| infra (CI redesign) | ci.yml, nightly.yml, tools/check_repo.py, tools/ci_plan.py, tests/test_ci_tools.py | PASS | 2026-12-11 | parent | first ci run on main at d3047fa green (gate, 2.6 min); the duplicate branch run skipped as designed; nightly not yet run |
| 103 | turbmom_r103_couette_additivity, turbmom_r103_kfixed_estimate | PASS | 2026-12-11 | parent | fresh worktree at 46f0613, pinned env (python 3.13.18, numpy 2.5.5, scipy 1.18.1); judge audit re-ran both OK |
| D38 (diagnostics) | turbmom_d38_apg_bands, turbmom_d38_inner_transport | PASS | 2026-12-11 | parent | fresh worktree at 2cb6a76, pinned env; judge re-review SOUND WITH LIMITS (negative derivation; claims limited per judge/D38_derivation.md) |
| infra (2-D RANS) | turbmom_rans2d_laminar, turbmom_rans2d_channel, turbmom_rans2d_flatplate, turbmom_rans2d_backstep; tests/test_rans2d.py 4 passed | PASS | 2026-12-11 | parent | fresh worktree at 0e913ae, pinned env; flatplate_273 (71 min) not replayed; step level 2 not run; grid change on step x_r 1.8% (levels 4/3), +2.1% vs CFL3D |
| data (step and hump profiles) | turbmom_step_profile_targets, turbmom_step_profile_sa_baseline; data/backstep_driver1985_profiles/make_profiles, data/hump_greenblatt2006/make_profiles | PASS | 2026-12-11 | parent | fresh worktree at fba8650, pinned env; data only, no model evidence |
| D40 (diagnostics) | turbmom_d40_outer_cap | PASS | 2026-12-11 | parent | fresh worktree at 0495c12, pinned env; judge DERIVATION SOUND WITH LIMITS at b628896, required fixes checked by the parent against the judge's list; data only, no march, no model evidence |
| D39 (diagnostics) | turbmom_d39_step_rule; tests/test_rans2d.py 4 passed | PASS | 2026-12-11 | parent | fresh worktree at 0d11ede, pinned env; negative derivation, judge final review SOUND WITH LIMITS at 5f8e987, wording fixes checked by the parent; the step was not solved; formula-level checks only, no model evidence |
| D41 (diagnostics) | turbmom_d41_outer_length | PASS | 2026-12-11 | parent | fresh worktree at the merge of cd8de6a, pinned env; judge DERIVATION SOUND WITH LIMITS at 045ee9b, required fixes checked by the parent against the judge's list; data only, no march, no model evidence |
| turbmom_scorecard_k_r61 | turbmom_scorecard_k_r61 | PASS | 2026-12-11 | parent | fresh worktree at a450c44, pinned env (about 3 h wall under load); Result 61 per row with the two-grid check: 51/73 pass, wall jet S and y_m not grid-converged; Principle and k-w columns bit-identical to scorecard_unified |
| infra (body-fitted 2-D RANS) | turbmom_rans2d_curv_order, turbmom_rans2d_curv_channel, turbmom_rans2d_curv_hump, turbmom_rans2d_curv_hill; tests/test_rans2d_curv.py and tests/test_rans2d.py 10 passed | PASS | 2026-12-11 | parent | fresh worktree at 9fc6c14, pinned env; TMR hump SA against CFL3D: separation +0.09%, reattachment +0.10% on 409x109; hill is capability only (separation not grid-converged); reference models only, no evidence for the rule |
| R61 grid check (wall jet, starred rows) | turbmom_r61_gridcheck_wj_dx, _wj_dy, _wj_outer, _sim, _sim_r05 | PASS | 2026-12-11 | parent | fresh worktree at 18e907e, pinned env; wall jet S converges to 0.0586 (fails), y_m/y_1/2 to 0.147 (passes); plane wake star is a tolerance artefact; round jet limit 0.0859 on the band edge; mixing layers not re-checked here (R61.md row 4: below the band in the grid limit). The bar does not read these logs yet |
| data (high-Re wall profiles) | turbmom_highre_wall_targets | PASS | 2026-12-11 | parent | fresh worktree at 280badd, pinned packages (numpy 2.5.3); data only: ZPG DNS/LES/PIV and APG DNS profiles with -uv; no law tested |
| D43 (diagnostics) | turbmom_d43_recovery_layer | PASS | 2026-12-11 | parent | fresh worktree at 87cd118, pinned packages (numpy 2.5.3); judge DERIVATION UNSOUND at 10f7760, SOUND WITH LIMITS at 2195184, remaining fixes checked by the parent at 87cd118; data only, no model evidence |
| D42 (diagnostics) | turbmom_d42_step_ownership | PASS (local), DIFF on CI runner | 2026-12-11 | parent | fresh worktree at c7beebb, pinned packages; on the CI runner (run 48823336398) two lines differ: iteration counts only (442 vs 383, 1199 vs 1081), same x_r/H. The fast solver's path depends on the processor; open |
| infra (fast solver set) | turbmom_rans2d_fast, turbmom_rans2d_fast_l3ref, turbmom_rans2d_backstep_l2 | PASS (local), FAIL on CI runner | 2026-12-11 | parent | fresh worktree at c7beebb, pinned packages, all OK; on the CI runner turbmom_rans2d_fast and turbmom_rans2d_backstep_l2 stop with 'Factor is exactly singular' in the scalar step (rans2d_fast.py splu). Not reproduced locally, including with AMD-type BLAS kernels. Stays PROVISIONAL; no result may rest on the fast solver until this is explained |
| gate (all logs changed since fb0cfea) | 27 scripts in two shards | PASS (local) | 2026-12-11 | parent | fresh worktree at c7beebb with the pinned numpy 2.5.3: shard 0/2 14 OK, shard 1/2 13 OK; check_repo clean; pytest 217 passed, 1 skipped. This replaces the replays made under numpy 2.5.5 (see note below). CI itself is not green: see the two rows above |
| D44 (diagnostics) | turbmom_d44_data, turbmom_d44_oracle, turbmom_d44_groups | PASS | 2026-12-11 | parent | data and groups replayed in a fresh worktree at 13ac5d7; oracle replayed at 9cf41e9 (script and log unchanged since), pinned packages; judge DERIVATION UNSOUND at 9cf41e9, SOUND WITH LIMITS at 27e3848, text items checked at 13ac5d7; second opinion (different model family) SOUND WITH LIMITS at b37f7d0, with a narrower reading of T3 and E3 that stands; scoped negative, no model evidence, not an impossibility result |
| D43 (second opinion) | turbmom_d43_recovery_layer | PASS | 2026-12-11 | second-opinion judge | replayed by the second judge with pinned numpy/scipy/sympy (python 3.12); SOUND WITH LIMITS at b37f7d0; adds domain conditions on E2 and E3 and a normalisation mismatch in the first S-a clause; none changes the x/H 32 outcome |
| D46 (reduction, line nonlocal) | turbmom_d46_wake_jet_reduction | PASS | 2026-12-11 | parent | fresh worktree at 16dccab, pinned packages; judge DERIVATION SOUND WITH LIMITS at eb2b436, fixes spot-checked by the parent at 16dccab; a reduction of the wake/plane-jet row, not an impossibility result and not evidence for a rule; second opinion pending |

Note, 2026-12-11 13:20 UTC: the parent container held numpy 2.5.5 and pytest 9.2.0, not the pinned 2.5.3 and 9.1.1, for the rows above dated 2026-12-11 from "D38 (diagnostics)" on (their "pinned env" is wrong in that respect). The pins were reinstalled and every log changed since fb0cfea is being replayed with them; the outcome is recorded below. `verify_logs.py` now prints a WARN line on any pin mismatch and a test fails on one.
| scorecard-sep salvage (8239eeb) | k-omega 2006 port in the curvilinear solver (opt-in), channel log, separated-flow status table | PASS for the channel log and tests (replayed at merge on ecbd1a1 base; 7 solver tests pass). The scorecard itself is unfinished: every k-omega separated cell is "not finished" | 2026-12-11 |
| infra C-grid checkpoint (2651042) | wake cut, far field, TMR NACA 4412 grid and data (all opt-in) | PROVISIONAL. Tests pass at merge (11) and curv_order replays. The 4412 log is one coarse grid (113x33), not grid-converged and not a verification; replayed by the parent at 2119051: OK | 2026-12-11 |
| D45 (ba17a63) | bound for local rules scaled on centreline difference and half-width: wake/jet spreading ratio between 1/4 and 1/2 | PASS: log replayed in a fresh worktree at ba17a63; judged twice, SOUND WITH LIMITS; four small text fixes still owed (report 2); second opinion from a different model family pending, so not yet an impossibility result | 2026-12-11 |
| D47 (2484df2) | scale-source statement, narrowed: with the molecular stress neglected, a viscosity-free single-intensity closure leaves the log-layer slope undetermined; one example with the molecular stress kept | PASS: log replayed at merge; judged three times (UNSOUND as first stated, then SOUND WITH LIMITS twice); revision 3 applies report 3's fixes and was spot-checked by the parent, not re-judged; second opinion pending | 2026-12-11 |
