# R106 gate (judge, GATE mode)

Reports stored verbatim.

## Report 1 (commit 8534ffe, 2026-12-12)

JUDGE REPORT  mode=GATE  item=R106  commit=8534ffe
VERDICT: NOT FROZEN
The knob check (A1) and the R0 reproduction check both rely on the verify_logs tolerance, which cannot detect anything for spreading-rate and ratio rows. Because of that, a refinement that never reached the solver would still be classed CONVERGED. Several thresholds and readings are also left open.

What I read: R106.md, R106_design.md, numerics_inventory.md, scorecard.py (lines 82-117, 209-220, 318-447, 536-628, 899-1098), turbmom_scorecard_k.py (lines 1-56), verify_logs.py, progress.py (the mark logic), the mlconv, gridcheck_sim and r61_free_converged logs, and assumptions.md. I ran git log on the reservation and the design file. I ran no scripts; GATE mode needs none.

FINDINGS (most serious first)
1. The tolerance makes two controls vacuous. verify_logs.py:29,53 accepts a number if it is within max(0.1, 1e-2·|x|). Every S value is about 0.04-0.19 and every ratio is below about 2.6, so any two such values "reproduce" each other.
   - Knob check (R106.md:102-103): R0's 0.0631 matches the mlconv target 0.0541 within that tolerance. The check passes even when R2y equals R0.
   - R0 reproduction (R106.md:89) and the MACHINE tag: they cannot fail for S or ratio rows.
   - Bit-identity of defaults for turbmom_scorecard_k(_r61) (R106.md:108-110): it is shown only through R0 at this tolerance. A real change to a default would also be indistinguishable from MACHINE.
2. Nothing happens when a knob fails to reach the solver. The A1 prediction is "R2y/R2x bit-identical, counts not doubled". No tag or verdict follows from it. A bit-identical R2y gives d = 0, which is CONVERGED. "Shows the refined run's grid size ... in its log" (R106.md:104) does not say whether that is the size the harness configured or the size the solver actually used. The result of failing the step-count doubling (R106.md:78) is also not stated.
3. Wrong label on a knob-check value. "round jet 0.10512 as logged" (R106.md:103) is the plane-jet g2 value (r61_free_converged.log:21). On g2 the round jet cycles between 0.08554 and 0.08663 (gridcheck_sim.log:26) and has no single value to reproduce. Reading A tests the plane jet; reading B tests the round jet against a band.
4. "1 point" in the R2xy trigger (R106.md:83) is undefined for S rows (the marched wake and the sigma-path mixing layers). The caps for R2xy are also not stated.
5. Two readings of `*` for marched rows in CLASSIFICATION CHANGES (R106.md:95-96). "`*` comes from the stop tests of R1 and R2" can mean:
   - reading A: only the scorer's existing sim/mix flags;
   - reading B: any step at its ×10 cap.
   For S-A ZPG/APG, which stalls at the cap (scratch data), reading B forces a classification change and reading A does not.
6. A control contradicts a committed log. R106.md:106 expects "k-ω mixing-layer rows: R2y within 0.1% (mlconv shows them converged)". But mlconv.log:19 shows k-ω r=0 at 0.1338 → 0.1315 (−1.7%), and scorecard_k.log:87 already marks that cell †. The file does not say what happens when a control fails.
7. The seen list is incomplete, and the overall verdict is already decided.
   - Not listed as seen:
     - Principle mixing layer r=0: 0.0769 → 0.0702 at n 2401 (−8.7%, mlconv.log:8).
     - k-ω mixing layer r=0: −1.7%.
     - k-ω similarity cells starred (scorecard_k.log:83-85).
     - S-A wake: 0.311 on the primary grid, 0.058 on the coarse grid (design A7).
     - Result 61 BL primary vs coarse ≤ 0.03% (design SEEN).
   - The † cells are given only "for example" (R106.md:31-32). The split between predicted and blind cells is therefore not defined.
   - r52_ml_n 2401 in R2y repeats the mlconv run exactly. The claim (R106.md:98) is therefore already refuted before launch, and the file does not say so.
8. Gaps in the tags.
   - R5 between 0.5% and 2% of R1 gives NOT CONVERGED with no tag.
   - In CYCLE, "spread not shrinking" has no reference to compare against.
   - R5 "started from the R2 solution" is undefined for marched rows, which start from an inflow and have no iterate state.
   - R2 can mean R2y, R2x or R2xy, and the file does not say which.
9. Which loops R1 covers. "Every cap ×10" (R106.md:68) is followed by a list that leaves out the fixed-count loops:
   - sigma.similarity `inner` and its bisection 80;
   - the klbl start-up 50×30;
   - the cpflow freeze.
   Reading A changes only the listed loops; reading B changes the algorithm. "Every loop met its tolerance" is undefined for loops that have no tolerance.
10. The economy rule (R106.md:71-72) opens no loophole that I could find. A loop that stopped on its own tolerance below its cap gives the same result at a higher cap. This holds only if every nested loop is instrumented, and the file does not say that an uninstrumented loop must be re-run.
11. The test of |d(R1,R0)| ≤ 0.1% is below the printed precision of the logs: S is printed to 4 decimals (about 0.15% at S = 0.06) and errors to 0.1 point. The number of digits the harness must log is not set.
12. Rn and Rw have no frozen reading. A3 and A9 therefore have no effect on the verdict. Wall-row yp_first is varied only for the k-ω and S-A parallel rows ("wall rows" is not defined). BL ymax and mixing-layer L are never varied.
13. Ledger: no row in assumptions.md names the assumption under test. The R105 gate required one (R105_gate.md:69).
14. The design control "must stay identical in R0" (R106_design.md:75) became "must both appear in R0" (R106.md:105), which is weaker. The change is not stated.
15. No rescoring and no change of default. Everything sits behind options, and the bar outcome is "reported, not applied" (R106.md:116-118). This item is consistent.

WHAT THE RESULT MAY CLAIM (once fixed): for each cell, the shifts under ×10 caps, y refinement and step refinement on the frozen configurations.
WHAT IT MAY NOT CLAIM:
- blindness for any cell under finding 7;
- independence from yp_first, ymax, L or the cpflow freeze;
- any rescored row or bar change;
- bit-identity of defaults, unless it is shown at a tolerance tighter than verify_logs.

NOT CHECKED: whether the 26/9 edge counts and the "22 of 33" figure are right; run times; the test suite; how the solvers handle loops internally beyond their signatures.

Files: /home/user/transition-research/reports/turbmom_results/R106.md, /home/user/transition-research/tools/verify_logs.py, /home/user/transition-research/validation/turbmom_scorecard_mlconv.log, /home/user/transition-research/validation/turbmom_r61_free_converged.log, /home/user/transition-research/validation/turbmom_scorecard_k.log

## Report 2 (commit d0e490b, 2026-12-12)

JUDGE REPORT  mode=GATE  item=R106 (revision 2)  commit=d0e490b
VERDICT: NOT FROZEN
Most of report 1 is fixed. Revision 2 still leaves forks that change a cell's tag or classification: the NODE, WALL-y1 and CYCLE tags are not tied to the CONVERGED test; the KNOB step-count test is undefined because marched steps are solution-adaptive; and the `*` rule in CLASSIFICATION CHANGES has two readings.

What I did: read R106.md, R106_gate.md, R106_design.md, assumptions.md row 60, scorecard.py (lines 205-216, 318-448, 536-626, 899-960), turbmom_scorecard_k.py (lines 33-56), sigma.similarity (lines 1260-1305), and the grid functions in bl, rans1d, komega and sa. I inspected the four JSONs with python, ran git log on the JSONs and on src/turbmom, and grepped validation/ for r106 files (none exist). I ran no scripts.

REPORT-1 FINDINGS
- 1 (tolerance): fixed. Comparisons now use repr values at relative 1e-9 (R106.md:76-77, 117).
- 2 (knob not reaching the solver): partly fixed. KNOB covers R2y/R2x/R2xy only (R106.md:114); R1 caps are not covered. See new findings 2 and 3.
- 3 (plane/round jet label): fixed (R106.md:136-137).
- 4 (R2xy trigger): fixed (R106.md:107-108).
- 5 (`*` for marched rows): fixed for marched rows (R106.md:126-127). New fork in new finding 4.
- 6 (k-ω mixing-layer control): fixed (R106.md:141-142). Note: mlconv compares n 801 with 2401, while R2y runs n 1601.
- 7 (seen list): partly fixed. See new finding 5.
- 8 (tag gaps): fixed.
- 9 (fixed-count loops): fixed, but the list is incomplete (new finding 7).
- 10 (economy rule): fixed. The caps enter only as range() bounds (grep of sigma, unify, komega, sa, rans1d), so the economy rule is sound.
- 11 (precision): fixed.
- 12 (Rn, Rw): partly fixed. The tags now exist but create new finding 1. Caps for Rn and Rw are unstated.
- 13 (ledger): fixed (assumptions.md:84).
- 14 ("identical"): fixed and declared (R106.md:139-140). The JSON values differ between the two solvers at about 1e-11, so per-solver reproduction is the only coherent reading.
- 15: still consistent.

NEW FINDINGS
1. CONVERGED and the tags disagree. CONVERGED "needs all of" a list (R106.md:117-119) that does not include NODE, WALL-y1 or CYCLE. Those three appear only as NOT CONVERGED tags (R106.md:120-124); the design's tag list (R106_design.md:66) had neither NODE nor WALL-y1. Take a cell that meets every listed condition but has Rw shifting 3%, or a `*` that persists with a steady spread.
   - Reading A: the cell is CONVERGED.
   - Reading B: the cell is NOT CONVERGED with tag WALL-y1 or CYCLE.
   This decides the k-ω similarity cells. Their S is stationary while the stop test sits at a noise floor (R106.md:38-39). With R0 and R1 spreads both near zero, "at least half" holds, so the CYCLE condition is met.
2. KNOB has no defined target for step counts. Marched steps are solution-adaptive: dx = dx_frac·W (sigma.py:852), dx_frac·max(θ,50)·10 (bl.py:191, klbl.py:171), with a solution-dependent stop. "The logged step count must double" (R106.md:99-100) and "not the configured refined value" (R106.md:114) give no tolerance.
   - Reading A (exactly 2N): every marched cell is NOT TESTED.
   - Reading B (approximately 2N): the cut-off is unstated.
   - Reading C: check the reported dx_frac instead.
3. "Its ×10 cap" when the R1 cap does not reach the solver. Take a loop at its cap in R0 whose R1 cap was not applied. The solver reports the old cap and the value is bit-identical.
   - Reading A: the loop is at its cap, but not at a ×10 cap, so the cell fails CONVERGED with no tag.
   - Reading B: "its R1 cap" is read loosely, d = 0, and the cell is CONVERGED.
   It is also unstated whether the tolerance and cap test (R106.md:118-119) applies to the loops in the R2y, R2x and R2xy runs or only to R1.
4. "`*` ... evaluated on the R1 and R2y runs" (R106.md:126-127) can mean either run or both runs. The two readings give different bar marks for Vf, and so different CLASSIFICATION CHANGES.
5. The seen rule names a source that does not exist. It takes `*` cells from "the stop-test notes" in the two JSONs (R106.md:41-44), but the JSONs contain only values, coarse values and not_grid_ok. `grep -c "stop test"` returns 0 for both JSONs; the notes are only in the .log files (for example scorecard_k.log:83-93). A harness that reads the JSONs as written marks every `*` cell blind.
6. A machine difference makes a cell NOT CONVERGED. Any R0 that differs from the JSON by more than 1e-9 gets the MACHINE tag, which by the definitions means NOT CONVERGED. The same test is the only bit-identity check for the two 3 h scripts (R106.md:143-145). The file does not say how to tell a machine difference from a changed default, or whether the run stops when that check fails.
7. Grid and loop details:
   - kl_n 3200 (R106.md:96) breaks the stated rule n' = 2n−1 (that rule gives 3199).
   - Rw uses n' = 2n with yp_first 0.025, so WALL-y1 mixes the near-wall spacing effect with ordinary y refinement.
   - The list of fixed-count loops leaves out the k-ω similarity inner `range(20)` (sigma.py:1281).
   - R5 does not say which fields are interpolated or how, and no warm-start option is listed under the frozen implementation.

WHAT THE RESULT MAY CLAIM (once fixed): for each cell, the shifts under ×10 caps and the separate y and step refinements on the frozen configurations, with seen and blind cells reported separately.
WHAT IT MAY NOT CLAIM: the overall claim, which is already refuted (R106.md:49-51); rescoring; independence from y_max, L, the cpflow freeze, the inner loops or yp_first outside the k-ω and S-A parallel rows; a single branch for marched rows; the Result 52 grouped column.

NOT CHECKED: the 26/9 edge counts; run times; whether the remeshed mixing layer keeps n; whether every listed cap matches the solver defaults beyond the spot checks of rans1d, komega, sa, unify and bl; the test suite.

Files: /home/user/transition-research/reports/turbmom_results/R106.md, /home/user/transition-research/src/turbmom/sigma.py, /home/user/transition-research/validation/turbmom_scorecard_k.json, /home/user/transition-research/validation/turbmom_scorecard_k.log

## Report 3 (commit e9373e8, 2026-12-12)

JUDGE REPORT  mode=GATE  item=R106 (revision 3)  commit=e9373e8
VERDICT: NOT FROZEN
Revision 3 fixes every finding in report 2. Some choices are still left to the implementer, and they change a cell's label or tag. The worst is the KNOB grid-size test on the rans1d-family wall grids, which as written marks every k-ω and S-A wall cell NOT TESTED. Rw also has no defined meaning for the k-ω Couette-Poiseuille rows.

What I did: read R106.md (whole file), R106_gate.md, and the d0e490b→e9373e8 diff. Read scorecard.py lines 209-220, 300-450, 500-630 and 899-961, plus turbmom_scorecard_k.py lines 32-56. Checked the grid functions (rans1d.grid, bl.make_grid, klwidth.grid, sigma.similarity) and the solver default caps. Inspected both scorecard JSONs and the scorecard_k.log table. Ran git log on the JSONs against src/turbmom. Ran no scripts.

REPORT-2 FINDINGS
- 1 (tags vs CONVERGED): fixed. R106.md:127-139 makes every tag a cause, and STALL is defined.
- 2 (KNOB on adaptive steps): fixed. R106.md:105-107 checks the reported step parameter.
- 3 (×10 cap reaching the solver): fixed. R106.md:124-128 applies KNOB and the cap test to every run that uses the R1 caps.
- 4 (`*` R1/R2y): fixed. R106.md:146-147 says "R1 or R2y".
- 5 (seen rule source): fixed. R106.md:42-47 now reads the .log marks.
- 6 (MACHINE): fixed. R106.md:140-144 compares against a re-run at the base commit. A limit remains (finding 7).
- 7 (grids and loops): partly fixed. kl_n 3199, Rw on the R2y size, range(20) and warm start are all fixed. New problems are in findings 1 and 5.

NEW FINDINGS (most serious first)
1. Fork in the KNOB grid size for wall rows. rans1d.grid (rans1d.py:26-29) returns [0]+geomspace(yp_first, Re, n), so the y array has n+1 points. R106.md:79-81 sets "grid size = length of its y array", and Rw (R106.md:110) is configured as "2n − 1 points".
   - Reading A: the configured value is 2n−1 points. The reported length is 2n, so every k-ω, S-A and Principle wall cell in R2y and Rw is KNOB, NOT TESTED.
   - Reading B: the configured value is the geomspace count. No KNOB is raised.
2. Rw is undefined for k-ω Couette-Poiseuille. R106.md:109 lists Couette-Poiseuille, but the k-ω KKH rows use the 1−cos(πs) grid with parallel_komega (scorecard.py:341-346), and that grid has no yp_first. S-A has no KKH row (scorecard.py:583). The three k-ω fixed-wall KKH cells could be skipped, could get a modified cos grid, or could be NOT TESTED, and each choice gives a different label. Report 2 missed this; it was already in revision 2.
3. KNOB does not cover the Rw and Rn knobs. The reported quantities are grid size, step, count, caps and tolerances (R106.md:79). Neither yp_first nor the δ99 option is among them, and the bit-identity test covers only R2y and R2x (R106.md:125). If yp_first never reaches the solver, Rw equals R2y bit for bit and WALL-y1 is silently absent. This is the same failure mode as report-1 finding 2.
4. Rn's method is left open. "`bl._delta99_interp`, or an equivalent parabolic or linear interpolation" (R106.md:73-74) is a choice, and the choice can move NODE across 2%. bl._delta99_interp exists (bl.py:66).
5. The CYCLE spread is undefined for derived values.
   - Ratio rows inherit the components' notes (scorecard.py:944-946) and have no iterates of their own.
   - The K-series mixing-layer S is the Richardson value 2b−a from two solves (scorecard.py:624-627).
   - "Last 10 iterates of the scored quantity" (R106.md:133) therefore has more than one reading for these rows: ratio of paired iterates, propagated component spreads, or inherited component tags.
6. "Nested" is false for some grids. bl.make_grid(n) is [0]+geomspace(n−1) (bl.py:30-31), so primary n=320 nests at 638, not at the listed 639. This affects bl and klbl. klwidth.grid re-selects the tanh stretching b with n (klwidth.py:54-68), so kl_n 3199 is not nested either. The listed numbers decide what is run, so this is a limit, not a fork. The result may not call these R2y runs nested refinements.
7. Tags mix cap effects with grid effects. R2y, R2x, Rn and Rw use the R1 caps (R106.md:112), but GRID-y, GRID-x, GRID-xy and NODE are measured against R0 (R106.md:131,138). A cap shift between 0.1% and 2% adds to each of them, so the tags cannot be attributed to grid or node alone.
8. MACHINE can label code drift as machine. Both JSONs predate sigma.py commit 26c458d ("no number changes"; git log 21557e4..e9373e8 -- src/turbmom). The procedure would label any drift since then as "machine". Bit-identity of defaults is therefore shown against the base commit, not against the committed JSON.
9. Unchanged and consistent: no rescoring and no default change; zpghi and r_m rows fall outside the bar's row prefixes. The R1 caps match the solver defaults and call sites I checked: rans1d 200, komega 4e4, sa call 4e5, sigma.parallel 2e5, parallel_komega call 4e4, march 50, bl 40, klbl 80, klwidth 3000, cpflow 6000, symmetric call 900, mixing_layer 4e5, mixing_layer_kl 2e5, KL_SIM 3000. The R2y counts are 2n−1 for sim, kkh, mix, kl_sim, kl_mix and the wake grid.

WHAT THE RESULT MAY CLAIM (once 1-5 are fixed): the per-cell shifts under ×10 caps, the listed y and step refinements, the δ99 interpolation and yp_first 0.025, with seen and blind cells reported separately.

WHAT IT MAY NOT CLAIM: the overall claim (already refuted, R106.md:51); nested refinement for the bl, klbl and kl wall grids; that GRID or NODE tags are caused by the grid or node alone; bit-identity against the committed JSON (only against the base commit); independence from y_max, L, the freeze, the fixed-count inner loops, or yp_first outside the listed rows; a single branch for marched rows; any rescoring.

NOT CHECKED: the 26/9 edge counts; run times; the test suite; whether _sa_bl_inflow and _apg_inflow use bl.make_grid; whether unify.mixing_layer's grid is nested at 2401; whether sigma.march with remesh keeps n.

Files: /home/user/transition-research/reports/turbmom_results/R106.md, /home/user/transition-research/src/turbmom/rans1d.py, /home/user/transition-research/src/turbmom/bl.py, /home/user/transition-research/src/turbmom/klwidth.py, /home/user/transition-research/src/turbmom/scorecard.py

## Report 4 (commit d8fbc47, 2026-12-12)

JUDGE REPORT  mode=GATE  item=R106 (revision 4)  commit=d8fbc47
VERDICT: NOT FROZEN

Every report-3 finding is fixed or turned into a declared limit. One fork remains that changes labels, and it is not new. Taken literally, the KNOB bit-identity rule marks every non-marched cell NOT TESTED through R2x, and revision 4's R5 trigger makes that literal reading more likely. A second fork, the parallel-row grid size, can move GRID-y labels.

What I did:
- Read R106.md in full, R106_gate.md, and the e9373e8→d8fbc47 diff.
- Read scorecard.py lines 236-450, 520-630 and 895-990; rans1d.grid; bl.make_grid, delta99 and _delta99_interp; komega/sa.solve; the sigma.march remesh (keeps n); turbmom_scorecard_k.py lines 28-56; progress_benchmark.json.
- Checked with numpy that rans1d.grid gives y[1] == yp_first exactly and len == n+1, and that bl.make_grid gives len == n with y[1] == 0.3.
- Ran git log on R106 and sigma.py; there are no r106 outputs under validation/. I ran no scripts.

REPORT-3 FINDINGS
- 1 (KNOB grid size): fixed. The configured value is now the n passed to the grid function (R106.md:79-80, 132-133).
- 2 (Rw for k-ω CP): fixed (R106.md:112-114). There is a leftover inconsistency, see L1.
- 3 (KNOB for Rw/Rn): fixed. The solver reports y[1] and the edge function, and the rule checks Rw against R2y and Rn against B for bit-identity (R106.md:80-81, 133-134).
- 4 (Rn method): fixed (R106.md:73, 110). bl.py:94 is the only delta99 call.
- 5 (CYCLE for derived rows): fixed for ratio and K-series Richardson rows (R106.md:144-146). Edge cases are in L4.
- 6 (nesting): declared as a limit (R106.md:104, 194).
- 7 (cap and grid mixing): fixed through B (R106.md:128-130, 139, 148).
- 8 (drift): fixed as MACHINE OR DRIFT (R106.md:150-155).

FINDINGS (forks that change a label)
1. R2x bit-identity for rows with no step knob. The rule is "R2y or R2x is bit-identical to B → KNOB, NOT TESTED" (R106.md:133-134). R2x lists only marched knobs (zpg_dx, apg_dx, wm_dx, mix_dx; R106.md:107). The R5 trigger applies |d(R2x, B)| to non-marched rows (R106.md:118), and "One harness pass per configuration covers every in-scope model" (R106.md:92).
   - Reading A: R2x is run on every row. Every parallel, KKH, similarity, unify and mixing_layer_kl cell comes out bit-identical to B and is labelled KNOB.
   - Reading B: R2x applies only to rows that have a step knob. Those cells are then classified normally.
   Revision 3 already had this wording ("R2y, R2x ... bit-identical to R0"); report 3 missed it.
2. The parallel-row R2y size is not written out. The rule is "rans1d/komega/sa geomspace(yp1, Re_τ, 2n − 1)" (R106.md:104). The primary n is not the same on every path: Principle and the r52 path use the rans1d.grid default of 600 (scorecard.py:330-333), k-ω uses 400 (komega.py:31) and S-A uses 400 (scorecard.py:562). The harness has one shared key, par_n, and the committed COARSE config applies a single par_n=200 to all of them (turbmom_scorecard_k.py:34).
   - Reading A: a different size per solver, 1199 and 799.
   - Reading B: one par_n for all paths, which gives a refinement ratio of 1.33 or 3 on some paths.
   The KNOB check passes under both readings, so nothing catches the difference, and GRID-y can change near 2%.

LIMITS (cannot change a label as written, or restrict only what may be claimed)
- L1. "Not claimed" still lists Couette-Poiseuille among the rows where yp_first was varied (R106.md:195-196), although Rw excludes it. The result may not claim yp_first independence for the k-ω CP rows.
- L2. Line 178 says bit-identity of the two 3 h scripts is "shown by R0 reproducing their committed JSON values at relative 1e-9". Under MACHINE OR DRIFT it is shown only against the base commit (R106.md:166). CLASSIFICATION CHANGES compares Vf with the committed cell (R106.md:156), so drift since the JSON commit would be counted as a classification change.
- L3. R106.md:79-80 says the y-array length is "not n" for bl.make_grid. That is false: len == n. KNOB compares n, so no label depends on it.
- L4. R5 and BRANCH for derived rows are not defined:
  - a ratio row can trigger R5 when neither component row does;
  - for the K-series Richardson pair (4801 and 9601 against 2401 and 4801), the R5 warm-start pairing is not stated.
  These are edge cases.
- L5. The "first-cell height" check has no configured value for the linspace, cos and tanh grids or the similarity grids. On those grids y[1] follows from n, which is already checked.
- L6. Carried over from earlier gates: the overall claim is already refuted; no nested refinement may be claimed for the bl, klbl and kl grids; GRID and NODE tags are attributed only through the same-caps comparison; there is no single-branch claim for marched rows; no rescoring; seen cells are not blind.

Freeze order: no r106 logs or JSONs exist, and the seen rule reads only files committed before the reservation.

WHAT THE RESULT MAY CLAIM (once 1-2 are fixed): the per-cell labels under ×10 caps, the listed y and step refinements, the interpolated δ99, and yp_first 0.025 on the rans1d-grid rows, with seen and blind cells reported separately.
WHAT IT MAY NOT CLAIM: everything listed under L1, L2 and L6.

NOT CHECKED: run times; the test suite; the 26/9 edge counts; whether 26c458d really changes no scored number; whether every instrumented loop list is complete beyond the spot checks in reports 2-3.

Files: /home/user/transition-research/reports/turbmom_results/R106.md, /home/user/transition-research/src/turbmom/scorecard.py, /home/user/transition-research/validation/turbmom_scorecard_k.py, /home/user/transition-research/src/turbmom/bl.py, /home/user/transition-research/src/turbmom/rans1d.py

## Report 5 (commit c506348, 2026-12-12)

JUDGE REPORT  mode=GATE  item=R106 (revision 5)  commit=c506348f6ed775e35f14d943fdd3a2a7f3cfc3bb
VERDICT: FROZEN WITH LIMITS
Both report-4 forks are closed, L1-L5 are applied, and the new text adds no fork that changes a label, tag or classification. The remaining ambiguities are limits.

WHAT I DID
- Read R106.md in full, report 4 in R106_gate.md, and the diff d8fbc47..c506348 (only R106.md, the gate file and papers.md changed).
- Read scorecard.py lines 82-160, 240-450 and 486-628, rans1d.grid, the komega.solve and sa.solve grid defaults, bl.make_grid, turbmom_scorecard_k.py lines 28-56, the row_prefixes in progress_benchmark.json, and numerics_inventory.md lines 51-73.
- Ran git ls-tree for r106 outputs. There are none, so freeze order is unchanged.
- I ran no scripts, because the harness does not exist yet.

REPORT-4 FINDINGS
1. R2x on rows with no step knob: FIXED. R106.md:109-111 says "marched rows only ... no other row ... gets an R2x run or enters any R2x test ... d(R2x, B) ... taken as 0". I checked every use: the R5 trigger (line 122), R2xy (126), Vf (134), GRID-x and GRID-xy (143) and KNOB (135-138). Each now has one reading. For non-marched rows Vf = R2y, so GRID-xy cannot fire on them.
2. Size of the parallel R2y grid: FIXED. R106.md:105-106 gives a size per solver (600→1199, 400→799, 400→799) and says the sizes are not passed through a shared par_n. The primaries match the code: rans1d.grid n=600 (rans1d.py:26) is used for Principle (scorecard.py:333) and for the R61 r52 path through rans1d.solve (rans1d.py:33, scorecard.py:173 path r52). k-ω uses n=400 (komega.py:31) and S-A uses cfg.get("par_n", 400) (scorecard.py:562). PRIMARY and FULL set no par_n. With geomspace, 2n−1 is nested.

LIMITS FROM REPORT 4
- L1 FIXED (R106.md:205-207).
- L2 FIXED as a limit (R106.md:186-188). CLASSIFICATION CHANGES still compares against the committed cell, but drift cells also report the comparison against the base-commit R0.
- L3 FIXED (line 81; matches bl.py:30-31 and rans1d.py:28).
- L4 FIXED (lines 150-153). See limit 3 below.
- L5 FIXED (lines 155-156).

LIMITS (none can change a label as written)
1. In scorecard vocabulary, "sigma-path mixing layers" (line 109) could mean path=="sigma", which is Principle only. The k-ω and S-A mixing layers also march through SG.march with mix_dx (scorecard.py:421, 582). The same sentence says "no other row has a step knob", and the inventory (numerics_inventory.md:51) lists Principle, k-ω and S-A under sigma.march. Together these force the reading that all three columns get R2x. The result should name all three.
2. Rw says "R2y grid size (2n − 1 points)" (line 119), but R2y passes n' = 2n − 1, which gives 2n points (line 81). Read literally, Rw has one point fewer than R2y. Rw should use the R2y n'. Rw with yp_first 0.025 also re-stretches the whole geomspace, not only the first cell, so WALL-y1 may not be attributed to the first cell alone.
3. For the K-series Richardson pair, line 150 says R5 is "per component solve". It does not say whether only the solve that triggered R5 is warm-started or both are (line 152, "each of the two"), nor whether BRANCH reads each solve's S or the Richardson S. This is an edge case and does not decide the overall result.
4. Carried over: the overall claim is already refuted (line 52); no nested refinement for the bl, klbl and kl grids; GRID and NODE tags are attributed only through the same-caps comparison; no single-branch claim for marched rows; no rescoring; seen cells are reported apart from blind ones.

WHAT THE RESULT MAY CLAIM: per-cell CONVERGED, NOT CONVERGED and KNOB labels and their tags under ×10 caps, the listed y and step refinements, interpolated δ99 on the R61 ZPG and APG rows, and yp_first 0.025 on the k-ω and S-A rows that use rans1d.grid, with seen and blind cells kept apart.
WHAT IT MAY NOT CLAIM: everything under limits 2-4 and the "Not claimed" list (R106.md:202-208). A CLASSIFICATION CHANGE on a cell with the MACHINE OR DRIFT note may not be put down to non-convergence unless the base-commit comparison shows the move.

NOT CHECKED: the test suite; run times; the 26/9 band-edge counts; whether 26c458d changes no scored number; whether the instrumented-loop list is complete; whether the high-Re ZPG and r_m rows are excluded from the bar beyond the row_prefixes match (I checked only that match).

Files: /home/user/transition-research/reports/turbmom_results/R106.md, /home/user/transition-research/reports/turbmom_ops/judge/R106_gate.md, /home/user/transition-research/src/turbmom/scorecard.py, /home/user/transition-research/src/turbmom/rans1d.py, /home/user/transition-research/src/turbmom/komega.py, /home/user/transition-research/src/turbmom/sa.py, /home/user/transition-research/src/turbmom/bl.py, /home/user/transition-research/validation/turbmom_scorecard_k.py, /home/user/transition-research/reports/turbmom_ops/numerics_inventory.md
