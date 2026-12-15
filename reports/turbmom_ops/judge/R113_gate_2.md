# Judge report, GATE (second), Result 113 (reservation revision 2, 2bf0e8e), 2026-12-15, stored verbatim

JUDGE REPORT  mode=GATE (second gate)  item=R113  commit=2bf0e8e (branch claude/baseline-verification)
VERDICT: PASS WITH CONDITIONS. Conditions C1-C8 below must be committed verbatim into R113.md before any re-scored cell is computed. If any condition is not adopted as written, or is reworded, the verdict is FAIL and the file needs a third GATE.
Reason: revision 2 answers most of the 15 findings. It still leaves two forks that decide scored cells: whether the R106 tags of a solve that a fix replaces lapse, and the omission of R106's R2xy. There are also smaller gaps in F3, FLOOR and the caps, which can be closed in the text.

What I ran: git fetch; git diff/log origin/main..2bf0e8e; git show of R113.md, R106.md, R109.md, baseline_verification.md, scorecard.py, sigma.py, unify.py, bl.py and the 6909e16 sa_march script; I parsed validation/turbmom_r106_verdict.json (scratch copy) and listed every tag, note, Vf_src and d. No verify_logs replay was possible, because no r113 script exists.

(c) FREEZE ORDER: CLEAN
- `git diff --stat origin/main 2bf0e8e` shows only reports/turbmom_results/R113.md.
- ec772ce..2bf0e8e otherwise brings only main's README and fp67 smoke log, through merge 10dde43.
- `git log --all -- validation/turbmom_r113* src/turbmom/*`: the latest change is on main (8449b58/b95aed0). No r113 file exists in any ref. sigma.mixing_layer_sim does not exist.
- The working tree is on main with an unrelated fp67 smoke run.
- No re-scored number can predate this freeze.

(a) THE 15 FINDINGS OF GATE 1
1. Partly answered. R2.4 (R113.md:246-255) repeats R2y'/R2x' and keeps the tags it does not re-test. Two problems remain:
   - The keep-tags clause creates a new fork (N1).
   - Vf' (line 256) drops R106's R2xy/GRID-xy (N2).
2. Answered: R2.0 line 150, R2.3 lines 232-238, T5 at line 175. The JSON confirms the STALL notes on k-ω plane jet, round jet, plane wake and both ratios, and on R61 plane_wake and wake_jet.
3. Answered: lines 216-217.
4. Answered: lines 213-214 (n 4801, no extrapolation).
5. Partly answered: numerics are frozen at lines 202-207 and no retry is allowed (line 212). See N3 and N4.
6. Answered: lines 239-240.
7. Answered by making F5 a reading on R106's Vf (lines 236-238). See N7.
8. Answered for every path (lines 226-229) except F3's own FREE run (N5).
9. Answered: line 225, and the recipe is pinned by commit (lines 196-197; I verified that the function run, n 800, umin_rel 1e-2 and the stop at 640 are in that script).
10. Answered: the R2.2 table, with one trigger per defect.
11. Answered: lines 220-224 (mix_dx 0.01/0.005, mix_n 1601, last doubling; matches scorecard.py:464-467).
12. Answered. Verified against the JSON:
   - Principle mix0.6/0.9 CONVERGED;
   - R61 mix cells GRID-y;
   - K1/K2/K2B have 0 APG cells;
   - S-A has 18 committed boundary-layer passes and 16 under S, 12 of them APG.
13. Partly answered. FLOOR (line 188) omits the F2 marches, which run at umin_rel 1e-2 into still air (6909e16:29), the V8 mechanism (N6). The walljet ufloor is excluded with the wall-jet scope.
14. Answered: lines 154-158.
15. Answered: lines 266-269 and 291-293.

(b) NEW FINDINGS (most serious first)
N1. Fork on tags of a replaced solve (lines 253-255 against 274-275). Under F2, S-A round jet, plane wake and both ratios carry CYCLE and BRANCH. Under F3, S-A and k-ω mix0 carry GRID-x, and F3 has no R2x'. No R2.4 repeat re-tests these tags.
   - Reading A (literal "kept"): those cells can never pass.
   - Reading B (the tag belonged to the replaced solve): they are judged only on the new tests. R2.6 assumes this reading ("wake/jet ... pass if both members are untagged"; r = 0 "about 0.067").
   - The fork decides at least S-A wake/jet and S-A mix0.
N2. Vf' omits R2xy (line 256 calls it "Result 106's definition"). R106 line 146 uses R2xy wherever |d(R2y)| + |d(R2x)| > 1%. The JSON gives Vf_src = R2xy for all six Principle T1 cells and for S-A zpg 3626/3969/4061. R2.6's claim that "Result 106's Vf puts m18n:1800 and 2100 inside the band" is an R2xy value. Implementers following line 256 and implementers following R106 will score these cells differently.
N3. The F3 governing equations are no longer in the operative text. Revision 1's A.F3 equations, with the similarity terms from ν̃ ∝ x and ω ∝ 1/x, were replaced, and line 202 only says "built on mixing_layer_kl's frame". mixing_layer_kl has exponent 0 and no such terms (sigma.py:1416-1470). One implementer may include those terms and another may omit them.
N4. The r = 0.3 development run is a near-proxy for the once-only check. The scorecard S = 0.5(1+r)/(1−r)Δ' is built to collapse across r (S-A 0.0672/0.0666 at r = 0.6/0.9 in the JSON). Debugging at r = 0.3 therefore shows the likely r = 0 outcome. Combined with N3, the check outcome can be steered during development. Nothing requires the r = 0.3 runs to be logged.
N5. F3 FREE (line 215): "freestream values ×0.01" for k-ω can mean K∞ and W∞ both scaled (ν_t∞ unchanged) or one of them. Elsewhere FREE scales ω or Winf only (lines 184-185).
N6. FLOOR omits the F2 marches (see 13).
N7. F5 as an option in scorecard._sim_out acts at the scorecard's own caps, while T5 and its STALL notes come from R1 caps (R106:157). Running the option is therefore not shown to reproduce the scored cells. F3's CAP clause says "last 100 iterates" (line 215), while R106 uses the last 10. In mixing_layer_kl those are 10 samples at stride 10 (sigma.py:1484), and the file should say so.
N8. The caps of B' are not stated. R106 measures shifts against B = R1 (R106:144-145). The 3 h budget rule (line 259) depends on the machine and is not reconciled with tools/run_resumable.sh.
N9. Wall-jet scope (lines 159-162): applied to all columns alike, and every cell in it is a fail today, so it cannot favour any column. But F4, the known k-ω freestream defect, is withheld from the k-ω wall jet. The re-scored k-ω free-shear count is therefore a lower bound.
Triggers T1/T2/T5 are enumerated from R106's committed record (8449b58), which predates this work, so they cannot be steered now. Their form was chosen with that record visible; this is declared at lines 18-26 and 295-297. S-A zpg 3032/3274 (d_R2x −1.8%/−2.0%) fall just outside T1; this follows the rule.

CONDITIONS (exact wording to add)
C1 (N1): "A Result 106 tag lapses only when the fix replaces the solve that produced it: F2 replaces the S-A similarity solve (CAP, GRID-y, CYCLE, BRANCH lapse); F3 replaces the marched recipe (GRID-x, GRID-y lapse). The replacing solve is labelled only by the R2.4 tests run on it. Every other tag is kept."
C2 (N2): "Vf' and the tags follow R106 lines 138-155 in full: R2xy' is run where |d(R2y',B')| + |d(R2x',B')| > 1% and is then Vf'; GRID-xy applies as in R106."
C3 (N3): restate revision 1's F3 equations, including the u·N_t and −u·W similarity terms, as the operative text.
C4 (N4): "Every r = 0.3 development run is logged and committed with the freeze commit. The F3 check is stated as not independent of that development."
C5 (N5): "F3 FREE scales K∞ and W∞ by 0.01 separately (two runs); each must agree within 2%."
C6 (N6): "FLOOR applies to the F2 marches."
C7 (N7, N8): "B' and all repeats use the R1 caps. The F5 option is not claimed to reproduce T5 unless shown in the log. The F3 STALL uses the 10 stored samples (100 iterations). A run is NOT TESTED after 3 h of cumulative wall time across resumes."
C8 (N9): "The re-scored free-shear counts exclude the wall-jet rows from the re-read, for every column, and are stated as such."

WHAT THE RESULT MAY CLAIM: the re-read scores of the seven audited columns under this one convention, excluding the wall-jet rows and the cells outside the JSON; which cells moved and why; the options.
WHAT IT MAY NOT CLAIM:
- published model scores;
- anything about a law;
- a distinguishable band-edge pass (k-ω wake_march, k-ω mix0);
- a blind F3 check;
- that the F5 option reproduces T5;
- any score for a cell left NOT CONVERGED or NOT TESTED.

NOT CHECKED:
- tools/verify_logs.py: nothing re-scored exists yet.
- The R106 verdict script's tag logic, beyond the JSON fields.
- Whether L = 1.5(1−r)/(1+r) is adequate at r = 0.
- The K-series freestream defaults beyond the klbl/mixing_layer_kl signatures.
- W08 Table A1 values (they reach the file through a coordinator FACT message; no lawful copy was read).
