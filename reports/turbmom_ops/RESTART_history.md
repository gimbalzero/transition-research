# turbmom: dated history of the restart notes

## State of 2026-12-26, 18:45 UTC (moved here 2026-12-27)

- **Read the [theory book](theory_book/README.md) first** (owner, 2026-12-25): the blackboard has what we believe, what is closed and the next step; the lab book has the reasoning.
- Form 1c is set aside, not refuted. Round four (eight ideas) ended without a form. Every idea team so far stops at the same unknown: how long swirls stay in step.
- **The big push runs until 27 December, 11:00 UTC** (owner's yes, 26 December): [who does what](push_12_26.md). A judge reads each plan first. The coordinator calls those judges, keeps the theory book, and closes the push.
  - Merged: Odette, Horatio, Imogen, Marcellus, Isaura, Serafina, Gwendolyn, Anneliese (sealed records there: session not archived), Anatole (second program agrees), Cressida (exact control, audited; end states kept there).
  - **Form 1c in real time.** RT1 (memory cut at 1.5 units) ended: row guard clear, "lives for 20 units", provisional until RT2 (half step, about 19:25) agrees and a judge has audited RT1, RT2, RT4, RT5 together. RT2 agreed and RT1 [counts, with limits](judge/push_bench_real_time_audit.md). Checks of its late stretch run since 19:12 UTC ([gate](judge/push_bench_late_checks_gate.md)): RT5x about 00:15, RT1w (births whole) about 01:15, RT2x by its clock at 08:20 UTC. RT4x (cut at 3 units) agrees with RT1 to t = 20, [upheld with limits](judge/push_bench_window3_audit.md). RT6 (full memory, only to t = 10) about 02:30 UTC (00:30 to 05:00). RT3 dropped, its guard file stays closed. The exact equations on the same waves live for 20 units, so a "died" couldn't be put down to waves and box alone.
  - **Restarts:** a saved state is only readable with the basis of the processor class that wrote it. RT4, RT4x, RT6 checked and clear; RT1, RT2, RT5 loaded no state. Net A is to be checked by Fitzwilliam. `tools/v2_bench_basis.py` does it.
  - **Direct search for a steady state: no wall search tonight.** The search in factors (gate: [Anselma](judge/push_factor_search_gate.md)) had to pass a hard practice case first. Case (a) ended 18:08 UTC by its rules with "no hard case in the whole list": no start got far enough. The search wasn't tested on anything hard and nothing about form 1c follows. A new plan and gate are needed; births enter whole from now on.
  - **Waiting for the owner:** the closed memory figures (P, Q, K), stopped by a safety control on every machine; RT5's file had gone out (da810c8e) and isn't opened. Nobody looks for another way. Aurelio's table on disk: the owner said yes (18:20 UTC), done.
  - **Box D, form 1c held against a true wall-bounded flow:** misses on energy by wave and by wave and height, undecided on what feeds -uv; [upheld with limits](judge/push_exact_check_box_D_audit.md), provisional. Marguerita (claude/push-exact-check-repeat, merged) repeated it from the start, bit for bit the same. Box C: the same three words, [upheld with limits](judge/push_exact_check_box_C_audit.md); Wolfram (claude/push-exact-check-repeat-c) repeats it. Form 1c without its cap runs on D since 21:52 UTC. The diagnosis without the cap has a [go with conditions](judge/push_box_D_diagnosis_gate.md); the older closure as a scale is struck. The truth library's box A may be used from y+ 30 up, with its label; C and D are released.
  - Clothilde: memory of singles under shear (sets A, C), words about 23:00 UTC; trios void. Dashiell: set 2 about 21:00 UTC, then a judge on the single swirls; the trio reading in the moving frame is with Annelise; its new sets would run to about 14:00 UTC on the 27th.
  - Honorine (log layer): done and merged; form 1c not solved there, no kappa; next steps in `push/log-layer/report.md`, section 6. Whoever goes on, not Honorine, sets a solve that isn't pushed.
  - Search 6 (Fitzwilliam), net A: "not finished"; no repeats; the diagnosis of its stall is [not upheld as written](judge/push_net_A_stall_audit.md): the cause isn't known.
  - Simulations: Bertrand A and B extended, marks read (A settled, not converged); Marisol box E read once about 00:25; Calliope grid B 01:45 to 03:15, stop 05:00; Ludovic done. In a box twice as long the one effect seen on grid A is small.
- Main has the theory book of today (87c98364). The session branch had a full green CI run at 4c238419.


Archive, not instructions: newest first, up to 2026-12-21 21:25 UTC. The current state is in [RESTART.md](RESTART.md).
Older entries name roles, rules and files that no longer exist.

**2026-12-21 21:25 UTC: the 1-D benchmark definition is complete: 119 scored rows FROZEN WITH LIMITS** (108 wall-bounded, 5 free shear, 6 transitional roughness; `judge/b1d_spec_draft4_gate.md`, `judge/b1d_f7_f5t_gate.md`; `b1d/SPEC.md`). The judge's six fixes for the last 11 rows are applied; a mechanical comparison was enough. Owed before scoring our rule: its own edge and start statement for free shear, and one calibration standard for all rows. Next: the solver (`claude/b1d-solver-1d`) adds F7 and transitional roughness after the wall-bounded flows.

**2026-12-21 21:05 UTC: the 108 wall-bounded 1-D rows are FROZEN WITH LIMITS** (`judge/b1d_spec_draft4_gate.md`; `b1d/SPEC.md` sections 5, 9 and 13). Bands are in `rows.json`, set by `tools/b1d_bands.py`: source 6, partial 2, independent sources 16, source against itself 4, floor 80. Free shear (F7) and transitional roughness are not frozen; the rows helper has the judge's list, and F7 needs a new gate. Next: the verified 1-D solver (`claude/b1d-solver-1d`, SPEC section 8, judge audits it), then S-A, k-ω 2006 and SST; our frozen rule only when the owner says so.

**2026-12-21 20:05 UTC: owner decision, all work moves to the newest Opus and Sonnet.** The rules are in `AGENTS.md` ("Models", "How to work"); the exact IDs are kept out of the repository, and the owner names them. The name `sonnet` still resolves to the previous Sonnet in these containers, so launch helper sessions with the exact ID and check `last_served_model`. B1D stage three (`claude/b1d-su2-f1f2f6`) is being handed over to a new session. v8 (`claude/v8-su2-wall-rows`) stays paused and restarts in a new session when the owner resumes it.

**2026-12-21 20:30 UTC: owner decision, bands come from the sources.** The rule is in `b1d/SPEC.md` section 5, fixed before any paper was read for it. Two helpers finish the benchmark definition: `claude/b1d-bands` (read the primary sources, propose a band per row) and `claude/b1d-rows-freeshear` (rows for jets, wakes, mixing layers and transitional roughness). The judge returned draft 3 NOT FROZEN (`judge/b1d_spec_draft3_gate.md`); draft 4 answers it, except for the bands. One more judge gate follows when both helpers have delivered: it covers draft 4, the bands and the new rows. Helper sessions: bands …rWj4pjuaX5Hdjsbta, rows …tjan6brAXKAyLjAAq. The 1-D solver helper (`claude/b1d-solver-1d`) stays paused until the spec is frozen. No model is scored. First bands proposal (52c5c45): a 11, partial 2, b 10, c 3, floor 82; sent back for missing independent sources and the new w_c. SPEC section 11 item 3 has an open question for the judge on part b (half range or full difference).

**2026-12-21 20:17 UTC: owner decision, all other work paused; finish the 1-D benchmark definition first.** The benchmark is now one page, `b1d/SPEC.md` (draft 2, at the judge). 2-D and 3-D work is parked in `parked_2d_3d/README.md`. Paused: the 1-D solver helper (`claude/b1d-solver-1d`), both SU2 helpers, the CFL3D channel runs, and the R86 AVX2 replay (stopped before it finished; still owed). Open before the freeze: free-shear rows, transitional-roughness rows, and the owner's decision on the bands.

**2026-12-21 20:15 UTC: owner decision, 1-D is separated from 2-D and 3-D.** 1-D is checked off on 1-D solves alone; a miss goes back to the 1-D derivation; then 2-D, then 3-D. Written as amendment 3 (`benchmark_1d_design.md` section 20), going to the judge. Both SU2 helpers were told to save, hand over and stop; their work is the 2-D and 3-D set. Next: a verified 1-D solver for S-A, k-ω 2006 and SST on all 14 flows (82 distinct cases, 108 rows), then the three columns, then our frozen rule.

**2026-12-21 20:03 UTC: owner decision, full focus on 1-D.** 2-D, 3-D and rule work stay paused. The nine idle sessions of 2026-12-13 and the paused v8 session are archived (nothing unpushed; work on their branches). Helper on `claude/b1d-su2-setups` (…tfdPkdv5iXhJQG1Ks) builds the missing SU2 setups: rotating pipe, curved channel, sink flow; each needs its own judge gate (A2.3). Order from here: stage-three handover and finish; amendment 3 to judge and referee; rotating channel and transpiration rows; the three new setups; then F5 rough walls, F7 and F5-transitional plans.

**2026-12-21 (later): B1D design FROZEN WITH LIMITS** (judge rev5 c47d98e; referee CONCUR WITH ADDITIONS; amendment 1 §17 drafted, gated with the row list). Stage two (rows.json, seen tool, SU2 smokes) given to the v8 helper session on `claude/b1d-rows`. Next: GATE rows.json + amendment 1, then SU2 setups and standard-model runs. F7 and F5-transitional need their own plans.
- 2026-12-21 13:11, owner yes: SU2 patches for F3 spanwise rotation (incompressible Coriolis source) and F4 transpiration walls. Helper session …t4ak42e79cfybD7ih, branch claude/b1d-su2-patches. Each patch is behind an option, defaults bit-identical, with laminar exact checks and observed order. Rotating pipe and curved channel get setup notes only. No scored row is run before amendment 3. The 3-D baselines helper was archived to stay within the 3-helper cap; its work is on claude/3d-baselines at b8c6637 (paused by owner order).
- 2026-12-21 (afternoon), owner decision: build a solver verification suite AFTER the B1D reference columns are done. Contents, per dimension (1-D, 2-D, 3-D): (1) laminar exact solutions and manufactured solutions with an observed order of accuracy, including turbulence-model source terms and our rules' terms; (2) NASA TMR code-to-code cases (2-D: flat plate, bump, NACA 0012, hump, backstep; 3-D: bump), with CFL3D as the second code; (3) mesh convergence and a fixed stop criterion; (4) built-in checks (momentum balance, mass, 1-D/2-D/3-D consistency); (5) a regression suite, short version in nightly CI and full version on every SU2/CFL3D build or patch, with defaults bit-identical. Tolerances are committed before any run. A helper session builds it; it is queued until stage three reports.
- 2026-12-21 (afternoon), owner decision: build NASA CFL3D here and make it the project's second solver, used to separate solver problems from model problems. Coordinator's plan, pending the TMR flat-plate check: a script (tools/crosscheck), not a solver-as-agent; a seeded sample plus every row near a band edge or with an unsettled mesh; differences above the threshold are findings; an independent setup agent for each new flow type. The CFL3D build and the TMR flat plate are running as a subagent.
- 2026-12-21 06:25: B1D row list FROZEN WITH LIMITS at ca4a844 (108 rows; judge re-GATE `judge/b1d_rows_regate.md`; freeze record §19, bbabc92). Stage three launched: SU2 S-A / k-ω 2006 klim / SST-Vm on F1, F2, F6 (session …r6VYKeQvekTkqPgny, branch claude/b1d-su2-f1f2f6); our rules not run. Owner questions open: SU2 patches for F3 rotating channel and F4 transpiration; CFL3D install.

**2026-12-21 05:21 UTC: owner decision, SST is a standard reference model** beside S-A and k-ω 2006, everywhere (CLAUDE.md, goal.md tier 1, lines.md). It is scored in SU2 (`SST_OPTIONS= V1994m`, TMR SST-Vm); no in-house SST yet; no SST column on v7 until scored; first on B1D.

**2026-12-21 05:13 UTC: owner decision, build a world-class 1-D benchmark first.** Design what is missing (rows, data, bands, profile scoring, solver and SU2 paths), run only the standard models (S-A, k-ω 2006, SST) on it, and do not run our rules yet. Step 1: in-repo inventory and literature survey (sonnet subagents), then a design document, judge GATE, then build. Rubric of the current 1-D rows: `rubric_1d.md`.

**2026-12-21 05:07 UTC: owner decision, everything paused; focus is getting 1-D to 100% first.**

All three helpers were told to stop at a checkpoint, commit a RESUME note and wait (v8 `claude/v8-su2-wall-rows`, 3-D/2-D baselines `claude/3d-baselines`, pt2 `claude/pt2-implement`). The 2-D-first order below and the kw06 rerun (v8 plan amendment 1) are on hold, not cancelled. Next: define the 1-D row set and target with the owner, then a derivation aimed at the 1-D misses (plane Couette 5/6 low by 3.5-7%, KKH moving wall, open channel Re_tau 181, ZPG low Re_theta, APG x = 600, free-shear spreading 2/11).

**2026-12-21 04:50 UTC: owner decision, 2-D fully benchmarked before any 3-D.**

Order:
1. SU2 baselines reproduce NASA TMR in 2-D: flat plate (done), 2-D bump (gate running), hump and NACA 4412 (helper `claude/3d-baselines`, plan first).
2. rans2d vs SU2 flat-plate gap (12.9%) explained (helper `claude/pt2-implement`).
3. PT2 SU2 vs 1-D march gap on the plate (−2.9%, 12.8% near the inlet) explained.
4. v8: every 2-D row re-scored in SU2.
5. P87c blind separated rows (owner's go).

Paused: the 3-D bump runs and the D89 duct implementation. D89 (principle-pt2q) stays FROZEN at f521ae8 for later. Survey of 3-D flows: `survey_3d_flows_2026-12-20.md`.
Owner decision 2026-12-21: one k-ω ZPG rerun in v8 at a 60000-iteration cap, declared on the v8 branch before it runs; G2 only if G1 converges; a second failure is recorded as unconverged, no further retry.

**2026-12-18 22:35 UTC: helper claude/harness-fixes-1218.** Architecture docs follow today's owner decisions (frozen set, SU2 solver of record, 1-D/2-D/3-D, second opinion removed). Judge AUDIT of F8 and of the v6 scoring change: both UPHELD WITH LIMITS (judge/f8_convention_audit.md, judge/v6_scoring_audit.md); text fixes applied, scorer unchanged. Owed to the coordinator (scorer side): owner_switch has no end condition if the R116 replay fails; tests/test_progress.py 5 failures; planner.md labels v6 as 'reading of Result 113'; progress.py text 'corrected inflow ... for every model' (K columns are F8-off); bar does not separate calibration rows. Prior art D85 part A: N2 (Baldwin–Lomax is the published field-quantity form). Fifteenth strategy review written.

**2026-12-20 17:25 UTC: owner setting on models; D87 and R119 merged.**

Models: from now on, helper sessions and subagents run on `sonnet`. `opus` needs the owner's yes for each task. At most three helpers at once. The two role skills are updated.

- D87 merged. Judge rev 2: SOUND WITH LIMITS. Referee: CONCUR WITH ADDITIONS. §15 additions made. The rule is version `principle-pt2`; it reduces to the lobe version L, not to the scored c1. Predictions are frozen in §15.3.
- R119 merged, PROVISIONAL. AUDIT: upheld with limits.
  - The textbook baseline passes 17/60 rows (Eitel-Amor 7/7, Superpipe 10/12).
  - By the frozen rule, c1 beats it: 33 against 17. c1's side had been seen, and most of the lead comes from HRTF.
  - Owed before PASS: the referee.

Sessions:
- D87, R119 and D88: archived.
- Rkein WIP: being pushed.
- v8: being restarted on `sonnet`.

**2026-12-20 17:05 UTC: D88 closed (SOUND WITH LIMITS, merged); sessions cut back (owner: too many).**

D88, the Superpipe diagnosis:
- Firm: numerics are not the cause. c1 sits +0.8 to +1.4% from the pipe DNS at Re_τ 6008 and 12055.
- Post hoc: the Superpipe λ sits +4.4% ± 1.2% and +4.35% ± 1.0% above that DNS, at y⁺ ≥ 100.
- Still open: R1, R1′, R5b and R4. R118 stands.
- Owed: the after-stage novelty check, and independent high-Re friction data (Hi-Reff, CICLoPE).
- Judge reports: `judge/D88_derivation.md` and `judge/D88_derivation_rev1.md`.

Sessions:
- The owner cap is at most three helper sessions at once.
- Rkein march convergence is paused (WIP on `claude/rkein-march-convergence`).
- Running: D87 (rev 2 with the judge), R119 (solving) and v8.

**2026-12-20 16:40 UTC: D87 judged UNSOUND (rev 0); three helpers started (owner-approved).** D87: the algebra holds, but the operator is not unique (nearest-root ties depend on order). Text and code disagree in two places, R2 skipped the momentum-quiet test, the corner τ̂ is singular, and the result depends on the domain cut. PT2 reproduces the lobe version L, not scored c1 (T); I recommended to the owner that it be named as its own version. Corrections were sent to the session.

New helpers:
- D88, Superpipe diagnosis, paper or data only (`claude/d88-superpipe-diagnosis`).
- Rkein APG march convergence, numerics behind an option (`claude/rkein-march-convergence`).
- R119, the textbook mixing-length baseline on R118's rows; reservation and GATE first (`claude/r119-baseline-r118-rows`).

**2026-12-20 15:35 UTC: D87 started, the Principle's 2-D/3-D field form (owner request).** It continues D85's open items: item 7a off the chord, the reading A/B fork, τ̂ off the wall-normal line, ownership versus nearest wall, |S|, and the chord direction. It builds on D86's lobe-end edge. The aim is a unique l at every point of any state, bit-identical to 1-D, and implementable in SU2 (v8 `principle_su2_port.md`). Failing on accuracy is acceptable; being undefined is not. Earlier work it rests on: D39, D42, D43 (negatives), D85, D86, prior art `principle_2d_tensor_form_before.md` (field generalisation N0, Baldwin & Lomax 1978). Helper session on `claude/d87-principle-2d-field`. The judge reviews in DERIVATION mode when the draft is ready.

**2026-12-20 15:55 UTC: R118 verified PASS (not bar-moving).** In-house interim reading, never-seen rows outside the bar.
- Passes: c1 33/57, k-ω 25/44, S-A 19/53. The columns' rows differ, so this is no ranking.
- Blind rows: c1 5/5 on Sillero. That is not out-of-sample for c1's C_f curve, because R77's march already brackets the range. k-ω 4/9; S-A 2/5, which depends on resolution.
- c1 fails Superpipe (−3.3 to −5.8%) and the round wake. Rkein is not passed in any column, and most of its rows are not two-level resolved.
- Checks: judge upheld with limits, referee CONCUR WITH ADDITIONS (§15), replay byte-identical.
- Owed: the Superpipe c1 shortfall and the Rkein march convergence are the clearest new failure rows for the frozen set.

**2026-12-20 14:15 UTC: I27 KILLED; thin-bubble measure check reads ARTEFACT (both screen-grade, merged from `claude/i27-screen`).** Solver validated on the tanh layer: R_t 1.313–1.318 against 1.315. With the measured ν_t, all 364 two-grid-verified saddles are convective. The sharp lips come closest (−0.044); the smooth bubbles come no closer than −0.099. The kill holds however the 245 undetermined stations are read. Measure check: D > 1.5 on 3 of 5 flows, and conv-div's ratio_l is in band. But ratio_θ is 0.38–0.71 on all five flows, and none reaches WMM's C_δω of 0.16. So the measures disagree on how slow and in what order, but every one reads below canonical. The thin tier needs a measure-specific target before any line aims at it.

**2026-12-20 13:20 UTC: R118 frozen; I27 screen started.** R118 re-GATE at 959aded6: FROZEN WITH LIMITS (`judge/R118_gate_rev1.md`); the R118 session was told to solve, carrying limits 1-4. Owner approved I27's first kill screen (P1-P5 from the charter) plus the thin-bubble growth-measure check (scout anomaly 1). Helper session on `claude/i27-screen`, sketch lane, screen-grade, with predictions committed before computing. Still in flight: v8 SU2 wall rows.

**2026-12-19 10:20 UTC: separated-layer evidence complete (screen-grade).** Xiao re-extracted near detachment (derived_near.npz; derived.npz unchanged); with Xiao the upstream screen reads SET EARLY IN THE LAYER at n 33 (+0.32/+0.29) and all four near-detachment candidates are KILLED at n 25-29. Prior art AFTER (N2; the implication 'a turbulence quantity must be carried' is N1, Johnson & King 1985, Simpson 1996; transported models also mis-predict these bubbles, Rumsey 2009, Coleman et al. 2018). The foundation question for separated rows goes to the owner.

**2026-12-19 10:05 UTC: owner approved both strategy-review-18 items.** (1) Separated family before any foundation call: prior-art AFTER check on the young-layer conclusion (subagent), and Xiao re-extraction near detachment with the open screens rerun at their frozen bars (session_017M8mhsY1UVenUB5v3vvoFV, branch claude/xiao-near-detachment). (2) Benchmark v8 starts: wall rows in SU2 for S-A and k-ω 2006 in 1-D/2-D/3-D, plus the Principle's SU2 port on paper (session_017M8mhqk5TJKDjZXxd7nJsm, branch claude/v8-su2-wall-rows).

**2026-12-19 08:30 UTC: nightly runner drift closed (merged).** `nightly_drift.md`: 5 real defects fixed, 12 machine-class drifts handled by AVX2 class references (owner approvals P1, P5 via P0, P9 recorded there); new check_repo rule 'inputs' (a log is regenerated with or after what it reads); SU2 source check reads committed outputs; the R115 option-off tests compare against a fresh same-machine run of a14199e. Errata appended to R21, R29 and R30 (claims resting on unconverged solves withdrawn or narrowed). R53's comparison column in unify_front/region moves (wall-jet S 0.1050→0.1354). Open: committed scorecard_unified.json lacks 3 diagnostic keys the code now writes.

**2026-12-19 08:10 UTC: Wilcox k-ω 2006 in SU2 (merged).** Patch `tools/su2_patches/0002-wilcox2006-komega.patch` adds KW2006 as its own turbulence model; S-A and SST byte-identical to the 0001-only build (12/12 files). TMR flat plate (Wilcox2006-klim-m): 545 grid C_f(0.97) +0.07% vs CFL3D, C_D -0.45%; grids agree to 0.2%/0.4%; in-house k-ω 2006 within 0.72%; 3-D extrusion reproduces 2-D to 1e-10. Not shown: MPI, channel. Report `solver_audit/su2_kw06.md`. Both reference columns can now be scored in SU2 for v8.

**2026-12-19 03:40 UTC: C2 killed in the sketch lane (screen-grade, not a judged negative).** Plan frozen at ed7923e before any run; outcome 9e25a68 (`sketches/c2_origin/PLAN.md`). The smooth-separation excess is a growth rate, not an origin shift (R_ω 1.62, R_l 2.12; shift needs ≤ 1.3), and the momentum-thickness virtual origin misses the sharp-lip intercepts by 1.8-5.2×. No derivation written. Open question for the separated family: which declared flow quantity sets a separated layer's growth rate. Session archived.

**2026-12-19 03:20 UTC: two sessions launched (owner approved).** (1) Separated family via inventor C2: screen the origin offset and smooth-separation excess first, then a derivation for the judge; SU2 2-D (branch claude/separated-c2, session_017M8mhttWoGns4xkuNNDnAp). (2) Wilcox k-ω 2006 as an SU2 patch, S-A/SST bit-identical, verified on TMR (branch claude/su2-komega2006, session_017M8mhs7Fxk4pYHZCJG16U4).

**2026-12-19 03:30 UTC: R117 verified.** D86's run (R117, option `edge_anchor='lobe'`) is merged and recorded PASS in verification.md after two judge audits, the referee and two independent replays. Outcomes: P86b″ PASS on calibration rows; P86c′ PASS; P86a FAIL 78/79 (APG m18n R2x, where the state overshoots at the domain top, R115 F8); P86d FAIL as written; ladder step 3 not beaten, so the bar does not move and `principle-c1` stays the default. Next per strategy review 16: never-seen rows (separated family via inventor C2), with the SU2 k-ω patch in parallel; both need the owner's go-ahead.

**2026-12-19 00:30 UTC: benchmark v7 and D86.** Owner decisions: each column's calibration and never-seen rows are shown beside the bar (benchmark v7; constants/calibration/; judge NOT UPHELD then UPHELD WITH LIMITS, referee CONCUR WITH ADDITIONS twice), and `principle-c1` is kept and disclosed as predating the fitted-once rule, tested forward with no refit (goal.md dated entry 2026-12-19). Never-seen: Principle 3/8 (KKH fixed-wall only; 5 separated rows have no solver), k-ω ≥18/55, S-A ≥26/60, not a ranking; free shear is calibration for the Principle. D86 (lobe-end edge anchor) closed sound with limits and merged; R117 (its run, option edge_anchor='lobe') passed GATE with limits and is running on claude/d86-lobe-end-anchor at d77a195. Inventor report on the separated shear layer: detachment-origin growth bound C2 survives marginally (N2). Next: R117 outcome, then audit; the separated-layer origin offset and the smooth-separation excess before any C2 derivation; SU2 k-ω patch and the v8 SU2 port.

**2026-12-18 23:20 UTC: SU2 patched build in the setup script.** `CPU_ARCH=haswell tools/su2_build_source.sh /opt/su2 patched` (11 min at -j 1) gives `/opt/su2/patched-haswell/bin/SU2_CFD`. On the TMR flat plate (1000 iterations) against conda 8.5.0: C_f max relative difference 5.8e-15, solution variables 6e-13 scaled, so round-off only, as for -march=native (not bit-identical: system compiler, not the recipe's). The environment setup script now builds this variant (owner approved the change); unproven until a fresh session starts.

**2026-12-18 23:00 UTC: CI.** Main CI had been red since about 07:37: the D82 pass-band check rejected bounds written with a trailing zero (0.2430), now accepted (tools/check_claims.py `bound_re`, test added); the R115 rescore timed out in verify-logs, and the long rescores are now listed in `validation/long_jobs.txt`, which `--changed`/`--all` leave out with a LONG line (owner rule of the same day: sampled replays, recorded in verification.md); the nightly now checks out full history. The nightly replay has failed every night since 12-12 on 17 scripts that do not reproduce on GitHub runners but do here; helper session claude/nightly-runner-drift is classifying them (nightly_drift.md due). Owner direction (same day): the S-A and k-ω reference columns move into SU2 with benchmark v7; SU2 8.5.0 has S-A and SST but no Wilcox k-ω 2006, so k-ω needs a KW-family USER patch checked against the 1-D cells (su2_source_build.md §5), or SST shown as a labelled extra column.

**2026-12-18 22:55 UTC: D85 closed and merged.** Four judge rounds and two referee reports (judge/D85_*.md, referee/D85_*.md). Part A SOUND WITH LIMITS: the field form PT reproduces today's inputs on the parallel rows and on one witness profile per marched and similarity type; today's edge needs a three-way anchor split (ledger #119), so R10/R11 are not met; l = 0 off the chord in 2-D is OPEN. Part B SOUND WITH LIMITS: no width constant fits free shear and the boundary layer under A80, A85.B1, A85.B3. P3rB (step x_r < 6.0 under reading B, sign-only assumption test of A85.8) is frozen and runs only after six GATE items (judge/D85_derivation_final.md). Critical path now: a label-free edge (inventor report due), then the SU2 hook.

**2026-12-18 22:40 UTC: no full replays (owner decision).** PASS = judge AUDIT upheld + short scripts replayed by verify_logs + for a bar-moving result a seeded random 10% sample (at least one) of its long jobs re-run from scratch (verification.md, top). R116 recorded PASS under it (541 of 542 jobs already identical); its replay session stopped and archived.

**2026-12-18 22:35 UTC: two new agents (owner decision).** `turbmom-referee` checks the judge on big calls (bar moves, derivation passes before a freeze, PASS rows, a line killed): own reading first, then CONCUR / CONCUR WITH ADDITIONS / DISSENT; reports in `referee/`. `turbmom-inventor` attacks one named blocker with candidate mechanisms and kill screens; reports in `ideas/inventor/`. First uses: inventor on the label-free turbulent edge (D85 finding A-1 and Part B); referee on the D85 re-review verdict if it passes. Replays (owner question): across 83 PASS rows, replays have changed no reported number; they caught a solver that crashes on another machine (rans2d_fast on the CI runner), a log with no generating script, and package drift. Owner to decide whether to cut full replays to spot checks.

**2026-12-18 22:25 UTC: SU2 in every new container (owner request).** The environment setup script now installs the packaged SU2 8.5.0 (`tools/su2_env.sh /opt/su2/pkg`, 11 s) and builds it from source (`tools/su2_build_source.sh /opt/su2 vanilla`: configure 79 s, compile 162 s on 4 cores, measured here 22:18-22:22 UTC). Unproven until a fresh session starts. The patched build (USER_ALGEBRAIC hook) is added to the script once `tools/su2_patches/` lands on main. D85 judged (judge/D85_derivation.md): Part A NOT UPHELD (reduction fails beyond the edges; the separated-row sign is a fork), Part B UPHELD WITH LIMITS; sent back to the helper for amendments.

**2026-12-18 22:15 UTC: owner decision, everything in 1D, 2D and 3D (R11 restated).** Every rule and every row is run in 1-D, 2-D and 3-D (plus whatever a row needs), SU2 the solver of record; a multi-D run of a flow that is 1-D on average must reproduce the 1-D answer (a dimension-consistency check). Jet-edge prior art (BEFORE, N2, stored): a velocity-level width is published and needs one constant per class (planar 0.07, axisymmetric 0.05); one c × half-width needs disjoint c for the two jets; untried: an integral or stress-profile width with one constant across jets, wake and mixing layer. Next for it: derivation (paper first), judged; it must also come in its 2-D tensor form.

**2026-12-18 22:05 UTC: owner decision (supersedes the 22:00 note): SU2 is the solver of record for EVERY row**, so that anyone can trust how the project measures and solves. In-house solvers become screening tools and cross-checks only. Consequences: (1) every row is re-set as an SU2 case and re-scored as a new benchmark version; until then the README bar keeps the v6 reading and says it is in-house; (2) references become SU2's own S-A and SST (recommended; Wilcox k-ω 2006 likely not shipped, to be confirmed by the build session); (3) the Principle's 2D tensor form (R11) is the critical path. Build session …s1rWrJ (claude/su2-source-build) scoped to: source build, bit-match, USER_ALGEBRAIC stub hook, and a porting plan per family.

**2026-12-18 22:00 UTC: owner decision, SU2 is the default solver for 2D and separated rows.** Our in-house 1D solvers stay the default for the 1D wall, boundary-layer and free-shear rows (they agree with SU2 within 0.5%, are far faster, and every committed score rests on them; defaults stay bit-identical). Blocker named: the Principle has no 2D form (its inputs are profile quantities: edge, wall distance, stress profile), so the separated rows need (1) a derivation of its 2D tensor form (R11), judged, then (2) an implementation in SU2 built from source. Helper session launched for the SU2 source build and its bit-match check against the packaged 8.5.0 on the TMR flat plate (S-A), no physics.

**2026-12-18 21:50 UTC: goal changed by the owner.** The zero-fitted-constants goal is replaced by one small set of constants fitted once on declared calibration flows and then frozen (goal.md, "Fitted once, then frozen" and "Keeping the constants honest": blind test first, implied-constant drift, ±5% sensitivity, refit only as a versioned event). The Principle is now a candidate (frozen set principle-c1; its calibration rows must be declared before its next claim). Next, approved by the owner: (1) data-only check whether the mild-APG misses are the tail of the x=600 deficit; (2) a derivation of the Principle's free-shear edge reference (jets spread too fast: plane +65%, round +21%), judged before any run. Failure map: principle_failure_map.md.

**2026-12-18 21:35 UTC: R114 closed, bar switched, second-opinion rule removed (owner).** R114: every owed cell replayed at 065cda9, byte-identical; verification PASS. R116: replay 541/542 identical; by the owner's decision the README bar now shows the v6 reading (Principle 39.2%, up to 42.2%; k-ω 37.6%; S-A 30.5%) before the last job (S-A ZPG ×100 caps, only three S-A cells well inside band) finishes; F8 on for every column. When the replay session (…rFW1wT, claude/r116-replay) reports: merge verify_r116.md, mark the R116 row PASS (the owner_switch sentence then drops from the README by itself), archive the session. The owner removed the different-family (second-opinion) rule; N3/N4 novelty items now need a second independent prior-art run instead. Next (owner): dig into where the Principle fails (free shear 2/11, separated 0/5, BL fails).

**2026-12-18 07:00 UTC: state.** K2d done: NO VERDICT (D81 §10.7; both seeds change m peak; x oscillates with dt,
run-to-run scatter 0.33 dominates; all six D81 values inside ±3 % uncertified). D81 parked (screen-grade for good).
claude/hz-fix merged (feb981f; `hz_row` option, its checks (2)(3) FAIL as frozen). D82 closed (fitted by ruling).
D83 closed (paper negative: componentwise multipliers collapse to energy κ_E). D84 (κ impossibility within L84):
first judge SOUND WITH LIMITS rev1-rev3, merged; second opinion (Codex) posted to Slack 06:35, pending. No run in
flight. Scout 2026-12-18 charters on main (ideas/scout_2026-12-18.md).

**2026-12-18 05:20 UTC: change of direction (owner ruling, goal.md).** D82 (host constants, merged 05e2cd9) closed:
setting a model coefficient so the model reproduces a DNS statistic of a reference flow is fitting, whether the DNS is
published or our own (two rulings, 2026-12-18). D82's exact result S1: a stationary-shear state forces β = αβ*, so the
log-layer κ is 0; no steady canonical problem fixes any host number. Hence no k-ω-type host can be constant-free; D81
stays screen-grade for good. New work targets models in which those coefficients do not exist. In flight: K2d (D81
§10.6, Couette time-step refinement, judged rev13 SOUND with limits) running with run_resumable on the C++ backend;
when its 3 decisive jobs are in data/d81_k2d/, run validation/turbmom_d81_k2d.py, commit the log, write §10.7. After
K2d: merge claude/hz-fix da39ae9 (hz_row option; its checks (2) and (3) FAIL as frozen, recorded in
data/d81_k2c_diag/REPORT.md), defaults unchanged.

**2026-12-17 14:25 UTC: state for the resume (coordinator).** Since the 22:35 note, on the D81 line (second-order rapid-distortion stress series on the π-only k-ω host; every number on that host is chosen, so all D81 numbers are screen-grade, fact 64):
- 3D solver `flow3d` (KMM velocity-vorticity, Fourier x Chebyshev, RK3/CN) built and checked: stage 1 (415b556, C1-C7) and stage 2, the k-ω host and stress models (e1da4a0, R1-R5). Options added, defaults bit-identical: shear-driven Couette (`drive="shear"`, bb7acf2, check S1-S3) and implicit x-z diffusion of k and ω (`hz_imp`, a4ac357; without it the channel blows up).
- K2c frozen in D81 §10 to §10.4: time-accurate 2D-3C rolls in multi-period boxes, Couette and channel, four jobs per row (grid, time step, seed). Judge: UNSOUND narrowly three times (rev8-rev10), then SOUND WITH LIMITS (rev11); limits adopted as reporting duties (§10.4). The owner chose the last judge pass.
- K2c run started at 0811789 (driver `tools/d81_k2c_run.py`, 12 jobs on 4 processes, about 38 CPU-hours, critical path about 12-20 h), resumed at 14:17 UTC after a container restart with `tools/run_resumable.sh validation/turbmom_d81_k2c.ckpt/run validation/turbmom_d81_k2c.ckpt/run.log 'validation/turbmom_d81_k2c.ckpt/*.npz' -- .venv/bin/python tools/d81_k2c_run.py`. Finished jobs land in `data/d81_k2c/`; when all 12 are there, run `validation/turbmom_d81_k2c.py` (frozen decision script, now PENDING), commit its log, write §10.5 with the reporting duties, tell the owner. Phase B (lifting A-2D3C) is frozen separately afterwards.
- Container lifetime (found 15:33 UTC): an idle session's container is reclaimed about 5 minutes after the turn ends, killing long runs. A harness-tracked background command (Bash run_in_background, e.g. a `pgrep` waiter, timeout up to 2 h, re-armed when it exits) keeps it alive. The K2c driver also saves every 120 wall seconds (4d81d2e).
- Solver audit: SU2 8.5.0 merged as a referee at the 0.5% level (bfb766d, 551f48c; its V3b 0.1% FAIL stays on record). Dedalus 3.0.5 cross-check of the 1D wall rows: 24/24 within 0.1% for S-A and k-ω 2006 (d5c6449). Open audit steps: 2 (marchers against SU2, one second-order marcher), 4 (rans2d against SU2), 5 (Dedalus against flow3d), 6 (scorer gaps); they wait for CPU while K2c runs.
- Still owed: R116 replay (on PASS tell the owner, post the second-opinion prompt; no bar switch before its report), R114 A2 replay, hill replays; open-access PDFs to the Drive folder.

**2026-12-16 22:35 UTC: resumed; owner ruling.** The owner is back; both replays told to resume from their checkpoints (sweep 23:33 UTC). Ruling (goal.md): a number our own code computes by solving the governing equations on a parameter-free canonical problem, converged and untuned, counts as derived; published DNS tables stay measured. Next: an oracle assumption test (is the π-only closure's outer layer adequate once the inner layer is right?) before any solver for the near-wall cell is built.

**2026-12-16 13:45 UTC: PAUSED by the owner; resume only when the owner returns.** Both running helpers were told to stop their runs (checkpoints kept), push their run record and start nothing: the Result 116 replay (`claude/r116-replay`, pinned e8dcf3a, 461 of 542 runs at 13:18) and the Result 114 step k-ω L2 replay (`claude/sep-yardstick-a2`, iteration 2800 of 4000 at 13:29). The coordinator's sweep timer is deleted. To resume: tell each to relaunch with `tools/run_resumable.sh`, and re-create the sweep. Research state: backlog facts 57 to 61 (two closed sketches on the π-only closure, the prior-art report on the wall offset, two scout reports). Open question to the owner: does a function computed once from the governing equations on the parameter-free near-wall problem count as derived? If yes, next is cross-field charter 1 (freeze the inner function from Couette data, blind test on open channel, annulus, duct); if no, the class proof (charter 2) and the constant-free wall goal stays open.

**2026-12-16 13:30 UTC: owner ruling, and one more closed sketch.** The owner rejected the fourteenth strategy review's recommendation (carry κ and the damping constant as measured wall inputs): every number in a rule is derived or set by the flow, measured inputs included, and the experiments continue in the coordinator session. Since the 08:50 note: Result 114 (separated yardstick) and Result 116 (band-edge re-read) are merged, audited UPHELD WITH LIMITS and PROVISIONAL (replays running on `claude/sep-yardstick-a2` and `claude/r116-replay`, the latter pinned to e8dcf3a; after its pass: tell the owner, post the second-opinion prompt, no bar switch before the report). Two sketches closed, both SCREEN-GRADE and both failing ladder step 2 (backlog facts 57, 58): the Principle with its fitted numbers removed (5/26; missing an outer reduction of the length), and Baumert's π-only two-field closure with a plain viscous wall (2/26; slope κ = 0.399 right, intercept B = 2.6 against about 5). What the two together say: a parameter-free log-law slope exists on paper; the open number is the wall offset B, i.e. how viscosity acts on the eddies next to the wall, and it must come out of the rule with no input. Next: a paper derivation of the viscous terms on the closure's own postulates, prior art first, judged before any run.

**2026-12-16 04:10 UTC: D77 merged as a judged negative** (SOUND WITH LIMITS twice; reports in `judge/`). Within the
Principle's form none of the examined conditions fixes p, q, c, κ or A; marginal stability (P7) and two others were
not attempted. Owed: a prior-art AFTER rating for D77; the judge on the ladder and error-size v1 (running); the
registry fixes; then the next candidate is the not-attempted route P7, with prior art first.

**2026-12-16 04:00 UTC: usage limit reached; state for the resume.** Main is at 8995332 plus this note. Every
helper was told to commit and push; long runs stay under `tools/run_resumable.sh`. Branches to pick up, each with the
checkpoint check before a merge:
- `claude/avenue-ladder` merged (037ffb1): the ladder script and its Principle pilot log are on main, unjudged; the
  ladder goes to the judge with the other two instruments before any candidate relies on it;
- `claude/registry-judge-fixes` (judge fixes 1-4 to the constants registry): merge, then the judge re-audits the
  registry and the error-size score v1 (merged at 8995332) together;
- `claude/d77-derive-constants` (D77 rev 1 complete at 507a58d8, not merged; selection conditions committed at
  72f8c98): back to the judge in DERIVATION mode, then the ledger wording from the report;
- `claude/r116-band-edge` (R116, 534 runs): when final, merge, AUDIT, replay, owner notice, second-opinion prompt;
- `claude/sep-yardstick` and `claude/sep-yardstick-a2` (R114 last cell): then the table, AUDIT, wire into the bar.
Owner's side: three papers for the (r/R)^q novelty rating; delete two old remote branches.

**2026-12-16 03:55 UTC: judge audit of the new instruments** ([report](judge/error_size_and_registry_audit.md)): error-size
score UPHELD WITH LIMITS (no ranking by median; rows without a value bias it; wall and boundary-layer bands are
tolerances); constants registry NOT UPHELD as described (scope, value matching, formal derived check, structural
choices missing). Nine required fixes; both go back to the judge before any use. D77 reported negative for all five
constants (1c4e53eb), with the judge in DERIVATION mode.

**2026-12-16 04:20 UTC: test avenue for the zero-fitted-constants goal built (24a94e0 and the next commit).**
Constants registry (`tools/constants.py`, `constants/principle.json`, `constants.md`; the Principle counts 6 fitted,
3 chosen); goal tiers 0a and 0b; the test ladder and the helper-session organisation in `lines.md`; lines
`stability` and `wildcard` benched in `lines.json`. In flight on helper branches: `claude/avenue-error-score`
(error-size score and profile diagnostics), `claude/avenue-ladder` (ladder script and Principle pilot),
`claude/d77-derive-constants` (derive p, q, c, then kappa and A). Owed: merge each after the checkpoint check and
the gate; a judge review of the error-size score before it is relied on; the pilot; judge DERIVATION on D77; R116
audit and replay, then the owner notice and the second-opinion prompt; R114 table; the thirteenth strategy review.

> **2026-12-16 03:45 UTC: goal changed by the owner to ZERO FITTED CONSTANTS** (goal.md, dated note; requirements R4).
> - The Principle (κ, A, p, q, c fitted once each) and S-A/k-ω are now labelled references; the README bar shows
>   0% for a constant-free rule (none scored yet) above the Principle's 32.6%.
> - In flight: D77 (paper only; derive p, q, c, then κ and A; session …usnAcG, branch claude/d77-derive-constants);
>   then judge DERIVATION. R116 (…r6gCQH) finishing; then AUDIT, replay, Codex second opinion via Slack. R114 A/A2.
> - Closed today: D76 (APG outer length, negative: not separable from a constant factor); LRA-T benched (9.23
>   UNSOUND). Novelty audit merged (Principle N2; (r/R)^q pending on three papers from the owner).
> - Owed: strategy review (thirteenth) on the new goal; lines.json re-charter (stability line first).

> **17:30 UTC update.** Result 113 verification PASS (confirming replay at 64c3597 OK, 904d94f). Benchmark v5:
> the README bar now shows only the Result 113 reading (owner instruction 12:40 done): Principle 32.6% (20/26, 12/34,
> 2/11, 0/5) beside k-ω 36.9% and S-A 32.7%. progress.py/planner.py/lines.py follow `current_reading`; scoreboard and
> planner regenerated; goal.md, CITATION.cff and README numbers updated. Next: R115 (APG inflow clip F8) GATE when the
> helper's draft arrives; R114 jobs A/B; a⁸ R5 on n64 and option-2 paper.

> **14:10 UTC update.**
> - **LRA-T a″ (frozen 9.6), formal verdict (fp65): UNCONVERGED.** Coarse κ 1.471 against fine κ 1.431 is a 2.8% gap,
>   over the 2% limit. Every valid state gives κ 1.43-1.93, against the band 0.37-0.43. a″ is closed; a⁵/a⁶ go on under 9.20.
>   One parse fix was disclosed in NOTES.md.
> - **Principle jets.**
>   - D55 is closed, judged SOUND WITH LIMITS: A65 is refuted, not a failure on a scored row.
>   - D56 (flank cut) and D57 (layer decay-index functional) are sketch negatives.
>   - D58 (Pope vortex-stretching invariant, zero in every planar flow) is in progress on claude/principle-jets-derivation.

> **Owner direction, 2026-12-17 (standing): prefer community-verified solvers.**
> - Where a community-verified tool exists for a job, it is the reference: SU2 for 2D/3D RANS (verified on NASA
>   TMR), Dedalus for spectral BVPs and cross-checks.
> - Our own codes stay where nothing verified can host our models (custom stress tensors, the KMM `flow3d`). There
>   they must reproduce the verified tool on shared cases first.
> - Plan and install tests: `reports/turbmom_ops/solver_audit/README.md`.
> - Score changes still go only through the claim lane, with the owner told before any bar change.
> - Owner, the same day: C++ is welcome when and where it is needed. That covers custom models inside SU2
>   (compiled from source), and moving hot solver paths from Python to C++. The same verification rules apply:
>   known-answer checks, committed logs, and reproducing the verified tool on shared cases.

> **Owner direction, 2026-12-17 (standing).** Flow is a 3D phenomenon. Everything we build must be accurate and
> correct, and must extend to higher dimensions as far as possible. In practice:
> - every stress relation is written and coded as a full 3D tensor relation in A = grad U (D81's rdt2 already is);
> - every dimensional reduction in a solver (1D, 2D-3C streamwise invariance, a single spanwise period) is named as a
>   ledger assumption with the test that would lift it, never left implicit;
> - a claim is limited to the dimensionality actually solved.
>
> For D81 after K2b, the owed lifts are:
> 1. oblique and streamwise-varying modes (α ≠ 0) in the linear operator, checked on a known 3D laminar answer first;
> 2. several spanwise periods (a box of more than one roll pair);
> 3. a 3D or unsteady run, before any law claim.

> **Owner instruction, 2026-12-15 about 12:40 UTC (standing).** When the Result 113 replay is recorded as PASS,
> update the generated progress bar in README.md and make it cleaner: it shows only the current, corrected reading
> (Result 113: the best rule's bar by family, our rules and the two reference models at their corrected scores).
> Remove the historical lines ("Before the numerics audit (v3)", "Not audited: Result 52") and the accounts of what
> was done to older rules; history stays in progress_history.md and the results, not in the bar. This needs a
> change to tools/progress.py and progress_benchmark.json (generator, never a hand edit of the block).

> **Yardstick outcome, 2026-12-15 12:15 UTC.** Result 113 merged to main (judged: GATE 1 FAIL, GATE 2 PASS WITH
> CONDITIONS, AUDIT PASS WITH CORRECTIONS, all in `judge/R113_*.md`; corrections section in R113.md). Reading:
> k-ω 36.9%, S-A 32.7%, Principle 32.6%, Result 61 31.2%, K2B 30.5% (stricter C1 reading: Principle 28.9%, S-A
> 30.5%). k-ω reads highest; the other four cannot be ordered; **no rule of ours is ahead of the standard models.**
> PROVISIONAL: the helper's fresh `verify_logs` replay is running; when it reports, record it in verification.md,
> then point `progress_benchmark.json`'s audited reading at the R113 JSON (only after PASS) and regenerate the README
> block and scoreboard. README has the section "The measuring stick"; goal.md and CITATION.cff carry the new
> numbers as provisional. History was rewritten on main (owner's decision) to drop checkpoint files: old → new
> SHAs in first_principles/NOTES.md; never merge `claude/frozen-run-alt` or `claude/baseline-verification` as they
> stand on the remote (they hold the old commits): take a filtered local copy, as done for R113.

> **Morning checkpoint, 2026-12-15 11:30 UTC (coordinator).**
> - **Yardstick.** Baseline verification merged ([baseline_verification.md](baseline_verification.md)): our S-A and
>   k-ω 2006 codes reproduce the published values where they exist (within about 1%; k-ω round jet −2.5%), but the
>   scoreboard's 25.9% and 21.0% are biased low by our numerics and scorer (S-A boundary-layer step, non-converged
>   similarity solves, a stop-test flag on converged k-ω cells, the marched mixing-layer recipe). Rough estimate
>   after fixes: S-A 32-34%, k-ω about 30%, level with or above our best rule (30.5%). The principle's ZPG rows are
>   step-converged (0.02 points). README carries a caution; nothing is to be called "ahead of the standard models".
> - **Result 113** (fixes behind options, the same audit on our own columns, re-scoring): reservation frozen at
>   b2a3b96 on `claude/baseline-verification` after GATE 1 FAIL and GATE 2 PASS WITH CONDITIONS C1-C8
>   (judge/R113_gate_1.md, R113_gate_2.md). Helper session_017M8mhuPPNrRh5ELoMPHwVX is implementing; defaults shown
>   bit-identical with options off (287 jobs). Ruling given: the k-ω marched-wake FREE test did not trigger, the
>   frozen text stands, the cell stays failed, a diagnostic bracket is reported. Owed after it ends: judge AUDIT,
>   merge, then the README section on the two models (owner instruction above), scoreboard, goal.md, CITATION.cff.
> - **LRA-T, a⁵ smokes (screen-grade, no κ seen).** n48 converged (dr 4e-5, state states_a6/smoke_a5_n48_run.npz);
>   n80 it 11 dr 1.6e-2 (branch frozen-run-cs015); n64 it 7 dr 3.3e-2 (frozen-run-fine2, log ..._n64_t40h);
>   n56@0.003 it 41 dr 1.0e-3 (frozen-run-cs0195). a⁶ smoke n48 it 25 dr 3.1e-4 (frozen-run-ximax60), bounded.
>   fp89 phase 1 on the n48 a⁵ state: ∫m^G/∫m − 1 = +0.102, +0.095, +0.072, +0.040, −0.061: marginal against the
>   10% gate G1, which is read once on the n80 state. fp89 phase 2 runs on frozen-run-alt (fp89_a5_n48h.log).
> - **a″ fine pass** (frozen 9.6, expected FAIL): still running on frozen-run-fine.
> - **This container restarts about every 45 min**: only jobs of minutes here; every long run is on a helper.
> - **Open with the owner:** eight 62 MB checkpoint files were committed by mistake in e12f789 and untracked in
>   6331767; they remain in history. History rewrite only on the owner's decision.
> - **Next:** n80 a⁵ state → gates G1-G4 of DERIV_LRA_T 9.20 → freeze a⁵ or a⁶ → judge → frozen runs → fp91.

> **Owner instruction, 2026-12-15 about 07:30 UTC (standing).** When the baseline verification
> (branch `claude/baseline-verification`) gives its final report: (1) fix whatever it finds wrong in our S-A and k-ω
> baselines (fixes behind options, defaults unchanged, convergence shown), and re-score the affected rows through the
> claim lane; (2) update `README.md` to describe the yardstick: the two industry models, what each is, how each
> scores here, how our copies compare with the published values, and what the literature already says about where
> they fail; (3) then continue the research autonomously toward the goal. Preliminary findings (07:15-07:21 UTC):
> k-ω agrees with the published values (channel, ZPG, plane jet, far wake; round jet 2.5% low); S-A has numerical
> errors of ours (ZPG march step error +4 to +14% at the scorecard step, similarity solver not converged on the
> round jet and wake, mixing layer not converged). Check whether the same march step error affects our own rule.


Read this to resume the research from where it stands. The parent session updates it after every result.

**Current state: read `HANDOVER.md` (removed 2026-12-21; in git history) first (2026-12-13).** The sections below are the running log; the opening sections date from 2026-12-10 and are superseded where they differ.


**Coordinator note, 2026-12-20 20:45 UTC.**
- Merged today: Rkein convergence (20ccd42), with the U_e smoothing option off by default; R120, the Rkein re-score (e962ffc, provisional), where each column passes 1/11 with numerics resolved, so the failure is physics.
- CI machine-class fixes (a81b1d5).
- Running: v8 SU2 wall rows (session …rFAbFae; ZPG and 3-D phases left) and principle-pt2 (session …sqVwwq; channel passes P87b1-3, flat plate running).
- Owner to delete claude/frozen-run-alt and claude/baseline-verification on GitHub; the proxy refused this session's delete. Nothing unique is on them except checkpoint files.
- Strategy review 21 written; next review at about 00:44.

## LRA-T checkpoint, 2026-12-15 06:07 UTC (overnight; owner away until ~12:00 UTC; supersedes the 05:28 one below)
- **Step 5′ decided (DERIV 9.12 step 5′ READING).**
  - n80 agrees with n64 within 1.1%, so n80 decides.
  - ∫m/∫g − 1 = 0.13-0.39 > 10% at every angle: A6 goes to paper, and a⁗ is not frozen.
  - The deciding grid for a⁵ and a⁶ is n80.
- **a⁵ (9.17)**, smokes bounded at n48 and n56@0.003 (helpers).
  - Tail flag: |m(20)| ≈ 1.5e-2 is above the 1e-2 of a⁵ rule 1, so TMAX5 must grow to 40 (NSTEP5 2000). This is owed
    as an amendment in the freeze entry.
  - Three-grid smokes at TMAX5 40 are running through the launcher:
    - n64 locally (fp67_smoke_a5_n64_t40.log);
    - n80 on helper cs015;
    - n48 on helper alt.
- **A6‴** (fp81 WEIGHT=P on the n48 a‴ background): m^G/m = 1.06-1.19, information only. It is re-measured on the a⁵
  state by fp89 phase 1.
- **If A6‴ > 10% there, the rival is a⁶** (9.19: two memories, three triad weights, the Hammett-Bowman 2002 MRMC
  structure, N1).
  - Judged SOUND WITH LIMITS, findings answered.
  - Code is ready behind MEMFORM=operator2; old paths bit-identical.
  - The three-weight energy identity is checked by fp90.
- **A6″** (shape beyond scalars): fp89 (operator triad against the closure, Reading A of 9.18 answers) is ready. About
  2.5 h per angle at n80; run it on the n80 a⁵ state.
- **Fixes in this stretch:**
  - θ ≥ 0 is checked at the transfer nodes (judge 9.19 finding 1; it applies to a⁵ too);
  - transfer_mem frees modes, so memory stays bounded at n80 (bit-identical);
  - the launcher records MEMFORM, TMAX5 and NSTEP5.
- **Audit item 8:** a⁗ n32 against n48 shows a shape DEFECT of 0.27 at ξ 8.2. Shape convergence must be shown n48 → n64
  → n80 on a⁵ (fp87 takes any two states).
- **Baseline verification launched (06:24 UTC, owner request).** Helper session_017M8mhuPPNrRh5ELoMPHwVX, branch
  claude/baseline-verification.
  - Task: check the scorecard's S-A and k-ω 2006 against published values (Wilcox 2006/2008, Spalart & Allmaras 1994,
    NASA TMR), with the pass criteria frozen before any run.
  - Outcome: whether the 26% and 21% reflect the models or our implementations.
  - It changes no defaults and does not rescore; the coordinator decides.
- **Still owed:**
  - the a″ fine pass and the formal a″ verdict (helper fine);
  - audit item 7 (fp73) on a⁵ states;
  - fp88 on an n48 state;
  - the a⁵ (or a⁶) freeze entry, then the judge, then the frozen runs at n80 through the launcher.

## LRA-T checkpoint, 2026-12-15 05:28 UTC (overnight; owner away until ~12:00 UTC; supersedes the 04:36 one below)
- **A6 screen (step 5′).** Bounded on the refined edge. ∫m/∫g is 1.09-1.37 at n48 and 1.12-1.38 at n64; time step
  converged (s4000 = s8000; s1000 = s4000). The grid fails 2% (3.0% at φ = 0), so the rule runs n80 once. It is running
  here through tools/run_resumable.sh; relaunch with the command in NOTES.md after any restart.
- **Split check:** without lift-up, the π/2 excess falls from 0.366 to 0.259 (n48). The remainder is "not lift-up";
  its parts are not separated (judge 9.17).
- **DERIV 9.17** (judge SOUND WITH FIXES, answered): a Jensen mechanism for A6 being short, under idealised hypotheses
  only. Rival a⁵, the operator-projected memory (fp67 MEMFORM=operator, lra_t/opmem.py; defaults unchanged; resume
  bit-identical; NSTEP5 = 1000). Its ledger:
  - A6″: scalar projection of the triad;
  - A6‴: FDT-type use of m for the response;
  - a⁵ rule 1: m bounded, θ ≥ 0, grid as step 5′.

  Prior art: N2, shallow.
- **In flight (all through the launcher):**
  - fp81 n80 (here);
  - a⁵ smokes n48 and n56@0.003 (helpers "fine2" and "cs0195");
  - fp81 WEIGHT=P, the A6‴ screen (helper "alt");
  - a⁗ smoke n48 (helper "cs015"; for audit items 7-8);
  - a″ fine pass (helper "fine", frozen 9.6 settings).
- **Next:**
  1. n80 → step-5′ reading.
  2. a⁵ smokes → audit items 7-8, then the A6″ and A6‴ gates at the deciding n (A6″ needs a paper entry on
     operator-triad conservation first).
  3. a⁵ freeze, then the judge.

## LRA-T checkpoint, 2026-12-15 04:36 UTC (supersedes the 03:48 one below; details in DERIV_LRA_T.md 9.14 and NOTES.md)
- **Update (later on 2026-12-15): resume backbone in place** (owner decision). Long runs start and restart through
  `tools/run_resumable.sh` and resume exactly from their own checkpoint (fp62, fp67, fp81; see orchestration.md "Long
  runs resume"). After any restart, call the launcher again with the same arguments.
- **fp81 n48 s4000 is in:** bounded, ∫m/∫g 1.09-1.37. Waiting for n64 s4000 and n64 s8000 on helpers before the
  step-5′ reading. If n64 agrees, A6 goes to paper with a well-posed fuller version (the operator response).
- **Owner setting:** progress comes from reasoning plus checks of a few minutes. The next decisive (frozen) run
  waits until the operator audit (NOTES.md, items 1-8) is clean.
- **a⁗ (DERIV 9.14):** a‴ + SBP4 zero-flux A7 (G7FORM=sbp4) + Galerkin L (LFORM=galerkin) + n ≥ 48. Not frozen.
  - Smokes are on helpers with watch loops: n = 48; n = 56 @ ξ_min 0.003; n = 32.
  - fp67 has exact checkpoint/resume (CKPT=1, RESUME=1; fp67_ckpt_check.log, bit-identical).
  - No κ of any a⁗ state may be seen before its freeze.
- **Audit status:**
  - item 1 G7: fixed (SBP4);
  - items 2-3, S1 edge and interior: numerical, gone at n ≥ 48/56 (fp80, fp84);
  - item 5, L energy: minor defect, fixed by the Galerkin L (fp83);
  - item 6, triad conservation: 0.1-0.2%, minor (fp85; split form optional);
  - items 7 (window) and 8 (n-convergence of the fixed point): open, to be done on the a⁗ smokes.
- **fp81 (A6 screen):** made memory-light at eb50d54 (the identical output is checked). Being rerun on three helpers:
  n48/s4000, n64/s4000, n64/s8000. The reading is fixed in 9.12 step 5′.
- **Still to do:** the a″ fine pass (helper, claude/frozen-run-fine), then the fp65 verdict.
- **Next:**
  1. Finish items 7-8 and fp81.
  2. Write the a⁗ freeze answering the 9.13 findings, then have the judge review it.
  3. Run the frozen runs with CKPT/RESUME.

## LRA-T checkpoint, 2026-12-15 03:48 UTC (supersedes the 01:55 one below; details in first_principles/DERIV_LRA_T.md 9.11-9.12 step 5′ and NOTES.md)
- **a″ (9.6, frozen)**: expected FAIL (κ 1.47-1.93). The formal verdict waits for the fine pass, which is restarted
  fresh on the helper "Frozen fine pass (DERIV_LRA_T 9.6)" (branch claude/frozen-run-fine, 57e5560). Container
  restarts (about hourly) keep killing it; if it cannot finish, ask the owner before allowing a checkpoint resume.
- **a‴**: set aside, no verdict (9.13 answers).
  - Judge finding 1: the seen sketch κ ≈ 0.34 means the runs could only confirm FAIL.
  - The frozen G7 carries the edge-flux defect.
- **Edge work** (owner decision 03:18, "freeze + fix edge"):
  - fp77: the L + G7 edge growth is the A7 boundary flux.
  - fp82: the SBP4 zero-flux A7 is consistent and negative definite. The A7 boundary choice (no sub-table flux at
    either window end) is in the ledger.
  - fp78-fp80: the S1 edge growth is +12 at n = 32 and vanishes at n ≥ 48 (interpolated background).
- **In flight: fp81** (9.12 step 5′), the A6 screening measurement at n = 48 and 64 with the SBP4 G7 and the
  interpolated a‴ R. The reading is fixed in step 5′. Runs, in my scratchpad and on helpers:
  - n48/s4000 on the "alt start" helper;
  - n64/s4000 on the "cs0195" helper;
  - n64/s8000 on the "fine backup" helper (claude/frozen-run-fine2).
- **Next by branch.**
  - Bounded and within 10%: derive a⁗ (a‴ + SBP4 G7, n ≥ 48), smoke it, and repeat fp81 on its state as the F5 gate.
    Then freeze, answering the 9.13 findings.
  - Bounded and beyond 10%: A6 to paper.
  - Not evaluable: edge work continues.

## LRA-T checkpoint, 2026-12-15 01:55 UTC (the active first-principles line; details in first_principles/NOTES.md and DERIV_LRA_T.md 9.6-9.10)

- **Rival a″ (frozen 9.6): expected FAIL.**
  - κ, against the band [0.37, 0.43]: coarse 1.471; alt start 1.471; C_s 0.195 → 1.568; C_s 0.15 → 1.664; ξ_min 0.003 → 1.933; ξ_max 60 → 1.639.
  - The formal verdict (fp65_verdict.py) waits for a fine copy, on helper branch claude/frozen-run-fine (iteration 15 at 01:40) and claude/frozen-run-fine2.
- **Named causes:**
  - A6′, the exponential memory: θ is about 5× too small at fixed R (fp66).
  - W, the window: +31% in κ from ξ_min, +11% from ξ_max (fp68).
- **Rival a‴ (DERIV 9.8-9.10): the closure's own memory, plus the shear weight. Judge: UNSOUND, findings answered in 9.9.**
  - Code: lra_t/memory.py, fp67_a6m_solve.py (SHEAR=1; prints no E).
  - Checks passed: fp67 (reproduces fp66; θ converged in s); fp69 (shear weight 0.3%); fp70 (a″ limit; T/noise agrees to 1e-4).
  - fp72 and fp74: the operator response is ill-posed on this grid, so A6 is a declared closure choice (9.10).
- **Gates owed before an a‴ freeze:**
  - W: fp73, on the helper smokes claude/smoke-a3-coarse and claude/smoke-a3-ximin003 (SHEAR=1).
  - fp71: angle interpolation of g, and the A7 share.
  - fp70 with NTI 4 refinement.
  - Then the freeze text (9.11), a judge re-review, and the frozen runs.
- **Rules learned:**
  - Always set OMP_NUM_THREADS=1.
  - The container restarts about hourly and kills local runs, so put long runs on helper sessions.
  - lessons.md: no untested shortcut in a frozen prediction.

## CI recovery checkpoint, 2026-12-13 07:15 UTC

**Integrations stopped.** Gates 49046178290 and 49058023698 failed on R106 R1, R2y and R5 timeouts.
Nightly 49048190530 failed on R5 time and a missing R27 footer. Issue #9 is open.
Main 955e81c gives each large audit configuration a dedicated runner and restores the full duct output.
The original R27 log passed locally, as did 18 CI tests and repository integrity.
Check the latest main gate containing 955e81c. An older run on 1d36e73 uses the old limits.
Nightly dispatches 49080753978, 49080789447 and 49080791414 cover 4/7 plus the current
positions of R5 and R27 (0/7 and 1/7). Confirm those jobs before closing #9. No green claim yet.

The workspace stopped mid-replay. After CI recovery use fresh pinned worktrees and capture
stdout to durable logs with exit codes. No local replay process remained at this checkpoint.

- Wildcard and stability code unchanged at the tips below. Re-run a36 with at least 12000 s,
  retaining all output for comparison of the timed kernel rows. Run S9 selfcheck, all CASE VARIANT
  rows of s9_runs.log in order, then verdict. Only two S9 rows completed before interruption.
- D54 integrated pytest was interrupted. Repeat both logs and pytest on e7a281e.
- R111 at 5e02b81 passed Coff, I0, I1, I2x and I2y on Python 3.12.14 with numpy 2.5.3,
  scipy 1.18.1 and sympy 1.14.0. Recheck at b3b7d79 including Con, I2xy, I4y and verdict.
  R112 reached 885b2ae without a final report. No R112 replay certified. Audit before any rescore.
- The native hill screen reached only a=3 on both strides. Finish both sharpnesses from
  the public NASA source per dense.md before drawing conclusions. The tenth review remains due.
  Include a proposal for separate stress-profile and drag scores on one unseen flow with a fixed rule.
- Owner sandbox commits are separate. No changes to scoring or judged line status.

## Coordinator checkpoint, 2026-12-13 02:45 UTC

The working score is 30.5% under R109, held-out 1/8. No upward movement. Check CI first. Main gate 49046178290 and nightly 49048190530 still running at this checkpoint. Issue #9 stays open until green. The floating canary reported package drift as a failure before 35fd99e. Its fix still needs confirmation in CI.

- R109 second opinion at ce58b24 upheld with limits. D45, D48 and D51 independent reports recorded at 847b75a. The unrestricted D48 wake inference failed, and its replay remains incomplete.
- D54 merged at e7a281e. Both frozen logs replayed at 83db171. Both opinions SOUND WITH LIMITS. PARTIAL only, assumption 61. No exclusion of the local class or change to requirements. Integrated tests in flight.
- Pending replays on pinned packages, in separate worktrees. Compare wildcard 868e0d3 with 9bc61ac and stability f1a4249 with 42dc968. Both report negative screens. Neither counts as a judged failure. Rebuild all 28 stability arrays before checking its verdict. Check timings and interpreter metadata separately on a36.
- R111 reports 33/34 at b3b7d79. Verify nine logs and audit before reserving any rescore. Reservation 39ff0f5 predates scripts. The first harness and first output share e1edd88. R112 still incomplete at 24e4fd4, reservation 91c1f5c. Its scripts also arrived in stages. Check later tips before integrating. No silent scoring changes.
- Native hill protocol 1bcd6ac. Extraction matched all 609 columns. Manufactured screen and tenth review pending. Review 10 scout and prior-art follow-ups at 7dab2d3, 49 ratings (2 N0, 18 N1, 29 N2). Seven outstanding paper copies added to the wanted list. No priority claim.
- Resume by fetching remote branches. Do not assume a pending replay passed. Preserve the owner decisions on the cylinder, licence, outside review, history and data requests.

## Goal
One physical principle that predicts turbulent momentum transport, the mean velocity profile and drag, from
geometry, fluid properties and the driving forces. It should hold in wall flows and in free shear flows (jets,
wakes, mixing layers) with one law, one constant set and no per-flow switches, and be tested at new speeds and
geometries without retuning.

## What is established (verified, on main)
- **Wall flows: the stress-length principle works.** l = kappa D d tau^p (r/R)^q, with 5 constants fixed once. Drag
  is within about 2% in channel, pipe and open channel; -3% to -7% in Couette; -6% to +7% in marched boundary
  layers; and it holds on many held-out geometries (ducts, annuli, Couette-Poiseuille families). It is as good as or
  better than Spalart-Allmaras and k-omega on every wall flow tested. Synthesis:
  `reports/Turbulent momentum transport findings.md`.
  Figure: `reports/figures/turbmom_scorecard.png`.
- **Free shear: no single rule passes yet.** The best unified rule is Result 61, the entrainment-edge family of
  Result 52 with the production-site axis factor and the geometric entrainment width. It scores 51/73 on the shared
  scorecard (`reports/turbmom_results/scorecard.md`). Wall flows, ZPG, 4 of 5 APG layers, the plane jet, the wake,
  wake/jet and (marginally) the round jet are all in range at once.
- **Blind tests falsify mean-shear-set eddy velocities in free shear (Result 61):**
  - the axisymmetric wake needs S 0.27-0.68 and round/plane wake 2.6-9.4; the rule gives 0.052 and 0.79;
  - HCG round-jet profiles: peak stress -29%, nu_t -21%;
  - nu_t vanishes on the axis and at the front, where the data are flat.
- **Data facts that constrain any principle:**
  - free-shear growth rates depend on initial conditions: plane wake S 0.072-0.103 across 13 bodies, round wake
    0.27-0.68, mixing layer 0.014-0.022, so targets are ranges;
  - measured u'/u0 is about 1 in round wakes vs 0.3-0.4 in plane wakes;
  - the stress-fraction fall-off exponent of nu_t is 0.25 in BLs vs 0.37-0.45 in the round jet.
- **Negative results that rule out whole families (do not retry):**
  - engulfment length sink (54);
  - region-size length limit (56);
  - finite-eddy velocity difference (57);
  - any local nu_t shape law (58): wake/jet stays at 0.41-0.48;
  - sigma front with length limit (59).

## In flight (check `list_sessions children=true` and the branches claude/turbmom-unify-r62, -r63, claude/turbmom-infra-speed)
- **Result 62:** transported-intensity closures (Results 41, 50, 53, 54; plus k-omega and SA) on the axisymmetric
  wake. This is the blind discriminator: does an eddy velocity carried along the flow give round/plane wake > 1?
- **Result 63:** a bounded eddy viscosity with no zeros on the axis or front, within Result 61's framework.
  The rule is committed (ff1fabd).
- **Infra (speed):** `src/turbmom/heldout.py`, a scorecard row cache, converged mixing-layer grids, and logging of
  Picard cycle bounds.
- **Result 62: decisive fail (reported 06:31 UTC; write-up in progress).** No transported closure passes the round wake.
  Round-wake S / round:plane-wake ratio:
  - R18 0.038/0.55; R50 0.038/0.63; H-sigma 0.040/0.86;
  - R53 0.059/1.05; R54 0.170/1.33;
  - k-omega 0.042/1.14; SA 0.164/1.38 (neither has a bounded similarity state).

  Target: S 0.27-0.68, ratio 2.6-9.4. Transport moves the ratio the right way only for closures with a carried
  length, or with no destruction term, and by at most 1.4x.
- **Result 63:** its own closed-form screen predicts failure (plane jet about 0.30). The parent stopped the full
  scorecard: it confirms with similarity solves only and writes up a screened negative.
- Result 62's early sign (before its stall): the R41/R50 transported closures give round-wake S of about 0.04; k-omega
  and SA have no bounded x^(1/3) similarity state. All children were stalled 03:43-06:30 UTC on the shared usage limit
  and were resumed at 06:31.
- Result 61's checks passed on re-verification (both scripts reproduce; 74 tests pass).

## In flight (launched 2026-12-11 06:42 UTC from main a450c44; all opus/medium; archive each after merge)
| Session | Branch | Task |
|---|---|---|
| session_017M8mhtHmG9ACqrvhpR9Esv | research/turbmom-scorecard-sep | (launched 12:21 from fae08a2) reference models (SA, k-omega) on the separated rows in scorecard format: step level 2/3, hump, hill; the bar wires it in through extra_logs |
| session_017M8mhswQen1TgrT5K1h9nP (15:38, 9300160) | research/turbmom-d44-freeshear | D44, derivation only: starting from the converged Result 61 free-shear rows (4/11), which exact statement and which assumption fail for the round jet, the mixing layers and the wall-jet spreading; search R62-R97 first; no law test |
| session_017M8mhrL1PghSqKW8W58BpJ (15:38, 9300160) | research/turbmom-infra-curv-cgrid | infra: C-grid with far field for rans2d_curv and the NACA 4412 near maximum lift with SA, checked against the NASA TMR reference; measured separation target with its spread |
| session_017M8mhtdTBqEdz6WcVQ77Z9 | research/turbmom-r61-walljet-grid | grid study merged and verified; follow-up running: validation/turbmom_r61_free_converged.py (11 free-shear rows at converged settings, scorecard format) for the bar's extra_logs |

Merged 16:00 UTC, high-Re wall data (research/turbmom-data-highre-wall, 280badd; verified with the pinned packages;
session archived): data/bl_zpg_sillero2013 (DNS, Re_tau 1307-1989), data/bl_zpg_les_eitelamor2014 (LES to 2479),
data/bl_zpg_piv_knoop2025 (PIV with measured -uv, Re_tau 1039-3590 on delta99), data/apg_bl_dns_rkein2023 (APG DNS,
beta 1.7-3.3, Re_tau 740-1257). Check log validation/turbmom_highre_wall_targets.log (diagnostics, no law): in ZPG
above Re_tau 1300 the measured l/delta99 shows no Reynolds drift (0.074-0.080 at eta 0.3, 0.081-0.086 at 0.5,
0.083-0.090 at 0.7; sources agree within about 3%, one PIV point 8% high), a1 0.27-0.28; in APG l/delta99 is
0.062-0.073, 15-25% lower, with a1 0.25-0.29. Still missing: APG with -uv well above Re_tau 1500 (wanted: Pozuelo
2022, Cuvier 2017 / Foucaut 2025, Marusic 2024, Gomit 2018; Eitel-Amor 2014 paper is closed access).

Merged 16:25 UTC, D43 (87cd118; scoped negative, nothing frozen; judge SOUND WITH LIMITS; session archived). On the
Driver-Seegmiller step at x/H 32 the measured length is 1.2-1.4 kappa*y at 0.15-0.6 H (0.68-0.85 upstream, same
route): CONTRARY to a wall-owned R61 inner layer there by the declared rule (ledger #45), conditional on the
flat-plate yardstick; x/H 20 unresolved, x/H 36 unscored, a layer thinner than 0.15 H not excluded, and the C_f
reference velocity is unverified. Near reattachment (x/H 6.5-16; hump x/c 1.2-1.3, opened blind) the excess comes
with stress well above the wall stress. Roof-owned (x/H 1-6) and lip-owned (x/H 2-6) forms give zero length in the
shear layer; floor clip form zero at x/H 4-5.5 (inherits #48, strained). Width scaling of the shear-layer length is
mixed. A blind expectation for the unopened alpha = 6 profiles is recorded in D43 section 6 (weak: see the judge).
Open: a measurement below 0.15 H in the recovery region (none committed) is what would decide #45.

LINE STRUCTURE ADOPTED, 17:15 UTC (owner decision; built in 7e5b283): read lines.md, goal.md, requirements.md,
coverage.md, scoreboard.md, strategy_review.md, ideas/backlog.md, second_opinion.md, prior_art.md,
external_review_brief.md. The incumbent (Result 61) is benched; lines `stability`, `nonlocal` and `wildcard` have
charters and state files but NO lead sessions yet: launch them (skill turbmom-line-lead, branch line/<id>, the prompt
in orchestration.md) only AFTER the history rewrite below, so their long-lived branches start on the new history.
The fourth slot is for the scout's first surviving audition. The heartbeat prompt was revised to match. Open owner
decisions: starting a second-opinion judge in the other runtime; sending the outside-reader brief.

CI, 17:10 UTC: jobs run again (public repository). The re-run on f45976e passed plan, integrity and both test jobs;
verify-logs shard 3 FAILED on validation/turbmom_rans2d_backstep_l2.py with "RuntimeError: Factor is exactly
singular" in rans2d_fast (splu in the turbulence scalar step); the other six scripts of that shard passed, including
turbmom_rans2d_flatplate (the solver-path fix of 8e6df48 works on the runner). The same script passed here earlier
on numpy 2.5.5; the local gate with the pins is replaying it now. Cause not yet found: fix it (never skip) before
merging solver work.

PENDING, owner-approved 17:00 UTC (do once the three running sessions are merged and archived, not before): the
repository is now public (owner's action, about 16:55 UTC; CI jobs start again). The eight oldest commits (2026-11-29,
hyptran) carry a personal address as author and committer. Rewrite those to the account's GitHub noreply address,
which changes every later commit ID; force-push main and every other branch; then add a note mapping the commit IDs
quoted in the reports (verification.md, judge files, RESTART) from old to new, re-pin the heartbeat and any open
reservation, and tell the owner to ask GitHub Support to purge the unreferenced old commits. Never write the address
into a file.

CI BLOCKED, 12:55 UTC (owner action needed): GitHub Actions refuses to start jobs ("recent account payments have
failed or your spending limit needs to be increased"; Billing & plans). Last green run on main: fb0cfea (05:59). The
run at 5805694 failed for solver-path numbers and a per-script timeout (fixed in 8e6df48, see ci.md), and e008014
failed on a stale planner file (fixed in e9acc21); the fixes cannot be confirmed on the runner until billing is
restored. Until then the parent runs the gate locally before each merge: check_repo, full pytest, and verify_logs
on every log changed since fb0cfea, in a fresh worktree with the pinned packages. The parent container had numpy
2.5.5 instead of the pinned 2.5.3 for today's verifications; reinstall the pin and re-run before trusting them.

Parent, 10:50 UTC: the bar now reads Result 61 from its grid-checked per-row log (verified): 46% -> 44% (wall-jet y_m
not grid-converged). Benchmark v3 then stops counting the KKH moving-wall rows (non-independent): 44% -> 45%,
a counting fix recorded as its own history row.
Children stalled on the shared usage limit 07:30-10:45 and were told to continue at 10:46. Nightly replay failed only
because turbmom_heldout_r61.py exceeded the 5400 s per-script limit on the runner; limit raised to 12000 s.

Merged 07:05 UTC (sessions archived):
- Step and hump profile data (data/backstep_driver1985_profiles, hump PIV, posted SA profiles); data only.
- D40 (negative, sound with limits): read singly or combined, R61's entrainment length leaves the APG outer length
  5-20% long on fixed LES profiles; A15's scaling fails again; A23 strained, not broken. With D38, both
  no-new-constant routes to the APG rows are closed; the next APG step needs a new derivation of the outer length
  (it is also too long in ZPG, absorbed by beta), screened on the ZPG march first.
- D39 (negative, sound with limits; merged 07:10): of the two ownership forms and two fronts examined, none is R61 on
  every scored row and also defined on the step without new choices. No step solve. Open needs N1-N8 in D39 section 5;
  leads: ownership by the nearest wall among those passing the stress-sign test (N8), a separation cut of stress
  regions (N1), a local front criterion (N4). src/turbmom/r61_2d.py keeps only formula-level pieces.
- D41 (negative, sound with limits; merged 07:25): on fixed profiles none of three outer forms (geometric l/delta99,
  Clauser, nu_t = N u_m delta99) stays within about 5% across ZPG Re_tau 250-1270 and APG; N differs channel/pipe by
  about 1.2x. Open: the stress/energy ratio a1 drops 6-10% in APG on the held-out DNS (energy route not closed);
  the Re drift flattens above Re_tau about 1000, so high-Re ZPG/APG data are needed (data hunt not launched yet: the shared usage limit showed a warning at 07:23 UTC).
- Body-fitted 2-D RANS merged and verified (src/turbmom/rans2d_curv.py, reports/turbmom_ops/rans2d_curv.md): SA on
  the TMR hump within 0.1% of CFL3D on 409x109; periodic hill capability only. Not done: NACA 4412 (C-grid),
  cylinder (URANS), k-omega port.
- rans2d fast linear solve merged (src/turbmom/rans2d_fast.py; step on TMR level 2: SA x_r/H 6.11); replay running.
- D42 (step ownership): negative, judge SOUND WITH LIMITS, revised and merged 12:40 (replay running). Robust finding: after
  reattachment the measured mixing length is 1.4-4.3 kappa*y (0.8 upstream): a wall-distance-capped length cannot
  give the recovery region.
- Screen, 12:50 UTC (do not launch): a streamline lag of the stress toward R61's length was already tested on the
  principle and failed (R14, R15, R41, R48, R50; R53/R54 for a carried length). A screen-grade march with existing
  options (bl.march history=('sigma', 1) with r60_beta; scratch, not committed, one step size in APG) shows the same
  on R61: APG x = 600 gets worse (-17.6 -> -20.1, -26.3 -> -30.1), ZPG Re_theta 2001 leaves its band (-1.8 -> -3.7),
  only m18n downstream improves; in free shear a lag lowers S, and every failing free-shear row is already low. The
  x = 600 deficit has no history signature (D38 Part 2). Only the step recovery has the sign of a carried length
  (D42), and it has no R61 target state (D39).
- Screen, 14:50 UTC (do not launch): carrying the length itself, U.grad(l) = (l_eq - l)/T with l_eq the full R61
  length. Not tested before in that form (R53/R54 carried a length with walls as the only limiter; both negative).
  Screen-grade, data only, scratch scripts not committed: the sign is right on both sides (longer after
  reattachment, shorter in APG), but with an eddy-turnover T the growth per turnover is the same in all five Bobke
  APG cases (0.044-0.047; ZPG 0.033), so the lag cannot order the measured outer deficits (-7% to -16%), and it
  shortens the ZPG outer length by 8-15% at three turnovers. On the step the excess decays over 2-8 turnovers
  depending on height, which looks like an internal layer growing from the wall rather than relaxation along a
  streamline. If the recovery region is pursued, start from the wall-grown internal layer (D42 section 8).
- Vault heldout1 sealed (9 targets; plaintext on Drive). A reservation that uses it names the rows it can run.

## Latest (2026-12-11 06:15 UTC: screens, 2-D solver, derivations in flight)
- Screens closed with data-only logs (no result numbers used):
  - KKH CP2/CP3 moving-wall rows are a scoring artefact (computed from the fixed-wall stress; amplification 9.6x/76x;
    a perfect model scores +8.4%/-15.4%): `validation/turbmom_kkh_conditioning.log`. Rows reported, not evidence.
  - Mixing layer: R74's deficit is mostly its low k level; K2 has the measured level and is 2% below the DNS rate
    (`reports/turbmom_ops/discriminator/mixing_layer_level_design.md`).
  - APG: near-wall length response to p+ grows (no saturation), `validation/turbmom_apg_lplus_saturation.log`; the
    x = 600 failure is the local near-wall deficit, not inflow (`validation/turbmom_apg_x600_apriori.log`).
  - No open second Couette budget at Re_tau 1000-2000 (author requests on the Wanted doc).
- 2-D steady RANS solver merged (src/turbmom/rans2d.py, reports/turbmom_ops/rans2d.md): Cartesian + solid blocks,
  SA and k-omega; TMR flat plate -0.2%, TMR step SA x_r/H 6.19 vs CFL3D 6.07. Body-fitted grids and URANS not done.
  Verification replay in progress.
- D38 (APG inner+outer change to R61): negative derivation (A14, A15 broken; R61's outer length also too long in
  ZPG, absorbed by beta). Judge DERIVATION pending; branch research/turbmom-d38-apg-derivation.
- D39 (R61 in 2-D, backward step) derivation session running (research/turbmom-d39-step-derivation).
- R61 two-grid re-score (validation/turbmom_scorecard_k_r61.py) running in the parent: may lower the bar.

## Latest (2026-12-11, R101, HUNT follow-up 2, heartbeat, failure-cause table)
- R101 (assumption test, PASS in verification): the R100 Couette core-length effect reproduces at matched Re on Lee & Moser 2018 Re_tau 501 tabulated budgets. R2-R1 = +3.59 drag points (100pi), +4.15 (20pi). Judge audit: UPHELD WITH LIMITS. Re vs source for the HO 1975 weakness is still not separated: needs a Couette budget near Re_tau 1000-2000.
- HUNT #1 follow-up 2: sigma_eff in the LM 100pi Couette core = 1.05 to 2.82 (y/h 0.5 to 0.95), matching Pirozzoli. The anomaly against assumption #1 stands (the earlier withdrawal was wrong).
- Failure-cause table: `reports/turbmom_ops/blame.json` -> `blame.md` (`python tools/blame.py --write|--check|--open`; `tests/test_blame.py`). Each cause is measured, hypothesis or unknown, and a measured cause needs a committed log. `--open` lists the untested causes: the planner's input. The principle's Couette deficit is attributed by R73 (outer band eta >= 0.6: -3.3 to -3.8 points at Re_tau 509-1033). R102 was reserved for the same split and withdrawn at the gate as a duplicate.
- Heartbeat: scheduled task every 2 h into the parent session (see orchestration.md#heartbeat).
- R103 (assumption test, PASS, audit UPHELD WITH LIMITS): in cpflow D7 the Couette cap and core-length contributions are not additive in the drag metric (I +0.88/+0.90); inside the frozen-k window; nearly guaranteed in advance, so not a test of k response. Benchmark v2: five separated rows frozen (bar unchanged). CI redesigned (reports/turbmom_ops/ci.md). Planner merged. Next free result number: 104.
- In flight (older line): planner + sealed vault child (research/turbmom-infra-planner) and 2-D RANS solver child (research/turbmom-infra-rans2d). Next free result number: 103 (102 withdrawn).

## Latest (2026-12-11, R100 and the progress bar)
- R100 (assumption test of ledger #2/#2b): R99's Couette core-length share is NOT CONFIRMED on tabulated
  Hoyas–Oberlack dissipation at Re_τ 1975: R2 − R1 = +1.13 (frozen ε convention), +0.72 to +1.47 across three
  conventions, against R99's +3.2 at 509/989. The outer cap remains the dominant term (DEF − R1 = −8.07, the R89 prior).
  Not separated: digitised source vs Reynolds number. Judge: UPHELD WITH LIMITS. Ledger #2 wording narrowed.
- README progress bar (tools/progress.py, benchmark v1): 46% (Result 61); default principle 31%; held-out 1/8.
  After each verified merge run `python tools/progress.py --write` and log changes in progress_history.md.
- Next: separate source from Re (Pirozzoli 509/989 vs HO budgets at a matched Re, if HO lower-Re budgets exist); the
  cap 'W' test on KKH budgets; a separated-flow benchmark family (it scores 0 in the bar). Next free result number: 101.

## Latest (07:00 UTC 2026-12-10)
- Results 62, 63 and 64 are merged. 62 and 63 are negative. 64 is data-first: the round wake is decay-fed (P/eps
  0.09-0.33), its dissipation length is SHORTER than its width (not longer), and its similarity state amplifies any
  closure constant by eps/P (3.5-9.4). So the round-wake rate needs the inlet intensity ratio u'/u0 as an input.
  This is the clearest statement yet of where a geometry-and-forcing-only prediction cannot be unique.
- In flight: Result 65 (a state-dependent C_mu screen; decisive: wake/jet AND round/plane wake) and the infrastructure
  session (heldout.py, row cache, converged mixing layers).

## Latest (R65, R66)
- R65 (negative, screen): C_mu = a1^2 eps/P. a1 = -uv/k still spreads 1.35x and is not a function of P/eps
  (plane wake 0.315 vs jets 0.24-0.25 at similar P/eps). Rodi ASM puts both round wakes in range with the far-wake
  intensity q as input (6.9, 2.8), but wake/plane jet 0.50 fails. P/eps orders round vs plane wake, not wake vs jet.
- R66 (negative, data-first): -uv/v'^2 = B is equal in plane wake and jets within 1.15x (the jets' low a1 is
  anisotropy), Re-independent in the channel log region (0.73-0.74), but wall flows carry 1.35-1.8x more stress
  per v'^2. An amendment (post hoc similarity screen with B fixed) was requested from the R66 session.
- Parent screen: the correlation coefficient -uv/(u'v') is 0.35-0.45 in every flow (textbook), but drifts with Re
  in the channel (0.45 to 0.37, inactive u'), so it is not the invariant. B falls with height in the channel
  (0.75-0.86 near the wall, 0.60-0.64 at y/h 0.5-0.7), toward the free-shear values.
- R67 (negative): B = -uv/v'^2 is 0.65-0.8 wherever a wall layer carries its own stress, neither a wall-distance
  nor a stress-fraction law; it falls only where v'^2 is transported in (centreline, BL edge).
- R68 (negative): no single-point model predicts phi = v'^2/k. The plane wake and mixing layer have phi > 2/3
  (v'^2/w'^2 1.4-1.7), a spanwise-roller signature that return-to-isotropy models cannot reach; the jets' low phi
  is slow release of u'^2 (effective IP c1 1.1-2.2 against 3.0-4.8 in wake and mixing layer).
- R69-R71 (negative, merged, verified): the mean-profile instability does not set the anisotropy; forcing adds
  v'^2 that carries little stress; within a class S follows sqrt(k) at fixed L_nu/width, but L_nu/width differs
  1.5-1.9x across classes under every width definition.
- R72-R76, R78 (all negative on their committed criteria, merged 2026-12-10): the cross-class length factor
  L_nu/width is not the streamwise integral scale (R72), not removed by transporting k (R74; per-class c_L
  0.69-0.78 jets, 1.32 mixing layer, 2.1-3.0 round wake), not intermittency (R75, makes it worse), and not the
  interface excursion sigma_I (parent screen in R78 amendment 1). Wall side: R73 locates the residuals (Couette:
  core l, rollers; APG: near-wall l 26-41% short at y+ 50); Kays-Crawford p+ damping lifts APG from 7/20 to 15/20 on
  converged steps but overshoots the strongest layer (needs saturation). R76: in the wall jet's inner layer
  kappa y D WITHOUT tau^p is within 4-14%; tau^p under-predicts l by 20-36% where the stress is drained by the outer
  jet. Lead: replace tau^p by a distance-to-the-other-boundary factor and test it a priori on channel, pipe, BL,
  APG and the wall-jet inner layer.
- R77, R79-R83 (merged 2026-12-10; all negative or undecided on their committed criteria):
  - R77 blind high Re: boundary-layer C_f holds to Re_tau 7.3e4 (-0.8% to +0.2%); Superpipe friction -3.3% to
    -5.8%, but the Superpipe reads 3-4% above pipe DNS where they overlap and all models drift alike (kappa 0.421).
  - R80: no stress or geometry law gives the wall length factor over 54 cases (wall jet +13-20% against channel
    -18% at equal stress). Best: nu_t = C v' y, 42/51. R81: lagged Kays-Crawford damping 16/20 APG rows but m18n
    +10 to +15%: its principle C_f is a cancellation (near-wall l short, outer l 30-56% long). R82: the outer l/delta
    is nearly flat and follows the vorticity thickness a priori, but replacing the edge cap makes the march
    ill-posed; an outer rule must keep an edge fall-off.
  - R79: temporal plane jets sit between wake and spatial jet in L_nu. R83: shape-free measures put wakes and
    temporal jets within 1.10-1.16x; mixing layers at 0.55x. Parent screen (post hoc, R83 amendment 1): with the
    excursion U_ex = dU/2 for mixing layers, uv_max/(U_ex sqrt(k_max)) is 0.103-0.124 in every temporal flow; the
    spatial still-air jet (0.081) is the outlier.
- In flight (model opus, effort medium): R84 wall outer rule with an edge fall-off; R85 blind test of the excursion
  scaling. Infra session (session_017M8mhrHd2HzwbLNoqyZrXu) told twice to push and stop; branch
  claude/turbmom-infra-speed last pushed at d09ede3 (converged mixing-layer rows option), not merged.
- Usage: archive each child as soon as it is merged (see lessons). R60-R68 children are archived.

## Roadmap from here to the goal (owner asked for it, 2026-12-10)
Candidate single rule to be derived and tested, replacing separate wall and free-shear rules:
"Eddies are as large as the room the mean shear gives them (distance to the wall, or the thickness of the shear
layer they sit in), and they move momentum at the speed of the turbulence energy they carry, which the flow feeds,
drains and carries along." In symbols: nu_t = C sqrt(k) L, L = min(kappa y D, c l_omega); k transported;
dissipation over the whole one-signed-vorticity region (derivation D2). The generator's memory is the k it leaves.
- Stage 0, honest baseline: finish R86; scorecard v2 at converged settings with one tau definition.
- Stage 1, derivation then one experiment: does the rule reduce to the wall law in channel and pipe (2%) WITHOUT the
  fitted stress exponent p and pipe exponent q (transport of k doing their job)? Gate: channel, pipe, open channel
  within 2%, ZPG and high-Re boundary layer within 1 point. If it fails, the wall law stays as the limit form.
- Stage 2, the bridge flows that now strain the wall law, same constants: Couette (one-signed vorticity across the
  whole gap: D2 predicts its larger core length), APG and sink flows, wall-jet inner and outer layers.
- Stage 3, free shear, same constants: temporal wake, jet and mixing layer first; then spatial layers; then the two
  open problems (still-air jets 30% low in transport; round wake fed by its generator's energy).
- Stage 4, flows never touched, predictions committed first: an aerofoil boundary layer with its near wake, a
  bluff-body wake, a jet in co-flow. Then the reliability map and the write-up, failures included.
Known to need a further input whatever happens: streamline curvature and rotation (Results on curved flows).
Method: literature first, derive, check against measured facts on paper, then ONE committed blind experiment per
survivor; at most 2-3 child sessions at once.

**Stage 1 first pass (D4, 2026-12-10): gate NOT met.** Wake-constant k-L rule with cap h/2 and no p, q: channel -2 to -3%, pipe -4 to -5%, Couette +2 to +5% (step-converged). Log layer is right; the miss is the outer region. Next derivation D5: stress-to-energy ratio as a dynamic quantity (v'-carrier), literature first.

**D5 (2026-12-10): partial, post hoc.** DNS: -uv/k is constant (0.22-0.26) to 0.7h; outer length goes flat where vorticity changes sign (channel, pipe, open channel), not in Couette. Width W = stress-weighted area / (wall stress x perimeter) (h/2, R/3) makes channel, pipe and open channel agree within 1 pt without q; blend exponent n (1.5) is fitted. Next: held-out annulus / square duct test with n fixed.

**D6 (2026-12-10): supported, post hoc.** With the wake constants, dissipation length = 2 x transport length at a wall (same factor as the mixing layer in D2; one-signed vorticity) gives -uv/k = 0.240 with no new constant (DNS 0.22-0.26); solved k+ within about 10% to 0.5h. R87 (session_017M8mhttSat2jYdbiuq3H7w, branch claude/turbmom-width-r87) is the held-out test of the D5 width on annuli and ducts.

**D7 (2026-12-10): stage 1 gate met for channel and pipe, post hoc.** 1/L^2 = 1/(1.43y)^2 + 1/W^2 with the free-shear W and wake C (coefficient 1), L_eps = 2L: channel -1.25..-0.28%, pipe -1.42..-0.51%, open channel -2.27..-0.77%, Couette +2..+8% (fails). No p, no q. Exponent 2 chosen post hoc. R87 asked to test this form held-out.

**D8 (2026-12-10): negative.** In flat-plate BL DNS the length is again linear then flat, but the flat value is 0.52 W (W = int tau dy / tau_wall = 0.62 d99), not W as in ducts. Next derivation D9: what halves the length at a free edge.

**D9 (2026-12-10): diagnosis.** At equal stress and energy a flat-plate boundary layer has 1.4-1.7x the channel's shear; stress/energy is 0.27-0.29 in both. The BL 'half length' is the energy budget (advection/entrainment), not eddy size. R88 (session_017M8mhum37chd3dTVMumvQg, branch claude/turbmom-bl-r88) tests the frozen D7 rule forward in a developing ZPG layer, with and without the stress-energy bound a1 0.30. In flight: R86 (writing up, decisive fail), R87 (annulus/ducts), R88.

**R87 merged (2026-12-10, corrected final 31f6213): NEGATIVE for D5 and D7 forms.** Annulus level fails (6 and 8 of 16 outside; channel limit +4.3 / +3.4% at Re_tau ~150 with the committed y* damping). Wall-to-wall ratio within -0.9..+3.5% for r_i/gap >= 0.125; thin rod -5..-20%. New module src/turbmom/klwidth.py. Archived.

**R88 merged (2026-12-10, f7c27eb): decisive FAIL. Archived.** D7 rule marched in ZPG: C_f +6.6..+11.4%, H -3.1..-5.4%; the 0.30 stress-energy bound never acts; model k and -uv/k match DNS within 5% but outer shear is 25-35% low, so the outer LENGTH is too long at a free edge (D9's energy-budget reading is refuted).

**R86 merged (2026-12-10, write-up 81513b3; child's own verification still running, parent re-run pending): NEGATIVE.** R81 + R84(b) passes 1/5 blind self-similar targets vs the principle's 2/5; beta 39 C_f -25.5% vs -7.9%. The principle remains the default for pressure-gradient layers.

**D10 (2026-12-10): negative.** Outer length = half the mirror-doubled extent (BL gets W/2) overshoots in the forward ZPG march: C_f -10.5..-6.2% (W gives +6.6..+11.4%). BL wants ~0.7 W forward, 0.52 W a-priori; no fitted factor adopted. Open problem: the free edge and Couette. Parent verification of R86 running (scratchpad v86.out).

**D11 (2026-12-10): map of what is ruled out.** Intermittency is not the cause of the BL plateau (reached where gamma ~1). W collapses channel/pipe/open channel; stress-gradient length l_g = tau_w/max|dtau/dy| collapses channel/open channel/BL and explains Couette, but not the pipe, and is ill-posed forward (runaway). Needed: a well-posed integral measure of momentum removal equal to h/2 (linear stress), R/3 (pipe), ~0.36 d99 (ZPG), infinite (Couette).

**D12 (2026-12-10): partial.** l_s = int(tau s)dA / int(s^2)dA, s = |div tau|: exactly h/2 (channel), R/3 (pipe), unbounded (Couette); ZPG forward C_f -5.1..+6.8% (W: +6.6..+11.4%), converged when evaluated beyond y+ 100 (full-domain evaluation is grid-unstable). Wake half gives 0.34 W: cannot replace W in free shear. Owner (2026-12-10): no stop rule, keep going.

**D13 (2026-12-10): framing.** Needed L/W table across flows (jets 0.7, BL 0.52-0.65, wake 1, ducts 0.9-1.04, ML 1.32, round wake 2.1-3.0, Couette unbounded); stress-shape measures cannot separate jet from wake; next: production/dissipation as the state variable (Rodi 1972), literature first. In flight: R89 (session_017M8mht3nsv5hwQ5qJEoqhS, branch claude/turbmom-cp-r89): l_s vs W on Couette-Poiseuille flows. R86 parent verification running (scratchpad v86.out).

**D14 (2026-12-10): consolidation.** Identity C_mu = a1^2/(P/eps); measured a1 (integral proxy) 0.24-0.32 over round wake, plane wake, plane jet, round jet while C_mu varies 7.9x. Self-similar free shear has 4 unknowns and 3 model-free relations: the ONE missing relation is the dissipation length k^1.5/eps. Owner (2026-12-10): parent works continuously on derivations (maths/physics, cheap checks), not on expensive simulations; children only for survivors. Next: a law for the dissipation length against the D14 table.

**D15 (2026-12-10): negative forward.** L_eps ~ L/(1-P/eps)^m (m 1/2-2/3) collapses the measured free-shear dissipation lengths (2.41x -> 1.10-1.17x) but the forward closure leaves the jets at S 0.19/0.21-0.23 (targets 0.105/0.094). The jet-wake gap is a1^2: stress/energy 0.22 (round jet), 0.27 (plane jet), 0.30-0.32 (wakes). Next derivation: a law for stress/energy from streamwise strain (normal-stress production), on paper first.

**R89 merged (2026-12-10, 996ee5b): NEGATIVE for both caps.** Couette-Poiseuille 7/21 each; l_s = W wherever stress falls linearly to zero; l_s better only in one-signed stress (Couette +1.5..+3.8% vs +6..+9%). Weak-wall stress and zero-stress position are the failures; the principle is better there. Archived.

**2026-12-10, D16 (data only).** Pointwise, stress/k at the shear peak is nearly the same in jets and wakes (0.26–0.36); D15's
"gap in stress/energy" came from mixing peak values at different places and is withdrawn. Stress/v² (log region) and
stress/√(k v²) (whole layer) are steadier than stress/k across wall flows and absorb the Couette outlier. Open: what sets
v²/k, and the dissipation length (the only place left for the jet–wake gap). Result 86 log had wall-clock timings on result
lines; removed, re-verification running. Remote main now carries the shared Claude/Codex runbook (`reports/turbmom_ops/orchestration.md`).

**2026-12-10, roles (owner decision).** The Claude parent session is research lead and integrating parent: it sets direction, confirms result numbers and merges to main. Codex works on its own branches and posts branch + SHA in Slack `#transition-research`; the repository stays the record. In progress on the Codex side: a data-only audit of D16 on `codex/turbmom-d16-alignment-audit` (spatial plane jet against the wake at the same stress location).

**2026-12-10, D16 audit merged (Codex, PR #8).** Spatial plane jet stress/k 0.277 against spatial wake 0.361: D16's claim is narrowed, stress/energy and dissipation length both remain in play; lead: spatially developing jets are lower than temporal ones (streamwise strain). Owner: both runtimes may freely use child/cloud sessions, workflows and subagents.

**2026-12-10, D17a/D17b.** D17a: streamwise strain cannot explain lower stress/energy in spatial jets (wrong sign, 4x too small). D17b: temporal plane jet and plane wake are the same flow by symmetry, so the plane jet–wake anomaly is the space/time step of the still-air jet (model 2.1, measured 1.4–1.8) plus the wake's starting-condition band; with the R74 constant x0.8 (wake at its unforced value 0.059) the plane jet is 0.124 with q and P/ε matching. Round jet (+55%) and round wake remain. Next: co-flowing-jet data as the test; the round jet's energy level. Codex has a standing queue in `reports/turbmom_ops/codex_queue.md`.

**2026-12-10, D18 and Result 90 launch.** D18 (post hoc): L = G·W with G = l_s(axisymmetric)/l_s(planar) (pipe 2/3 exactly, round-jet shape 0.876) gives round/plane jet 0.91–0.94 against measured 0.90 (Result 74: 1.33). Blind test Result 90 running (child session_017M8mhsDyXCoytadV4WVbnp, branch `research/turbmom-r90`, reserved at df51afc): G from the solution's own stress; criterion round/plane jet 0.78–1.02. Still open: both jets ~20% fast together (space/time step), round wake.

**2026-12-10, D19 and Result 91 launch.** Result 90 decisive PASS reported by the child (self-consistent G 0.887, round/plane jet 0.97; not yet merged/verified). D19: the R74 model at constant x0.9 matches the temporal plane jet (S, q, P/ε) and is wrong only in the step to space (2.08 vs measured 1.40–1.83); one exact omission found, the normal-stress term of the momentum equation (estimate: step → ~1.7). Result 91 running (child session_017M8mhrRfTXWBxCKhg4nfqy, branch `research/turbmom-r91`, reserved at 36bf4cf): criterion plane jet/plane wake ≤ 1.83. Dropped on paper: length lag, length ∝ l_s (mixing layer off by 2).

**2026-12-10, R90 verified, R91 partial, D20 and Result 92 launch.** R90 merged and verified PASS (round/plane jet 0.97). R91 decisive: PARTIAL (plane jet/wake 2.06 → 1.84 with the normal-stress term; pass line 1.83; energy did not amplify the cut); child still writing up. D20 (post hoc candidate): one outer length per connected turbulent region, L² = ½ Σ T_i² over its one-signed-stress layers: mirrored flows unchanged, mixing layer r_m 0.0204 / 0.0151 (measured 0.016–0.022 / 0.014 unforced), boundary layer C_f −0.2 to +4.3% (not passed). Result 92 running (child session_017M8mhuHm2gvnU3A2L1zmhv, branch `research/turbmom-r92`, reserved at d1619b4): annulus thin-rod friction ratio within ±5%, then Couette–Poiseuille. Owner (same day): keep deriving, never fit, never case-specific.

**2026-12-10, R91 verified; D21.** R91 merged and verified PASS (verdict partial). D21: the round wake is the marginal case of the model (free-decay exponent equals the similarity requirement at length factor ≈1.22): its rate is set by the generator's turbulence level, not by a constant; score it on the S–q–P/ε relation. Remaining there: S/q 0.20–0.23 in the model against 0.45–0.60 measured. Energy-weighted width idea dropped.

## Next decisions
- **Working hypothesis after Result 62 (to screen before launching).** Measured u'/u0 is about 1 in the round
  wake, so k ~ u0^2 ~ x^-4/3. That is the decay exponent of freely decaying turbulence (grid turbulence n of about
  1.2-1.4). In the plane wake k ~ x^-1, sustained by production. So the round wake looks like freely decaying
  turbulence carrying a passive deficit, and its spreading would be set by large-eddy decay physics, whose exponent
  depends on initial conditions (Saffman/Loitsyansky invariants). That would also explain why free-shear rates
  depend on the generator. Candidate: an eddy velocity transported with destruction set by the region's large-eddy
  scale (one-equation, region length), not by a local equilibrium. Screen it in closed-form similarity (round and
  plane wake, plane jet) before any session.
- If Result 62 passes the round wake, combine the transported eddy velocity with Result 61's entrainment edge, and
  re-score everything plus the held-out set.
- If it fails, the missing input is probably non-local in time (the initial conditions / coherent structures that
  set the free-shear ranges). Test that through the forced-vs-unforced spread (MRE 1998, Wygnanski 1986).

## How to resume
1. Read `CLAUDE.md`, then this file, then `reports/turbmom_ops/lessons.md`.
2. As a parent: load the `turbmom-parent-orchestrate` skill. As a researcher: load `turbmom-run-result`.
3. Environment: the `turbmom-env-setup` skill.
4. The owner's standing instructions:
   - work autonomously;
   - merge results to main promptly (verify in the background);
   - report honestly and never overclaim;
   - notify the owner only for a verified groundbreaking result, in 2 sentences;
   - tell the owner which papers cannot be obtained;
   - no long scheduled wake-ups; react to events.

**2026-12-10, D22 (single-layer flows).** Ducts fix the core coefficient at 0.85–0.95 of W (0.707 gives +1.0 to +2.6%
in bulk velocity), so ducts belong with the wake (about 1.0 T), not with the mixing layer and boundary layer (0.7 T).
What sorts the two groups is whether the layer ends at a turbulent zero-shear place (symmetry plane, axis, free
surface, zero-stress wall), not the number of layers. Two readings were checked and not adopted: an rms diffusion
scale (wake 1.60 σ, mixing layer 1.67 σ, but wrong for jets and Reynolds-dependent at walls) and production over
dissipation (sorts wakes and the mixing layer, not ducts, boundary layer or jets). Result 92 replay: PASS.
Next derivation: what a turbulent zero-shear end does to the eddies beside it. Next free result number: 94.

**2026-12-10, D23.** The duct core now uses the wake's own pair of lengths (transport and dissipation both W away
from walls; the wall branch keeps 1.43y and 2.86y). Post hoc on the D7 data: all 14 duct rows inside 2%
(−0.8 to +1.3%); boundary-layer C_f error falls from +6.7..+11.4 to +4.4..+7.9; Couette worsens by 2 points.
Options: `eps_cap` in `validation/turbmom_d4_stage1_wall.solve` and in `klbl` constants (defaults unchanged).
Result 93 (reserved, child running) is the blind test on annulus and Couette–Poiseuille.

**2026-12-10, D24.** With D23's pair the boundary layer takes the mixing layer's length (0.707 T for both lengths):
C_f error −3.7 → −0.9% over Re_θ 1007–4061 (D7: +6.7 → +11.4), H within ±1.6%. So away from walls there is one model
and two lengths, T (layer ends at a turbulent zero-shear place) and 0.707 T (free edge). Open: one functional that
gives both and handles unequal layers (waiting on Codex item 6c data and Result 93).

**2026-12-10, Result 93 (blind): PARTIAL.** D23 changes the gate count 15/37 → 16/37 on annulus and
Couette–Poiseuille; in the to-wall solvers it moves ducts from −0.3..+0.9% to +1.5..+3.0%, so its duct gain was an
artefact of the y+ 60 patch solver. D22–D24 numbers carry a 1.5–2 point solver uncertainty. Next: fix ONE near-wall
treatment for every flow (ducts, boundary layer, annulus, Couette–Poiseuille) and redo the D22/D24 table in it
before reading anything at 2%: this is Result 94 (reserved, child running). Next free result number: 95.

**2026-12-10, Result 94: D24 NOT CONFIRMED.** In the single to-wall treatment (`klbl` option `wall="klwidth"`), the
boundary layer with the mixing layer's length is inside 2% on C_f at 2 of 9 stations; the error drifts 8 points
over Re_θ 1000–4000 (Re_τ 360–1270), so a low-Reynolds wall-layer effect contaminates the outer-length reading.
Ducts in that treatment want a = 1.0 with the D7 pair. The boundary-layer/duct length ratio stays near 0.65–0.7.
Use treatment W for all future wall comparisons. Next: boundary-layer target at higher Reynolds number = Result 95 (reserved, child running).
Next free result number: 96.

**2026-12-10, Result 95: D24 CONFIRMED at high Reynolds number (replay PASS).** Boundary layer with the
mixing layer's pair (0.707T, 0.707T), to-wall treatment: C_f −1.2/−0.5/+0.2%, H −0.7% at Re_θ 15000/27000/50000
against oil-film C_f (criterion fixed in advance). D7 pair +10%, D23 pair +7%. Open mismatch: ducts want (W, 2W)
with coefficient 1 or (1.2W, 1.2W); the boundary layer wants equal lengths. Papers not obtained (tables taken from
an arXiv reproduction): Nagib–Chauhan–Monkewitz 2007, Monkewitz–Chauhan–Nagib 2007, Chauhan–Monkewitz–Nagib 2009.
Next free result number: 96.

**2026-12-10, Result 96 reserved (child running).** One frozen candidate K1 (C fixed by the unforced temporal wake,
C × 0.9; equal lengths λGT away from walls with λ = 1 or 1/√2; normal-stress term; to-wall treatment) run across
every flow family with one constant set: the consolidated status table. Next free result number: 97.

**2026-12-10, D25.** At high Reynolds number the boundary layer fits (0.6T, 1.2T) as well as (0.707T, 0.707T): it
cannot decide the pairing. Robust statement: the boundary layer needs 0.59–0.60 of the duct's length in units of
the stress width, in either pairing. Dissipation data (Codex item 3) must decide the pairing.

**2026-12-10, D26 (data).** From DNS, with production as a proxy for dissipation: in ducts the dissipation length is
D7's 2L out to mid-height and the transport/dissipation ratio stays 0.5 (D23 is wrong a priori in ducts). In the
boundary layer the dissipation length levels at 0.75 T, the transport length at 0.52–0.56 T, ratio rising 0.56 →
0.75. Reading: a blocking ratio (½ near a wall, 1 free) and a dissipation length Λ that is 0.7–1.0 T everywhere
except ducts (2 W). Note for Result 96: K1 uses equal lengths in ducts, which D26 now says is wrong a priori; the
table is still wanted as a status measurement. Next: derive the blocking ratio as a function of y/Λ.

**2026-12-10, D27 (data, corrects D26).** With the true channel dissipation (budget files added to
`data/channel_dns`), the transport/dissipation length ratio B is ½ in the log layer and rises to 0.8–0.9 at the
centre; it follows B = ½(2a·y/Λ)^(1/3) within 7% at Re_τ 2003 (empirical exponent, one flow). Λ peaks at 0.6–0.7 h,
between D7 and D23. Next: blind check of B on pipe/boundary-layer/Couette budgets (Codex item 3) and a forward test
with Λ's cap as the single outer length (to-wall solver; reserve as the next result once Result 96 is in).

**2026-12-10, Result 96 (status table of frozen candidate K1; replay PASS).** One constant set (C × 0.9 from the
unforced wake), equal lengths λGT, to-wall treatment. Inside its band: wake (calibration), round/plane jet ratio
0.936, mixing-layer growth 0.0176, boundary-layer H 5/5, annulus 8/16, Couette–Poiseuille 8/21. Outside: plane jet
0.134 (+28%), round jet 0.126 (+34%), channel and pipe 0/9 (+2.2 to +3.9%), boundary-layer C_f −5.7 → −2.0%
(Re_θ 4000–50000), round wake and Couette (expected). Lowering C to match the unforced wake moves every wall flow
0.7–2.5 points the wrong way: the wake calibration and the wall flows pull C in opposite directions.
K1 is not a viable candidate as frozen; the absolute jet rates and the wall/free constant are the two large gaps.
Next free result number: 97.

**2026-12-10, literature check and D28.** Literature (sub-agent, abstracts and open reports): the blocking-ratio form
of D27 not found as such (closest: Hunt, Spalart & Mansour 1987; Durbin 1991); the axisymmetric factor G of Result
90 not found; no published quantitative account of the space-to-time step for plane jets. Papers not obtained are
listed in the derivation log. D28 (data): v²/k rises with y/Λ across channel, pipe, open channel, boundary layer and
Couette (0.24 at y/Λ 0.23 to 0.44 above 1; 12–24% spread per bin, 55–85% at fixed y/δ); ν_t = c′ v² k/ε holds with
c′ 0.170–0.178 across the Re_τ 2003 channel (published v²-model result). Direction: an algebraic wall-normal share
as a function of y/Λ; needs budgets for other flows (Codex item 3) before a forward test.

**2026-12-10, D29 and Result 97 (reserved, child running).** Candidate K2: ν_t = (3/2) C Φ √k Λ with the wall-normal
share Φ = ½/(1 + 0.175 Λ/y) (1/3 in the log layer, ½ with no wall), constants taken from wall data, nothing
calibrated on the wake. Data basis: L_ν/Λ = 1.5 v²/k across the Re_τ 2003 channel; unforced free shear has a share
of about ½; jets agree with the wall-derived constant and the plane wake is the outlier. Blind criterion: both jet
spreading rates inside their bands. Next free result number: 98.

**2026-12-10, D30 (plane wake from its own energy balance).** Exact integral relations give the dissipation length
from the measured growth rate and k profile alone. Unforced wake Λ/T 0.61, unforced mixing layer 0.68 (experiments
0.72, 0.80; forced 0.95, 1.14): the same length in both, so the wake = T / mixing layer = T/√2 switch is not in the
data, and forcing acts through the length. Stress per energy a1 is 0.31–0.38 in every natural layer while
ν_t/(√k Λ) varies twofold. K2's wake (0.0534) is two partly cancelling errors (length 1.6× too long, a1 26% low).
Wake growth rate is ill-conditioned (±5% in a1 or Λ moves S by about 20–25%). Part 2 (spatial jets): plane jet Λ/T 1.25–1.34, round jet 0.76. A temporal plane jet and a temporal plane wake are
the same flow (frame change + reflection), so the 0.060 and 0.0715 simulations are one flow from two initial
conditions and the 'one natural length' claim is weakened (0.61 and 1.02 for that one flow). Robust: ν_t/(√k T) is
0.058–0.063 in mixing layers and 0.10–0.13 in wakes and plane jets, which one constant C cannot give. Next test
for any candidate: the pair (a1, ν_t/(√k T)) at the stress peak per flow, not the ill-conditioned spreading rate.
Next free result number: 98.

**2026-12-10, D31 (observation).** At the stress peak, a1² Λ/T = 0.081–0.105 in eight plane free-layer rows (wakes,
temporal jet, mixing layers, spatial plane jet) while ν_t/(√k Λ) spans 0.077–0.185: uv² ≈ 0.11 √k T ε. In a k–L
rule with Λ = T this is the stress bound |uv| ≤ √(0.75 C C_D) k = 0.294 k, active only where P > ε, with no new
constant; it would replace the mixing layer's 1/√2 switch. Known idea (Rodi 1972; Bradshaw bound in SST). Round
jet does not fit (0.052). Candidate K3 = K2 + one free length + this bound; freeze and reserve as Result 98 after
Result 97 is merged. Next free result number: 98.

**2026-12-10, Result 97 merged (child's verdict: decisive PASS on jets; replay and judge audit pending).** K2 without
a wall: plane jet 0.1031, round jet 0.0953 (both inside), ratio 0.924; plane wake 0.0534 (below), mixing layer 0.0137
(2% under), round wake 0.054. Walls (measurement, nothing adopted): ducts need an outer cap of 1.6–1.9 W, the
boundary layer 0.95–1.0 T (ratio about 1.7); a second reading of Φ gives 1.06 W and 0.78 T and no cap that fits C_f
and H together. Not blind in the strict sense (0.75 was derived after C × 0.8 had been seen). The judge
(`.claude/agents/turbmom-judge.md`) now gates every reservation and audits every result. Next: K3 reservation
(D31), judge gate, then Result 98. Next free result number: 98.

**2026-12-10, after the Result 97 judge audit: which rows can count as evidence.** From
`validation/turbmom_scorecard_unified.log`, Wilcox k-ω 2006 passes channel, pipe, open channel (except Re_τ 181),
Couette–Poiseuille fixed wall, both still-air jets and the round/plane and wake/jet ratios. It fails: plane Couette
(−8.9 to −13.3%, 0/6), channel Re_τ 186 (+6.6%), plane wake similarity (0.110, just above 0.105) and marched
(0.037), mixing layers with co-flow r 0.6/0.9 (0.044–0.046 against 0.06–0.11), the wall jet (S 0.099, y_m/y½ 0.103)
and APG boundary layers. A decisive criterion for any new candidate must include some of these rows (rule in
`orchestration.md#judge`). The natural suite: jets + plane wake + co-flow mixing layer + plane Couette + wall jet,
with one constant set. Result 97's jets alone do not count. D31's stress bound screened negative (plane jet leaves
its band). Next free result number: 98.

**2026-12-10 23:45 UTC.** Result 97 replay PASS (verification row added). Codex item 3 merged as D32: true
boundary-layer dissipation gives Λ_max ≈ 0.52 δ ≈ 0.83 W; D27's blocking form holds to y/δ 0.3 and over-predicts
by 15–21% at 0.6–0.8; D31's combination drifts with Re and sits 15–30% below the free layers. Next: pipe and Couette
budgets (Codex), and a one-form outer cap that gives the channel's 0.61–0.71 h and the boundary layer's 0.52 δ,
with a decisive suite that includes rows k-ω fails. Next free result number: 98.

**D33 (observation).** From true dissipation, the outer cap L_c (in 1/Λ² = 1/(2.86y)² + 1/L_c²) is 0.55–0.57 δ in the
boundary layer at every Re_τ 360–1990, and 0.66 → 0.70 → 0.80 h in the channel at Re_τ 550 → 950 → 2000 (still
rising). Candidate reading, not adopted: cap = 0.71 × thickness of turbulent fluid (intermittency), which matches
both at Re_τ ≈ 1000. Waiting on Codex item 3b (Lee–Moser 5200, pipe, Couette budgets; BL intermittency).
Next free result number: 98.

**2026-12-11 00:55 UTC, D34.** Codex 3b merged. Outer cap L_c rises with Re in channel (0.66 → 0.85, Re_τ 550 →
5200) and pipe (0.60 → 0.79), stays at 0.56 δ in the boundary layer, and Couette has none (Λ/y 4.0–4.5, above the
log value everywhere, growing with Re; matches the sign of every model's Couette friction deficit). Reading:
inactive very-large-scale energy lengthens Λ = C_D k^1.5/ε (same mechanism as rollers in free shear, D30). Next,
fixed in advance: repeat the table with 1.5 v² in place of k; success = internal trend < 0.02 per e-fold and
channel/BL < 1.15 at Re_τ ≈ 2000. No Result 98 until a candidate survives this. Next free result number: 98.
**D34 test NEGATIVE:** replacing k by 1.5 v² in the dissipation length leaves the channel/pipe Re trend (+0.035 to
+0.079 per e-fold) and the channel/BL gap (1.3); mid-layer v²/k is Re-independent (0.40–0.45). Next idea to derive
before testing: the core's transported-energy balance (internal flows import energy at mid-height; the BL exports
it to its edge). Next free result number: 98.

**2026-12-11 02:20 UTC, D35 (test NOT MET, partial).** Codex 3c merged. With the active energy implied by the
closure's own transport law (k_a = √(ν_t ε/(C C_D)), no new constant), the channel/pipe Re trend of the outer cap
disappears (+0.015, +0.003 per e-fold): the trend was inactive energy, which the model's k does not contain. One cap
still does not serve all: boundary layer 0.37 δ, pipe 0.40–0.43 R, channel 0.49–0.52 h; Couette has none. Next:
why the channel's active cap is 25% above the pipe's (ν_t at mid-height differs the same way). Next free result
number: 98.

**D35 corrected (02:40 UTC).** The active-energy formula lacked D7's factor 2; corrected: pipe trend vanishes
(+0.005/e-fold) but the channel keeps half of its trend (+0.039), the boundary layer's active cap falls with Re
(−0.077), ratios channel/BL 1.42, pipe/BL 1.10, Couette no cap. "The trend was inactive energy" withdrawn as too
strong. Next free result number: 98.

**2026-12-11 02:45 UTC.** Launched: Result 98 (Couette oracle: does the D7 energy equation give Couette friction
when the dissipation length is taken from DNS? judge gate FROZEN WITH LIMITS after three rounds; child
session_017M8mhsEzHyCo8jJsv2gQEa, branch research/turbmom-r98) and the infra scorecard (K-series + baselines +
discriminating rows; child session_017M8mhvCFAwGC711t3U59rS, branch research/turbmom-infra-scorecard). Codex: 3d.
Next free result number: 99.

**2026-12-11 03:30 UTC, Result 99 (first full discriminator → gate → run → audit cycle).** Couette deficit in
cpflow D7: removing the outer cap gives +8.86/+8.32 points (Re_τ 509/989; uncapped D7 ≈ the scorecard principle);
then Λ_DNS beyond y/h 0.45 recovers the oracle within 0.05/0.32 point (frozen CORE SUPPORTED). Near-wall length and
core ν_t multiplier ≤ ~1 point. Judge: UPHELD WITH LIMITS. Partly seen; only one order was run (no additivity); the R3
estimates missed. Replay PASS. Discriminator calibration: 5 of 7 inside. Next cheap test: the reverse order (core
change with the cap kept). Physics reading (narrow): for the Couette DNS profiles the tested cap formula has no finite solution, and the active
length runs ~15–27% above 2.86y in the core. That is evidence against this formula in Couette, not against every
outer limit.
Next free result number: 100.

**2026-12-11 03:35 UTC. Paper-first process adopted** (owner). Every law starts as a derivation entry (template),
which is judged in DERIVATION mode before its prediction is frozen. The prediction uncertainty, the measurement
spread and the numerical error are stated separately. Negatives are scoped to the formula tested. Codex 3d merged
and re-run at F = 2: the active cap is about 1.0h in the channel (flat, two codes) and 0.72R in the pipe at Re_τ
1000; mild APG 0.64δ, strong APG 0.15δ; the tested formula has no finite Couette solution. In flight: D37 (derive
the outer cap; child session_017M8mhrjSYCYzNmBXbEXkfy, branch research/turbmom-d37). Next free result number: 100.

**2026-12-11 03:45 UTC.** D37's first draft was judged UNSOUND (judge/D37_derivation.md). The CP3 case does not
separate A9 from cpflow's existing cap 'W', from the U-max distance or from the gap width. A9 can be read two ways,
and the calibration was undercounted. It is back with its author. Side result (the D37 author's assumption test of
#2b on branch research/turbmom-d37, criterion fixed first): on the tabulated Hoyas–Oberlack Couette budgets at Re_τ
1975, the 2b cap formula again has no finite L_c. But the active length exceeds 2.86y by only 1–8% at y/h 0.4–0.6,
not the 15–27% of D36, which came from Pirozzoli's digitised ε. **Caveat for R98/R99:** their Λ_DNS core excess came
from that digitised reconstruction, and the same source gave the unconfirmed HUNT #1 Couette anomaly. R99's
"core excess ≈ 3.2 points" should be re-checked against tabulated ε before anything relies on it (different
Re_τ: 509/989 against 1975).

**2026-12-11 03:50 UTC. D37 closed as OPEN** (merged at 7dbaa16; both scripts replay).
- What stands: the exact identity Λ_a ≡ K φ^¼ l_m (K = 7.128), and the cap-existence condition given D35.
- A9 ("the hierarchy ends at the total-stress zero") is cpflow's existing cap 'W' restated (2W = y₀ exactly), so it
  is not new.
- No committed dataset separates it from the U-max, gap and half-gap rivals by more than the 12.8% resolution, so
  no prediction is frozen.
- What would test it: budgets from a Couette-type CP DNS (Zhang 2024 or Cheng 2023). That would test 'W' against
  "no cap" for same-sign stress.
- Available assumption tests of 'W': KKH CP1 (y₀ against gap) and CP3 (total-stress against Reynolds-stress zero).
  **Update 05:50 UTC:** screened and SKIPPED (validation/turbmom_kkh_conditioning.log). The CP2/CP3 moving-wall rows
  are computed from the fixed-wall stress (Rm = sqrt(tf−2a)·Re), so every model's error there is its fixed-wall error
  amplified 9.6× / 76×, plus a −1.8% header-a inconsistency in CP2. A perfect model would score +8.4% / −15.4%. Cap W
  is not the cause; the moving region (9 and 0.5 viscous units) holds no layer to test. Next is a scoring decision
  (planner kkh-moving-score), not physics.
- The Hoyas–Oberlack Couette test (Re_τ 1975) is evidence against 'W' in Couette.
- Next: an assumption test of 'W' on the KKH budgets (ERCOFTAC case046); a request for CP budgets from the authors;
  re-checking R99's core excess against tabulated ε.

**17:36 UTC, 2026-12-11.** D44 merged (judged SOUND WITH LIMITS at 13ac5d7; no verification row until the oracle
replay finishes). The three line leads were launched from 4578a81, before the history rewrite, at the owner's prompt:
`stability`, `nonlocal`, `wildcard` (session ids in lines.json). At the rewrite, each lead must push, then reset to its
rewritten `line/<id>` branch. Six shallow literature checks of past negatives are stored as leads only
(prior_art_reports/neg_*.md): a fast cheaper agent finds where to look but did not read a paper.

**17:50 UTC, 2026-12-11. Local gate complete; CI still red.** All 27 logs changed since fb0cfea replay OK locally
with pinned packages. On the CI runner the fast solver fails (singular factor in two logs, different iteration
counts in D42). Not reproduced here, including with AMD-type BLAS kernels. Until explained: the fast-solver rows stay
PROVISIONAL, and the converged free-shear log is NOT wired into the bar (it must first pass on the runner).
Owner settings today: line leads run on the coordinator's model and are permanent peers; everything started below
them runs on the child setting.

**18:00 UTC, 2026-12-11.** Owner: only the coordinator runs on the stronger model; leads and everything below run on
the child setting (in both skills). Owner assigned Codex as second-opinion judge; task posted in Slack (D44, then
D43). Status summary posted in Slack. D45 reserved for the wildcard line's class statement (wake/plane-jet ratio).

**20:50 UTC, 2026-12-11. After the usage-limit stop (18:00-20:40).** Every session and agent stopped at about
18:00 UTC on the shared five-hour limit; restarted at 20:45. Second opinions on D44 and D43 merged (both SOUND WITH
LIMITS, record in second_opinion.md); D44 has its verification row. Scout report stored (ideas/scout_2026-12-11.md,
backlog I7-I10). CI: run 48823336398 ended failed (fast solver, shards 1 and 3); a newer run on b37f7d0 is in
progress. Fast-solver diagnosis (agent, worktree branch infra/fast-solver-robustness) found 2 failures in 20
perturbed runs at CFL 200, one of them a silent wrong fixed point; resumed. Reserved: D45 (wildcard), D46 (nonlocal).
Strategy review 2 written. Next: fast-solver fix, benchmark audit against the scout's frame points, usage rationing.

**Status note, 2026-12-11 22:50 UTC (heartbeat).** Bar 45.2%, held-out 1/8, unchanged. Merged since the last note:
D45 (wildcard; bound for local rules scaled on centreline difference and half-width), D47 (scale-source statement,
narrowed after three judgements), the fast-solver divergence guard, the k-omega 2006 port and the airfoil-grid
checkpoint (both unfinished infrastructure). Lines: `stability` and `nonlocal` are benched on their leads'
recommendations; only `wildcard` is active, auditioning backlog I6 (extra-strain factor; passed one screen-grade
sketch, its parameter is fitted, and it has no wall-distance-free base yet). Auditions killed by their own rules:
I7 (vorticity-gradient length), I11 (shear-time gain), I8 (one-dimensional turbulence, on the published record).
Second opinions wanted from Codex on D45, D46, D47. **CI on main is red and blocked:** the run on b37f7d0 has one
replay shard still in progress since 18:40 UTC (it times out at 340 minutes) and main runs are never cancelled, so
the run on the fast-solver fix (30ff024) is queued behind it. That old run also shows two more logs that differ on
the runner: `turbmom_rans2d_curv_channel` (iteration counts and residual-level noise; the friction coefficient
agrees) and `turbmom_r61_gridcheck_wj_outer` (the wall-jet spreading rate at fixed resolution differs by a few tenths
of a percent between machines). An agent is diagnosing both on branch `infra/runner-dependent-logs`. Next: get CI
green, then audit the benchmark against the scout's frame points; the next strategy review is due at the next
heartbeat.

**Status note, 2026-12-12 00:15 UTC.** The diagnosis of the runner-dependent logs
([walljet_march_convergence.md](walljet_march_convergence.md)) found that `walljet.march`'s per-step Picard iteration
hits its cap of 40 in most steps, that the scored Result 61 wall-jet values change with the cap (S from failing to
inside its band, y_m/y_1/2 from passing to failing, in the diagnosing agent's own runs, not in a committed log), and
that the peak height is read at a grid node. The wall-jet rows of every model are therefore marked NOT CONVERGED in
verification.md, `r61_gridcheck.md`'s wall-jet conclusions are withdrawn, and D44's statement that the wall-jet
spreading decides the free-shear incompatibility is open. The scorer, the bands and the bar are unchanged. Next: a
claim-lane result that makes the march converge behind an option (defaults unchanged), interpolates the peak,
passes the two-resolution check and rescores the wall-jet rows of all three models; reservation and judge GATE
first. The curv_channel and D42 log fixes are merged. Also open: the coarse channel grid can run to its iteration
cap on some rounding paths.

**Status note, 2026-12-12 00:50 UTC (heartbeat, third strategy review written).** Bar 45.2% with the wall-jet
caveat; held-out 1/8. R105 (wall-jet march convergence re-check) is reserved, gated FROZEN WITH LIMITS after four
judge passes, and running in a child session on `research/turbmom-r105-walljet-convergence` (implementation
committed at 0bdf0ca before stage 1). Backlog since the last note: I6 dropped by `wildcard` (it passed its test but
contradicts the round-jet eddy-viscosity profile); `wildcard` is choosing audition 4 on paper. The airfoil
coarse-grid log was withdrawn (unconverged; moved to tools/unfinished). CI: the run on f26679a (with the fast-solver
fix) is still in progress; the wall-jet grid check and the Result 61 scorecard log will keep main red until R105
settles them. Third strategy review: audit the numerics behind every scored row after R105. Second opinions wanted
from Codex on D45, D46, D47.


### Status note, 01:50 UTC 2026-12-12
- R106 (numerics audit of every scored row except the wall jet) reserved, gated five times (NOT FROZEN ×4, then
  FROZEN WITH LIMITS at c506348) and launched at c44ceff as session_017M8mhsXmb3aetsKwB8TXfB on branch
  research/turbmom-r106-numerics-audit. Inventory behind it: `numerics_inventory.md`. Committed logs already show
  Result 61's mixing layers move about 14% under n 2401, so the bar is expected to move once R105 and R106 are judged
  and a separate rescoring change is made.
- R105 stage 2 running (session_017M8mhsE6xPFiNcPc3NvStK).
- Codex second opinions on D46 and D47 merged (both SOUND WITH LIMITS); fixes applied at 925c244. D45's is still owed.
- New shared data: Stanley 2002 spatial plane-jet DNS, Er 2023 temporal plane-jet DNS.
- Wildcard: audition 4 (round/plane class statement) being written as D48; prior art stored.
- Stability: S5, S6 dead as declared; I10 prior art running. Nonlocal: S9 withdrawn, S12 failed as declared;
  backlog I5 free-shear part covered.

**Status note, 2026-12-12 02:45 UTC (heartbeat; no strategy review at this firing).** Bar 45.2%, held-out 1/8,
unchanged. CI: the last completed main run (f26679a) is red on the wall-jet logs and the 2-D channel k-omega stall;
later queued runs coalesced; the infra child pushed a candidate fix (research/turbmom-infra-rans2d-ci-stall 31dbee0,
suite still running, not yet reviewed). R105 (verdict 3 NON-UNIQUE written, child replaying controls) and R106 (R0
clean; R1/R2y running) not yet reported. D48 (wildcard, b80ea10) is with the judge in DERIVATION mode; the round-wake
identity is allowed only as a separately judged corollary, the round-wake band marked SEEN. D49 is being revised by the
stability lead into a scoped diagnostic negative with no predictions (same judged attempt, revision 2). Nonlocal stays
benched until a slot frees.

**Status note, 2026-12-12 04:45 UTC (heartbeat, fourth strategy review written).** Bar 45.2%, held-out 1/8,
unchanged for four reviews; the owner is told. CI green on main (c33ac6a and the seven runs before it) after the
2-D channel stall fix (infra, merged at 13a7b6c). Merged since the last note: D48 and D51 (wildcard class theorems,
judged negatives, second opinions owed). D49 revision 3 in progress. I13 killed (kill re-checked). R105 verdict 3
NON-UNIQUE written, controls replaying; R106 R1 logged. The review recommends moving effort to the separated family
and a sound instrument: the wildcard slot auditions I12; one judged rescoring after R105/R106 that labels each
failing row as physics, numerics or missing infrastructure.

**Status note, 2026-12-12 06:45 UTC (heartbeat; no strategy review at this firing).** Bar 45.2%, held-out 1/8,
unchanged. CI green on main (a3d749d). Since 04:45: D49 merged (stability, judged scoped negative); stability's
attempt-2 sketch S8 (KH eigenfunction width in the separated layer) died by its declared rule and the line is benched
on its lead's recommendation; the owner's question on exact nonlinear constraints was checked against the literature
and logged as backlog I14, not admitted (published bounds miss Couette friction by 11-16 times). Only `wildcard` is
active (I12 audition, sketches pushed, report awaited). R105 control replays and R106 (preliminary verdict pushed,
R5 running) have not reported finals.

**Status note, 2026-12-12 08:45 UTC (heartbeat, fifth strategy review written).** The bar is 45.2% and held-out 1/8, both unchanged. CI is green.

Merged since the last note:
- R105 (wall-jet march NON-UNIQUE; assumption 59 broken; coordinator replay 10/10 OK);
- D52 (wildcard I16 closure; a judged negative after three judge reports);
- the Hoyas-Oberlack Couette-2000 budget data audit (ledger #1's Couette-2000 entries unreliable; data README warning);
- the scout report c (I17, I18) and the hump HUNT (a κd cap is not what fails at the hump stress peak).

I17 was killed (prior art plus its kill test), and A8 and F2 were killed or dropped. All three challenger lines are benched with return conditions. R106 is running its last check (R5), and R105's six long control replays are pending; archive the R105 child after they are recorded.

Next, per the fifth review:
- judge R106, then one judged rescoring that labels each row as physics, numerics or infrastructure;
- commit the full 2-D hump PIV field;
- the owner to run the Codex second opinions for D45, D48 and D51.

**Status note, 2026-12-12 10:45 UTC (heartbeat; no strategy review at this firing).** The bar is at 45.2% and held-out at 1/8, both unchanged. CI is green at 7d779c8.

Since the last note:
- The full 2-D hump PIV field is committed (data/hump_greenblatt2006_2dpiv, check log reproduces).
- The HUNT follow-up on that field: in the lower flank the uv-to-strain relation is local, but the scale is not. Along plunging streamlines ν_t follows the fluid, not d. At x/c 1.2 the stress shows history. These are listed as carried facts in the backlog.
- R105's control replays are complete (30 OK, 2 pre-existing DIFF), and its child is archived.
- R106 has pushed its results and verdict to its branch (ca26ef6) but has not yet reported.

Next: R106 replay, judge AUDIT and merge, then the judged rescoring.

**Status note, 2026-12-12 12:45 UTC (heartbeat, sixth strategy review written).** The bar is at 45.2% and held-out at 1/8; CI is green. R106's results are on its branch at eaa2b6d. Its would-be bar (reported, not applied) lowers Result 61 from 45% to 27%, mainly through a node test on the 25 APG cells. A judge AUDIT is running, and the coordinator is replaying the R106 logs at eaa2b6d (task output in the scratchpad). Nothing changes on the bar until the judged rescoring.

**Status note, 2026-12-12 14:45 UTC (heartbeat, status only).**
- The bar is at 45.2% and held-out at 1/8; CI is green at a10a218.
- **Phase-correlation import (owner-authorised).** The separate workstream's phase work is merged (200a03b). Both judge AUDITs ruled UPHELD WITH LIMITS. It is not a rule and nothing is scored. It adds a section to requirements.md, "Exact input-sufficiency facts".
  - The cubic sign result holds for equal triad amplitudes only.
  - The freeze order cannot be verified after the squash.
  - None of it bears on stationary flows driven by geometry, fluid properties and a mean drive.
  - The 1.75× β difference between Moser's forced and unforced temporal wakes is recorded as a data fact for wake rules.
- **R106.** Text fixes are pushed (7cf7086). The child's and the coordinator's replays are still running. Merge after both, then a judged rescoring with one convention.
- **Next.** The seventh strategy review is at about 16:45.

**Status note, 2026-12-12 18:45 UTC (heartbeat, status only).** Bar 45.2%, held-out 1/8, unchanged. CI green on main through 4eca4a0; no open ci-nightly issue. Since 14:45: the claims layer (machine-readable claims per derivation, checked in CI, Lean compiled in its own job) is on main with four files and 81 rows, judged NOT UPHELD three times and now scoped by a stated threat model (honest mistakes, not a hostile author); D53 revision 2 merged as a judged constraint with a claims file. Separated-flow series (wildcard, sketch lane, carried facts 12-24 in `ideas/backlog.md`): relative to the attached-layer relation among the three thin-layer groups, DNS and LES separations from smooth crests read 1.4-2.2, three flat-plate bubbles 0.68-0.75, the sharp step 1.04; acceleration (graded), curvature, layer age, reverse-flow strength and production history each failed a frozen or declared test; the instrument check (fact 24) showed measured profiles are unusable and voided two refutations; a common-density control on the DNS contrasts is open. No rule has come out of the series. Nonlocal: I21 negative recorded (inherited time-scale class dead for SA, k-ε, k-ω 2006); I21b (frozen-mean-field test) running. R106: third replay of the three slow logs still running after two hours. Codex: no reply yet on D45, D48, D51 or the D48 Lean request. Next: eighth strategy review at 20:45, which must decide whether the separated-flow series continues or is closed as phenomenology.

**Status note, 2026-12-12 20:50 UTC (heartbeat with the eighth strategy review).** Bar 45.2%, held-out 1/8, unchanged for eight reviews. Main CI green through dceadcd; the nightly replay is red on `turbmom_unify_length` (three machine-dependent diagnostic lines of Result 53's unconverged wall-jet march), fix in progress: the script stops printing those numbers and its log is being regenerated from scratch; nothing else is merged from a line until it is in. Since 18:45: the novelty loop is in force (36 items, N0 2, N1 15, N2 19, none higher) and the README carries the counts; the clean-slate line reached twenty rows with an outcome and had its formal review (continues, narrowed to a service role); its torque score was independently reviewed, fixed and shared (fact 37); carried facts 32-43 recorded, all screen-grade; the wake mean profiles of Moser, Rogers and Ewing were digitised (`data/plane_wake_moser1998`); the nonlocal line's I21b was not decidable and its C-SL candidate closed before freezing. Direction changed by the review: the next candidates must return both stress components in 2-D and are screened on the torque score; first joint step is to make that score claim-grade and run published closures through it as a reference table. R106's last three logs still replaying. Open: Drive uploads of the papers marked "open (upload)"; novelty obligations in `novelty.json`; the owner decisions listed in the review.

**Status note, 2026-12-13 00:40 UTC (heartbeat with the ninth strategy review).** Bar 45.2%, held-out 1/8, unchanged for nine reviews. Correction to the 20:50 note: its sentence that nothing would be merged from a line until the nightly fix was in was not kept; sketch and state files from the lines were merged in between (no result, no solver change). The usage limit stopped every session from about 21:04 to 23:40 UTC. Since 20:50: Result 106 merged (audit upheld with limits, all logs replayed; would-be bar not applied); R108 reserved, judge GATE pass with seven conditions (`judge/R108_gate.md`), the clean-slate lead is settling them and nothing has run; carried facts 45-48 (Xiao dissipation column undefined; wildcard auditions 31 and 32; nonlocal I23/I23b artefact and withdrawal); novelty register at 40 items with the wall part of Result 61 now N1; the message-economy rule is in AGENTS.md, lines.md, the session brief and both skills. Nightly: `unify_length` fixed and replaying; two hard-coded paths fixed; `unify_engulf` log regenerating (same unconverged Result 53 number), then dispatch the nightly again; issue #9 stays open until green. Next: reserve the judged rescoring; R108 run after the conditions; prior art for wildcard F3; nonlocal I23c outcome.


**Status note, 2026-12-13 00:50 UTC (session rotation, owner decision).** All four lead sessions were archived to cut context cost (they held 127k to 534k tokens each). Rule: `lines.md`, Session rotation; each line's `STATE.md` opens with a HANDOVER. Fresh leads: nonlocal session_017M8mhqjzFCVYup7NmyPGu5 (first task: run the frozen audition I25, acked), wildcard session_017M8mhsyRSvLwtYKDqmtdLm (first task: freeze the channel-against-Couette check of proposal 16d7271). Clean-slate: no session; start one on `line/cleanslate` when the R110 GATE ruling arrives (R108 is a NULL awaiting judge AUDIT; R110 reserved). Stability: benched, no session. Child running: R109 rescoring, session_017M8mhuSZcc7dzYEqk2i5uj (branch research/turbmom-r109-rescore). Since 00:40: carried facts 49-50; R109 GATE passed on revision 2; novelty register 42 items (N0 2, N1 17, N2 23). Nightly: `unify_engulf` log still regenerating in the coordinator's scratch worktree; then dispatch the nightly again. A fresh coordinator can start from this file, `lines.json` and `strategy_review.md`.

**Status note, 2026-12-13 01:20 UTC (bar restated; corrects the 00:50 note).** The bar is now **30.5%** on benchmark v4, the audited reading of Result 109 (verification PASS; judge AUDIT upheld with limits, conditions C1-C4 done). It was 45.2% before the numerics audit. No model changed: a cell that Result 106 labelled NOT CONVERGED now counts as failed. K2B (c1.0) 30.5% and the Principle 28.9% lead and are not distinguishable; Result 61 is 26.7%; k-ω 21.0%, S-A 25.9%. Result 52 (40.1%) was not audited: excluded, not beaten. Held-out line 1/8 (Result 61), not re-read. A second opinion from a different model family on R109 is owed.
- Corrections to the 00:50 note: the `nonlocal` and `cleanslate` lines are benched with no session; R110 was withdrawn before launch; the nonlocal(2) session is archived.
- R108 is closed as a NULL (judge AUDIT upheld with limits; corrections appended to R108.md).
- `wildcard` (session ending ...qmtdLm, fresh): a34 withdrawn by its frozen rule (fact 52); a35, the active/inactive split, failed its kinematic stage (fact 53). The lead is holding for a turnover charter from the scout.
- Scout: three charters requested; when they arrive, store the report verbatim, add them to `ideas/backlog.md`, run prior art on the best, send one to the wildcard lead.
- Nightly: engulf log fix pushed (8f7777f) and the nightly dispatched; issue #9 stays open until green.
- Owed as separate reservations after R109: an interpolated edge read on the refined grid for Result 61's boundary layers; a numerics audit of Result 52.
- `tools/lines.py` now reads the audited reading, so the scoreboard and the README agree.

**Status note, 2026-12-13 01:45 UTC (owner asked for five moves; all launched from main 115fc04).**
1. Standing entry exam: a subagent builds `validation/turbmom_entry_exam_targets.py` and `reports/turbmom_ops/entry_exam.md` on branch `infra/entry-exam` (data readings only). On return: replay, merge, link from `requirements.md` and the line-lead skill.
2. Class statement D54 (no local map fits channel and Couette normal stresses): session ending ...CbwtEL, branch `research/turbmom-d54-class-statement`. It sends a freeze SHA and waits for an ack before the blind cases; then judge DERIVATION, prior art AFTER, and a second opinion (owner starts Codex).
3. Parallel foundations: I23 runs in `wildcard` (a36, frozen 9bc61ac, acknowledged); I24 (stochastic linear response) is in a prior-art check; if it survives, restart a `stability` lead with it as a turnover charter.
4. Numerics: a subagent drafts reservations R111 (converged edge read for the pressure-gradient boundary layers) and R112 (numerics audit of Result 52) into the scratchpad; the coordinator reviews, commits, runs the judge GATE, then launches.
5. Data: session ending ...kynkxU, branch `data/turbmom-separated-budgets`, surveys and commits open separated-flow datasets that could grade a stress rule.

**Status note, 2026-12-13 02:05 UTC (pause and hand-over).** The owner paused this coordinator to hand the work to Codex. State, work in flight and next steps are in `HANDOVER.md` (removed 2026-12-21; in git history). Five sessions were told to finish their frozen runs, push and stop; the heartbeat is disabled; the separated-flow data session is archived (data merged, fact 55).

**2026-12-13.** D54 at 83db171 replayed and judged PARTIAL. Assumption 61 remains open. Both jet comparisons retain scope limits. R109 upheld under the retrospective reading.

**Note, 2026-12-16 08:00 UTC.** Instruments closed: the ladder, the constants registry and the error-size score
passed the closing judge audit (`judge/instruments_closing_audit.md`, upheld with limits); the last fix (ladder log
legend) is merged at b61d2a8. D78 (marginal stability sets the coefficients) is merged at d309db3 as a judged
scoped negative, sound with limits on both reviews (`judge/D78_derivation.md`, `judge/D78_derivation_rev1.md`):
within linear parallel operators the modal and energy conditions do not give κ or B, and planar free layers have no
energy-neutral state. Not tested, so still open: Malkus's 1956 construction, Sen & Veeravalli's anisotropic operator,
nonlinear and non-parallel operators. The constant-free bar stays at 0% with no candidate; D77 and D78 are both
closed. In flight: prior-art AFTER rating of D78; a scout request for three constant-free charters; R116
(claude/r116-band-edge) and the R114 main run (claude/sep-yardstick). Helper sessions for D78 and the instrument
fixes are archived.

**Note, 2026-12-16 08:50 UTC.** D79 (k-ω skeleton with constants from canonical limits) is merged at 30d0496 and
CLOSED with its K2 test VOID: no intercept computed, not evidence either way; the judge capped it at "fitted 1"
(`judge/D79_derivation.md`, `judge/D79_derivation_rev1.md`). The scout report of 2026-12-16 is in
`ideas/scout_2026-12-16.md` (backlog fact 56); its charter 3 is killed on accuracy
(`prior_art_reports/d79_before_and_charter3_kill_test.md`). The fourteenth strategy review records that goal.md's
stop rule is met and recommends: keep the goal, work next on "zero fitted, wall inputs measured", and screen the
Principle with every fitted number removed on the wall step. Still in flight: R116, R114's final commit and audit.

- 2026-12-16 23:45 UTC (owner ruling): numbers from published theory, derived from its premises, may be used (labelled chosen) once their derivation is checked and no other way is available; the theory stays questionable unless extremely fundamental (goal.md). D81 (RDT rolls): K1 survived; §2 tensor form −4/15, −4/21, −2/15, 0; K2a freeze judged UNSOUND (judge/D81_derivation_rev1.md), revision §4 in progress; owed: a prior-art check of the Baumert derivation of α = ½, β = 1/π², σ = 1.
