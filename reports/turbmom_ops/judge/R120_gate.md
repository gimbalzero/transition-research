# Judge GATE: R120

JUDGE REPORT  mode=GATE  item=R120  commit=bd9277b
VERDICT: FROZEN WITH LIMITS
Two independent implementers would build the same test from this file, and its pass rule and bands are R118's. But the file misstates three things: how many changes it makes, the size of the target/input mismatch, and what was knowable before the freeze. Those statements must be corrected before launch.

FINDINGS (most serious first)

1. **The headline is already fixed by committed files. The run cannot have an unknown outcome.** The conv log (4b2f437) prints sigma = 4 C_f at L3 for all 11 stations. R118's apg log prints the targets. I divided one by the other. The c1 column gets 1/11 (X 178.875, -0.67%). k-ω gets 1/11 (91.125, +1.45%). S-A gets 1/11 (310.0, +2.61%). Everything else is outside ±3%.
   - R120.md:28-32 says "the errors against the DNS are not [known]". That holds only for the author's private knowledge, not for the record.
   - **Required:** state that the counts can be computed from the conv and R118 logs before this commit, and that the R120 run is a reproduction, not a test whose outcome was open.

2. **"Exactly R118 §3.3, with one change" (line 42) is false.** The levels also change, from R118's (n320, dx 1)/(n640, dx ½) to L2/L3 (lines 57-59). This was chosen after the conv log showed S-A L1-L2 = 2.142% at X 91.125.
   - I checked the committed numbers under R118's levels: c1 L2 -0.79%, k-ω +1.48%, S-A +2.75%, with L1-L2 differences of 0.034%, 0.215% and 1.341%. No verdict flips, so this is not a rescue.
   - **Required:** declare it as a second change and say why it was made.

3. **(b) The target and the input are inconsistent by more than the file says.** Lines 36-38 and §6.3 give the mismatch as "about 0.3% in C_f".
   - I computed 2(U_e,raw/U_e,σ4 - 1) at the 11 stations: +0.58, +0.98, +1.25, +0.45, +0.51, +0.31, +0.52, +0.95, +0.77, +0.30, +0.92%. Sigma 8 gives almost the same values.
   - The sign is the same at every station, so it biases the errors positive, up to 1.25%. The residual std of U_e is 0.2%, with peaks of 0.67%.
   - The model C_f is 2τ_w/U_e,smoothed² (`turbmom_rkein_conv.py:34`). The target uses raw U_e. The rule is still unambiguous, but the comparison carries this offset.
   - The S-A X 310 pass sits 0.39 points inside the band. That is less than the offset at that station (0.51%) and below the roughly 0.7% sigma 4/sigma 8 difference reported in the WIP (line 16).
   - **Required:** correct the mismatch figures. Add a rule that a pass whose margin is below the station's mismatch, or below its sigma 4/8 difference, is reported "not distinguishable".

4. **(a) The order of events is only partly disclosed.**
   - a6cce02 (17:30) records marches already run at sigma 2, 4, 8 and 16 (WIP lines 13-17). The freeze at c035800 (17:46) says "before any smoothed march is run" (WIP:31) and cites the sigma 16 march finding as part of its reason (line 51).
   - The candidate set {2, 4, 8, 16} and the 10% threshold were therefore written with march behaviour in view. Sigma 4 sits exactly at the threshold (0.10 against "at most 10%").
   - No committed script reproduces the selection table. c035800 touched only the WIP, and the table's column labels contradict each other: "wrong-sign fraction" holds APG-signed fractions.
   - Whether the paused helper read the target is not recorded.
   - Mitigation: sigma is a weak lever, since sigma 4 and 8 agree within about 0.7%. The material choice is whether to smooth at all, made after R118 failed. That is disclosed (lines 33-35, §6.2) and owner-approved.
   - **Required:** R120 §1 must cite a6cce02's sweep and say that the selection table is not reproducible from a committed script.

5. **Sigma 8 does not fit the freeze's own rule, and the sensitivity check only goes one way.** The freeze rule caps sigma below δ99_min/2 = 5.9 (WIP:49) so that it does not smooth the layer's own scale, and sigma 8 is above that cap. A sigma 4/8 difference therefore cannot be attributed to noise alone. Sigma 2 is not run. **Required:** state both points in §4.

6. **k-ω's only pass is at X 91.125, next to the start transient.** The transient is not converged, moves by up to 5% with the Picard cap, and the cap moves C_f by 0.19% at X 90 (conv log). §3 covers the case where that row fails, not the case where it passes. **Required:** a pass there must carry the same transient note.

7. **The ±3% band is a convention, not a measured spread.** The data README says "Uncertainty: none stated in the dataset" (README:59). This is acceptable as R118's frozen band. It must be stated, kept separate from the numerical error (L2-L3 ≤ 0.45%) and from the mismatch in item 3.

8. **Minor: line 10 says "versioned input change", but no version name is given for the input.**

The pass rule (lines 69-74), the SEEN classification (lines 14-18), the headline-only use of sigma 4 and the ban on sigma 8 counting (lines 92-97) are clear and adequate. The default path is untouched: `turbmom_d70_t2p.py:72` reads `if ue_sigma:`.

WHAT THE RESULT MAY CLAIM: per-column counts on 11 SEEN rows with sigma = 4 smoothed U_e, in-house interim, at L2/L3, reproduced from what was already committed.

WHAT IT MAY NOT CLAIM:
- that it was blind or predictive;
- that the closure improved over R118;
- a near-edge pass (S-A X 310) as distinguishable;
- that sigma 8 agreement validates sigma 4 as noise-only;
- that k-ω's X 91 pass is free of the start transient;
- any ranking, SU2, or 2-D/3-D result.

NOT CHECKED:
- I did not re-run `tools/verify_logs.py` on `turbmom_rkein_conv.py`. The supplied copy is not a git worktree, and running in place would write into it.
- The helper's original scripts and any target reads: they are not committed.
- The sigma 8 numbers: none are committed at the current code.

Files: /tmp/claude-0/s/755704392552/scratchpad/r120gate_bd9277b/reports/turbmom_results/R120.md, /tmp/claude-0/s/755704392552/scratchpad/r120gate_bd9277b/reports/turbmom_ops/rkein_convergence_WIP.md, /tmp/claude-0/s/755704392552/scratchpad/r120gate_bd9277b/validation/turbmom_rkein_conv.log, /tmp/claude-0/s/755704392552/scratchpad/r120gate_bd9277b/validation/turbmom_r118_apg.log
