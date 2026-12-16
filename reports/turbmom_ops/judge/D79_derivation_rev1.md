JUDGE REPORT  mode=DERIVATION (re-review)  item=D79 rev 1  commit=6f60925437b0805db86a540b3701e84a76afea4d
VERDICT: SOUND WITH LIMITS (6f60925)
Five of the six fixes are resolved. Fix 4 still leaves two choices open, and either one can turn the outcome into VOID for one implementer and PASS/FAIL for another. K2 is therefore not yet closed.

Commit note: the requested commit 69da7d55 does not exist in any ref. I judged 6f60925, the head of origin/claude/d79-canonical-limit-constants, as the coordinator's correction instructs. Diff range: 80a177e..6f60925.

FIX-BY-FIX
1. σ* is resolved. It is now "fitted" in the registry draft, D79.Kin and §12. The fitted count is 1.
2. Resolved, with residue (findings 3 and 4).
   - a₁ and Sk/ε are registered as theory outputs at a chosen window, as screen inputs.
   - 4.73 and 29.8 are moved to group "reference-flow".
   - K_o, the spectrum shape, kp, N, the window bounds and the averaging rule are added as chosen.
   - My class count of the draft: fitted 1, measured 1, chosen 11 (10 plus the skeleton), reference-flow 2, exact 7. This matches the status line, §12 and the draft note.
3. K1 is resolved.
   - §12 and K1a declare that K1 carries no evidence.
   - I re-derived P7 by hand: α = (1/n)(ε/P), so β/β* − α = (1/n)(1 − ε/P).
   - verify_logs on validation/turbmom_d79_canonical_constants.py: OK.
4. Partly resolved. Now fixed: the grid, N 4000, y_a 1e-3, Y 1000, the boundary values (consistent with E5), the averaging (in ln y⁺ over 50-300), e_num (one-at-a-time, primary set, ≤ 0.02), VOID with one pre-committed refinement, the verdict set (W_mean × Saffman) and the pass/kill rule (§0, unchanged). u_pred is defined as the max − min over the eight sets with no verdict role. No numeric value is stated in advance; the author says so, and this is a limit (see below). Two forks remain open (findings 1 and 2).
5. Resolved. The "±0.1" is dropped and ±0.3 is labelled chosen. The fit-range mismatch is stated, and the 350-830 reading is added.
6. Resolved. The n = 1 reading is scheduled, and the decay exponent is not claimed to be fixed.

Nothing found tainted by results:
- No band is widened.
- No new verdict claim is made.
- No B exists. I searched every ref: there is no k2 script, and the K1 script and log hold no B. The pickaxe search for turbmom_d79_k2 hits only f9f8110.
- The new readings (the Wilcox set at κ 0.408, which I checked; n = 1; 350-830) have no verdict role.

FINDINGS
1. Fork in the convergence test (§12 Grid).
   - The rule is "max residual … < 1e-10" with no stated scaling of the residual.
   - Reading A: the ω equation in its natural form. At y_a = 1e-3, ω ≈ 1e8 and βω² ≈ 1e15, so an absolute 1e-10 is unreachable in double precision. The run does not converge, and K2 is VOID.
   - Reading B: the residual scaled, or written in ln ω. The run converges and gives a verdict.
2. Fork for the other seven sets (§12 Other sets).
   - "That run VOID" is stated, but nothing says what happens to P79b/c when a non-primary set does not converge.
   - Reading A: K2 is VOID. Reading B: the range is taken over the sets that converged. Reading C: kill.
3. Wording added in 711e061 (§11) breaks fix 2. It reads "a blind intercept test (K2) of a fully theory-set skeleton", but σ* is fitted and fix 2 bars "theory" credit.
4. Stale counts are left in the text. Line 186 of the entry (R4) still says "fitted 0 … measured 3, chosen 5". §12 explicitly supersedes only §5 and the status line. The K1 log header still prints "sigma* 0.5 chosen". In the draft, the reference-flow entries have class "chosen". tools/constants.py does not read "group", so a mechanical count gives chosen 12 plus the skeleton.
5. Minor forks below the e_num bound:
   - interpolation of the diffusivity at cell faces;
   - k positivity or clipping during Newton;
   - the exact mixing-length start;
   - U⁺(y_a) = 0 versus y_a.
   Each moves B by much less than 0.02 if Newton converges to the same root. I did not run this.

REMAINING REQUIRED FIXES
1. In a dated amendment, before any B is computed, define the convergence criterion without ambiguity: give the residual scaling, or state that the criterion is on the update only.
2. In the same amendment, state the outcome of P79b/c when any non-primary set, or any check run, does not converge.
3. Remove or qualify "blind … fully theory-set" in §11, and mark R4 (line 186) as superseded.

K2 MAY NOT RUN: findings 1-2 leave the VOID versus decided outcome to the implementer. Once a dated amendment closes them, without touching the band, κ, B_req or the sets, K2 may run as frozen at that commit.

WHAT THE RESULT MAY CLAIM: the exact canonical-state algebra (E1-E7, P7). If K2 passes, the claim is limited to this: within a chosen ±0.3 tolerance, at κ 0.384, for these screen-grade inputs, with fitted 1, measured 1, reference-flow 2 and chosen 10 plus the skeleton.
WHAT IT MAY NOT CLAIM:
- zero fitted, or tier-0a;
- "derived", "theory-set" or "blind theory" constants;
- that EDQNM predicts B;
- robustness across measured κ;
- a prediction uncertainty. u_pred is not stated in advance, and the source's numerical error is unknown;
- the numerical accuracy of the seven non-primary sets, since e_num is computed on the primary set only.

NOT CHECKED: the K2 integration, which does not exist (I may not write code); Wilcox's provenance for σ*; any computation outside git.
Files: /tmp/claude-0/s/755704392552/scratchpad/d79r1/reports/turbmom_derivations.md (D79 §0, §11, §12); /tmp/claude-0/s/755704392552/scratchpad/d79r1/reports/turbmom_ops/constants/drafts/d79_canonical_komega.json; /tmp/claude-0/s/755704392552/scratchpad/d79r1/reports/turbmom_ops/claims/D79.json
