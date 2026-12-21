# Strategy review

Written by the coordinator at every second heartbeat ([lines.md](lines.md#strategy-review-reports-to-the-owner-unprompted)).
Newest first. Each entry answers the five questions and ends in one recommendation.

## 2026-12-21, about 20:55 UTC (twenty-seventh entry; covers 16:45 to now)

1. **Movement.**
   - The bar and the held-out score are unchanged, as expected: the owner paused everything but the 1-D benchmark.
   - The benchmark is now one self-contained page for 1-D alone (`b1d/SPEC.md`, draft 4). 2-D and 3-D work is parked.
   - The judge has refused two drafts of the page. After the last one, 104 of 108 rows had sound definitions, inputs and
     centres; the other four are answered in draft 4 and not yet re-judged. No band is frozen and no model is scored.
   - Two helpers have pushed first versions: bands from the source papers (1fbe324) and rows for free shear and
     transitional roughness (12e3334: 5 scored free-shear rows, 2 reported only, 6 roughness rows).
2. **Negatives in a row.** None on physics; nothing was tried. On the benchmark, 16 of the 108 rows needed a correction
   after the list was frozen. Most were targets or inputs taken from file headers, or two sources mixed in one row.
3. **Due for change.**
   - The papers rarely state an uncertainty: 81 of 108 bands still rest on our own floor. That is a limit of the
     literature, and it must be printed with every score.
   - Free-shear bands are 5% to 26%. Those rows can show a large error, not separate two decent models.
4. **The frame.**
   - Free shear is 1-D only within the thin-layer approximation, which is worth about 10% in the round jet by the helper's
     estimate. The SPEC says "exactly", so either the wording or the place of these flows must change. The judge decides.
   - Main CI: at 440742f every finished job but one is green (two still running at this entry). The one failure printed
     round-off digits; fixed in this commit.
5. **Recommendation.** No change of direction. One judge gate on draft 4, the bands and the new rows together; freeze;
   build and verify the 1-D solver; score S-A, k-ω and SST. Our own rule waits for the owner.

**Owner notice:** no rule has moved the bar or the held-out score for fourteen reviews; expected under the pause.

## 2026-12-21, about 16:45 UTC (twenty-sixth entry; covers 12:45 to now)

1. **Movement.**
   - The bar and the held-out score are unchanged, as expected under the 1-D-first pause.
   - B1D stage three is still running (latest push ac6fa8a: pipe, annulus, KKH started).
   - Interim channel reading:
     - S-A converges on the grid, 0.8–1.5% from the DNS, and passes 1 of 5 rows.
     - k-ω 2006 and SST do not converge on the G1–G3 grids: they move 0.7–1.2% per halving because the ω wall value depends on y1. G4 and G5 were requested, labelled pending amendment 3.
   - New tools, all on owner yes:
     - SU2 patches 0004 (Coriolis) and 0005 (transpiration) pass the laminar exact checks at 0.03% or better, with defaults bit-identical (claude/b1d-su2-patches 829d47f, not merged).
     - CFL3D was built and reproduces TMR's CFL3D flat-plate C_f and C_D on three grids to 0.0035% (8586bcb).
     - The CFL3D body-force patch is running.
2. **Negatives in a row.**
   - Main CI is red on the AVX2 runner class.
   - Two causes were fixed at source (62c6ca1):
     - the B1D rows check compared bytes, and now compares floats to 1e-9;
     - the wall_jet log held notes the script never printed.
   - Triage of ten other scripts is running: it will decide whether each is pure class drift and needs a class log per nightly_drift.md.
   - selfsimilar_r86 flips Y/N verdict flags between CPU classes. It needs a judge reading before any class log is committed.
3. **Due for change.**
   - The A2.1 grid rule (first cell y⁺ ≤ 1) is too coarse for ω-equation models.
   - Verify_logs sharding by sorted position lets old scripts enter CI months after their logs were committed. Shard by a stable hash.
   - The S-A frame-vorticity setting was decided (relative-frame vorticity scored, absolute as a sensitivity), with the +33% smoke known. It goes in amendment 3.
4. **The frame.**
   - CFL3D becomes the second solver for the reference models. Our rules keep in-house against SU2 as their second check.
   - The verification suite follows B1D (owner yes).
5. **Recommendation.**
   - When stage three reports, draft amendment 3: D1–D10, G4/G5, patches 0004/0005, the SA frame setting, the CI float-compare change. Then run the judge GATE and the referee.
   - Use CFL3D k-ω/SST on the unsettled channel rows to separate the solver from the model.

**Owner notice:**
- No rule has moved the bar or the held-out score for thirteen reviews. This is known and expected under the pause.
- Blocked: main CI on the AVX2 class (triage running). Nothing awaits an owner decision.

## 2026-12-21, about 12:45 UTC (twenty-fifth entry; covers 08:45 to now)

1. **Movement.**
   - The bar and the held-out score are unchanged, which is expected under the owner's 1-D-first pause.
   - B1D stage three (SU2 reference models on F1, F2, F6) is still running. Branch `claude/b1d-su2-f1f2f6` is at
     275989f, with channel and open-channel units in. No score has been reported yet.
2. **Negatives in a row.** None new. The helper has disclosed ten deviations from the frozen design in its
   STATE.md:
   - D1: SU2 patch 0003, axisymmetric with periodic, plus the KW2006 1/r terms.
   - D2: the pipe 3-D wedge.
   - D3–D4: grid detail the design left open.
   - D5: F6 gas settings.
   - D6: half channels.
   - D7: iteration control, with the stop loosened to 5e-4.
   - D8: path check.
   - D9: units run before the tolerance change.
   - D10: Aitken extrapolation of the slow pseudo-time decay. Raw values are kept and the extrapolation is
     flagged. The check is 0.005% against a 1e-4 run.
3. **Due for change.**
   - The design under-specified the solver control: stop criterion, extrapolation and slab width. Every one of
     these is now a helper's choice.
   - Amendment 3 must put D1–D10 to the judge before any B1D score is reported, with D7 and D10 checked hardest
     because they decide whether the scored numbers are converged.
4. **The frame.** Unchanged since entry 24.
5. **Recommendation.**
   - When stage three reports, the coordinator drafts amendment 3 (D1–D10). The judge gates it against the scores'
     raw data, and the referee checks it, since it fixes the reference columns.
   - The owner's decisions on the SU2 patches (F3 rotating, F4) and CFL3D are still owed.

**Owner notice:**
- No rule has moved the bar or the held-out score for twelve reviews. This is known to the owner and expected under
  the pause.
- Blocked: F3 rotating channel and F4 (owner decision asked).

## 2026-12-21, about 08:45 UTC (twenty-fourth entry; covers 04:50 to now)

1. **Movement.** The bar and the held-out score are unchanged.
   - By owner order (05:07) every rule-side line is paused, and the work is the B1D 1-D benchmark with reference
     models only.
   - The design passed through five GATE rounds and was frozen with limits (87db9a9). The referee concurred with
     additions.
   - Amendments 1 and 2 were made. The row list was frozen with limits at ca4a844 (108 rows, 14 flows; bbabc92).
   - Stage three (SU2 S-A, k-ω 2006 klim and SST-Vm on F1, F2, F6) is running. The SU2 build is verified on
     laminar exact solutions to 0.07% or better (15afa7f).
2. **Negatives in a row.**
   - The SU2 smokes show that vanilla 8.5.0 cannot run the F3 rotating channel (absolute-frame wall velocity) or
     F4 (no transpiration wall). It also cannot run a periodic axisymmetric pipe; the helper wrote patch 0003,
     disclosed as deviation D1.
   - The pipe 3-D wedge was changed to 1 cell with symmetry sides (D2).
   - D1 and D2 change frozen §19 rules. Amendment 3 goes to the judge before any pipe or annulus score.
3. **Due for change.**
   - The B1D bands are 106/108 chosen floors, and 92 primaries were not read. Reading the DNS primaries' stated
     uncertainties would turn floors into measured bands.
   - The benchmark is not blind. No rule of ours can claim unseen rows on it.
4. **The frame.**
   - B1D replaces the v7 wall rows as the 1-D measuring stick once the reference columns are in.
   - Our rules are scored on it only after the owner's go.
5. **Recommendation.**
   - Get the owner's decision on the SU2 patches for F3 rotating and F4, and on CFL3D. Without the patches those
     two families stay out of the headline.
   - Then judge amendment 3 when stage three reports.

**Owner notice:** no rule has moved the bar or the held-out score for eleven reviews. This is known to the owner
and is expected under the 1-D-first pause. Blocked: F3 rotating channel and F4 in vanilla SU2 (owner decision
asked).

## 2026-12-21, about 04:50 UTC (twenty-third entry; covers 00:50 to now)

1. **Movement.** The bar and held-out score are unchanged.
   - principle-pt2 flat plate (implementation check): two-grid change within 2% (SU2 0.55%, rans2d 1.4%). SU2 G2 against the 1-D march: −2.9% at Re_θ 4061 and up to 12.8% near the inlet, an R11 dimension mismatch for marched rows. rans2d sits 12.9% above SU2 (undiagnosed; time-boxed diagnosis running). Both SU2 grids hit maxiter with C_f(4061) flat.
   - Main CI on 20597cb: the two lanes that failed on machine drift before (pools 1 and 7) now pass; five pools still running at 4 h.
2. **Negatives in a row.** The 3-D bump baselines are blocked on numerics, not physics. With the frozen settings SU2's unlimited second-order schemes limit-cycle or wander, and every candidate shows a common slow force drift (about 0.9% per 1000 iterations). The selection rule was ill-posed twice (6 orders unreachable from a low residual peak; a 1e-6 drift test needing about 1e5 iterations). Coordinator amendment: JST (first in order to pass the residual test), adaptive CFL, drift < 1e-4 per 1000 iterations, fixed caps, extrapolated values labelled iteration-unconverged; judge re-gate before any scored run. Every threshold choice here was made after seeing residuals (never forces) and is disclosed.
3. **Due for change.**
   - The flat-plate result says the BL rows may move when re-scored in SU2 (−2.9% at the end station). v8's ZPG rows should be read with that in mind; it is a property of the march (thin-layer, lagged τ̂), to be diagnosed before any v8 BL bar reading.
   - rans2d against SU2 (12.9%) must be explained before rans2d is used to screen any 2-D rule.
4. **The frame.** Unchanged: blind scoring with frozen constants on the separated family (P87c) is the only route to move the bar; D89's duct is the first 3-D test and is a new-benchmark-version row.
5. **Recommendation.** Hold P87c until the rans2d/SU2 gap is explained (P87c runs in SU2, but the march/SU2 gap on the plate is the same family of question). Ask the owner about the k-ω ZPG rerun cap (still open).

**Owner notice:** no rule has moved the bar or the held-out score for ten reviews (known to the owner; direction is the owner's). Blocked states this window: 3-D bump numerics (amendment pending re-gate); k-ω ZPG G2 (owner decision on the cap).

## 2026-12-21, about 00:50 UTC (twenty-second entry; covers 20:45 to now)

1. **Movement.**
   - The bar and held-out score are unchanged.
   - Ladder v2 (owner decision): the machine-dependent wall-jet y_m/y_1/2 row is scored no value for every rule (judge GATE FROZEN WITH LIMITS). Both ladder logs now agree across machine classes, and the stale AVX2 reference is removed (4fe858d). Under v2, principle_lea's step 3 reads "does NOT beat" on both classes.
   - Owner request: add genuinely 3-D mean flows so the paper walks 1-D, 2-D, 3-D, with baselines reproducing published solutions. Survey committed (1b84876): TMR 3-D bump (published SA/k-ω code-to-code numbers), then square/rectangular duct; Boeing 3-D bump, TMR supersonic duct, juncture flow later. The 3-D baselines helper's plan is FROZEN WITH LIMITS after three gates; its SU2 bump runs started 00:31 (a driver Re bug was found and the runs restarted; attempt 1 at CFL 50 diverged on three runs, so the frozen retry ladder is in use).
   - D89 (principle-pt2q, coordinator, opus by the owner's yes) FROZEN at f521ae8: one added stress term c_q(ν_t/|S|)adj(S) that is exactly zero in every planar flow, with c_q = 1.88 fitted on the channel's cross-plane anisotropy (7 constants). Blind duct predictions (sign, and magnitude from three solves) against the Pirozzoli DNS. Judge UNSOUND, then SOUND WITH LIMITS; referee CONCUR WITH ADDITIONS. Exact by-products: no local function of ∇U can produce a skewed layer's stress lag (needs history or non-locality); anisotropy cannot carry free shear (D55 rev 2 stands).
2. **Negatives in a row.** None new. D89's limits are honest negatives: the duct test cannot separate the rule from S-A-QCR (implied c_q 2.40), and the round jet moves under the new term.
3. **Due for change.**
   - Main CI: every push in this window cancelled the previous run (concurrency), so no main run completed since a81b1d5's pools; a0fc790 is running. The ladder step-3 machine drift is resolved by v2.
   - v8 SU2 wall rows: S-A 3-D plate matches 2-D; k-ω ZPG 2-D G1 hit its 30000 cap unconverged and its G2 was refused by the plan (owner decision owed on a higher cap). 3-D short runs remain.
   - principle-pt2 flat plate: SU2 G1 at 24k/30k iterations; G2 queued.
4. **The frame.** The bar can move only through blind scoring with frozen constants: P87c (step, cylinder, NACA 4412) after the PT2 flat plate, and the separated family is the only place with room (each row 5 points; S-A and k-ω are 0/5 there). 3-D rows will be a new benchmark version and are expected to lower every column at first.
5. **Recommendation.** Keep the order: PT2 flat plate → merge → P87c run (owner's go) → principle-pt2q implementation → duct. Decide the k-ω ZPG cap question in v8 (recommend: allow one rerun at 60000 iterations, declared before it runs, matching the pipe rows' cap).

**Owner notice:** no rule has moved the bar or the held-out score for nine reviews. The owner has been told and has set the direction (2-D/3-D form, 3-D benchmark).

## 2026-12-20, about 20:45 UTC (twenty-first entry; covers 16:50 to now)

1. **Movement.**
   - The bar and held-out score are unchanged.
   - R119 is verified PASS. The textbook mixing-length baseline passes 17/60 of R118's rows, and c1 beats it by the frozen rule (33 vs 17). That win depends on HRTF and Nagib: without both, 16 vs 17. Not a ladder step.
   - D87 (principle-pt2, the label-free 2-D/3-D form) is merged with frozen predictions (judge SOUND WITH LIMITS at rev 2, referee CONCUR WITH ADDITIONS).
   - principle-pt2 now runs in rans2d and in SU2 (patch 0003, built). On the channel at Re_τ 550 it passes the frozen P87b checks: SU2 two-grid 0.11%, 3-D against 2-D 0.0000%, SU2 2-D against 1-D 0.033%; rans2d agrees with SU2 within 0.16%. This is a code check on a flow that is 1-D on average, not evidence for the 2-D physics. The flat plate is still running.
2. **Negatives in a row.**
   - R120, the owner-approved Rkein re-score with U_e smoothed (σ 4, σ 8 beside), is merged and provisional (AUDIT upheld with limits).
     - Every station is now two-level resolved, and each column passes 1/11; the S-A pass is not distinguishable.
     - The other 30 rows miss the ±3% band by up to about 35%.
     - So Rkein's failure is not numerical, for any of the three closures. The rows were seen in R118: this is a re-score, not a never-seen test.
3. **Due for change.**
   - Main CI: the first 8-lane run (085430b) ended the timeouts on six lanes. It exposed four machine-class reproducibility failures, fixed at a81b1d5 (two AVX2 class references; two script defects corrected; `nightly_drift.md`). Pools 0 and 2 are still running at about 4 h, so a green main is not yet confirmed.
   - Model setting (owner): helpers and subagents run on sonnet, the judge and referee on opus, at most three helpers. The three sonnet helpers so far finished their tasks at about a third of the earlier opus cost.
4. **The frame.**
   - What can move the never-seen count is still blind scoring with frozen constants: the D87 P87c rows (step, cylinder, NACA 4412) once PT2's flat-plate check passes, and v8 in SU2 (ZPG and 3-D phases left).
   - Rkein is now a physics question: what history effect is missing in an out-of-equilibrium APG layer. The Superpipe offset (D88: +4.4% between facilities) stays a data question.
5. **Recommendation.**
   - Finish the PT2 flat plate, then put the P87c run (held-out, frozen) to the owner.
   - Do not start new Rkein physics until R118's other failures are ranked. Rkein is one data set, and three closures of different kinds all fail it, so it may be a target-definition issue as much as a closure one: ask the prior-art agent what the literature says first.

**Owner notice:** no new rule has moved the bar or the held-out score for eight reviews. The owner has been told, and the direction (the 2-D form, blind scoring) is the owner's.

## 2026-12-20, about 16:50 UTC (twentieth entry; covers 12:50 to now)

1. **Movement.**
   - The bar and held-out score are unchanged.
   - R118 is verified PASS. It is the first scoring of the frozen sets on eight data sets the constants never saw, and the result is in-house interim.
     - c1 passes 33/57. Its blind rows pass 5/5, but they are not out-of-sample for the curve.
     - k-ω passes 25/44 (blind 4/9). S-A passes 19/53 (blind 2/5, depending on resolution).
     - c1 fails the Superpipe 0/12, 3.3-5.8% low and growing with Re. It also fails the round wake.
     - No column passes Rkein: most rows are not two-level resolved.
   - I27 is KILLED at screen grade: all 364 verified saddles are convective.
   - The thin-bubble measure check reads ARTEFACT under its frozen rule, but every measure reads below canonical.
2. **Negatives in a row.**
   - I27.
   - D87 rev 0 is UNSOUND: the operator was not unique, and the text and code disagreed. Rev 1 is under review.
3. **Due for change.**
   - Main CI had not been green since 2026-12-15. The last-green base had grown to 122 scripts, and two lanes hit the 340-minute limit each run. Fixed: 8 pool lanes and 3 jobs (085430b); see the lesson of today.
   - Nothing is benched.
4. **The frame.**
   - The owner set the 2-D/3-D Principle as the next aim: D87 (PT2), ready for when SU2 is ready.
   - A label-free 2-D rule reduces to the lobe version L, not to scored c1 (T), because c1's edge split is per-geometry. So the SU2 Principle will be a separate named version, principle-pt2. This was put to the owner as a recommendation.
   - Three owner-approved helpers are running:
     - D88, the Superpipe diagnosis;
     - Rkein march convergence;
     - R119, the textbook baseline on R118's rows (GATE FROZEN WITH LIMITS, solving).
   - v8 SU2 wall rows: long runs in progress.
5. **Recommendation.** Take D87 through the judge and the referee. Then build PT2 in rans2d and as SU2 patch 0003 together, cross-checked on the channel and the flat plate. Use D88's named assumption before proposing any versioned refit.

**Owner notice:** no new rule has moved the bar or the held-out score for seven reviews. The owner has been told, and the current direction (the 2-D form, blind scoring) is the owner's.

## 2026-12-20, about 12:50 UTC (nineteenth entry; covers 2026-12-19 08:50 to now)

1. **Movement.** None. Work stopped from about 10:45 UTC on 2026-12-19 to 11:00 UTC on 2026-12-20 on a weekly usage
   limit; twelve heartbeats were missed. Before the stop: the prior-art AFTER check on the separated-layer conclusion
   (N2; the implication that a turbulence quantity must be carried is N1, Johnson & King 1985), Xiao re-extraction
   (the young-layer level is not inherited, n 33; four near-detachment candidates killed at n 25-29), scout charter I27
   (absolute-instability-gated coherent energy; prior art N2), and the R118 reservation (blind scoring of eight data
   sets outside the bar) committed for GATE.
2. **Negatives in a row.** The separated-family screens above (screen-grade). Main CI found a fault the k-ω 2006 merge
   introduced (the TMR flat-plate check read the new kw06 files); fixed at c448a58, log unchanged.
3. **Due for change.** Nothing benched. Open owner decision: whether to run I27's first kill screen together with a
   check of the thin-bubble growth measure (the scout and the prior art both flag that the slow tier may be an
   artefact of the measure).
4. **The frame.** The only work that can move the never-seen count soon is R118 (pending GATE) and, later, v8 in SU2
   (wall rows paused by the limit since 01a8fab).
5. **Recommendation.** GATE R118 and run it; resume v8; put the I27 and measure-check question to the owner.
   **Owner notice:** no new rule has moved the bar or the held-out score for six reviews.

## 2026-12-19, about 08:50 UTC (eighteenth entry; covers 04:50 to now)

1. **Movement.** None. Headline, never-seen counts and held-out score unchanged. Infrastructure moved: Wilcox k-ω 2006
   runs in SU2 (patch 0002; S-A and SST byte-identical; TMR plate C_f(0.97) +0.07% vs CFL3D on the 545 grid; in-house
   k-ω within 0.72%), so both reference columns can be scored in SU2. The nightly runner drift is closed: 5 defects
   fixed, 12 machine-class drifts handled by class references, a new check_repo rule for stale logs.
2. **Negatives in a row.** No new physics tested this period. Errata on three old results: R21's N = 0.25 claim and
   R29's r_c < gap claim withdrawn, R30's "+6% at Re ≥ 20000" narrowed to the 40000/87000 rows (all rested on
   unconverged inner solves). None was on the bar.
3. **Due for change.** The separated family is blocked on the owner's call (entry 17): prior art and Xiao
   re-extraction before a foundation decision. Nothing benched.
4. **The frame.** With k-ω 2006 and S-A both in SU2, the v8 port (every row re-set in SU2, in 1-D, 2-D and 3-D, for
   all columns) is unblocked for the references. The Principle's own SU2 path exists only through the USER hook stub;
   porting it is the larger piece.
5. **Recommendation.** (a) The entry-17 recommendation stands (prior art plus Xiao re-extraction, then the foundation
   question). (b) Start the v8 SU2 port with the reference columns on the wall rows, where both are now verified,
   while the Principle's SU2 port is planned on paper. **Owner notice:** no new rule has moved the bar or the
   held-out score for five reviews.

## 2026-12-19, about 04:50 UTC (seventeenth entry; covers 00:50 to now)

1. **Movement.** None. R117 (D86 lobe-end anchor) is verified PASS as a record (two judge audits upheld with limits,
   referee CONCUR WITH ADDITIONS, two independent replays): P86b″ PASS on calibration rows, P86c′ PASS, P86a FAIL 78/79
   (APG m18n R2x, the R115 F8 overshoot), P86d FAIL as written, ladder step 3 not beaten. The bar and the held-out
   score are unchanged; `principle-c1` stays the default.
2. **Negatives in a row.** The separated family, opened on the never-seen rows (owner approved 03:20): C2 killed in the
   sketch lane (the smooth-separation excess is a growth rate, not an origin shift); the inventor then screened ten
   further forms against predictions frozen before each script (all screen-grade): no local mean-flow, pressure,
   curvature, deceleration, wall-descent, incoming-θ or near-detachment geometric quantity sets the growth rate. What
   predicts it is the young layer's stress per ΔU² at 0.1-0.3 L_b (Spearman +0.72, n 33); that level is not inherited
   from the arriving boundary layer (+0.34, n 12, below the frozen +0.5 bar). Sharp lips grow at the closure's own
   rate; thin bubbles slower; deep smooth bubbles 1.5-3.3× faster, monotone in hill width in Xiao's family.
3. **Due for change.** The evidence argues against closing separated layers with an algebraic length from the local
   mean flow, which is the Principle's foundation. It is not yet strong enough for a foundation decision: only 4 flows
   have two stations inside 0.1 L_b, the Xiao family needs re-extraction, and no prior-art check has been run on the
   conclusion.
4. **The frame.** The never-seen count (3/8) can rise only through rows outside one KKH data set; the separated rows
   are now the hardest part of the benchmark for this foundation, not the cheapest. The SU2 k-ω 2006 patch is on
   track (TMR plate C_f(0.97) +0.15% vs CFL3D on the 273 grid; finer grid running). CI: main runs keep cancelling each
   other under frequent pushes; pool0 has two known faults (SU2 check needs committed outputs; R114 hill cell, owner
   approved for the long-jobs list), both with the nightly-drift session.
5. **Recommendation.** Before any change of foundation: a prior-art check (AFTER) on the conclusion "separated-layer
   growth is set by the young layer's stress level, not by the local mean flow" (and on how transported models fare on
   our separated rows), and re-extraction of Xiao's columns near detachment so the open screens reach n ≥ 10. Then
   put the foundation question to the owner with that evidence. **Owner notice:** no new rule has moved the bar or
   the held-out score for four reviews.

## 2026-12-19, about 00:50 UTC (sixteenth entry; covers 2026-12-18 22:30 to now)

1. **Movement.** None from physics. The headline is unchanged (Principle 39.2%, up to 42.2%; k-ω 37.6%; S-A 30.5%).
   Benchmark v7 (owner decision) now prints each column's never-seen rows beside it, under one data-set-level standard
   (judge NOT UPHELD, then UPHELD WITH LIMITS; referee CONCUR WITH ADDITIONS twice): Principle 3/8 (one KKH data set,
   wall, Re_τ ~150; the other 5 are separated rows with no solver), k-ω ≥18/55, S-A ≥26/60, not a ranking. The
   Principle's lead comes from rows its constants were fitted on or chosen with in view (40/68); free shear is
   calibration (R18 reading, R50 branch). `principle-c1` predates the fitted-once rule (scripts committed with or after
   their runs) and is kept and tested forward (goal.md, 2026-12-19). Held-out unchanged.
2. **Negatives in a row.** D85 closed sound with limits (no width constant fits free shear and the boundary layer
   under its assumptions); D86 closed sound with limits after a referee dissent forced its mixing-layer prediction to
   be derived from the closure's own similarity solution (R 1.614-1.635). Inventor (separated layer): four of five
   candidates killed; C2, a detachment-origin growth bound, survives marginally (N2). Not counted as negatives yet.
3. **Due for change.** Nothing benched. The one test in flight, R117 (D86 run), can at best confirm the closure's
   own arithmetic on calibration rows; it cannot separate the new anchor from a raised constant (0.06%) and loses the
   textbook ladder step 4 (13 vs 22). The decisive gaps are where the never-seen count is zero: separated flows (no
   solver) and anything outside one KKH data set.
4. **The frame.** v7 makes visible what the headline hid: on rows nobody tuned for, the references pass about a third
   and the Principle has three passes on one data set. Risk: further work on free shear improves calibration rows
   only. Novelty register: 80 items; none at N3 or above.
5. **Recommendation.** After R117 lands, put the next session on rows that can count as never-seen: the separated
   family (C2's origin offset and smooth-separation excess, then a derivation, with SU2 2-D as the solver of record)
   and blind scoring of new flows with the frozen set. In parallel, the SU2 k-ω patch, so the references move into SU2
   with v8. **Owner notice:** no new rule has moved the bar or the held-out score for three reviews.

## 2026-12-18, about 22:30 UTC (fifteenth entry; covers 2026-12-16 08:50 to now)

1. **Movement.** The bar moved from 32.6% to 39.2% (up to 42.2%) for the Principle, but **not by any new rule**: the
   same frozen Principle was re-read under benchmark v6 (Result 116's band-edge re-solve on three grids, plus the F8
   inflow-clip convention), shown by the owner's decision before the replay PASS. The judge audited both changes
   today (UPHELD WITH LIMITS): F8 was chosen after its effect on every column was known, and the rise cannot be
   attributed to removing a defect; the lead over k-ω (37.6%) is about two boundary-layer cells and not robust;
   S-A's 30.5% is set partly by convergence labels. Held-out score unchanged (Result 61's 1 of 8; the sealed set of
   nine unrevealed). No constant-free rule was found before the goal changed; under the new goal (one frozen constant
   set) the Principle is the only candidate and its calibration rows are not yet declared.
2. **Negatives in a row.** Since the last review, every closure was negative or void, none moved the bar: two sketches
   (the Principle with its fitted numbers removed, 5 of 26 wall rows; Baumert's π-only closure, 2 of 26, κ right, B
   wrong); D81 parked screen-grade for good (K2d no verdict; every host number on the k-ω host is chosen); D82 closed
   (setting a coefficient to match a DNS statistic is fitting, by ruling); D83 closed (componentwise multipliers
   collapse to the energy form); D84 judged SOUND WITH LIMITS (κ impossibility within its class). Counted on the
   constant-free search: six in a row. Result 114 (separated yardstick: nobody passes a separated row) verified PASS.
3. **Due for change.** The constant-free search is closed by the owner's change of goal (2026-12-18). The open work is
   the Principle as a frozen-set candidate, and its 2-D/3-D tensor form, which SU2 as solver of record and the
   1-D/2-D/3-D rule (R11) now make the critical path: without it the Principle cannot run a separated row (0 of 5)
   or be re-scored on SU2 at all. The free-shear edge reference (jets spread 21-65% too fast) is the second gap.
4. **The frame.** Three changes today reset the frame: one frozen constant set instead of zero; SU2 for every row;
   every rule in 1-D, 2-D and 3-D. The bar is still the in-house v6 reading and is labelled so. Two risks: (a) the
   bar has moved twice in a week by re-reading the yardstick, not by physics, so a reader can mistake scoring work
   for progress; (b) the field-quantity generalisation of an algebraic closure is published (Baldwin–Lomax 1978,
   rated N0 inside D85's prior art, N2 overall), with known failures in separation and after reattachment, so D85
   must say which part is ours and beat that published form. Novelty register: 78 items (N0 3, N1 24, N2 51); none
   at N3 or above.
5. **Recommendation.** Make D85 (the Principle as one tensor closure, judged on paper first) the single critical
   path, with Baldwin–Lomax (with the Visbal–Knight fixes) implemented in SU2 as its published baseline on the same
   rows. Before the first SU2 re-score: declare the calibration rows of `principle-c1` and report them apart; give the
   owner_switch display an end condition if the R116 replay fails, and fix the five failing progress tests and the
   planner's v6 label (judge findings); then re-score every row on SU2 as one versioned event with the
   dimension-consistency check. **Owner notice:** no new rule has moved the bar or the held-out score for two
   reviews; the movement since the last review is a re-reading of the yardstick.

## 2026-12-16, about 08:50 UTC (fourteenth entry; the stop rule of goal.md applies)

**Owner reply, 2026-12-16 about 13:00 UTC (supersedes the recommendation below):** measured wall inputs are not accepted. Every number is derived or set by the flow. The search continues on that strict reading (see RESTART.md, 13:30 UTC note).

1. **Movement.** None. The bar for "one rule, no fitted constants" reads 0%: no candidate exists. The fitted
   references are unchanged (Principle 32.6% with 6 fitted constants, k-ω 36.9%, S-A 32.7%); Result 116 is still
   running, and Result 114 (separated yardstick, both standard models 0 of 5 with flagged runs) awaits its audit.
   The instruments (constants registry, error-size score, test ladder) passed their closing audit.
2. **Negatives in a row.** Four closures today on the constant-free search, none moving anything: D77 (within the
   Principle's form the examined conditions do not fix its exponents or constants; judged), D78 (linear parallel
   marginal stability, modal or energy, does not give κ or B; no energy-neutral planar free layer; judged), the
   scout's charter 3 (dynamic-coefficient LES; killed on accuracy by its frozen paper rule), and D79 (two-equation
   skeleton with constants from canonical limits; closed with its test VOID after three freezes, and capped by the
   judge at "fitted 1" whatever the outcome). Before these: the stability, wildcard and linear-response foundations
   were benched with no rule at tier 0a.
3. **Due for change.** The stop rule in goal.md is met: three foundations in a row benched with no rule at tier 0a.
   The coordinator must recommend a narrower goal or a different kind of object; the owner decides.
4. **The frame.** The scout's frame sign F1 (screen-grade, its own calculation) says the wall drag rows need κ to
   about ±2%, while every parameter-free κ in the record or the literature lies far outside (0.012-0.018, 0.02-0.06,
   0.23, 0.56-0.62, 0.71-0.77, 1.43-1.93). If that holds, "zero measured" cannot be reached on the wall step by any
   route now known, and the search for a derived κ is not where the next gain is. goal.md already allows κ as a
   labelled measured input ("a real step, not the goal"). What has never been tried is the cheapest rule of that
   kind: the Principle with every fitted number removed (p = q = 0, c = 1, damping exponent at its derived value),
   keeping only the wall inputs as measured. Its free-shear edge form, l = κ·H(b₋, b₊), carries no constant of its
   own and is the part rated N3 (unconfirmed) for novelty.
5. **Recommendation.** Keep the goal's wording. For the next cycle take "zero fitted constants, the two wall inputs
   (κ and the sublayer constant) measured, everything else derived or computed by the flow" as the working target,
   which goal.md already names as a step. Run one sketch-lane screen of the stripped rule on the wall step against
   the textbook baseline (10 of 26 to beat), written down before it runs. If it fails the wall step, recommend to
   the owner a different kind of object, a rule with one transported field whose constants are set by exact budget
   constraints, and ask for the decision then. In parallel, the judged negatives D77 and D78 and the instruments
   are deliverables in their own right (goal.md, "Impossibility results are deliverables").

## 2026-12-16, about 03:50 UTC (thirteenth entry; first under the zero-fitted-constants goal)

1. **Movement.** Under the new goal the bar for "one rule, no fitted constants" reads 0%: no constant-free rule
   exists yet. The fitted references are unchanged (Principle 32.6% with 6 fitted constants, k-ω 36.9%, S-A 32.7%;
   Result 115's 40.7% for the Principle waits on Result 116 and the second opinion). Held-out unchanged; the sealed
   set is unrevealed.
2. **Negatives in a row.** Two routes closed today without moving anything: D76 (adverse-pressure outer length; not
   separable from a constant factor 0.80) and the linear-response series (its last derivation ruled unsound). D73
   to D76 on the algebraic length make four closures in a row on that foundation's outer layer.
3. **Due for change.** The lines `stability` and `wildcard` are benched; the standing-lines setup is replaced by a
   coordinator with helper sessions. The Principle becomes a labelled reference.
4. **The frame.** The old frame allowed a constant fitted once on a reference flow; the owner judged that contrary
   to the aim and it is removed. Risks of the new frame: (a) a constant-free rule may not exist in algebraic form,
   which would itself be a reportable result if shown for a class; (b) "derived" can hide a fit, so the registry
   requires the condition committed before the value and a judge report; (c) the pass/fail bar hides size of
   error, so an error-size score is added beside it and reviewed by the judge before use.
5. **Recommendation.** Run D77 (derive p, q, c, then κ and A) to a judged derivation; whatever constants it cannot
   derive are named as the open problems. In parallel finish the test ladder and its two baselines, pilot it on the
   Principle, and take the first constant-free candidate through the wall step only. If D77 derives none of the
   five, open the marginal-stability foundation with the ladder as its test, and tell the owner.

## 2026-12-16, about 02:20 UTC (twelfth entry)

1. **Movement.** The bar's reading is unchanged: R113, with k-ω 36.9%, S-A 32.7% and Principle 32.6%.
   - Result 115 (F8 APG inflow clip) reads the Principle at 40.7%. It is provisional. The judge AUDIT was UPHELD WITH
     LIMITS: the lead is not distinguishable, because it rests on about 10 band-edge passes. The replay PASSED at
     2c0a897 (verification.md).
   - The bar does not switch until two things are done:
     - R116, the band-edge re-read of every column, finishes and is audited;
     - a second-opinion judge from a different model family reviews it (second_opinion.md).
   - That makes three reviews in a row with no change on the bar, so the owner is told.
2. **Negatives in a row.**
   - **APG chain (D70–D74).**
     - D70 T2′: Principle NEGATIVE. The x=600 dip is not a history effect.
     - D71: SEEN diagnostic. The Principle's frozen-stress near-wall equilibrium is 13–26% low in C_f.
     - D72: a published-form √τ̂ inner length fixes the inner proxy on held-out Rkein (10–11/11), but only 2/4 on
       Coleman, and the whole layer overshoots.
     - D73: a blind sign-class test. A middle/outer ΔU excess at 4/4 β≥1 stations on Coleman B (AUDIT UPHELD WITH
       LIMITS; one flow; no baseline).
     - D74: the oracle march meant to separate outer length (R1) from frozen-stress artefact (R4) was judged UNSOUND,
       confounded both ways.
     - Process: D73 needed three UNSOUND rounds before its freeze. Two lessons were recorded:
       - a judge-free rule change before held-out data (D72 rev 2.1);
       - a band rule added after the verdict (D73 rev 3.1; it did not fire).
   - **LRA-T.**
     - a⁸ not launched, its starting legs failing R5 (label corrected 2026-12-16) (μ<0 at both angles on the converged n80 state).
     - Option 2a FAILS its E0 sketch.
     - 2b is the last branch of option 2; its 9.23 derivation is with the judge.
     - The a⁶ n80 run was stopped as NOT converged and superseded.
3. **Due for change?** Partly.
   - The APG work has narrowed the BL failure to a located cause: an outer layer that is too long under APG, or a
     history artefact. That is real progress, but no blind evidence yet separates the two.
   - The next step needs held-out APG data with stress profiles. Coleman A/B/C, Rkein and Bobke are all SEEN for these
     quantities.
   - LRA-T has had five consecutive negatives (a″, a⁵/a⁶, a⁷, a⁸, 2a). If 2b fails its first conservation check, the
     line should be benched and its findings written up as judged negatives.
4. **The frame, and how new any of it is.** Unchanged: N2 at most. A prior-art AFTER check on D73 is running.
   The D72 inner length is N1 (Bi 2026; Galbraith 1977).
5. **What would move the bar soonest.**
   - **(a) Finish the yardstick:** R116 (band edge) and R114 (separated family, step k-ω L2 about 8 h). Then decide
     R115 with a second opinion.
   - **(b) APG outer layer:** a discriminator DESIGN for R1 versus R4 (running), then held-out data. Obtain
     constant-β and non-equilibrium APG DNS/LES with stresses if none are uncommitted.
   - **(c) LRA-T:** one more branch (2b), then bench.

**Recommendation.**
- Do not switch the bar until R116 and the second opinion are done.
- Put the next derivation effort on the APG outer layer, from the discriminator design.
- Obtain held-out APG data first, so that no more seen-data tests are spent.
- Bench LRA-T if 2b fails its first check.

## 2026-12-15, about 15:45 UTC (eleventh entry)

1. **Movement.** No rule has moved the bar. Result 113's confirming replay is running; one log line differed only in
   job order, and is now sorted. The reading stands: k-ω 36.9%, S-A 32.7%, Principle 32.6%, Result 61 31.2%, K2B
   30.5%. Two reviews in a row with no movement, so the owner is told (lines.md rule).
2. **Negatives in a row.**
   - **Free shear (D55–D64), ten scoped negatives in one day.** Judged: D55 and D56–D58 SOUND WITH LIMITS, D59 UNSOUND
     as written, then corrected. Synthesis at the end of D55–D64 in the derivation log. Established:
     - the Principle's free-shear length (1% edge) is about 1.5× too long in jets;
     - no local, layer-index, vortex-stretching, pressure-strain or interface-edge member examined fixes the jets with
       one constant and bit-identical wall rows;
     - k-ω's jet/wake ratio is an edge/free-stream effect, not transported physics (D63);
     - the deciding data (wake uv, k, ε together; GW76 intermittency) are missing or scattered.
   - **LRA-T.**
     - a″ frozen verdict UNCONVERGED (coarse/fine 2.8%; κ 1.43–1.93 against 0.37–0.43 at every valid state).
     - a⁵/a⁶: the scalar projection is 26–34% at n48 (G2 limit 10%), so they are expected not to freeze.
     - a⁷ (Markovian RMC): screen C0 FAIL (memory 4–5× short).
     - a⁸ (full operator triad, equal-time positivity checked; judged SOUND WITH LIMITS) is being coded with eleven
       pre-registered checks.
3. **Due for change?** Yes. The bar is four equally weighted families. Principle: walls 20/26, BL 12/34, free 2/11,
   separated 0/5. A separated row is worth 5 points of total, a free-shear row 2.3, a BL row 0.7, a wall row 1.0.
   - The separated family is 25% of the bar and every column scores 0 on it. That is not because the models fail: no
     reference log has been finished. A 2-D solver exists (rans2d, rans2d_curv) and reproduces CFL3D S-A within 2% on
     the step and the hump. scorecard_sep.md stopped when a worker restart killed a 7-hour single-core run.
   - Our rules cannot yet run separated flow: D39 found that Result 61 does not extend uniquely to a separated 2-D
     shear layer. That missing physics is a real one.
   - BL: S-A leads 19/34 against 12/34; the failing rows have not been clustered since Result 113.
4. **The frame, and how new any of it is.** Unchanged: N2 at most in the register. Free-shear prior art (Eisfeld
   2017–21; Yoder et al. 2013) shows the field's own answer is flow-type switching, which our rules forbid.
5. **What would move the bar soonest.**
   - **(a) Make the yardstick complete on the separated family.** Finish S-A and k-ω cells with resumable runs on
     helpers. This is honest accounting: it raises the reference columns, not ours.
   - **(b) The BL family**, where the largest number of rows is lost to S-A: cluster the 22 failing Principle rows
     from Result 113's cells by cause, before any derivation.
   - **(c) Separated flow for our rule**, paper first, from D39's premises. This is the highest-value physics, and
     also the hardest.

**Recommendation.**
- Keep LRA-T a⁸ going (checks, then a prediction entry and the judge).
- Pause free shear until the missing data are found.
- Open two helpers:
  - one to finish the separated-family reference cells, resumable, under a GATE-judged reservation;
  - one to run a data-only diagnostic of the Principle's 22 failing BL rows from committed Result 113 cells, grouped
    by cause, with no new rule.
- The next derivation targets whichever BL cluster is largest.

## 2026-12-15, about 13:00 UTC (tenth entry)

1. **Movement.** No new rule has moved the bar since the lines were opened. The yardstick moved instead. Result 113
   (judged: GATE 1 FAIL, GATE 2 PASS WITH CONDITIONS, AUDIT PASS WITH CORRECTIONS; replay pending) re-read every
   column after fixing numerical defects found by checking our two reference codes against published values. Reading:
   k-ω 36.9%, S-A 32.7%, Principle 32.6%, Result 61 31.2%, K2B 30.5% (stricter reading: Principle 28.9%, S-A 30.5%).
   **No rule of ours is ahead of the standard models**; k-ω leads by about two cells. Held-out 1/8, not re-read.
2. **Negatives in a row.** The LRA-T line (first-principles log-layer closure) has frozen tests 9.6 (a″, expected
   FAIL, last run converging) and is preparing a⁵/a⁶ (DERIV 9.20, not frozen). Its screens today: the scalar memory is
   insufficient by 13-39% (A6 to paper); the operator memory (a⁵) is bounded and converges on n48 and n56; the
   two-memory refinement (a⁶) changes the energy profile ten times less than the operator memory did (shape 0.003
   against 0.032); the response/correlation memory difference is 4-10%, marginal against the 10% gate; ρ_W 1.5%.
3. **Due for change?** Yes, in emphasis. Two facts: (a) where the standard models beat us is free shear (k-ω 7/11,
   S-A 4/11, Principle 2/11, Result 61 3/11) and our strength is walls (Principle 20/26 against k-ω 18, S-A 10); (b)
   the LRA-T line's frozen output is one number, the log-layer constant κ, so even a PASS does not move a benchmark
   row. It is a test of the foundation, which is worth finishing, not a route to the bar this week.
4. **The frame, and how new any of it is.** The LRA-T closure is a known framework (Kraichnan's Lagrangian closures;
   the two-memory form is Hammett and Bowman's multiple-rate Markovian closure, rated N1). Applying it to the
   log-layer constant from the Navier-Stokes equations alone, with no fitted constant, would be new if it passed; the
   register holds nothing above N2.
5. **What would move the bar soonest.** Free shear for one of our rules without losing its wall rows: the K-series
   already reaches 6/11 free shear but only 16/26 walls; the Principle has 20/26 walls but 2/11 free shear. A single
   rule that holds both would read about 40%, above k-ω. That is a claim-lane derivation, not a merge of two rules
   (a per-flow switch is ruled out).

**Recommendation.** Finish the LRA-T frozen test already in preparation (gates on the n80 state, then one frozen
run set), and in parallel open one paper-first derivation on why the Principle fails free shear while K2B passes it,
starting from the committed per-row cells of Result 113, with the prior-art check first. No solver run until that
derivation passes the judge.

## 2026-12-13, about 00:40 UTC (ninth entry)

1. **Movement.** None, for a ninth review: the bar is 45.2% and held-out 1/8. All sessions were stopped by the usage
   limit from about 21:04 to 23:40 UTC. Result 106 (numerics audit) is merged: judge AUDIT upheld with limits, all 11
   logs replayed. Its would-be bar is reported, not applied. Main CI was green through 7c91ed7; runs on the later
   commits are in progress. The nightly replay is still red (issue #9): the first log is fixed and now replays, and
   the rerun on a different shard found a hard-coded path in two scripts (fixed) and the same unconverged Result 53
   wall-jet number printed by `turbmom_unify_engulf` (log being regenerated).
2. **Negatives in a row.** Nothing reached the claim lane. Sketch lane since 20:50:
   - `wildcard`: audition 31 did not kill the class of 2-D S,Ω algebraic closures and did kill the QCR baseline in the
     hill bubbles (fact 46); audition 32 could not be evaluated, and with it the pure-strain test is closed on the data
     we hold (fact 47). The lead has named a new foundation that returns both stress components (F3: transport of the
     stress direction with a strain-based relaxation time); prior art is being checked before any audition.
   - `nonlocal`: I23 reported a kill that the coordinator traced to its normalisation; I23b confirmed an artefact
     (the layer thickness took the top-wall gradient), voided the kill and withdrew the residence-time reading
     (fact 48). A corrected rerun is declared and acknowledged.
   - `cleanslate`: no new ledger row; it wrote the R108 reservation and scripts. Judge GATE: PASS WITH CONDITIONS
     (seven, text against script); nothing has run.
3. **Due for change?** The change of review 8 is being carried out and is not yet testable: the torque score is
   not claim-grade until R108 says where the DNS can grade anything. No further change is due before that.
   One process fact: two of the three sketch results in this period were wrong or void at first report (I23) or
   rested on an undefined data column (auditions 29 and d3, fact 45). Both were caught by the replay-and-question
   step, not by the lead's own rule. The freeze rule now needs a stated normalisation check whenever a verdict is a
   ratio of normalised quantities.
4. **The frame, and how new any of it is.** Register: 40 items, N0 2, N1 17, N2 21, none at N3 or N4. New since the
   last review: the wall part of Result 61 is rated N1 (Galbraith, Sjolander and Head 1977, seen through a secondary
   source; ours differs in constants); the torque target stays N1 and scoring closures by it stays N2 at standard
   depth (Perot 1999 read in full: it never scores a closure by the torque); the misalignment test is N2 at shallow
   depth (Schmitt 2007 nearest). Nothing the project holds would be called new by a reviewer.
5. **What would move the bar soonest.** The judged rescoring that Result 106 makes possible will most likely LOWER
   the recorded bar for every column, ours included (the audit's would-be figure for Result 61 is 27% under its
   strictest convention, mainly from a node test on the 25 adverse-pressure-gradient cells). That is a correction of
   the yardstick, not a loss of physics, and it must be done before any new rule is compared with the reference
   models.

**Recommendation.** (i) Reserve the single judged rescoring now (one convention, chosen and justified in the
reservation, judge GATE before it is applied), so that the bar every line competes against is the audited one.
(ii) Run R108 as soon as its seven conditions are settled. (iii) Wildcard's F3 is auditioned only on the torque score
once R108 gives a floor, and on the attached channel angle meanwhile. (iv) The owner is told: nine reviews without
movement; the bar is likely to be restated downward by the rescoring; the wall part of the best rule is published.

## 2026-12-12, about 20:50 UTC (eighth entry; includes the clean-slate line's formal review)

1. **Movement.** None, for an eighth review: the bar is 45.2% and held-out 1/8. Main CI is green through dceadcd.
   The nightly replay is red on one log (`turbmom_unify_length`, three diagnostic lines of Result 53's unconverged
   wall-jet march that differ between machines, known since 2026-12-09); the script is being changed to stop
   printing machine-dependent numbers, and no line result is merged until that is in. R106's last three logs are
   still replaying (about four hours, on a loaded machine).
2. **Negatives in a row.** Since 16:45 nothing reached the claim lane. In the sketch lane:
   - `wildcard`: the separated-flow series (auditions 24-30, facts 22-28) ended without a rule. Wall blocking, the
     elliptic blocking field, a one-constant C_μ relation and a constant l_m/L were each refuted or voided by their
     own frozen tests. What stands is a table: on DNS and LES, flat-plate bubbles, the sharp step and smooth-crest
     separations fall in three groups of one shear-layer statistic.
   - `nonlocal`: three ways of closing the separated layer's −uv as one scalar failed: an inherited upstream scale
     (I21), the same with the measured mean field frozen (I21b: not decidable, and k-ω's hump deficit does not
     respond to a hundredfold change of the inflow scale), and relaxation to the free-mixing-layer value (C-SL,
     closed by its own pre-freeze check: the hump sits 1.2-1.4 times above it).
   - `cleanslate` (opened 16:55 at the owner's request): twenty ledger rows with an outcome, none of them a rule.
3. **Due for change: yes, and the three lines now say the same thing from three sides.**
   - In reversed flow the normal-stress part of the turbulent torque is about 0.7 of the shear part (29 hills, facts
     31-32), and a scalar eddy viscosity fitted to the DNS shear fails the normal-stress grade in both regions
     (fact 37). No parallel or thin-layer row of the benchmark tests that part at all.
   - The thin-layer momentum equation loses leading terms before separation (fact 39), so a marched rule cannot
     reach the bubble.
   - The separated layer is not a relaxing mixing layer and does not inherit its scale from upstream (nonlocal).
   - So every candidate so far, which sets one scalar (a length or an eddy viscosity) and returns −uv, is aimed at
     the wrong object for a quarter of the bar. The object a rule must return in 2-D is the pair (normal-stress
     difference, shear stress), or their torque.
4. **The frame, and how new any of it is.** The novelty register has 36 items: N0 2, N1 15, N2 19, none at N3 or
   N4. The 2-D freedom and the torque as a closure target are published (Perot and Moin 1996, N1); the three
   separated-layer ideas rated today are N2 at shallow depth with published counterexamples to their expected
   shape. The one part no search found is the method: scoring an arbitrary closure by its torque on a fixed DNS
   mean field. Stated plainly: the project has rediscovered why the field moved from eddy-viscosity models to
   stress-transport models for separated flow, and has not yet produced anything a reviewer would call new.
5. **Clean-slate line, formal review at twenty rows** (input: `lines/cleanslate/REVIEW_INPUT.md`; all screen-grade).
   - Kill condition (no row contradicts what other lines assume, and no new well-defined quantity): NOT met. Rows
     that qualify standing assumptions: a fixed log-layer k⁺ (it grows 2.84 to 4.78 over Re_τ 550-5200), one κ
     (channel and pipe plateaus differ 5.9%; a half-decade plateau needs Re_τ near 5000), k-based lengths with one
     constant (−10% per e-fold of Re_τ), the thin-layer march near separation, 1-D-validated rules carried to 2-D,
     self-similar free-shear targets (normal stresses remember the start), the duct secondary-flow band. No row
     contradicts the incumbent's inner-plus-outer structure. Quantities no line uses: the torque, εh/u_τ³, the
     y⁺ ≈ 120 locality limit, the dissipation-to-stress anisotropy ratio.
   - What it did not do: find an assumption "humanity got wrong". Every row that failed was already known to fail
     in the literature or in this project; the lane's value was in measuring how much, on committed data, with
     frozen tests, and in building the torque score.
   - Decision: the line continues, narrowed as its lead proposes. No more textbook rows; no closure law for the
     torque. It maintains the torque score and the drift facts as pre-solve checks for the other lines.

**Recommendation: one joint next step, in the claim lane, on the object the three lines converged on.**
   - (i) Make the torque score claim-grade and use it as a reference table first: run the published closures the
     repository already has, and one published stress-transport or explicit algebraic stress closure with its
     authors' constants, through it on the hills, and add a second geometry (the Coleman bubbles, which have the
     pressure field). Frozen bands, two resolutions, committed logs, judge at the gate. This says how far the
     published state of the art is from the data a priori, which the project has never measured, and it is the
     part rated not found in print.
   - (ii) `nonlocal` and `wildcard` take their next foundation only among rules that return both stress components
     in 2-D; a candidate is screened on the torque score before any solve. The nonlocal lead's v′² question is
     admitted as that line's first step, with the three design changes from its prior-art report.
   - (iii) Finish the nightly fix and R106, then the judged rescoring.
   - (iv) The owner is told: eight reviews without movement; the direction changes from "a better length" to "a
     rule for two stress components"; nothing so far is rated new; and the open owner decisions (the unsteady
     solver for the cylinder row, the licence, the outside reviewer, the second-opinion judge) are unchanged.

## 2026-12-12, about 16:45 UTC (seventh entry)

1. **Movement.** There has been none for a seventh review: the bar is at 45.2% and held-out at 1/8; CI is green.
   - R106 was judged UPHELD WITH LIMITS. Its would-be bar is a convention, not a finding: scored on the refined
     values, Result 61 stays at about 44%. 8 of its 11 logs reproduce. R1, R2y and R5 timed out under CPU contention
     and are replaying again without a time cap. Merge follows.
   - The phase-correlation import (owner-authorised) is merged and judged UPHELD WITH LIMITS. It adds exact
     input-sufficiency facts to requirements.md and scores nothing.
2. **Negatives in a row.** There are no new physics attempts, because all three challenger lines are benched. Over
   the last 48 hours the lines produced judged negatives only: D45, D48, D49, D51 and D52, plus the killed auditions
   I12, I13, I16 (as D52), I17, A8 and F2. They are useful as constraints and moved nothing.
3. **Due for change: yes, the direction.** Separated flows are a quarter of the bar and score 0/5 for every column.
   - The reason is not physics alone. The 2-D solvers exist and are verified: rans2d for the step, rans2d_curv for
     the hill and hump. S-A's step x_r is grid-converged (6.30 and 6.19 H, within 2%), and the hump matches CFL3D
     within 2% on two grids.
   - No per-row scorecard log feeds the separated rows into the bar, so even the reference models read 0. The
     incumbent, Result 61, has no unique 2-D definition (D39), so it cannot score there at all.
   - Every line so far has worked inside the other three families, where a row is worth 0.74-2.27 points. A perfect
     rule there tops out near 75%.
4. **The frame.** The bar is the right goal, but the work has been aimed at the part of it that is already mostly
   solved.
   - The hump HUNTs give the first data-backed constraint on the separated family: in the flank the stress-to-strain
     relation is local, the scale is not, and ν_t follows the fluid.
   - The exact phase facts say an exact closure needs more than reduced statistics. They do not block a stationary
     rule.
5. **Recommendation: change of direction, toward the separated family.**
   - (i) Commission an infrastructure child, with no physics, to score the step, hill and hump rows for every column
     that has a 2-D definition: the references, and the Principle if it extends. Use frozen bands, the two-grid check
     and committed logs. This makes the bar honest about who can win there; it does not move the best single rule.
   - (ii) The next line must be a rule defined in 2-D from the start, whose first test is the committed hump and step
     profiles. The scout has been asked for such charters (16:30). The best survivor of its kill test is admitted as
     the only active line; the benched lines stay benched.
   - (iii) Finish R106, then the judged rescoring with one reading convention.
   - (iv) Separately decide whether the cylinder row needs an unsteady solver. Without one, 100% is unreachable by
     construction.
   - This changes direction, not the goal or the benchmark. The owner is told.
   - **Correction (same day, after the R107 GATE FAIL, `judge/R107_gate.md`).**
     - The separated-row scoring had already been attempted on 2026-12-11 (`scorecard_sep.md`): S-A done, k-ω
       unfinished. The k-ω hump diverges with every setting tried, and the S-A step pass rests on the fast solver
       that fails on CI.
     - Reference columns cannot move the headline bar, so (i) only adds context. R107 is withdrawn before launch.
       The scoring path is built inside the first 2-D candidate rule's reservation, where it can move the bar.
     - Recommendation (ii) stands unchanged and is now the whole recommendation.

## 2026-12-12, about 12:50 UTC (sixth entry)

1. **Movement.** There has been none for a sixth review: the bar is at 45.2% and held-out at 1/8.
   - R106, the numerics audit of every scored row other than the wall jet, has written its results to its branch (eaa2b6d). They are under judge AUDIT now, and the coordinator is replaying its logs.
   - Its reported, not applied, would-be bar lowers Result 61 from 45% to 27%. The cause is mostly its 25 APG boundary-layer cells: they fail a node test (interpolated δ99 at the edge moves 1 + e by 2.3-4.2%), and 9 of them also fail the grid test. Its mixing layers and round jet fail as well.
   - The Principle stays at 29%. S-A's round jet and plane wake are not solutions in any tested sense, and k-ω's m13n APG rows move by up to 11% on the refined grid.
   - If the audit upholds this, the instrument has been flattering the best rule by about 18 points.
   - **Correction after the judge AUDIT (UPHELD WITH LIMITS, `judge/R106_audit.md`):** 18 of the 19 lost Result 61 passes are lost only by the "NOT CONVERGED fails" convention, because their refined values stay in band. The would-be bar cannot be adopted as is, and scored on the refined values Result 61's boundary layers stay at about 24/34. The expected correction is a few points, not 18.
2. **Negatives in a row.** There are no new physics attempts since the fifth review, because all challenger lines are benched.
   - New facts: the full 2-D hump PIV field is committed. Its HUNT follow-up found that in the separated-layer flank the stress-to-strain relation is local while the turbulence scale is not: ν_t follows the fluid as streamlines plunge toward the wall. At x/c 1.2 the stress shows history.
   - R105's control replays are complete.
3. **Due for change.** Nothing changes until R106 is judged. If it is upheld, the incumbent's boundary-layer advantage (23/34 against the Principle's 7/34) is largely a numerics artefact: Result 61's APG rows are not converged in the node sense. The "best rule" may then be closer to the Principle than the scoreboard shows.
4. **The frame.** The question for the judged rescoring is whether the NODE test measures convergence of the model equations or a change in how the scored quantity is read (an interpolated δ99 against a grid-node value).
   - If it is the latter, the right fix is to read δ99 by interpolation for every column and rescore, not to fail the cells.
   - Either way, the bar must be computed from converged, consistently read values before any physics claim is weighed against it.
5. **Recommendation.** Make the judged R106 AUDIT the gate for everything else.
   - (i) If it is upheld, run one judged rescoring. It reads every scored quantity the same way for every column (interpolated, converged) and labels each failing row as physics, numerics or infrastructure; the bar moves only through it.
   - (ii) If the rescoring lowers Result 61 substantially, re-ask which rule is the incumbent, and re-read D44 and the line return conditions against the corrected rows.
   - (iii) Keep the lines benched until then. The separated-family fact from the hump (a carried eddy viscosity in the flank) is the first input to the next scout call.
   - This is no change of goal or benchmark; it is a change in the instrument's numerics, pending a judge.
   - The owner is told, because no line has moved the bar for six reviews, and because the audit may lower the published bar substantially.

## 2026-12-12, about 08:50 UTC (fifth entry)

1. **Movement.** There has been no movement for a fifth review: the bar is at 45.2% and the held-out score at 1/8.
   - R105 is merged as a negative. The wall-jet march has two converged states, so those rows stay NOT CONVERGED and assumption 59 is broken.
   - R106, the numerics audit of every other scored row, is still running its last check (R5).
   - A data audit found that the Hoyas-Oberlack Couette Re_τ 2000 budgets are internally inconsistent. Ledger #1's Couette-2000 entries are now marked unreliable. No scored row uses those budgets.
2. **Negatives in a row.** Since the fourth review:
   - I12 and I13 were killed.
   - I16 survived its audition, became D52, and was judged negative after three reports: the closure as a whole (A1-A4) is refuted on the committed Couette budgets.
   - A8 was killed, F2 was dropped on paper (it is Bradshaw's 1973 interaction hypothesis), and I17 was killed: its separated half by prior art (a published EB-SMC hump bubble of about 0.63c) and its wall half by its declared test.
   - The `wildcard` line has run nine auditions since its class-statement foundation closed. One passed (I16) and was then judged negative.
   - D49 (`stability`) was merged as a scoped negative.
3. **Due for change.** All three challenger lines are now benched, each with a written return condition:
   - `stability`: a concrete operator use that decides a scored row. The cylinder route via the self-consistent model was reviewed and declined: there is no committed mean field, the stress is mostly incoherent at Re 3900, and there is no solver.
   - `nonlocal`: a plane-jet DNS with a resolved axis.
   - `wildcard`: a charter whose a-priori test gets both the channel τ/k and the Couette-core τ/k rise with one constant set, or one aimed at a separated row.
   - No candidate in the backlog meets any of these. I18 (solved large-scale motions) needs a 3-D solver that does not exist.
4. **The frame.** This week's negatives are consistent and now quantitative:
   - In the Couette core, τ/k is not a local function of P/ε (judged).
   - No single-energy local link fits the channel and Couette together.
   - Neither superposition with a constant structure ratio nor LRR-IP elliptic relaxation of the uv redistribution reproduces the Couette-core τ/k rise. The uv budget is nearly degenerate, which amplifies a 10-25% error in the redistribution into a 50% error in τ.
   - On the separated family, the hump HUNT refuted the idea that a wall-distance cap is what fails. The measured length is 16-71% of κd at the stress peak, and SA's own peak length is 1.2-1.6 times too short with no cap active. Published RSMs fail the hump bubble too.
   - Together: the cheap closure classes are exhausted on the rows that decide the bar. What is left is either a different kind of object (solved coherent motions, I18), or an honest account of what the instrument can score.
5. **Recommendation.** Stop opening new lines until the instrument is sound. Then spend effort where the bar is currently wrong, not where a rule is missing:
   - (i) When R106 reports: judge it, then run one judged rescoring that labels every failing row as physics, numerics or missing infrastructure (the marched plane wake among them). No row is changed except through that judged result.
   - (ii) Obtain the full 2-D hump PIV field. It is published on the CFDVAL2004 page and not yet committed. It would decide whether the near-wall excess over κd in separated flow is a length or a transport effect, the one separated-family question the data can still answer cheaply.
   - (iii) Ask the owner to run the Codex second opinions owed on D45, D48 and D51.
   - (iv) Reopen a line only when its return condition is met. A scout call seeded with the five carried facts and the hump HUNT may be made once (i) has landed.
   This changes the direction (consolidation instead of new auditions), not the goal or the benchmark. The owner is told, because no line has moved the bar or the held-out score for five reviews, all three challenger lines are benched, and the review recommends a change of direction.

## 2026-12-12, about 04:45 UTC (fourth entry)

1. **Movement.** None for a fourth review: bar 45.2%, held-out 1/8. The numbers behind the bar have weakened. R105
   (wall-jet march, verdict written, controls replaying) reports NON-UNIQUE: the scored wall-jet S depends on the
   inner scheme, the step and the outer grid (0.064-0.076), so those rows stay NOT CONVERGED. R106 (all other scored
   rows) has R0 clean and R1 logged; its claim is already refuted for the mixing layers by a committed log. The
   expected net effect of the coming judged rescoring is down by about 1-2 points.
2. **Negatives in a row.** Since the third review: D48 and D51 (`wildcard`, class theorems on the round/plane jet
   row, merged as judged negatives) and D50 (`nonlocal`, closed negative); D49 (`stability`) revised twice and now
   a scoped diagnostic negative (report 2 SOUND WITH LIMITS, revision 3 in progress); I13 (parcel excursion length)
   killed at its declared a-priori test, kill re-checked by the coordinator and robust to the fitting choice. No
   positive mechanism has reached the entry exam since the line structure was adopted.
3. **Due for change.** `wildcard` has three judged attempts (D45, D48, D51), all class statements; its foundation is
   closed and its slot is free. `nonlocal` is benched (return condition: a spatial plane-jet DNS with a resolved
   axis; one lawful source checked, figures only). `stability` is finishing D49. The scout, asked for a positive
   mechanism outside every exclusion, returned one charter (I13, now dead) and the reading that the committed data
   leave no allowed lever for the wake/jet split outside the spatial/temporal route already held by `nonlocal`.
4. **The frame.** Two findings change where effort pays. (a) Bar arithmetic: a runnable separated row is worth
   5 points, a free-shear row 2.27, a wall row 0.96, a boundary-layer row 0.74; the separated family is 0/5 and
   the free-shear rows Result 61 fails are mostly numerics (mixing layers once converged, the wall jet, a round-jet
   row decided by a cycling iterate at the 0.1-0.4% level) or infrastructure (the marched plane wake has no march
   on Result 61's path). (b) Every class statement this week narrows the space for local similarity closures on
   free shear, the family where the lines have spent most of their time, without adding a candidate.
5. **Recommendation.** Point effort at the separated family and at a sound instrument, not at more free-shear class
   statements. Concretely: (i) the `wildcard` slot auditions backlog I12 (an operator-defined wall distance, defined
   in any geometry; relevant to D39's non-uniqueness of Result 61 in enclosed 2-D flow), with a declared a-priori
   test on the committed backward-facing-step profiles and the convergence limits D49's judge set on λ_z; (ii) after
   R105 and R106 are judged, one judged rescoring that also states, row by row, which failures are numerics or
   missing infrastructure (the marched plane wake among them), with no row changed except through the judged
   result; (iii) no further class statement on the jet rows is admitted unless it covers a rule someone has proposed.
   This changes the direction of the lines, not the goal or the benchmark. The owner is told, because no line has
   moved the bar or the held-out score for four reviews and because the review recommends a change of direction.

## 2026-12-12, about 00:50 UTC (third entry)

1. **Movement.** None for a third review. The bar is 45.2% and held-out 1/8. The bar now carries a caveat: the
   wall-jet rows are marked NOT CONVERGED ([walljet_march_convergence.md](walljet_march_convergence.md)), so one
   passing free-shear row of the best rule is in doubt and the bar may go down when R105 is judged.
2. **Negatives in a row.** Since the second review: five ideas tried and dropped by their own rules without reaching
   the entry exam (I7 vorticity-gradient length, I11 shear-time gain, I8 one-dimensional turbulence on the published
   record, I6 extra-strain factor, and the `stability` foundation after four sketches). Three class statements were
   written and judged (D45, D46, D47); each holds only in a narrowed form and none has its second opinion yet.
3. **Due for change.** `stability` and `nonlocal` are on the bench on their leads' recommendations. Only `wildcard`
   is active (one judged attempt, D45). Three slots are open and no audition has survived to fill one.
4. **The frame.** The instrument is weaker than the second review feared, and the evidence is now in hand, not
   suspected. (a) A scored row of the best rule is the 40th iterate of an inner iteration that does not converge;
   making it converge moves both wall-jet values across their band edges (diagnosis, not yet a result). (b) Five
   committed logs differed on the CI machine; two were print formatting, one was an unconverged run the coordinator
   should not have merged, and two are the wall jet. (c) The outer iteration of the step solver diverges on some
   rounding paths at the settings two scripts use. (d) From the lines: a constant spreading rate of 0.100 sits in
   three free-shear bands, so those rows test an idea weakly; and the wake against jet difference looks like a
   flow-wide level of eddy viscosity, about a factor of two, not a local response (screen-grade). No one has shown
   that the remaining scored rows are converged in the sense R105 applies to the wall jet.
5. **Recommendation.** Treat the bar as provisional and audit the numerics behind every scored row before counting
   any further audition: for each solver path on the scorecard, log the inner-iteration residuals at the scored
   settings and state whether each row is a converged solution, as R105 does for the wall jet. Run it as one
   claim-lane result after R105, with the plan judged first. This is a recommendation to re-check the benchmark's
   numbers, not to change the goal or the direction of the lines. The owner is told, because no line has moved the
   bar or the held-out score for three reviews and because this concerns the benchmark.

## 2026-12-11, about 20:50 UTC (second entry)

1. **Movement.** None on the scoreboard: 45.2% and held-out 1/8, as at the first entry. Two reviews without movement
   is the owner-notification condition; the owner is told in this session. What moved is off the scoreboard: D43 and
   D44 are merged and confirmed by a second judge from a different model family, and three lines ran for about 25
   minutes before the shared usage limit stopped everything for two and a half hours.
2. **Negatives in a row.** No line has a judged attempt yet. Screen-grade only: `nonlocal` closed Villermaux's
   published forms, a profile-window reading and a streamline kernel; `stability` closed uniform-eddy-viscosity modal
   marginality and a net-amplification rule (the round jet is out by a factor of about ten in both).
3. **Due for change.** Nothing. The trial period (three judged attempts per line) has not started to count.
4. **The frame.** Three independent sources now point at the same place. (a) `nonlocal` and `wildcard` both reduce the
   wake/plane-jet row to streamwise development: a temporal wake is a temporal jet, and local rules scaled on velocity
   difference and half-width are bounded below the measured ratio (D45, D46, both still to be judged). (b) The scout
   finds the benchmark weaker than it looks: about six or seven independent free-shear rows out of eleven, reference
   model scores that are partly solver artefacts (four k-omega rows inside their bands but counted as failed), a
   separated family whose maximum is 3/5 until an airfoil and an unsteady solver exist, so tier 2 is unreachable for
   any rule today, and a scored row that flips with the grid. (c) The literature checks say the failing rows are
   decades-old named problems. Separately, the fast solver has a silent failure mode (a converged-looking wrong
   answer in 1 of 20 perturbed runs at CFL 200), so no number that used it can be trusted until that is fixed.
5. **Recommendation.** Before any line reaches the claim lane, spend one coordinator cycle on the instrument, not the
   physics: fix the fast solver; audit the benchmark against the scout's eight frame points (independent rows, band
   widths against the initial-condition spread, the reference models' unconverged rows, the unreachable tier); and
   ration the shared usage limit, which the three leads and their literature checks exhausted in under an hour.
   No change of direction or goal is recommended.

## 2026-12-11, about 17:30 UTC (first entry; written when the line structure was adopted)

1. **Movement.** None. The bar is 45.2% (benchmark v3), unchanged in substance all day: 46% in the morning, 44% after
   the grid-checked re-score, 45% after a counting fix. Held-out 1/8, unchanged.
2. **Negatives in a row.** Seven judged or pending-judgment derivations on the algebraic-length foundation (D38-D44),
   plus two screens of new ideas, all negative.
3. **Due for change.** The incumbent line (Result 61's algebraic length) is far past three negatives. It goes to the
   bench and stays on the scoreboard as the score to beat.
4. **The frame.** The benchmark is our own construction and has never been reviewed outside the project. D44 and
   D39-D43 are candidates for impossibility results about a class of rule ([goal.md](goal.md)).
5. **Recommendation.** Start three lines on foundations that do not use wall distance as the source of the length
   (stability, non-local, wildcard), give the fourth slot to the scout's first surviving audition, and assign one
   derivation to turn D44 into a class statement.

The owner raised the stagnation before the coordinator did. The review exists so that this does not happen again.
