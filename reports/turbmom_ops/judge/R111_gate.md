# Judge reports: R111 (gate)

## Report 1 (GATE, commit f4dcc0d, 2026-12-13)

JUDGE REPORT  mode=GATE  item=R111  commit=f4dcc0d
VERDICT: FROZEN WITH LIMITS, on condition that text fixes C1-C6 below are committed before launch.
The labelling procedure (I0, I1, I2y, I2x, I2xy; CAP', GRID-y', GRID-x', GRID-xy', KNOB; B' = I1; Vf') is fully specified and uses only existing options, so any two implementers would assign the same labels. But the text left in after the rulings still cites the dropped Ic test. Stop rule 1, the ruling-3 flag, the EDGE' note and the Result 52 rows each read two ways, and the disclosure of what was seen is incomplete.

FINDINGS (most serious first)
1. Text the rulings made void is still in the file. R111.md:40-42 (pchip implementation), :35 (rival H-read2), :55 (Ic), :61 (CAP' cites "Ic"), :63 (READ'), :64-65 (KNOB: "or Ic is bit-identical"), :79 and :113 still depend on it. Ruling 1 (:121) voids "any text above that depends on READ'", so each reader decides which clauses fall. H-read2 is now untested, so H-read and H-read2 cannot be told apart.
2. The claim and the "may" list overstate what the run can show. :30 says cells are "converged by R106's frozen tests", but R106's NODE test (R106.md classification) is replaced by nothing. :101 "whether the NODE tag is removed by an interpolated read" is true by construction, because no read test is run. The run can show grid and cap convergence of the interpolated-read value only. It cannot decide whether the scored node-read values are converged (R109.md:114 follow-up (a) asks for exactly that).
3. Stop rule 1 (:73-74) reads two ways. (A) Bit-identity against the committed R106 R1/B JSON: a different machine stops the run spuriously. (B) Bit-identity against the base commit, as R106's Controls and stop rule 2 (:75) do: the run proceeds. Its second clause ("any Result 61 value outside its ZPG and APG rows") also needs runs that :50 does not list.
4. Ruling 3 (:123) says "moves by more than 2%" without saying against what. (A) d(Vf', Vf), the old stop rule 3: unknown. (B) d(I1, B): known to be 1.4-1.6% (verdict.json, I checked all 9 ZPG cells), so nothing is flagged.
5. Ruling 2 (:122) adds Result 52 as reported-only but gives no runs, no baseline and no outputs. Result 52 was out of R106's scope (R106.md Scope), so it has no R106 B, R1 or Vf to compare with. Results 60 and 63 also reach bl.py:97 (:97) and are not mentioned. Result 52 is not in C-all's column list (:45-46), but the file never says that its non-identity is not a stop.
6. EDGE' "as R106" (:67) reads two ways: R106's EDGE uses R0. Reading A takes R0 as I0 (interpolated); reading B takes the node-read R0.
7. The disclosure of what was seen is incomplete. validation/turbmom_unify_sigma.py:315-316 (commit 6d42496 and later, 2026-12-09) holds committed stress-length ZPG values with the interpolated edge on a 3x finer grid (about -0.7 to -0.9 points against the node read). This contradicts the premise at :92 and R109.md:73 that no one has run the interpolated read on a refined grid. It is for an earlier model, not Result 61, but it is the same read on the same march.
8. The base commit is "stated at launch" (:3). It must be named before launch. The labels are relative, so this is a limit, not a fork.
9. Wording: :26 "16 NODE-only cells" (all 16 APG NODE-only cells, dy -1.27 to -1.89%; verified) is a different set from the 16 cells at :6-7 (14 NODE-only plus 2 GRID-y NODE passes; verified). Readers will mix them up.
I verified every R111 code citation against the source; the line numbers match to within one line.

CONDITIONS
C1. Delete or strike :35, :40-42, :55, :63, :113 and the Ic references at :61 and :64-65. Restate stop rule 3 as ruling 3.
C2. Restate the claim (:30) and May (:101) as "converged under CAP'/GRID tests with the interpolated read". Add to May-not: "the read error of the interpolated read is bounded" and "the node-read scored values are converged".
C3. Fix what stop rule 1 compares against (base commit, or JSON with MACHINE) and say which Result 61 rows are run.
C4. Fix the quantity and threshold for the ruling-3 flag.
C5. For Result 52: list its runs, its comparison, and that it is outside C-all and stop rule 1. Or drop it to R112. State the scope for Results 60 and 63.
C6. Define the R0 in EDGE', add finding 7 to the seen list, name the base commit, and separate the two "16" sets.

WHAT THE RESULT MAY CLAIM: per cell, whether the Result 61 ZPG/APG value with the interpolated cap read is cap-, y- and step-converged by the 2% tests; the I4y trend as reported.
WHAT IT MAY NOT CLAIM: blindness for I1 (it is R106's Rn); a read-error bound; convergence of the scored node-read values; any rescore, bar or physics; nested refinement; independence from y_max, y1 or the inflow.
NOT CHECKED: I re-ran no scripts (none exist for R111 yet). I did not check the zpg band constant (only TOL_LES = 5 is at scorecard.py:50), sigma.py:149-153, or any scratch work outside git.
