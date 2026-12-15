# Judge AUDIT on Result 115 (at 2c0a897), stored verbatim

JUDGE REPORT  mode=AUDIT  item=R115  commit=2c0a897
VERDICT: UPHELD WITH LIMITS
The script does what was frozen, and the counts and scores recompute exactly. But the headline ranking "the Principle reads highest" holds only if the band-edge passes are counted, which §G says may not be claimed as distinguishable. Without them the order reverses, and the write-up understates this.

FINDINGS (most serious first)
1. The ranking depends on band-edge passes. R115.md:18 says "reads highest", and :336-337 says the lead "rests in part on cells inside the band-edge tolerance". I recomputed from the JSON and progress_benchmark.json (bl family n = 34):
   - The Principle beats k-ω (36.9%) only with at least 6 of its 11 new APG passes (bl 18 gives 37.0%). 8 of those 11 are band-edge cells.
   - Without its 10 band-edge passes it scores 33.3%. That is below k-ω (36.9%) and Result 61 (36.3%).
   - Three new passes (b1n:1800 B' −5.06, m13n:1800 −5.57, m13n:2100 −5.01) are outside the band at B' and enter it only through the R2y correction (+0.5-0.7%). m13n:1800 passes at −4.96.
   - Correction: the headline must say the order over k-ω and Result 61 is not distinguishable. "In part" should read "entirely". A strict reading of all columns would also need their own band-edge cells in other families removed; that was not computed.
2. S-A's drop from 12 to 3 follows the frozen rules but is a labelling result, not an accuracy result.
   - 8 of the 9 lost cells stay inside ±5% at F8 (−1.16 to −3.48). Of these, 6 fail on CAP with |d_cap| 0.11-0.17% against the 0.1% line; the surviving passes sit at 0.066-0.074%. The other 2 fail on GRID-y at 2.04% and 2.06%. Only b2n:1500 (−5.27) actually leaves the band.
   - At F8, S-A's bl.march ends 54-74% of its B' steps at the R1 Picard cap, and almost all at the default cap (JSON `capped`). The option-off S-A jobs have no capped steps.
   - The frozen sentence "rested on a floor step and are re-read at its intended step" (:318) must not be read as "the R113 S-A values were wrong". The control with step refinement keeps all 12 S-A passes (CAP is not tested in the control, GC2 C4).
3. Result 61's +7 sits on a thin margin. All 7 shed NODE with d_node −1.77% to −1.93% against a 2% threshold.
4. F8 acts the same on every column's inflow (the single `_apg_inflow` call in `_job` and `_job_ext`; option keyed in `_CFG_KEYS`). Its numerical effect is not the same. At equal dx_frac, sigma.march gets 16-25× finer steps, and bl.march leaves the floor step for a θ-based step about 13× coarser. This is declared (GC2 "matched resolution"), but it is why CAP appears only for S-A.
5. No measurement spread for the Bobke LES C_f is committed (data/apg_bl_dns/README_source.txt). The margins can be compared only with the ±5% band, not with the measurement spread.

VERIFIED (what I ran or read)
- Frozen text: `git diff 8f9d918 2c0a897` changes only the title, status and index lines, and appends the Result section. The rescore script has one commit, c96d6ca (17:33:14), before the first partial log (3792bb5, 17:34) and never changed. src is unchanged after 5fc36a3. The defaults script change (1628628) only fixes the job count (30 → 25), as declared.
- Rules, checked in turbmom_r115_rescore.py:
  - The B' pairs (0.01, 0.005) then (0.005, 0.0025), per cell, with GRID-x if neither pair agrees, follow GC2 C1.
  - R2x' is SEQ[ib+1]; R2y' uses bl_n 639; R2xy' is run when |d_y| + |d_x| > 1%; Vf follows R106:145.
  - CAP follows R106:153, using a default-cap run at B'.
  - NODE uses bl_edge interp at B'.
  - FREE uses kinf 1e-14 for F4 cells and nutinf_rel 0.1 (1e-3 ×100) for default cells; S-A FREE is logged only.
  - The k-ω setting per cell comes from the JSON: 17 cells at F4 and 8 at the default, which I confirmed.
  - The d_F8 rule and the 4% line follow GC2 C4.
  - KNOB: no R2x or R2y result is bit-identical to B, and no step or grid record differs from its setting.
- Recomputed from JSON: passes 17/1/3/7 against baselines 6/1/12/0; scores 40.7/36.9/26.1/36.3; the band-edge lists; G and the NOT CONVERGED lists; #84 decisions. All match the write-up.
- Re-ran two decisive jobs with the committed script (S-A b1n F8 dx 0.005 at R1 caps and at R0). The values are bit-identical to the JSON and d_cap matches.
- verify_logs on turbmom_r115_defaults.py: OK. pytest tests/test_r115_apg_clip.py: 4 passed.
- Implementation check: the log matches the D68 rows.

WHAT THE RESULT MAY CLAIM: the APG re-read under F8 and the frozen per-cell rule (Principle 6→17, k-ω 1→1, S-A 12→3, Result 61 0→7; scores as stated); #84 refuted for Result 61 and undecided for the others; the solver fact about the step rules reading the domain tail.

WHAT IT MAY NOT CLAIM: that the Principle reads highest, or is above k-ω or Result 61, in any distinguishable sense; that S-A is less accurate on APG at F8 (it fails on convergence labels); that F8 alone caused any change for the Principle, k-ω or S-A; anything about a law; x = 600.

NOT CHECKED: the full verify_logs replay of turbmom_r115_rescore.py (about 210 min on 4 processes; over the time limit), so the log is reproduced only for 2 of 270 jobs. The D68 logs themselves. Whether the R113 S-A cells were CAP-tested at R106 on the same basis.
