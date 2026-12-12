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
