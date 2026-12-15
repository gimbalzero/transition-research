# Judge GATE on Result 116 (reservation at 90a1505), stored verbatim

JUDGE REPORT  mode=GATE  item=R116  commit=90a1505
VERDICT: PASS WITH CONDITIONS (C1-C6; C1-C3 must be fixed in the file before launch)
The cell selection is frozen, complete within its stated scope, reproducible and uses the same rule for every column, but the reproduction check, shared-job L0 and the e2 = 0 rule each split into forks that change marks.

FINDINGS (most serious first)
1. The reproduction check cannot be satisfied as written. R116.md:99 says "each L0 must reproduce the current value V of its cell (the JSON value) to 1e-9 relative, or to the R113/R115 B' it came from". §A defines V as Vf, and the candidate script reads `v=c['Vf']`. For all 101 R109-source candidates, Vf != B (I checked the verdict JSON; e.g. par:channel186 B 1.66017, Vf 1.66199). Reading A (L0 against V) makes about 101 cells NOT TESTED, so they fail in both bracket ends. Reading B (L0 against R106 B) tests them. → C1.
2. One shared job has different L0 values. R116.md:49 says "rows that share one solve are solved once", but L0 is set per cell (:51). The S-A ZPG march is one job covering zpg:1007-4061 (r113 jobs JSON). Its R113 F1 cells (3626, 3969, 4061) have B' 0.0025, and its R109 cells (1421, 2001, 3274) sit at the R106 base step. Reading A solves one sequence per distinct L0. Reading B solves one sequence per job, which breaks reproduction for one subset. The same can happen for APG marches with mixed B'. → C2.
3. The e2 = 0 case has two rules. :69 says "e2 = 0 with e1 != 0 counted as monotone with c_k = 0". That line sits under "Otherwise", where U_k = 3·max(|e1|, |e2|), while the monotone branch gives U_k = 1.25|c_k| = 0. Separately, :78 makes "an L2 value bit-identical to L1 where L1 differs from L0" NOT TESTED (KNOB). Three readings give U = 0, U = 3|e1| or NOT TESTED. → C3.
4. NOT TESTED counts as a fail in both bracket ends (:88-90, G5), and the job order under the 14 h session cap is not frozen (§F). Cells lost to budget, KNOB or a reproduction mismatch therefore lower a column's P^hi. That can make verdict 2 ("order decided") look decided because of untested cells. The order also depends on scheduling, which is not blind to which column benefits. → C4.
5. Some terms are not defined in R116 itself. "Score" is not defined: count or the weighted family total (`new_total` in the R115 JSON). The eligible set is not listed (by inference from R109/R115: Principle, Result 61, K1, K2 c1.0, K2B c1.0). The sentence for where each reference column's bracket lies has no frozen text. Judge R115 finding 1 concerned the Principle against k-ω, a reference column, so verdict 2 as written would not answer it. → C5.
6. The L2 settings are incomplete. :53-55 omit knobs that R106:117-119 uses for R2y: Result 61 similarity nxi/max_step, mix_n, kl_sim_n, kl_mix and the marched wake grid. The Result 61 free candidates (S:round_jet, ratio:round_plane) need these. Both carry CYCLE and fail whatever is decided, so no mark changes, but the rescore has no L2 setting for them. → C6.
7. Minor, not affecting marks. R116's r21/r32 labels are the reverse of Celik's (Celik's 1 is the finest grid). Every listed sequence has ratio exactly 2 (320/639/1277, 600/1199/2397, 400/799/1597, 1201/2401/4801, 1600/3199/6397, 1001/2001/4001, and step halving), so the unequal-ratio branch is never used. bl.make_grid and kl_n are not nested (R106:116-117), which weakens the Celik asymptotic assumption. That limit is not declared.

VERIFIED
- `verify_logs.py --jobs 2 validation/turbmom_r116_candidates.py`: OK at 90a1505.
- 133 candidates, 82 pass and 51 fail, with the 13 tagged cells and the per-column counts exactly as in §A. No R106 or R115 cell has Vf None, so none is silently dropped.
- The 2% rule and the distance d are applied identically to all 7 columns.
- The reservation, script and log are in one commit. No R116 rescore script or log exists. The declared seen items match.

CONDITIONS
C1 State that L0 must reproduce B / B' (not Vf), with the JSON field named per source.
C2 State whether L0 is set per cell or per job when a job's cells have different bases.
C3 Give one rule for e2 = 0, and say whether the KNOB bit-identity rule overrides it.
C4 Either bracket NOT TESTED cells like UNDECIDED, or freeze the job order and add to verdict 2 that the order holds only if the NOT TESTED cells, counted as passes, do not reverse it.
C5 Name the score (weighted total as in R115 `new_total`), list the eligible columns, and freeze a sentence that places the reference columns' brackets against the leader.
C6 Give the L2 settings for every knob of every candidate, or declare those cells NOT TESTED in advance.

WHAT THE RESULT MAY CLAIM: decided marks and per-column brackets under the frozen uncertainty rule; the order of eligible columns only under verdict 2 as amended by C4.
WHAT IT MAY NOT CLAIM: anything about NODE, CAP-threshold or d_F8 margins (judge R115 finding 3), which are not discretisation margins; cells whose current V is more than 2% from an edge; measurement-spread statements; any law evidence.
NOT CHECKED: the cost estimates; whether the solvers report grid size and step as §C KNOB assumes; the R113 and R115 B' step per APG cell.
